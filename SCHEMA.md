# File formats

The exact meaning of every generated file in this repository. `scripts/ingest.py` writes these files and `scripts/check_sync.py` verifies them against this document's rules. If a rule here and a file ever disagree, the check fails: the file is wrong, not the rule.

## Words used everywhere

| Word | Meaning |
|---|---|
| product | `core` is the Equal AI app (the Figma mode "Equal AI (core)"). `messages` is the Equal Messages app (the Figma mode "Messages (extension)"). |
| theme | `light` or `dark` (the Figma modes "Light" and "Dark" of the Color collection). |
| platform | `ios` or `android` (the Figma modes "iOS" and "Android" of the Platform collection). |
| context | One product, one theme and one platform, written `product.theme.platform`, for example `messages.dark.android`. There are 8. |
| key | The unique name of a token in this repository: its collection, a slash, and its Figma name, for example `Spacing/scale/xs`. A Figma name alone is not unique (`scale/xs` exists in Spacing and in Radius). |
| token | One Figma variable. |

## Values

- **Colour:** an object `{"hex": "#RRGGBB", "alpha": n}`. `hex` is always 6 upper-case digits. `alpha` is the exact opacity Figma stores, from 0 to 1 (1 is opaque). An 8-digit hex is never written, because rounding alpha to 1/255 loses it (0.3 is neither `4C` nor `4D`).
- **Number:** a plain number. Figma stores 32-bit floats; values are rounded to 6 decimal places, which only removes float noise (`0.4000000059604645` is written `0.4`). A number always has a unit, below.
- **String** and **boolean:** as they are in Figma.
- **Alias:** `{"alias": "<key>"}`. It appears only under `values`, never under `resolved`.

## Units

Every token of type `number` has a `unit`. No other type has one (`null`).

| `unit` | On iOS | On Android | In `dist/tokens.css` | Given to |
|---|---|---|---|---|
| `length` | points (pt) | dp | px | Variables scoped to gap, width and height, corner radius or stroke width |
| `text-length` | points (pt) | sp | px | Variables scoped to font size or line height |
| `percent` | 0 to 100 | 0 to 100 | divided by 100 (0 to 1) | Variables scoped to opacity. Code on both platforms uses 0 to 1. |
| `milliseconds` | ms | ms | `ms` | `Motion/duration/*` and `Motion/messages/*` |
| `seconds` | s | s | `s` | `Motion/spring/*-response` |
| `percent-of-font-size` | % of the font size | % of the font size | em (divided by 100) | `Typography/tracking/*-percent` |

One `length` value is the same physical size on both platforms: 1 pt on iOS equals 1 dp on Android. A number that matches none of these rules stops the build, so a number without a unit cannot enter the repository.

## `tokens/tokens.json`

| Field | Meaning |
|---|---|
| `schema` | `2`. |
| `figma.file` | The key of the Figma file. |
| `figma.exportedAt` | The moment of the export, UTC, set inside Figma by the export script. Every generated file comes from this one export. |
| `contexts` | The 8 contexts, in the order every `resolved` object uses. |
| `collections[]` | Each Figma variable collection: `name`, its `modes`, its `defaultMode`, and `count` of variables. |
| `tokens[]` | Every variable, below. |
| `textStyles[]`, `effectStyles[]` | Every local style, below. |

### A token

| Field | Meaning |
|---|---|
| `key` | `collection` + `/` + `name`. Unique. Use this to refer to a token. |
| `id` | The Figma variable id. Unique, and stable when a variable is renamed. |
| `collection`, `name` | As in Figma. |
| `type` | `color`, `number`, `string` or `boolean`. |
| `unit` | See Units. |
| `values` | What the variable holds in each mode of its own collection, keyed by the mode's Figma name: a literal value or an alias. Exactly the collection's modes, no more and no fewer. |
| `variesBy` | Which of `product`, `theme`, `platform` change the resolved value. Empty when it is the same everywhere. |
| `resolved` | The final value in each of the 8 contexts, with all 8 keys always present, after following every alias the way Figma does. A token that does not vary repeats one value 8 times. |
| `platforms.ios.name`, `platforms.android.name` | The code name the Figma variable carries for that platform, or `null` when it carries none. Never an empty string. |
| `platforms.ios.note`, `platforms.android.note` | When the name is `null`: what the Figma description says about that platform (for example "not built yet (Messages extension)"), or `null` when it says nothing. Always `null` when there is a name. |
| `cssName` | The CSS custom property this repository gives the token. Figma defines no web names; this one is `--eq-` + collection + name, lower-case with dashes. Unique. |
| `figmaScopes` | The property kinds Figma offers the variable for. Empty for primitives, which are hidden from pickers. |
| `origin` | `core`, `messages` or `platform`, read from the first tag of the description. `null` when the description has no tag: the Figma file does not say. |
| `tags` | The words in the square brackets that start the Figma description, split at `·`. |
| `summary` | The description without the tags and without the "iOS: …" and "Android: …" parts. |
| `figmaDescription` | The description exactly as it is in Figma. |
| `hiddenFromPublishing` | As in Figma. |
| `parameters` | Motion tokens only, when the description gives them: `{"dampingFraction": n}` for a spring, or `{"easing": {"type": "cubic-bezier", "values": [x1, y1, x2, y2]}}`. Figma variables hold one number, so these live in the description; they are read from it, not invented. |

A missing platform name is not a missing value. Every token resolves on both platforms; `name: null` means that platform's app has no constant for it yet.

Several tokens can share one platform name by design: the size, line height and weight of one text role all carry that role's name. `AUDIT.md` lists the shared names that are not text roles.

### A text style

