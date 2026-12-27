# Keeping Figma, this repository, the site and the equal-ds plugin in step

The Figma DS file (`dgdJ6OjhdqxKsrFwo4qgby`) and this repository must always say the same thing. A change can start
on either side, or in an app's build. Every change gets an entry in the change log (`changes/`, rendered to
`CHANGES.md` and the site's **Change log** page) with what changed, why, who asked and who approved.

Mode: **draft, then approve.** The daily sync finds and prepares changes on its own. Nothing is pushed, deployed or
written to Figma until the design-system owner approves that change.

## The daily sync

A scheduled Claude task on the owner's Mac runs this every morning (missed days run at the next chance). It can also
be started by hand: "run the DS sync".

### 1. Find changes

1. **Figma.** Open a Figma session on `dgdJ6OjhdqxKsrFwo4qgby` and run `figma/scripts/fingerprint.js` (read-only)
   through `use_figma`. Save what it returns and run `python3 scripts/check_sync.py --live <file>`. On Mondays, and
   whenever the fingerprint differs, also do a full export (`figma/README.md`: `export.js` through the export channel,
   `decode_channel.py`, the layers and the doc images), since components and docs are not in the fingerprint. Ingest
   into a branch `sync/<date>`, never into `main`. Delete the temporary "zz · export channel" page afterwards.
2. **This repository.** `git fetch`. Entries in `changes/` with status `proposed` or `approved` and source `repo` or
   `app` are changes waiting to go into Figma.
3. **App builds.** `check_sync.py` check 9 compares the Messages iOS build with the tokens. A mismatch the build
   meant (a new or changed colour) is a change with source `app`.

### 2. Write it down

For each change found in Figma, on the `sync/<date>` branch:

```bash
python3 scripts/ds_changes.py draft --from main --source figma --reason "…" [--decision D…] [--title "…"]
python3 scripts/ds_changes.py render
python3 scripts/check_sync.py        # every check must pass
```

The reason comes from the Figma file: the newest row on the changelog page, the variable or component description,
or the library publish note. If none says why, write `Reason needed` and ask for it in the report. `author` is who
made the change in Figma if known, otherwise the owner.

### 3. Report

If anything is waiting, send one message through the owner's Slack webhook (the equal-ds plugin's
`config/gap-relay.json`; JSON body `{"message": "…"}`), starting `DS sync <date>`, with
`python3 scripts/ds_changes.py summary <id>` for each change and how to answer: reply in the sync's Claude session
with `approve <id>`, `reject <id> because …`, or a reason for any `Reason needed`. Send nothing when nothing changed.

### 4. Apply, only after approval

The owner's `approve <id>` covers everything below for that change, and nothing else. So does his approval on the DS desk
(decision D26): the equal-ds plugin's Ship loop starts by itself, from his chat or from the hourly desk run on his Mac.

- **Figma → repo:**
  1. `ds_changes.py approve <id> --by <name>`.
  2. Merge `sync/<date>` into `main`. Set the version by the entry's `bump` (`package.json`, the export metadata) and
     add the release notes to `CHANGELOG.md`. **Steps 1 to 4 are one command** once the notes are written:
     `python3 scripts/release.py <id> --only "<the names that were approved>"` (`--plan` shows it first). It stops if the
     change holds anything not named, if a check fails (the record goes back as it was) or if the site doesn't come up.
     Run the same line again to carry on. `--check` says whether GitHub, the site and the plugin hold the same version.
  3. `ds_changes.py apply <id> --version <v> --commit <sha>`, then `render`, then `check_sync.py`.
  4. Commit and push (README: the personal account). `sh scripts/deploy_vercel.sh` (it also builds the plugin data
     bundle, so installed plugins pick the change up within the hour).
  5. Add the row to the changelog page in Figma.
- **Repo or app → Figma:**
  1. `approve`, then make the change in Figma through `use_figma`: the variable, aliased and scoped like its
     neighbours, with its description and code syntax; the component; the changelog row.
  2. Then do everything in "Figma → repo" from a fresh full export, so the repository is generated from Figma.
- **Rejected:** `ds_changes.py reject <id> --by <name> --reason "…"`, render, commit. If the change was made in
  Figma, say what to undo there; don't undo it without being asked.

### Never

- Push to `main`, deploy the site, or write to the Figma file without the owner's approval of that change.
- Hand-edit generated files. Change Figma (or propose the change in `changes/`), then export.
- Touch any company repository.

## Component code

The component code lives in `code/` here, and the plugin's `kits/swiftui`, `kits/compose` and `kits/react` are synced
copies of it (`sync.py` copies them and `assets/code.json`; `sync.py --check` and `validate.py` fail when a copy
differs). A change to the code is a change with source `repo` and direction `repo only`: `ds_changes.py draft` lists
it as `code` items, computed from `code/index.json`. It needs the owner's approval like any other change, then it
ships with the next push and deploy; the data bundle carries the code to installed plugins.

## Proposing a change from this side

Add an entry with `source: repo` (or `app`) and `status: proposed`: say what should change in `title`, `reason` and
`notes`, and list the items you expect (`kind`, `name`, `action`, `after`). The next sync reports it; on approval it is
made in Figma first and comes back here through an export.
