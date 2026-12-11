# Messages iOS build

What the Equal Messages iOS app ships, kept here so it can be compared with Figma.

- `tokens.json`: the colour, type, spacing, radius, stroke, size and opacity values read from the app's Swift design system. `scripts/check_sync.py` compares its colours with the Figma values in the Messages product mode.
- `EQUAL-DS.md`: the app's own notes on what its design system changes and why.
- `guides/`: the written rules of the build.
- `previews/`: each component redrawn in HTML from the Swift code, with its guidelines.
- `generator/`: the scripts that produced the previews. They are kept for reference and still point at the folders they were first run in.

Refresh this folder whenever the build's design system changes.
