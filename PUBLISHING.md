# Documentation publishing

This repository contains public documentation and synthetic screenshots. Keep application source, account data, tokens and backup files out.

GitHub Pages serves the `main` branch, `/docs` directory. Entry points are `docs/index.html` (Arabic) and `docs/en.html` (English). Styling and interaction are shared in `docs/style.css` and `docs/site.js`. The site has no runtime package dependencies, tracking or paid services.

## Edit and build

Edit bilingual content in `scripts/build_site.py`. Provider notes are preserved separately in `scripts/provider-notes.json`. Run:

```sh
python3 scripts/build_site.py
python3 -m http.server 4179 --directory docs
```

The generator writes both HTML pages and localized `content-*.json` files. It also includes complete native HTML guides for readers without JavaScript or when interactive content cannot load.

## Verify

Use a local installation of the free `@playwright/test` package. Set `PLAYWRIGHT_PACKAGE_JSON` to the absolute path of the package.json belonging to that installation if it is outside this repository, then run:

```sh
node scripts/check_site.mjs
```

`GUIDE_URL` can target a deployed site (include the trailing slash). Checks cover both languages at three widths, every guide step, image enlargement, Escape and focus restoration, carousel keyboard controls, FAQ, native fallback and old direct links. Screenshots are written to ignored `.preview/`.

Before publishing, inspect mobile and desktop captures and all new assets. Check relative links, the complete staged file list and provider instructions. Never copy application history into this repository. Review Pexels eligibility and availability on official pages before changing its instructions; do not imply that paused key issuance is available.

After push, confirm that both deployed HTML pages, scripts, content and images match the committed files. Documentation deployment does not change the extension, its version, or its store publication status.
