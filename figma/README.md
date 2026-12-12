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
| `export-layers.js` | The layer tree of every documentation section, in parts, plus its vector graphics. The website draws the documentation from these. Decode each part into a temporary file. |
| `set-web-names.js` | Gives every variable its token name as the Web code syntax, so Dev Mode shows the name this repository uses. Run it after adding or renaming variables. |
| `fingerprint.js` | A small fingerprint of every variable and text style, for `check_sync.py --live`. It returns its result directly; no channel. |

The three files from `export.js` must come from the same run. `ingest.py` refuses to mix exports.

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

## Has Figma changed since the export?

Run `fingerprint.js` in the Figma file, save what it returns, and:

```bash
python3 scripts/check_sync.py --live fingerprint.json
```

It lists every variable that was changed, added or deleted since the export.
