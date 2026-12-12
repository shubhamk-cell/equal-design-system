# Changelog

Versions follow [semantic versioning](https://semver.org): major when a token or component is removed or renamed, minor when one is added, patch when a value changes.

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
