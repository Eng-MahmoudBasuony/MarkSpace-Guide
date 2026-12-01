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

## Published-version badge

`docs/release.json` records only a version confirmed in the public Chrome Web Store listing. It does not read the private application's development branch or package version.

The `Refresh published extension version` workflow runs approximately every 15 minutes, can be dispatched manually, and runs when its extraction script changes. It uses a standard public-repository runner and the built-in repository token; no store credentials, additional key, paid runner, artifact storage or private-source access is needed.

The updater validates the listing identity and one explicit Version field. Missing, malformed or ambiguous metadata fails without replacing the last confirmed file. An unchanged version produces no commit. After a changed version, the workflow regenerates both static pages, commits only public metadata/pages and explicitly requests a Pages build (token-authored commits alone do not trigger legacy Pages builds).

The browser checks the small same-origin JSON file on load, on returning to the tab and every five minutes while visible. The server-rendered badge remains usable without JavaScript or a network response. Development-channel data is rejected. This is periodic updating, not an instant store-publication event: Google caching, Pages deployment, delayed scheduled runs or GitHub's inactivity rules can delay changes.

Run extraction tests with `python3 -m unittest discover -s scripts -p 'test_store_version.py'`. Refresh locally with `python3 scripts/update_store_version.py` before rebuilding the pages. The public source is https://chromewebstore.google.com/detail/markspace/hchbjfgdblmjefgmemealomnbmpnleoa?hl=en.

## Suggestions

The public suggestion form opens `.github/ISSUE_TEMPLATE/feature-request.yml` in this repository. Keep its `use-case` and `behavior` IDs aligned with the prefill parameters in `docs/site.js`. GitHub Issues must remain enabled. Review and editing happen only in page memory; do not add tracking, automatic issue creation or a credential to client code. The visitor completes submission on GitHub. Test with `node scripts/check_suggestions.mjs` using the same Playwright setup above.