| Field | Meaning |
|---|---|
| `id`, `name` | As in Figma. |
| `letterSpacing` | `{"unit": "percent" or "pixels", "value": n}`. |
| `textCase`, `textDecoration` | As in Figma, lower-case. |
| `boundVariables` | For each bound property (`fontFamily`, `fontStyle`, `fontSize`, `lineHeight`), the key of the token it is bound to. |
| `inPlatformMode.ios`, `inPlatformMode.android` | What the style renders as when a frame's Platform mode is iOS or Android: `fontFamily`, `fontStyle` (the font's style name), `fontWeight` (the number for that name: Regular 400, Medium 500, SemiBold 600, Bold 700), `italic`, `fontSize`, and `lineHeight` as `{"unit": "pixels", "percent" or "auto", "value"}`. Sizes are in `text-length` units. An unbound property is the same in both. |
| `origin`, `tags`, `summary`, `figmaDescription` | As for a token. |

No text style differs between the two products; the build stops if one ever does.

### An effect style

`id`, `name`, the description fields, and `effects[]`: `type` (`drop-shadow`, `inner-shadow`, `layer-blur`, `background-blur`), `color` (a colour, or `null` for blurs), `offsetX`, `offsetY`, `blur`, `spread` in `length` units, and `visible`.

## `dist/`

| File | Meaning |
|---|---|
| `dist/ios/tokens.<product>.<theme>.json`, `dist/android/tokens.<product>.<theme>.json` | Everything one app needs in one theme: for every token except primitives, keyed by `key`: `name` (that platform's code name or `null`), `type`, `unit` (that platform's unit: `pt`, `dp`, `sp`, `%`, `ms`, `s`, or `null`) and `value`. The file names its own `platform`, `product` and `theme`. |
| `dist/tokens.css` | Every token except primitives as a CSS custom property. Values switch with `data-product`, `data-theme` and `data-platform` on any ancestor; the default is core, light, iOS. Units follow the table above. |
| `dist/platform-names.json` | For every token except primitives: `key`, `ios`, `android` (a name or `null`). |
| `dist/platform-coverage.json` | For each collection: how many tokens it has, how many are named on each platform, how many differ by platform, and the keys with no iOS name and with no Android name. |

## `components/components.json`

`pages[]`, one for each page of the Figma file that has content (the separator pages become `group`):

| Field | Meaning |
|---|---|
| `id`, `name` | As in Figma. |
| `slug` | The page name in lower-case with dashes. Unique. Folder name under `assets/figma/`. |
| `group` | `Start`, `Foundations`, `Components` or `Guides`: the separator page above it in Figma. |
| `documentationFrame` | The page's `Doc · …` frame: `id`, `width`, `height`. `null` if the page has none. |
| `intro` | The texts of the documentation frame's header, in order. |
| `sections[]` | Each section of the documentation frame, below. |
| `components[]` | Each component or component set on the page, below. |

A section: `id`, `title`, `tag` (the tag drawn beside the title, or `null`), `lead` (its top-level texts), `frame` (its position and size inside the documentation frame), `image` (`file`, `width`, `height`: the image of that section in `assets/figma/`, at exactly that pixel size, one pixel per Figma unit), `usesComponents` (ids of the components it shows that are on a page) and `usesRemovedComponents` (ids of components it shows whose main component is no longer on any page).

A component: `id`, `name`, `type` (`component-set` or `component`), `description` (as in Figma), `size`, `properties` (each with `type`: `variant`, `boolean`, `text` or `instance-swap`; `default`; and `options` for a variant, else `null`), `variants[]` (`id`, `name`, `width`, `height`; empty for a single component), `tokens` (keys of every token anything inside it is bound to), `textStyles` and `effectStyles` (names), and `pinnedModes` (the variable modes set on the component itself, for example "Messages (extension)").

Icons and illustrations are components too. They are listed on their pages with `id`, `name`, `size` and `variants`, and their files are indexed under `assets/`.

## `assets/`

| File | Meaning |
|---|---|
| `assets/icons/index.json` | Every icon: `id`, `figmaName`, `family` (`messages`, `ios` or `android`), `name` (the Figma name without the family), `size` and `file`. |
| `assets/icons/platform-map.json` | The Equal AI icon set is drawn once per platform under one name. For each name: the iOS file and the Android file, `null` where that platform has no drawing. |
| `assets/illustrations/index.json` | Every illustration: `id`, `name`, `variant` (for example "Theme=Dark", or `null`), `width`, `height`, `file`. |
| `assets/figma/<page slug>/<section id>.png` | The image of one documentation section. |

Illustration files are the SVG Figma exports, with one change: a bitmap embedded in an SVG is scaled down to 3 times the size it is drawn at. Vectors and layout are untouched.

## `figma/snapshot/`

| File | Meaning |
|---|---|
| `variables.raw.json`, `structure.raw.json` | The export, exactly as the Figma script produced it. Everything else is generated from these two. |
| `resolved-by-figma.json` | From the same export: the value Figma's own resolver gave every variable in every context. Used only to prove this repository resolves aliases as Figma does. |
| `fingerprint.json` | A short hash of every variable and text style, to compare with the live Figma file later. |
| `assets.json` | The day the icons and illustrations, and the documentation images, were taken from Figma. |

## `MANIFEST.json` and `AUDIT.md`

`MANIFEST.json` lists every file under `tokens/`, `dist/`, `components/`, `assets/` and `figma/snapshot/`, and `AUDIT.md`, with its size and SHA-256 hash. A file changed by hand no longer matches and the check fails.

`AUDIT.md` is generated. It counts what the export holds, shows how far iOS and Android are covered, and lists the questions the Figma file itself leaves open.
