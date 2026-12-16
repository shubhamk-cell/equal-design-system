# Messages iOS app

A copy of what the Equal Messages iOS app ships, taken on 2026-12-11, colours and notes refreshed on 2026-12-16, kept here so it can be compared with the tokens. It is not generated from Figma, and it is not the source of truth for the app: the app's own repository is. There is no Android app for Messages yet.

- `tokens.json`: the colour, type, spacing, radius, stroke, size and opacity values read from the app's Swift design system. `scripts/check_sync.py` compares its colours with the token values for the Messages brand.
- `EQUAL-DS.md`: the app's own notes on what its design system changes and why.
- `guides/`: the written rules of the app's design system.
- `previews/`: each component redrawn in HTML from the Swift code, with its guidelines.

Refresh this folder whenever the app's design system changes, and update the date above.
