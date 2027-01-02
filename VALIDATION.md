# MarkSpace 1.55.0 public guide · January 2, 2027

The public listing and the developer dashboard both displayed 1.55.0. The badge and both readers now use 1.55.0. The review notice was removed and the release notes moved to Latest versions.

Five version tests, 48 pages, 322 reader layouts, 335 walkthrough checks and 74 suggestion checks passed. The English mobile and Arabic desktop landing pages were inspected after promotion.

# MarkSpace 1.55.0 guide preview · January 2, 2027

The review preview keeps the public badge at 1.54.1. Step 5 in both workspace chapters shows the default destination in a blank workspace. Both screenshots came from the extracted 1.55.0 candidate in offline profiles with sample data. The saved link appeared as a single card without a folder card.

Both screenshots and the Arabic mobile and English desktop landing pages were inspected. Five version tests, 48 pages, 322 reader layouts, 335 walkthrough checks and 74 suggestion checks passed.

# MarkSpace 1.54.1 public guide · January 1, 2027

The public Chrome Web Store listing returned 1.54.1 at 21:49 UTC. Both languages show that version in the badge and guide. The bilingual release notes now appear under Latest versions. The review notice has been removed.

All 48 pages passed link, asset, version and step checks. Five Store version tests, 322 reader layouts, 335 walkthrough checks and 74 suggestion checks passed. The Arabic and English landing pages were also inspected at 390 and 1440 pixels.

# MarkSpace 1.54.1 guide preview · January 1, 2027

- The review notice covers the changes from 1.53.0 through 1.54.1. Both languages kept the public badge at 1.52.0 during this local check.
- Verified 23 chapters and 88 numbered steps per language. All 48 pages passed local link, asset and step checks. The workspace and private item chapters use seven new screenshot pairs with sample data.
- Checked 322 Chromium reader layouts in Arabic and English at 320, 390, 768, 1024, 1440, 1809 and 2560 CSS pixels. Verified screenshot order and language in both new chapters, then reviewed mobile and desktop captures.
- The walkthrough and suggestion suites passed 335 and 74 checks. Five version extraction tests passed. These checks cover the documentation only. Store status and live deployment require separate verification.

# Illustrated guide 2.0 · December 24, 2026

The manual covers MarkSpace 1.38.7. This documentation update leaves the extension and its store listing unchanged.

- Verified 21 chapters with 75 numbered steps per language. The build checks local links, matching step anchors, release history and documented version across 44 HTML pages.
- Captured 50 localized screenshots from the extension using sample data. Older interactive walkthroughs remain available and are labeled separately.
- Checked all 168 reader layouts in Chromium at 320, 390, 768 and 1440 CSS pixels in Arabic and English. Exercised menu focus, search, language switching, zoom, Escape, appearance preferences, reading position and no-script access.
- The existing walkthrough and suggestion suites passed 335 and 74 checks respectively. Five version extraction tests passed.
- These are documentation checks. They do not certify third-party account access, live sync, store distribution, API eligibility or behavior in other browsers.

# Guide redesign validation — December 1, 2026

This change updates the public documentation site only. It does not change the extension package, store version or private application source.

## Checked

- 221 browser interaction checks across Arabic and English at widths of 360, 768 and 1440 pixels.
- All six feature guides, the item-type comparison guide, and every step; previous/next navigation and the final return action.
- Image enlargement, Escape, focus restoration and body scroll locking.
- Carousel selection, wraparound, keyboard tab navigation and manual controls; no automatic rotation.
- FAQ interaction, direct guide links and existing backgrounds/sync fragments.
- No horizontal overflow or broken images in the tested layouts.
- Complete native illustrated guides when JavaScript is disabled or localized content cannot load.
- All relative file references resolve; public files were checked for local paths, credentials and private application code.
- Footer image has an alpha channel and transparent exterior. Supplied brand originals remain separate and unchanged.

## Scope and limits

Screenshots use a disposable, isolated browser profile with example bookmarks and a sample tab. Optional tab access was pre-granted in this screenshot fixture. No real Google account or Pexels key was used. Sync screenshots explain where to connect; they are not evidence of live cloud synchronization. These checks validate the guide website, not multi-device extension behavior.

Browser checks use Chromium. Safari and Firefox have not been manually tested. Native dialogs and the static fallback avoid requiring a paid service or a third-party runtime library.

