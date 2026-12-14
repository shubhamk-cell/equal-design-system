# Status

Generated from the Figma export of 2026-12-14T06:46:26.223Z by `scripts/ingest.py`. Do not edit by hand.

## What the export contains

| Item | Count |
|---|---|
| Tokens (Figma variables) | 734 |
| of which palette colours (not for direct use) | 261 |
| Text styles | 62 |
| Elevation styles | 9 |
| Components and component sets | 131 |
| Documentation sections | 183 |

## What differs, and by what

Every token has one name and, unless listed here, one value everywhere.

| Differs by | Tokens | What they are |
|---|---|---|
| Theme (light or dark) | 146 | Colours |
| Brand (Equal AI or Messages) | 36 | The action colour and what follows it, and a few button settings |
| Platform (iOS or Android) | 36 | The type scale, the minimum tap target and system bar sizes |

## Where today's apps stand

The tokens are the same for both platforms. This table shows how many of them each app's code has a constant for today (the name in `dist/app-code-names.json`). A token without one still has its value; that app has not built the constant yet.

| Tokens | In the iOS apps | In the Android app |
|---|---|---|
| 473 | 391 | 211 |

## Open questions in the Figma file

1. Tokens with different values share the iOS app constant `DSColors.error`: `color.component.toast.error`, `color.component.sheet-action.danger`.
2. 5 variables have no origin tag in their Figma description: `palette.direct.placeholder-light`, `palette.direct.placeholder-dark`, `palette.direct.feedback-error-dark`, `palette.alpha.black.43`, `palette.alpha.white.34`.
