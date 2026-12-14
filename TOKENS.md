# Token format

The tokens in `tokens/` follow the [W3C Design Tokens Format Module 2025.10](https://www.designtokens.org/TR/2025.10/format/) and combine through a [resolver file](https://www.designtokens.org/TR/2025.10/resolver/). This page says how Equal uses that format, so that nothing has to be guessed.

## Sets

| Set | Files | Holds |
|---|---|---|
| core | `tokens/core/*.tokens.json` | Everything that is the same for every brand, theme and platform: the palette, spacing, radius, size, stroke, opacity, motion, typography scales, elevation. |
| brand | `tokens/brand/equal-ai.tokens.json`, `tokens/brand/messages.tokens.json` | The few values Equal AI and Messages set differently. Both files hold the same token names. |
| theme | `tokens/theme/light.tokens.json`, `tokens/theme/dark.tokens.json` | The semantic colours. Both files hold the same token names. |
| platform | `tokens/platform/ios.tokens.json`, `tokens/platform/android.tokens.json` | What follows each platform's own conventions: text styles, the type roles' sizes, the minimum tap target, system bar sizes. Both files hold the same token names. |

`tokens/equal.resolver.json` combines them: the core set, then one brand, one theme and one platform. That gives 8 combinations, written `brand.theme.platform`, for example `messages.dark.android`.

## Names

A token's name is the path to it in the file, joined with dots: `color.bg.surface`. It is the Figma variable's collection and name: the collection gives the first part, the Figma name the rest, with `/` becoming `.`.

| Figma collection | First part of the name |
|---|---|
| Primitives | `palette` |
| Product | `brand` |
| Color | `color` |
| Spacing, Radius, Size, Motion, Typography, Platform | `spacing`, `radius`, `size`, `motion`, `typography`, `platform` |
| Stroke & Opacity | none: the Figma names already start with `stroke` or `opacity` |

Text styles are named `text.` and the style's Figma name (`Role/button` is `text.role.button`). Elevation styles keep their Figma name (`Elevation/level2` is `elevation.level2`).

A text style's size and line height never differ by brand. Its family and weight may: then its `typography` token refers to the bound token for that value (for example `"fontWeight": "{platform.type.button.weight}"`), which the brand set resolves, and in `dist/tokens.json` the style lists the other brand's values under `brands`.

Platform names are made from the token name and nothing else:

| Platform | Rule | `color.bg.surface` |
|---|---|---|
| Swift | `EqualTokens.`, the first part capitalised, the rest in camelCase | `EqualTokens.Color.bgSurface` |
| Android | `eq_` and the name in snake_case | `eq_color_bg_surface` |
| CSS | `--eq-` and the name with dashes | `--eq-color-bg-surface` |

## Types and values

| `$type` | `$value` | Used for | Notes |
|---|---|---|---|
| `color` | `{"colorSpace": "srgb", "components": [r, g, b], "alpha": a, "hex": "#rrggbb"}` | Colours | `alpha` is the exact opacity from Figma, 0 to 1. `hex` is exact; `components` are the same colour as fractions, rounded to 5 places. |
| `dimension` | `{"value": n, "unit": "px"}` | Spacing, radius, size, stroke width, font size, line height | One `px` is one point on iOS and one dp on Android (one sp for font size and line height). `$extensions` names the unit on each platform. |
| `duration` | `{"value": n, "unit": "ms"}` or `"s"` | Motion | Durations are milliseconds. A spring's response is seconds; its damping is in `$extensions`. |
| `number` | `n` | Opacity, letter-spacing ratio | Opacity is 0 to 1. Figma shows it as 0 to 100; the token is that divided by 100. `typography.tracking.latin-percent` is a percentage of the font size. |
| `fontFamily` | a string | The typeface | |
| `fontWeight` | a number, 100 to 900 | Weights | Figma names a font style (`SemiBold`); the token holds its number (600). |
| `typography` | `fontFamily`, `fontSize`, `fontWeight`, `letterSpacing`, `lineHeight` | Text styles | As the format requires, `lineHeight` is a multiple of the font size and `letterSpacing` a dimension. The exact line height in px and the letter spacing as Figma states it are in `$extensions`. |
| `shadow` | `color`, `offsetX`, `offsetY`, `blur`, `spread`, `inset` | Elevation | |
| `boolean` | `true` or `false` | One brand setting | Not part of the W3C format, which has no boolean type. Used by `brand.component.button.loading-shows-label` only. |

A value written `"{color.bg.sheet}"` is a reference to another token. Numbers are rounded to 6 decimal places, which only removes the noise of Figma's 32-bit floats (0.4000000059604645 is written 0.4).

`$description` is the Figma description without its tag and platform notes. `$deprecated` is `true` for a token tagged Retired in Figma.

## `$extensions`

Each token carries this design system's own data under the key `in.equal.ds`:

| Field | Meaning |
|---|---|
| `figmaId`, `figmaName`, `collection` | The Figma variable the token is. |
| `origin` | `equal-ai` if the token is part of the core, `messages` if it exists for Messages, `platform` for the one platform-only switch. From the tag in the Figma description. |
| `tags` | The words in the square brackets that start the Figma description. |
| `appCode.ios`, `appCode.android` | The constant that holds this token in today's app code, or `null` if that app has none yet. A token is the same on both platforms whether or not an app has a constant for it. |
| `appCodeNote` | What the Figma description says about a missing constant, for example "not built yet". |
| `units` | For a dimension: the unit on each platform, `pt` and `dp`, or `pt` and `sp` for text. |
| `figmaUnit` | `percent` for opacity, where Figma's number is 100 times the token's. |
| `spring`, `easing` | For motion tokens: the damping fraction, or the cubic-bezier curve, read from the Figma description. |

## `dist/`

| File | Holds |
|---|---|
| `dist/tokens.json` | Every token in one list: its name, type, description, its value in each Figma mode, its resolved value in all 8 combinations, what it varies by, its name on each platform, its app constants and its Figma details (`shownAsPercent` marks opacity, which Figma shows as 0 to 100). Also every text style and elevation style. |
| `dist/json/<brand>.<theme>.<platform>.json` | Every token's final value for one combination, as `{"$type", "$value"}`. No references. |
| `dist/ios/<Brand>/EqualTokens.swift` | Swift constants for one brand. Colours switch with light and dark appearance. Lengths are points, durations seconds. |
| `dist/android/<brand>/res/values/equal_tokens.xml`, `values-night/equal_tokens.xml` | Android resources for one brand: colours, dimensions (dp, sp), integers (milliseconds, weights), floats (opacity), strings and booleans. `values-night` holds the colours that change in dark. A colour's alpha is rounded to 1/255, as Android resources require. |
| `dist/css/tokens.css` | CSS custom properties, switched with `data-brand`, `data-theme` and `data-platform`. |
| `dist/app-code-names.json` | For each token: the constant in the iOS apps and in the Android app today, or `null`. |

The palette is left out of the Swift, Android and CSS files: screens use semantic tokens.

## `components/components.json`

`pages[]`, one for each page of the Figma file. A page has `id`, `name`, `slug`, `group` (`Start`, `Foundations`, `Components` or `Guides`), `documentationFrame`, `intro`, `sections[]` and `components[]`.

- A section is one block of the page's documentation: `id`, `title`, `tag`, `lead`, `frame`, `image` (the file in `assets/figma/`, with its exact pixel size), `usesComponents`, and `usesRemovedComponents` for instances whose main component is gone.
- A component has `id`, `name`, `type` (`component-set` or `component`), `description`, `size`, `properties`, `variants`, `tokens` (the names of every token anything inside it is bound to), `textStyles`, `elevation`, and `brands` when the component is pinned to one.

## `assets/`

- `assets/icons/index.json`: every icon with `id`, `figmaName`, `family` (`messages`, `ios`, `android`), `name`, `size`, `file`.
- `assets/icons/platform-map.json`: the Equal AI icons are drawn once for each platform under one name; this pairs the two files.
- `assets/illustrations/index.json`: every illustration with `id`, `name`, `variant`, `width`, `height`, `file`. A bitmap embedded in an illustration is scaled to 3 times its drawn size.
- `assets/figma/<page>/<section id>.png`: one image per documentation section, one pixel per Figma unit.

## `figma/snapshot/layers/`

The layer tree of every documentation section, one file per page, as `figma/scripts/export-layers.js` exports it. The website draws the documentation from these with the tokens, instead of showing pictures. Keys are short because the files are large:

| Key | Meaning |
|---|---|
| `k` | The kind of layer: `F` frame (also components and instances), `T` text, `R` rectangle, `E` ellipse, `S` a vector graphic (an index into `_svgs.json`), `A` an illustration (`id` is its entry in `assets/illustrations/index.json`). |
| `x`, `y`, `w`, `h` | Position in the parent and size, in Figma units. |
| `l`, `g`, `p`, `ja`, `aa`, `wr`, `cg` | Auto layout: direction (`H`, `V`), gap, padding (top, right, bottom, left), alignment along and across the direction, wrapping and the gap between wrapped rows. |
| `sh`, `sv`, `ab` | How the layer is sized in its parent (`H` hugs its content, `L` fills; absent is fixed), and `ab` for a layer placed freely inside an auto-layout parent. |
| `f`, `st`, `r`, `o`, `fx`, `cl` | Fills, stroke, corner radius, opacity, effects, and whether the layer clips. A paint has `h` (hex), `a` (opacity), and `v`: the id of the Figma variable it is bound to. |
| `m` | The variable modes pinned on the layer: `b` brand, `t` theme, `p` platform. |
| `s` (text) | The text in runs, each with its font, size, weight, line height, letter spacing and colour. |
| `c` | Child layers. |

Images used as fills are in `assets/figma/images/`, named by Figma's image hash. `_svgs.json` holds the vector graphics the `S` layers point at. `_illustration-inks.json` lists the line-art illustrations whose shapes are bound to a colour variable, so they are drawn in that colour and follow the theme.

## `figma/snapshot/` and `MANIFEST.json`

`variables.raw.json` and `structure.raw.json` are the export exactly as Figma produced it; everything else is generated from them. `resolved-by-figma.json` holds Figma's own resolved value of every variable, used to prove the tokens resolve the same way. `MANIFEST.json` lists every generated file with its SHA-256 hash.
