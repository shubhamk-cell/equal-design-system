# Changelog

Versions follow [semantic versioning](https://semver.org): major when a token or component is removed or renamed, minor when one is added, patch when a value changes.

## 2.1.2 (2026-12-14)

Values are those of the Figma export of 2026-12-14T17:10:44Z. A patch: one component looks different, with the same key, variants and tokens. 734 tokens, 62 text styles.

- **Green Card · Android** now follows the Green Card frames in the EQAI Android file (Notification flow · v3, 2987:3994), which replace Green Card v2 as its source: a black card with a soft lime glow, the caller (avatar and name) and the Equal logo, one line from Equal fading into lime, and below it a black View in app footer. With actions adds one tinted lime pill with a lime key line and one grey pill. The live header (dot, status, timer) is gone.
- Kept from the DS where the frames differ: the contact avatar instead of a photo, and View in app in `labelLarge` (14) where the frame uses 13.

## 2.1.1 (2026-12-14)

Values are those of the Figma export of 2026-12-14T16:08:41Z. A patch: the two call-surface components look different, with the same keys, variants and tokens. 734 tokens, 62 text styles.

- **Live Activity · iOS** now looks like the cards on the EQAI iOS Notifications page: a timer chip with the call direction, a status line that fades into the brand colour, a tinted Join pill with a brand key line, a soft brand glow on the Lock Screen (light and dark), and the Equal mark in Compact and Minimal. Compact is drawn as one 230 × 36 pt pill.
- **Green Card · Android** now looks like Green Card v2 in the EQAI Android file: a frosted near-black shell with a soft lime glow, a glowing live dot, a glossy lime panel and 32 dp action chips.
- Kept from the DS where the product cards differ: the category avatar (iOS) and contact avatar (Android) instead of photos, the copy "Equal is on the call…" and the action Join (decision 47), and no 12 pt italic style for the expanded footer line.

## 2.1.0 (2026-12-14)

Values are those of the Figma export of 2026-12-14T15:44:43Z. A minor version: two components added, no token changed. 734 tokens, 62 text styles, 30 pages.

- New page **Call surfaces** (decision D15): what Equal shows outside the app while it handles a call.
- **Live Activity · iOS**: Apple's four presentations, Compact, Minimal, Expanded (Dynamic Island) and Lock Screen in light and dark. It follows Apple's Live Activity rules: the Dynamic Island is always black with the lime key line, only the Lock Screen view takes a background, there is at most one button, Join (decision 47: one verb for stepping into a call on every surface), and it is at most 160 pt tall. Drawn from the EQAI iOS file (Notifications, Live activity for Review).
- **Green Card · Android**: with actions (up to three, suggested from the call, one primary) or without. Black shell with a live header, a lime panel and a footer with the logo and View in app. It never replaces the system Answer and Decline. Drawn from the EQAI Android file (Notification flow · v3, Green Card v2).
- Both are bound to existing tokens and text styles; no token was added. The Core → Messages changelog page has a row for them, so its images and layers were taken again.

## 2.0.0 (2026-12-14)

Values are those of the Figma export of 2026-12-14T06:52:21Z. A major version because two tokens were removed. 734 tokens (719 before), 62 text styles, 509 components on 29 pages (496 on 28).

- Colours: 14 values changed to fix contrast, among them placeholder text, the strong fill, dark-mode error, field and checkbox edges, the green and orange avatar ink in Messages, the error toast and two chat-timeline greys.
- 17 new tokens: five colour primitives behind the contrast fixes (placeholder light and dark, dark-mode error, black at 43% and white at 34%), the size, weight and line height of the card-label type role, and nine web tokens for breakpoints, content width and the two display sizes.
- Removed: the red avatar tone, `color.component.avatar-tone.red.*` (`.ground` and `.ink`), and its two rows on the Color page.
- Deprecated: `color.button.secondary`. It will be removed in the next major version.
- Text styles: the sheet title is now SemiBold; the card label is bound to its new type tokens; the button label's weight now comes from the brand (Bold in Equal AI, SemiBold in Messages). A text style's family and weight may now differ by brand: its token refers to the bound token, and `dist/tokens.json` lists the other brand's values under `brands` (see `TOKENS.md`).
- Icons: seven new Android icons (exclamation mark in a circle, thumbs up and down with filled versions, phone down, filled star) and a redrawn Android "done all". 308 icons now.
- Components: the Verified seal is gone and the Skeleton row's avatar is 60 pt. A new Drafts group page (`Drafts · design review`) holds draft components for design review (three sets and four single components, all marked `[DRAFT]`); it has no documentation frame, so the site does not show it or list its drafts in search.
- Descriptions and the text on most documentation pages were updated, so every page's images and layers were taken again.

## 1.1.1 (2026-12-12)

- The sample person's name in the text-field, typography and chat-timeline examples is now a made-up one ("Karan Mehta"), in Figma and here. No token or component changed.
- `ingest.py docs` can retake the images of named pages only.

## 1.1.0 (2026-12-12)

- The layers of every documentation section are now part of the export (`figma/snapshot/layers/`). The website draws the documentation live from them with the tokens; it no longer shows pictures of Figma.
- Every Figma variable shows its token name in Dev Mode (Web code syntax). A check fails if Figma and the repository disagree.

## 1.0.0 (2026-12-12)

The repository now follows the W3C Design Tokens format.

- Tokens are in `tokens/` as W3C design token files, in four sets (core, brand, theme, platform) combined by `tokens/equal.resolver.json`.
- Every token has one platform-neutral name, such as `color.bg.surface`. Earlier keys such as `Color/bg/surface` are gone.
- New outputs: Swift for iOS, resource XML for Android, CSS, and flat JSON, for each brand.
- "Product" is now called "brand" (`equal-ai`, `messages`).
- iOS and Android share every token. Only the `platform` set differs between them.
- `SCHEMA.md` and `AUDIT.md` are replaced by `TOKENS.md` and `STATUS.md`. `build/messages-ios` moved to `apps/messages-ios`.

Values are those of the Figma export of 2026-12-11T13:31:36Z.

## 0.3.0 (2026-12-11)

- In Figma: origin tags added to 188 variables; the two Outlined variants of Sheet action restored.

## 0.2.0 (2026-12-11)

- Units on every number, exact alpha on every colour, resolved values for every combination.
- Schema, reference, asset and manifest checks.

## 0.1.0 (2026-12-11)

- First export of the Figma file: tokens, components, icons, illustrations and the website.
