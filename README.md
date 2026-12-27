# Equal Design System

The design system behind Equal AI in its two styles, **Equal AI with Old UI** and **Equal AI with Messages+revamp**, on iOS and Android. Until version 3.0.0 the two were called Equal AI and Messages; in tokens, code and folder names they are still `equal-ai` and `messages`.

This repository is the source of truth for code. It holds the design tokens in the W3C Design Tokens format, ready-made files for iOS, Android and the web, the specification of every component, and the icon and illustration libraries. All of that is generated from the Equal design system Figma file and verified against it on every push. It also holds the component code: starter code in SwiftUI, Jetpack Compose and React, built on those tokens, in [`code/`](code/README.md).

- **Website (visual reference):** https://equal-design-system.vercel.app
- **Figma file:** https://www.figma.com/design/dgdJ6OjhdqxKsrFwo4qgby/
- **Token format:** [TOKENS.md](TOKENS.md)
- **Component code:** [code/README.md](code/README.md)
- **How to change something:** [CONTRIBUTING.md](CONTRIBUTING.md)
- **What the current export contains:** [STATUS.md](STATUS.md)
- **Release notes:** [CHANGELOG.md](CHANGELOG.md)

## Principles

1. **One system.** Old UI is the base. Messages+revamp uses the same tokens and components and changes a small set of values.
2. **One name per token.** `color.bg.surface` is called that in Figma, in this repository and, written in each language's style, in Swift, Android and CSS.
3. **Same on iOS and Android.** Colour, spacing, radius, size, borders, opacity and motion are identical on both platforms. Only what each platform has its own convention for differs: the type scale, the minimum tap target and system bar sizes.
4. **Roles, not raw values.** Screens use semantic tokens (`color.text.primary`), never palette colours or numbers.
5. **Figma decides, this repository records.** A value changes here only through a new export from Figma.

## Use the tokens

Pick the folder for your platform and brand. Every file is generated; do not edit it.

### iOS

`dist/ios/EqualAI/EqualTokens.swift` or `dist/ios/Messages/EqualTokens.swift`. Add the file to your target.

```swift
Text("Call screening is on")
    .foregroundColor(EqualTokens.Color.textPrimary)
    .padding(EqualTokens.Spacing.scaleMedium)
    .background(EqualTokens.Color.bgSurface)
```

Colours follow light and dark appearance on their own. Lengths are points; durations are seconds.

### Android

`dist/android/equal-ai/res/` or `dist/android/messages/res/`. Copy `values/equal_tokens.xml` and `values-night/equal_tokens.xml` into your module's `res` folder.

```xml
<TextView
    android:textColor="@color/eq_color_text_primary"
    android:padding="@dimen/eq_spacing_scale_medium"
    android:background="@color/eq_color_bg_surface" />
```

Lengths are dp, text sizes sp, durations milliseconds. Dark values are in `values-night`.

### Web

`dist/css/tokens.css`.

```html
<html data-brand="messages" data-theme="dark">
```

```css
.card { background: var(--eq-color-bg-surface); padding: var(--eq-spacing-scale-medium); }
```

### Anything else

- `dist/json/<brand>.<theme>.<platform>.json`: every token with its final value for one combination.
- `dist/tokens.json`: every token with all of its values, names and Figma details in one file.
- `tokens/`: the source token files, for any tool that reads the W3C format.

## What is in the repository