The provider’s paused key issuance and wallpaper-use restrictions were rechecked against the official Pexels API and help pages on December 1, 2026. The guide keeps dated provider notices and recommends local image upload first.

## Item-type comparison

The carousel includes a real example folder, website link and sticky note in one screenshot. Both language versions use English sample names and content. Three localized descriptions explain the purpose of each type and open the matching creation step directly. Link cards show the website favicon and its existing ambient treatment; the guide does not imply a custom photo-background capability for links.

## Published-version badge

- Confirmed public store version 0.29.2 on December 1, 2026. Development version 0.30.0 is not used as the published badge.
- Five extraction/persistence tests pass: listing identity, whitespace and four-part versions, missing/ambiguous metadata, invalid components and no repeated commit for unchanged data.
- Browser checks pass in both languages at 360 and 1440 pixels, including update from mocked published metadata, rejection of development metadata, and network/no-script fallback. The full 221 interaction checks also pass.
- The automatic workflow is verified separately after pushing; live approval of a future extension revision cannot be simulated as a real store publication.

Automatic refresh verification on December 1, 2026:

- Push-triggered store check: https://github.com/Eng-MahmoudBasuony/MarkSpace-Guide/actions/runs/46570579595 — succeeded.
- Manual end-to-end refresh, including the explicit Pages build request: https://github.com/Eng-MahmoudBasuony/MarkSpace-Guide/actions/runs/46571046259 — succeeded.
- Both live language pages display 0.29.2, matching the published-channel metadata and public store listing. No private-source release number is exposed as published.

## Task-based illustrated guides — December 1, 2026

- Each feature is split into independently selectable topics. Desktop uses a side menu; mobile uses an expandable Guide topics menu. Changing a topic resets its short step sequence, and completing it returns focus to the topic menu.
- Bookmarks begins with Folder / Link / Sticky note comparison and English sample examples. Separate topics cover creation, editing, moving, folder covers and deletion; direct carousel actions still open the matching creation form.
- Ten new screenshots were captured from the preserved 0.29.2 store distribution in a disposable browser profile, using synthetic English examples and the approved landscape. No user bookmarks, account or API key was used. The private application source is unchanged.
- All 335 browser interaction checks passed in Arabic/English at 360/768/1440 widths: every topic/step/image, zoom, keyboard focus and Escape, carousel, FAQ, old direct links, no horizontal overflow, native no-script and content-failure fallback. Five published-version parser tests also passed.
- Generated HTML/content rebuilt successfully; existing release metadata and updater remain unchanged. These documentation checks do not assert live Google synchronization or provider-key eligibility.

## Feature suggestions — December 1, 2026

- A Suggest a feature navigation entry opens the new section in both languages. Readers can browse existing public feature issues and react/comment rather than duplicate them.
- A short required title/use-case form and optional proposed behavior lead to a review screen. Editing keeps the draft in page memory. Only the visitor's explicit Continue on GitHub link opens the issue form in a new tab; final creation requires their GitHub account and confirmation. No suggestion data is sent while typing or reviewing, and drafts are not persisted locally.
- Added a public GitHub issue form with matching field IDs and title prefix. GitHub's documented template/field query parameters prefill it. URL encoding is bounded below 7,000 characters at maximum Arabic input lengths; preview content is rendered as plain text.
- Public visibility, account requirement, exclusion of personal/secret data and no promised implementation date are disclosed before continuing. A direct GitHub link remains available without JavaScript; the form works even if walkthrough content fails to load.
- Passed 74 dedicated browser checks across AR/EN and 360/768/1440 widths, all 335 guide interaction checks, five release parser tests and YAML validation. Tested blank/whitespace inputs, optional text, editing, safe special characters, maximum encoded drafts and navigation/layout.
- No live suggestion was created for testing. Final authenticated GitHub submission was not exercised. Existing application/store release remains unchanged.

Reference: https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue

## Checklist and session previews · December 24, 2026

Captured 18 localized images in isolated Chromium using synthetic data on development build 1.40.7. Verified the countdown with both counter styles after saving and reopening a checklist. The initial fixture used a regular bookmark URL and the timer rejected it. Repeating with a MarkSpace note URL worked.

The guide checker passed 44 pages. The reader suite passed 294 layouts. After updating the widget illustration, all preview images decoded without horizontal page overflow on notes, sessions and widgets in both languages at 320 and 1440 pixels. The 74 suggestion checks and five version tests passed. These previews do not establish store availability or test live sync.
