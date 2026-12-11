# Exporting from Figma

The Figma file is read through the plugin API. The scripts here run in any plugin console inside the file, or through an agent that can run plugin code in it.

## Why there is an "export channel"

A full export is several megabytes of JSON, and the Figma variables REST API is only available on some plans. So an export script writes its result into the pixels of an image on a temporary page (`zz · export channel (temporary, safe to delete)`), three bits per pixel with a length and a checksum. A screenshot of that image at its natural size is downloaded and `scripts/decode_channel.py` turns it back into the exact JSON. The decode fails loudly if a single byte differs.

## The scripts

| Script | Exports | Decode into |
|---|---|---|
| `_channel.js` | The `emit()` helper. Paste it above any export script. | |
| `export-variables.js` | Collections, modes, variables, text styles, effect styles. | `figma/snapshot/variables.raw.json` |
| `export-structure.js` | Pages, documentation sections, components with properties, variants and bindings. | `figma/snapshot/structure.raw.json` |
| `export-resolved.js` | Figma's own resolved value of every variable in each product, theme and platform mode, for the resolver check. | `figma/snapshot/resolved-by-figma.json` |
| `export-vectors.js` | Icons and illustrations as SVG, in parts of about 1 MB. | any temporary file, then `scripts/ingest.py vectors <files>` |
| `fingerprint.js` | A small fingerprint of every variable and text style, for `check_sync.py --live`. No channel needed. | |

Each export returns the node id of its channel image. Take a screenshot of that node at exactly its own width and height, save it as PNG, then:

```bash
python3 scripts/decode_channel.py screenshot.png figma/snapshot/variables.raw.json
```

## Documentation images

Take a screenshot of each `Doc · …` frame at its natural size, save it as `<frame id with a dash>.png` (for example `24-176.png`) in one folder, then:

```bash
python3 scripts/ingest.py docs <folder>
```

crops one image per section into `assets/figma/`. This step and the illustration step use macOS `sips`.

## Afterwards

Delete the temporary page in Figma, then run `python3 scripts/ingest.py all`, `python3 scripts/check_sync.py` and `python3 scripts/build_site.py`.
