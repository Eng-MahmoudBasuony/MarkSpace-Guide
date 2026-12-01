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
