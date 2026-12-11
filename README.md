# Equal design system

The Equal design system as files: every token, component, icon and illustration of the unified Figma file, in forms that code and people can read, plus the website that presents them.

It is paired with the Figma file `dgdJ6OjhdqxKsrFwo4qgby`. Everything under `tokens/`, `dist/`, `components/` and `assets/` is generated from an export of that file. Nothing in those folders is written by hand, so the repository can only differ from Figma when Figma has changed since the last export, and a check says when that is the case.

## What is here

| Path | What it holds |
|---|---|
| `tokens/tokens.json` | All 719 variables: modes, aliases, resolved values for each product, theme and platform, the iOS and Android name, scopes and description. Also the 62 text styles and 9 effect styles. |
| `dist/tokens.css` | CSS custom properties. Set `data-product="core\|messages"`, `data-theme="light\|dark"` and `data-platform="ios\|android"` on any element to switch values. |
| `dist/tokens.<product>.<theme>.json` | Flat resolved values for one product and theme. |
| `dist/native-names.json` | The iOS and Android name of each token. |
| `components/components.json` | Every page of the Figma file: its documentation sections and each component's description, properties, variants and the tokens, text styles and effects it is bound to. |
| `assets/icons/` | 301 icons as SVG, in three families: `messages`, `ios`, `android`. |
| `assets/illustrations/` | 74 illustrations as SVG. |
| `assets/figma/` | The documentation sections of the Figma file as images, one per section. |
| `build/messages-ios/` | The Messages iOS build's side: its colour values, its written guides and notes, and HTML previews of its components drawn from the Swift code. |
| `figma/snapshot/` | The raw export the rest is generated from, and its fingerprint. |
| `figma/scripts/` | The scripts that export from Figma. |
| `scripts/` | `ingest.py` (export to files), `check_sync.py` (the checks), `build_site.py` (the website). Python 3.9 or later, standard library only. |
| `site/` | The website's page, styles and script. |

## See the website

```bash
python3 scripts/build_site.py
```

```bash
python3 -m http.server 4173 --directory _site
```

Then open `http://localhost:4173`. The site also opens straight from `_site/index.html`.

It has a page for each foundation (colour, type, spacing, radius, stroke, size, elevation, opacity, motion, platform, product layer, primitives), the icon and illustration libraries, a page for each component page of the Figma file, the guides, and a sync page with the results of the checks. The switches in the top bar show the values of either product (Equal AI or Messages) and the token names of either platform (iOS or Android).

## How it stays in step with Figma

Three places hold the design system. Each has one job.

- **Figma** is where design decisions are made: variables, styles, components and documentation.
- **This repository** is the exported, versioned record that code reads. A commit that changes `tokens/` is a change log entry.
- **The app build** ships Swift (and later Kotlin) tokens. `build/messages-ios/tokens.json` is a copy of the colours the Messages iOS build uses.

```bash
python3 scripts/check_sync.py
```

runs four checks and fails if any does:

1. `tokens/`, `dist/` and the fingerprint are byte for byte what `ingest.py` produces from the snapshot (nobody edited them by hand).
2. Every resolved value here (each of the 719 variables, in each of the 8 combinations of product, theme and platform: 5,752 values) equals what Figma's own resolver returned for it at export time.
3. Every token a component is bound to exists.
4. Every colour of the Messages iOS build equals the Figma value in the Messages product mode, in light and dark.

A fifth check compares the snapshot with Figma as it is now:

```bash
python3 scripts/check_sync.py --live fingerprint.json
```

where `fingerprint.json` is what `figma/scripts/fingerprint.js` returns when run in the Figma file. It lists every variable that was changed, added or deleted since the snapshot, and says if a primitive or a text style changed.

### After a change in Figma

1. Run the fingerprint and the `--live` check to see what changed.
2. Export again (see `figma/README.md`) and decode the exports into `figma/snapshot/`.
3. `python3 scripts/ingest.py all`, then `python3 scripts/build_site.py`.
4. Commit. Apply the changed tokens to the app build and refresh `build/messages-ios/` so check 4 passes.

### After a change in the build

Make the same change in the Figma file in the same round of work, then export and rebuild as above. Check 4 fails until Figma and the build agree.

## What the checks do not cover

- A component's layout or wording edited in Figma shows up in the next export (its description, properties, variants, bindings and its documentation image), but nothing compares a component with the app's code.
- The build check covers colours of the Messages iOS build. Spacing, radius, type and the Equal AI build are not compared yet.
- Icons and illustrations are exported, not diffed against the apps' asset catalogues.
