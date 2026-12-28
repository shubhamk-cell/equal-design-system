# Contributing

Design decisions are made in the Figma file. This repository records them. So a change starts in Figma and arrives here as a new export; nobody edits a token file by hand.

## Changing a token, a style or a component

1. Make the change in the [Figma file](https://www.figma.com/design/dgdJ6OjhdqxKsrFwo4qgby/). Give a new variable a description that starts with its tag (`[Core]` or `[Messages extension]`), and bind components to semantic tokens, never to the palette.
   A new component goes on the page for its kind: a card on Cards & banners, a toast on Sheets, dialogs & toasts, a button on Buttons. Its documentation section goes there too. Never make a page for a feature (D39). The `pages` check fails on one.
2. Export (see [figma/README.md](figma/README.md)) and regenerate:

   ```bash
   python3 scripts/ingest.py all
   ```

3. Run the checks. All of them must pass.

   ```bash
   python3 scripts/check_sync.py
   ```

4. Add a line to [CHANGELOG.md](CHANGELOG.md) and raise the version in `package.json`:
   - a token or component removed or renamed: a new major version
   - a token or component added: a new minor version
   - a value changed: a new patch version
5. Open a pull request. The diff of `tokens/` is the design change; reviewers read that.
6. After it merges, update the apps to the new `dist/` files and publish the site with `sh scripts/deploy_vercel.sh`.

## Changing something in an app first

If a value changed in an app's code, make the same change in Figma in the same round of work, then follow the steps above. The `apps` check fails until the app and the tokens agree. Refresh `apps/messages-ios/` when the Messages iOS design system changes.

## Changing the component code

The code in `code/` is written by hand and follows the design; it never decides it. A component's look changes in Figma first (above). Then:

1. Edit the file in `code/swiftui/`, `code/compose/` or `code/react/`. Never edit the equal-ds plugin's copy: its sync overwrites it.
2. Above every new view, composable or exported function, add the line that says which component it is the code for (`// DS component: <name>`; the forms are in [code/README.md](code/README.md)). Read the code before you write the line.
3. Regenerate the index and the hashes, and run the checks:

   ```bash
   python3 scripts/code_index.py
   python3 scripts/ingest.py manifest
   python3 scripts/check_sync.py
   ```

4. Compile it: `python3 scripts/code_index.py --typecheck` for SwiftUI; Compose and React as [code/README.md](code/README.md) says.
5. Add a line to [CHANGELOG.md](CHANGELOG.md): code added for a component is a minor version, a fix a patch.

## What not to do

- Do not edit anything in `tokens/`, `dist/`, `components/`, `assets/` or `figma/snapshot/`. `MANIFEST.json` and the checks reject it.
- Do not edit `code/index.json`; `scripts/code_index.py` writes it. And do not edit the component code anywhere but in `code/`.
- Do not add an iOS-only or Android-only token unless the platforms' own conventions require it. Tokens are the same on both; only the `platform` set differs.
- Do not use a `palette` token in a component.

## Changing the scripts or the site

`scripts/ingest_core.py` holds the generator, `scripts/check_sync.py` the checks, `site/` the website. After a change to the generator, run `ingest.py all` and the checks, and commit the regenerated files with it.
