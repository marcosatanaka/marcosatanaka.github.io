# Localization

For a new language, a new translation, or a change to an existing translated page, follow the [localization and publishing guide](_tools/README.md). It covers page discovery, the language registry, shared assets, and local preview.

Write the localized copy directly in the target language. If starting from an existing translation, edit it passage by passage with the same care as a new translation. Read the finished page for fluency and compare it with the source for meaning. This includes quotations, feature names, metadata, and screenshot descriptions.

Edit the static HTML at the matching paths. After adding a page or language, run `python3 _tools/sync_languages.py` from the repository root and include the generated HTML and sitemap changes in the same commit.
