# Publishing translated pages

The repository contains the HTML served by GitHub Pages. Edit each language version directly. The Play and MusicBox publishing scripts stage and push release notes only.

1. Create the English page at its public path using an existing page as a template. For each translation, mirror that path under the lowercase language tag. For example, `about.html` pairs with `pt-br/about.html`. Use `index.html` for the homepages.
2. Translate the copy, image descriptions, link labels and metadata. Preserve section IDs. Link to translated pages when available. Use the resource title when linking across languages. Use file-relative paths for navigation, shared downloads, images and CSS. For example, link from `pt-br/about.html` to `../images/me.png`. Link to the explicit `index.html` filename when targeting a homepage so it also opens directly from disk.
3. For a new language, add its HTML language tag, native name, translated navigation label and Apple badge locale to `LANGUAGES` in `sync_languages.py`. Use the language tag for the URL folder, even when Apple's badge uses a regional code. For a right-to-left language, also add the tag to `RTL_LANGUAGES` so the HTML root gets `dir="rtl"`. Add only finished translations to its folder.
4. From the repository root, run `python3 _tools/sync_languages.py` (Python 3.9+). It discovers matching files and updates their canonical links, reciprocal alternates, and footer switchers. It also rebuilds the sitemap, including standalone pages and omitting redirects and pages marked noindex.
5. Preview from the repository root with `python3 -m http.server 8000 --bind 127.0.0.1`. Open the translated URL, follow its language links, and check the diff. Publish the HTML and sitemap together through the usual repository workflow.

## Translation conventions

The current site languages cover the homepage, app catalog, previous work, bio, blog index, and six press kits. The language registry lists their tags and native names. The Simplified Chinese MusicHarbor kit has its own iPhone and iPad screenshots, downloadable archive, and mainland China pricing. Preserve those when updating that kit. Traditional Chinese uses the script tag `zh-Hant` under `/zh-hant/`, the `zh-tw` badge artwork, and the shared screenshots and US pricing. To identify existing translations for an English page, look for its relative path in the locale directories. The old Chinese press-kit URL redirects to its new location.

Preserve the author’s voice, product names, factual claims, and release dates. Translate titles, descriptions, social metadata, meaningful image descriptions, and accessible control labels. Keep quoted prices in their original market and currency, label US prices clearly, and verify any new local price with an authoritative source. Flag conflicting source facts in the handoff.

Write each page as an editor addressing a native speaker of that language. Read the whole English passage to understand what the author means, then choose the phrasing, word order, and level of formality a local reader would expect. Translate a sentence as a unit even when a link or emphasis splits it across HTML elements. Keep first-person recollections personal and attributed quotations faithful to their speakers.

Check feature names against the app’s localized interface when available. Use those names for buttons, menus, and actions, and use idiomatic language in the surrounding prose. For screenshot descriptions, identify what the screen shows. Distinguish a button the reader can see from an instruction to press it. Preserve artist names, album titles, and the search query shown in an image.

Before publishing, read every page in the target language on its own, including navigation, image descriptions, tables, and sharing metadata. Rewrite awkward passages, then compare them with the English for facts, tone, omissions, and accidental additions. Apply the same review to any machine-generated draft. Link checks and language detection verify technical properties only.

Keep App Store IDs, external destinations, download targets, and fragment IDs. Reuse shared screenshots and the document icon in `images/press-kit-icon.svg` for translated press-kit badges. Use plain resource titles for cross-language links, without a repeated language suffix.

Check the native footer language selector on a homepage and a nested page, including its ordinary links with JavaScript disabled. Test both the local server and an HTML file opened from disk. Verify that each translated page lists the same versions in its selector and reciprocal hreflang links, has its own absolute canonical URL, and appears in `sitemap.xml`. Homepage canonicals end in a slash.

## App Store download badges

The site serves Apple’s original web SVGs from `images/app-store-badges/<apple-locale>/`. The 56 locale folders include every choice in Apple’s web selector plus Hindi (`hi-in`) from its bulk artwork package. Each folder contains `black.svg` and `white.svg`. Brazilian Portuguese uses `pt-br` and European Portuguese uses `pt-pt`. [Apple Marketing Tools](https://toolbox.marketingtools.apple.com/en-us/app-store/us/app/1440405750) · [Apple’s badge guidelines](https://developer.apple.com/app-store/marketing/guidelines/)

When adding a language, use the appropriate directory name as the last value in its `LANGUAGES` entry. For example, the French pages under `/fr/` use `("Français", "Langue", "fr-fr")`. Copy an existing badge image, translate the accessible text, keep the app’s destination, and run the sync script. It writes the correct relative image path into the HTML. A missing white variant uses the same locale’s black artwork.

For artwork updates, download **Download on the App Store** under **Download (All Versions)** on Apple’s guidelines page. Use the supplied SVGs at their original proportions. The archive’s `IN` folder contains Hindi, `CZ` contains Czech, and `HKTW(TC)` supplies both `zh-hk` and `zh-tw`. For Hebrew, use `HB`, the revision used by Apple’s web selector.
