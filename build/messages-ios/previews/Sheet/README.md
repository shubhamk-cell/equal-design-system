# Sheet

A bottom sheet for one decision or one short flow.

**Equalizer contract:** `bottom_sheet` (rows, surfaces and states). The mark disc, the step counter and the confirmation are new in this build.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `title` | Text | required |  |
| `line` | Text | none | One or two lines under the title |
| `icon` | Icon | required | On the mark disc |
| `tone` | neutral, danger, done, failed | neutral | The mark's colour |
| `step` | n of m | none | Shown when the flow has more than one step |
| `content` | view | none | Chips, cards or a Field |
| `actions` | one Button and a way out | required |  |

## Parts and tokens

| Part | Token |
| --- | --- |
| Sheet | `background-sheet`, `radius-role-sheet` (28) top corners, `layout-sheet-margin` (24) either side; the system's own sheet, no shadow token |
| Backdrop | `background-overlay` |
| Handle | The system's own drag indicator, centred |
| Mark | A 48 disc, `background-raised` with a `stroke-subtle` edge; the icon at 24 in `text-primary`, `feedback-error` (destructive, failed) or `feedback-success` (done) |
| Step | `text-secondary`, `caption` |
| Title | `text-primary`, `sheetTitle` (22/28 bold), `space-medium` (16) under the mark |
| Line | `text-secondary`, `rowBody` (15/20), `layout-title-gap` (8) under the title |
| Content | `space-comfortable` (20) under the line; raised cards are `background-raised` with `radius-role-card` |
| Height | As tall as the step it shows, up to `ratio-sheet-max-height` (90% of the screen); past that the content scrolls |

## Rules

- One handle. One primary or danger Button. A text Button as the way out.
- A flow with several steps stays in one sheet that changes height; it does not swap sheets.
- Layers on a sheet are lighter than the sheet.
- While you type, the sheet goes full height.
- Logout, Delete Account and revoking AI data sharing end on the same steps: remove call forwarding, a two-step progress, then done, or the failure state with Try Now and Email Support.

## Accessibility

Role dialog, labelled by its title. Focus moves into the sheet; swiping down or the way-out button closes it.

## Source

Static rendition, hand-written from `Features/You/AccountData.swift` (AccountFlowSheet). The anatomy puts the reasons and the confirmation in one step to show both; in the app they are steps 1 and 2.