| Path | What it holds |
|---|---|
| `tokens/` | The design tokens, in the [W3C Design Tokens format](https://www.designtokens.org/TR/2025.10/format/). `core/` is shared by everything, `brand/` holds what Equal AI and Messages set differently, `theme/` holds light and dark colours, `platform/` holds the iOS and Android type scale and system sizes. `equal.resolver.json` says how they combine. |
| `dist/` | Files built from the tokens for each platform. |
| `components/` | Every component of the Figma file: description, properties, variants and the tokens it uses, and every documentation section. |
| `code/` | The component code, written by hand: starter code for SwiftUI, Jetpack Compose and React, built on the tokens, for both styles. `code/index.json` says which component has code on which platform. The equal-ds plugin takes its copy from here. See [code/README.md](code/README.md). |
| `assets/icons/`, `assets/illustrations/` | Every icon and illustration as SVG, each with an index. |
| `assets/figma/` | An image of every documentation section of the Figma file. |
| `apps/` | What the apps ship today, for comparison. Not generated from Figma. |
| `figma/` | The raw export everything is generated from (including the layers of every documentation section, which the website draws live), and the scripts that take it. |
| `scripts/` | `ingest.py` generates, `check_sync.py` verifies, `code_index.py` indexes the component code, `build_site.py` builds the website, `change_visuals.py` works out what each change looked like before and after. `release.py` ships an approved change in one command; `test_release.py` tests that on copies. Python 3.9 or later, no dependencies. |
| `site/` | The website's source. |

## Token names

A token's name is its group and its path, joined with dots.

| Group | What it is | Example |
|---|---|---|
| `color` | Semantic colours, light and dark. The ones to use. | `color.text.primary` |
| `spacing`, `radius`, `size`, `stroke`, `opacity` | Layout and shape | `spacing.scale.medium` |
| `motion` | Durations and springs | `motion.duration.fast` |
| `typography` | Font family, tracking and each platform's type scale | `typography.family.base` |
| `text` | Text styles (a role such as body or button) | `text.role.button` |
| `elevation` | Shadows | `elevation.level2` |
| `platform` | Values that follow iOS or Android conventions | `platform.min-tap-target` |
| `brand` | What Old UI and Messages+revamp set differently | `brand.action.light` |
| `palette` | Raw colours behind the semantic ones. Not for direct use. | `palette.grey.14` |

The same name in each language:

| Token | Swift | Android | CSS |
|---|---|---|---|
| `color.bg.surface` | `EqualTokens.Color.bgSurface` | `@color/eq_color_bg_surface` | `var(--eq-color-bg-surface)` |
| `spacing.scale.medium` | `EqualTokens.Spacing.scaleMedium` | `@dimen/eq_spacing_scale_medium` | `var(--eq-spacing-scale-medium)` |

## Verified, not typed

```bash
python3 scripts/check_sync.py
```

| Check | What it proves |
|---|---|
| generated | Every generated file is byte for byte what the export produces. |
| figma | The export resolves every variable, in every brand, theme and platform, exactly as Figma itself does. |
| tokens | The token files are valid, and read on their own through the resolver they give Figma's values. |
| references | Everything a component or style points at exists, and every name is unique. |
| outputs | The Swift files compile, the Android resources are well-formed, and each output holds every token. |
| assets | Every image, icon and illustration listed exists at its stated size, and nothing else is in `assets/`. |
| layers | Every documentation section has its layer tree, bound only to variables, graphics and images that exist. |
| manifest | `MANIFEST.json` holds the current hash of every generated file, and of every file of the component code. |
| apps | The colours the Messages+revamp iOS build ships equal the token values. |
| changes | Every entry of the change log follows its schema, and `CHANGES.md` is rendered from the entries. |
| colour-roles | Every exported component and example uses each colour token for its job (D21). |
| code | `code/index.json` is what `scripts/code_index.py` generates, every `// DS component:` line names a real component, every file under `code/` belongs there, and every token name the code uses is in `dist/`. |

The checks run on every push. `STATUS.md` shows what the current export contains.

## The website

```bash
python3 scripts/build_site.py
```

```bash
python3 -m http.server 4173 --directory _site
```

The site is a visual reference built from this repository. It adds nothing of its own. `sh scripts/deploy_vercel.sh` publishes it.

### See what changed

On the **Change log** page every entry that can be shown has a **See what changed** control. It opens, in place:

- **Pictures**: each documentation section the change touched, from and to, side by side or under a slider. They are the pictures in `assets/figma/` as they were at the entry's `base` and at its `commit`, read from git history.
- **Tokens, text styles and icons**: the values from and to, per app, theme and platform where they differ.

`scripts/change_visuals.py` works this out during the build and copies the earlier pictures into `_site/changes/`. Run it on its own to print what each entry would show:

```bash
python3 scripts/change_visuals.py
```

- Build from a full clone. A clone without history (the default on GitHub Actions) still builds; its change log has the token values but no pictures, and says so.
- Two pictures that differ only by stray pixels of a new export are left out and counted. This needs macOS `sips`; without it every pair whose files differ is shown.
- The copied pictures are capped at 25 MB (`EQUAL_SITE_CHANGE_PICTURES_MB`). Over the cap they are made smaller, never dropped.

## Use the component code

`code/swiftui/`, `code/compose/` and `code/react/` hold starter code for the components, built on the tokens above. It is
code to copy into an app and make its own, not a library. Look a component up in `code/index.json` (or on the website's
Component code page): it gives the file and the symbol on each platform, or says there is no code yet. What each
platform needs, how the two styles are chosen, and how to change the code are in [code/README.md](code/README.md).

```bash
python3 scripts/code_index.py              # rewrite code/index.json and print the coverage
python3 scripts/code_index.py --typecheck  # also typecheck the SwiftUI code against each style's tokens
```

## Not covered

- A component's layout is not compared with any app's code.
- The component code is not compared with Figma value by value. The `code` check proves it is indexed and uses only tokens that exist; only SwiftUI is typechecked by a script here.
- The apps check covers the colours of the Messages+revamp iOS build only.
- Documentation images are checked for presence and size, not content.
