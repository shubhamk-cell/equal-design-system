# Messages iOS build

A copy of what the Equal Messages iOS app ships, taken on 2026-12-11, kept here so it can be compared with Figma. It is not generated from Figma and it is not the source of truth for the app: the app's own repository is. There is no Android build of Messages yet.

- `tokens.json`: the colour, type, spacing, radius, stroke, size and opacity values read from the app's Swift design system. `scripts/check_sync.py` compares its colours with the Figma values in the Messages product mode.
- `EQUAL-DS.md`: the app's own notes on what its design system changes and why.
- `guides/`: the written rules of the build.
- `previews/`: each component redrawn in HTML from the Swift code, with its guidelines.

Refresh this folder whenever the build's design system changes, and update the date above.
