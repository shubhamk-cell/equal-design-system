# Equal design system

The single source of truth for the Equal design system, as files. It holds every token, component, icon and illustration of the unified Figma file in forms that code and people can read, for both products (Equal AI and Equal Messages) and both platforms (iOS and Android).

Everything under `tokens/`, `dist/`, `components/`, `assets/` and `figma/snapshot/` comes from one export of the Figma file. None of it is written by hand. `scripts/check_sync.py` proves that on every push.

- **What every field means:** [SCHEMA.md](SCHEMA.md).
- **What the export contains, platform coverage, and open questions in the Figma file:** [AUDIT.md](AUDIT.md) (generated).
- **How to export from Figma:** [figma/README.md](figma/README.md).

## What is here

| Path | What it holds |
|---|---|
| `tokens/tokens.json` | Every Figma variable: its values per mode, its unit, its resolved value in all 8 combinations of product, theme and platform, and its code name on iOS and on Android. Also every text style and effect style. |
| `dist/ios/`, `dist/android/` | One flat file per product and theme for each platform, with that platform's names and units. |
| `dist/tokens.css` | CSS custom properties, switched with `data-product`, `data-theme` and `data-platform`. |
| `dist/platform-names.json` | The iOS and Android name of each token. |
| `dist/platform-coverage.json` | What each platform has named and what it has not. |
| `components/components.json` | Every page of the Figma file: its documentation sections and each component's description, properties, variants and bindings. |
| `assets/icons/` | Every icon as SVG, with an index and a map of which names are drawn for both platforms. |
| `assets/illustrations/` | Every illustration as SVG, with an index. |
| `assets/figma/` | An image of every documentation section of the Figma file. |
| `figma/snapshot/` | The raw export the rest is generated from. |
| `figma/scripts/` | The scripts that export from Figma. |
| `build/messages-ios/` | A dated copy of what the Messages iOS build ships, for comparison. Not generated from Figma. |
| `scripts/` | `ingest.py` generates, `check_sync.py` verifies, `build_site.py` builds the website. Python 3.9 or later, standard library only. |
| `site/` | The website's page, styles and script. |
| `MANIFEST.json` | A hash of every generated file. |

## Rules of this repository

1. **Figma decides, this repository records.** A value changes here only through a new export.
2. **A token is referred to by its key**, `Collection/name` (for example `Spacing/scale/xs`). A bare Figma name is not unique.
3. **Every number has a unit, every colour has an exact alpha, every token has a resolved value in every context.** Nothing is left to be inferred.
4. **Both platforms are always stated.** A token carries its iOS name and its Android name; where one is missing it is `null`, with what Figma says about it. Values that differ between iOS and Android are resolved separately.
5. **Generated files are never edited.** `MANIFEST.json` and the checks catch it.

## iOS and Android

- Lengths are points on iOS and dp on Android; text sizes are points on iOS and sp on Android. One value is the same physical size on both.
- `dist/ios/` and `dist/android/` hold the resolved values each platform should show, with that platform's names and units.
- Text styles state what they render as in the iOS platform mode and in the Android platform mode.
- The Equal AI icon set is drawn once per platform; `assets/icons/platform-map.json` pairs them by name.
- `AUDIT.md` shows how many tokens each platform has named. A token without an Android name still has an Android value: the Android app has not built a constant for it yet.

## The website

```bash
python3 scripts/build_site.py
```

```bash
python3 -m http.server 4173 --directory _site
```

Then open `http://localhost:4173`. The site is a visual reference built from these files; it adds nothing of its own. `scripts/deploy_vercel.sh` publishes it.

## The checks

```bash
python3 scripts/check_sync.py
```

| Check | What it proves |
|---|---|
| generated | Every generated file is byte for byte what `ingest.py` makes from the export. |
| resolver | Every value resolved here, for every variable in every context, equals what Figma's own resolver returned in the same export. |
| schema | The token and component files follow `SCHEMA.md`: required fields, units, complete contexts, unique keys, ids and CSS names. |
| references | Every alias, token, text style, effect style and component that something points at exists. |
| assets | Every documentation image, icon and illustration listed exists, at its stated size, and no other file is in `assets/`. |
| manifest | `MANIFEST.json` lists every generated file with its current hash. |
| build | Every colour of the Messages iOS build equals the Figma value in the Messages product mode, in light and dark. |

One more check compares the snapshot with Figma as it is now:

```bash
python3 scripts/check_sync.py --live fingerprint.json
```

`fingerprint.json` is what `figma/scripts/fingerprint.js` returns when run in the Figma file. The check lists every variable that changed, was added or was deleted since the export.

## After a change in Figma

1. Run the fingerprint and the `--live` check to see what changed.
2. Export again and decode into `figma/snapshot/` (see `figma/README.md`). Retake the screenshot of any documentation page that changed.
3. `python3 scripts/ingest.py all`, then `python3 scripts/check_sync.py`.
4. Commit. The diff of `tokens/tokens.json` is the change log.
5. Apply the changed tokens to the apps and refresh `build/messages-ios/`.

## After a change in an app's design system

Make the same change in the Figma file in the same round of work, then export as above. The build check fails until Figma and the build agree.

## What is not checked

- A component's layout is not compared with any app's code. The repository records what Figma says about each component.
- The build check covers the colours of the Messages iOS build. Other token types, the Equal AI builds and the Android builds are not compared.
- Documentation images are checked for presence and size, not content: after a visual change in Figma, the page's screenshot has to be retaken.
