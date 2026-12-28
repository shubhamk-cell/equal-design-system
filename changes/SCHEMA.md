# Change entries

One JSON file per change set, named `<id>.json`. `scripts/ds_changes.py` writes them; `CHANGES.md` is rendered from
them. What changed (`items`, `summary`, `bump`) is computed from the exports, never typed. Why, who asked and who
approved are the people's words.

| Field | Type | Meaning |
|---|---|---|
| `id` | string | `<YYYY-MM-DD>-<slug>`, the file name without `.json` |
| `title` | string | One line: what the change is |
| `date` | ISO 8601 UTC | When the entry was drafted |
| `status` | `proposed` \| `approved` \| `applied` \| `rejected` | `applied` means it is in Figma and in this repository (for `repo only`: in this repository) |
| `source` | `figma` \| `repo` \| `app` | Where the change started |
| `direction` | string | `figma → repo`, `repo → figma`, `app → figma → repo`, or `repo only` for a change that never touches Figma (component code) |
| `author` | string | Who asked for it (a name, never an email) |
| `reason` | string | Why, in a sentence or two: the problem it fixes or the need it meets |
| `decision` | string or null | The decision it implements or opens, e.g. `D13`, `§9 #45` |
| `bump` | `major` \| `minor` \| `patch` \| `none` | Semantic version effect: remove or rename → major, add → minor, value → patch |
| `version` | string or null | The DS version it shipped in; null until applied |
| `approvedBy`, `approvedAt` | string, ISO 8601 or null | Who approved it and when; required for `approved` and `applied` |
| `appliedAt` | ISO 8601 | When it landed |
| `commit` | string or null | The repository commit that holds it |
| `figma` | object | `file` (key), `exportedAt` (the export it was computed from), `previousExport` |
| `base` | string | The commit the diff starts from |
| `rejection` | string | Why it was rejected, by whom and when; required for `rejected` |
| `notes` | string or null | Anything else: follow-ups, app work needed |
| `summary` | object | Counts per `<kind> <action>` |
| `items` | array | One per change: `kind` (`token`, `text-style`, `component`, `icon`, `code`), `name`, `action` (`add`, `change`, `remove`, `deprecate`, `describe`, and `move` for a component that went to another page), and for values `before` / `after` per context (`*` when every context has the same value). A `code` item is a component whose code in `code/` changed: `before` / `after` give its status (`built`, `partial`, `none`) per platform, from `code/index.json`. Code on its own never makes a major version |
