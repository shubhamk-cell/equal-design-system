# Exporting from Figma

The Figma file is read through the plugin API. The scripts in `figma/scripts/` run in a plugin console inside the file, or through an agent that can run plugin code in it.

## The export channel

A full export is several megabytes of JSON, and Figma's variables REST API is only available on some plans. So an export script writes its result into the pixels of an image on a temporary page (`zz · export channel (temporary, safe to delete)`): three bits per pixel, with a length and a checksum. A screenshot of that image at its natural size is downloaded, and `scripts/decode_channel.py` turns it back into the exact JSON. The decode fails if a single byte differs.

```bash
python3 scripts/decode_channel.py screenshot.png figma/snapshot/variables.raw.json
```

## The scripts

| Script | What it does |
|---|---|
| `_channel.js` | The `emit()` helper. Paste it above `export.js` or `export-vectors.js`. |
| `export.js` | One run, one time stamp, three channel images: the variables and styles (decode into `figma/snapshot/variables.raw.json`), Figma's own resolved values (`resolved-by-figma.json`) and the pages, sections and components (`structure.raw.json`). |
| `export-vectors.js` | Every icon and illustration as SVG, in parts of about 1.2 MB. Decode each part into a temporary file. |
| `export-layers.js` | The layer tree of every documentation section, in parts, plus its vector graphics. The website draws the documentation from these, and `check_sync.py` checks their colours (see below). Decode each part into a temporary file. |
| `set-web-names.js` | Gives every variable its token name as the Web code syntax, so Dev Mode shows the name this repository uses. Run it after adding or renaming variables. |
| `fingerprint.js` | A small fingerprint of every variable and text style, for `check_sync.py --live`. It returns its result directly; no channel. |

The three files from `export.js` must come from the same run. `ingest.py` refuses to mix exports.

## Helpers that stay in Figma

A variable whose name starts with `_figma/` is a helper, not a token: hidden from publishing, no scopes, and left out by
`export.js`, `fingerprint.js` and `set-web-names.js`. There is one, `_figma/theme` in the Color collection: the text
`Light` or `Dark`. A nested piece with a Theme option takes that option from it, so it follows the colour mode: the Equal
button in both variants of Tab bar (Old UI). Connect the next one the same way: `instance.setProperties({ Theme:
figma.variables.createVariableAlias(variable) })`, on the instance inside the main component.

## Steps

1. Run `_channel.js` + `export.js`. Screenshot each of the three channel images at exactly its own width and height and decode it into `figma/snapshot/`.
2. If icons or illustrations changed: run `_channel.js` + `export-vectors.js`, decode each part, then

   ```bash
   python3 scripts/ingest.py vectors 2026-12-11 part0.json part1.json
   ```

   with the day of the export in place of the date.
3. If any documentation page changed: screenshot each `Doc · …` frame (and the `Cover` frame) at its natural size, save each as `<frame id with a dash>.png` (for example `24-176.png`) in one folder, then

   ```bash
   python3 scripts/ingest.py docs 2026-12-11 <folder>
   ```

   It needs a screenshot of every page, each at exactly the frame's size, and crops one image per section. To retake only some pages, add their page slugs after the folder (for example `… docs 2026-12-12 <folder> typography`); `figma/snapshot/assets.json` then records the day for those pages.
4. If any documentation page changed: run `_channel.js` + `export-layers.js`, decode each part, then

   ```bash
   python3 scripts/ingest.py layers part0.json part1.json
   ```

5. Delete the temporary page in Figma.
6. `python3 scripts/ingest.py all`, then `python3 scripts/check_sync.py`.

Steps 2 and 3 use macOS `sips`.

## What the layer export holds for the colour-roles check

`check_sync.py` check `colour-roles` (decision D21, `scripts/colour_roles.py`) reads the layer trees in
`figma/snapshot/layers/` to see which colour variable each layer is bound to, and where. Since 17 Dec 2026
`export-layers.js` adds these fields to every layer, next to the ones the website draws from (the format is otherwise
unchanged, and `ingest.py layers` stores them as they come):

| Field | On | What it is |
|---|---|---|
| `n` | every layer | The layer name. Left out on a text layer whose name is still its text. |
| `ty` | a layer whose Figma type isn't the usual one for its kind | `INSTANCE`, `COMPONENT`, `GROUP`, `BOOLEAN_OPERATION`, … A frame-like layer (`k: "F"`) is otherwise a `FRAME`, an SVG layer (`k: "S"`) a `VECTOR`; text, rectangles and ellipses are always their kind. |
| `mc`, `mi` | an instance or a component | The name and id of the component it is (for a variant: its component set). |
| `bv` | a layer drawn as one SVG (`k: "S"`: icons, vectors, small glyph frames) | The colour variables bound inside it: `[variable id, "f" (fill) or "s" (stroke), layer type, layer name, thickness]`. |

A snapshot from an older export has none of these. The check then runs the rules it can (text, fills, strokes,
opacity, edges, deprecated and brand variables), says **needs a fresh export**, and skips the rest: rule 1 (sheets are
`bg/sheet`), rule 8 (component tokens only in their component), divider names, Brand/ and Illustration/ components and
the variables inside SVG layers. It also shows each layer by its position in its section instead of its path. Run
step 4 (`_channel.js` + `export-layers.js`, decode, `ingest.py layers`) to give it the full picture.

The check's own files: `scripts/colour_roles_map.json` (which components each `component/<group>/*` colour belongs
to, where `brand/*` may be used, what counts as a bottom sheet) and `scripts/colour_roles_allow.json` (exceptions,
each with its layer path and a reason; empty to start with). `python3 scripts/colour_roles.py` prints every violation
with its page, component, layer path, property and variable.

## Has Figma changed since the export?

Run `fingerprint.js` in the Figma file, save what it returns, and:

```bash
python3 scripts/check_sync.py --live fingerprint.json
```

It lists every variable that was changed, added or deleted since the export.
