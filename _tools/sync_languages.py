"""Refresh language navigation and the sitemap for the checked-in static pages."""
from collections import defaultdict
from html import escape
from html.parser import HTMLParser
from os.path import relpath
from pathlib import Path
import re
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://marcosatanaka.com"
# HTML language tag: native name, navigation label, Apple badge locale
LANGUAGES = {
    "en": ("English", "Language", "en-us"),
    "pt-BR": ("Português (Brasil)", "Idioma", "pt-br"),
    "zh-CN": ("简体中文", "语言", "zh-cn"),
    "de": ("Deutsch", "Sprache", "de-de"),
    "fr": ("Français", "Langue", "fr-fr"),
    "es": ("Español", "Idioma", "es-es"),
    "it": ("Italiano", "Lingua", "it-it"),
    "ja": ("日本語", "言語", "ja-jp"),
    "ru": ("Русский", "Язык", "ru-ru"),
    "ar": ("العربية", "اللغة", "ar-ar"),
    "nl": ("Nederlands", "Taal", "nl-nl"),
    "pl": ("Polski", "Język", "pl-pl"),
    "tr": ("Türkçe", "Dil", "tr-tr"),
    "ko": ("한국어", "언어", "ko-kr"),
    "sv": ("Svenska", "Språk", "sv-se"),
    "da": ("Dansk", "Sprog", "da-dk"),
    "zh-Hant": ("繁體中文", "語言", "zh-tw"),
    "vi": ("Tiếng Việt", "Ngôn ngữ", "vi-vn"),
    "id": ("Bahasa Indonesia", "Bahasa", "id-id"),
    "hi": ("हिन्दी", "भाषा", "hi-in"),
    "uk": ("Українська", "Мова", "uk-ua"),
    "th": ("ไทย", "ภาษา", "th-th"),
}
RTL_LANGUAGES = {"ar"}


class Head(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.indexable = True
        self.canonical = None
        self.feed(html.partition("</head>")[0])

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("name", "").lower() == "robots":
            if {"noindex", "none"}.intersection(re.split(r"[,\s]+", attrs["content"].lower())):
                self.indexable = False
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            self.indexable = False
        if tag == "link" and "canonical" in attrs.get("rel", "").split():
            self.canonical = attrs["href"]


def url(path):
    path_url = "/" + path.as_posix()
    if path.name == "index.html":
        return path_url.removesuffix("index.html")
    return path_url


def update_page(html, language, versions):
    # These pages use the same head and footer convention as the English site.
    html = re.sub(r'^    <link rel="(?:canonical|alternate" hreflang="[^"]+)" href="[^"]+">\n',
                  "", html, flags=re.M)
    html = re.sub(r'^        <nav class="language-switcher".*?^        </nav>\n',
                  "", html, flags=re.M | re.S)
    head = [f'    <link rel="canonical" href="{ORIGIN}{url(versions[language])}">']
    _, language_label, badge_locale = LANGUAGES[language]

    def badge_src(match):
        directory = Path("images/app-store-badges") / badge_locale
        badge = directory / match["style"]
        if not (ROOT / badge).is_file():
            badge = directory / "black.svg"
        if not (ROOT / badge).is_file():
            raise ValueError(f"Missing App Store badge for {language} in {directory}")
        return f'src="{relpath(badge, versions[language].parent)}"'

    html = re.sub(r'\bsrc="(?:\.\./)*images/app-store-badges/[\w-]+/(?P<style>black\.svg|white\.svg)"',
                  badge_src, html)
    nav = [
        f'        <nav class="language-switcher" aria-label="{language_label}">',
        f'            <label hidden>{language_label}',
        '                <select autocomplete="off">',
    ]
    fallback = []
    for tag, (label, _, _) in LANGUAGES.items():
        if tag in versions:
            path = escape(url(versions[tag]))
            head.append(f'    <link rel="alternate" hreflang="{tag}" href="{ORIGIN}{path}">')
            href = escape(relpath(versions[tag], versions[language].parent))
            selected = " selected" if language == tag else ""
            nav.append(f'                    <option lang="{tag}" dir="auto" value="{href}"{selected}>{label}</option>')
            if language == tag:
                fallback.append(f'                <span lang="{tag}" aria-current="page">{label}</span>')
            else:
                fallback.append(f'                <a href="{href}" lang="{tag}" hreflang="{tag}">{label}</a>')
    script = relpath("language-switcher.js", versions[language].parent)
    nav.extend([
        "                </select>",
        "            </label>",
        '            <div class="language-links">',
        *fallback,
        "            </div>",
        f'            <script src="{script}"></script>',
        "        </nav>",
    ])
    if "</head>" not in html or "    </footer>" not in html:
        raise ValueError(f"Expected a head and footer in {versions[language]}")
    direction = ' dir="rtl"' if language in RTL_LANGUAGES else ""
    html = re.sub(r'<html lang="[^"]+"(?: dir="(?:rtl|ltr)")?',
                  f'<html lang="{language}"{direction}', html, count=1)
    html = html.replace("</head>", "\n".join(head) + "\n</head>", 1)
    if len(versions) > 1:
        html = html.replace("    </footer>", "\n".join(nav) + "\n    </footer>", 1)
    return html


def main():
    groups = defaultdict(dict)
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    folders = {tag.lower(): tag for tag in LANGUAGES if tag != "en"}
    for file in sorted(ROOT.rglob("*.html")):
        path = file.relative_to(ROOT)
        if any(part.startswith((".", "_")) for part in path.parts):
            continue
        lang = folders.get(path.parts[0], "en")
        key = path if lang == "en" else Path(*path.parts[1:])
        groups[key][lang] = path

    for key, versions in groups.items():
        if "en" not in versions:
            raise ValueError(f"Missing English page for {key}")
        for lang, path in versions.items():
            file = ROOT / path
            source = file.read_text(encoding="utf-8")
            head = Head(source)
            if not head.indexable:
                if len(versions) > 1:
                    raise ValueError(f"Translation group contains a non-indexable page: {path}")
                continue
            if len(versions) > 1 or 'class="language-switcher"' in source:
                updated = update_page(source, lang, versions)
                if updated != source:
                    file.write_text(updated, encoding="utf-8")
            elif head.canonical and head.canonical != ORIGIN + url(path):
                continue
            ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = ORIGIN + url(path)

    ET.indent(sitemap, space="  ")
    (ROOT / "sitemap.xml").write_bytes(ET.tostring(sitemap, encoding="utf-8", xml_declaration=True) + b"\n")


if __name__ == "__main__":
    main()
