# ExpertsAndConnectors

Two pages off the profile: who works for you, and the apps they may use.

**Equalizer contract:** `expert_portrait` and `equal_list_row` cover the parts; the tile and the connector row are native to this build.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `expert: what for, name, line, rating` | Text | required | The tile |
| `connector: name, what for, used by` | Text | required | The row |
| `connected` | Bool | false | A tick and a menu, or a Connect pill |

## Parts and tokens

| Part | Token |
| --- | --- |
| Expert tile | `background-surface`, `radius-role-card` (16), a `stroke-subtle` edge, `layout-card-padding` (16), at least 200 tall |
| Face | 48 |
| Rating | `text-secondary`, `caption`, with a star at `icon-xs` (12) |
| What the expert is for | `text-primary`, `listTitle` (16/21 semibold) |
| Name | `text-secondary`, `helper` (13/18) |
| Line | `text-secondary`, `rowDetail` (12/16), two lines |
| Chat | Button: outline, small, full width |
| Connector row | A SettingsCard row: the app's mark on a `background-elevated` tile with `radius-s`, the name in `rowTitle`, what it is for and who uses it in `rowDetail` |
| Connected | A tick and "Connected" in `text-action` |
| Not connected | Button: outline, small ("Connect") |

## Rules

- Experts: a line on what experts are, then "Always on" with the Call Expert as its own card, then the grid of tiles.
- No green status lines on expert cards. Green on these pages is the Connected tick only.
- Connectors: a line on what they are for, search, filter Chips (All, Connected, Everyday, Payments), then a Connected group and a Not connected group.

## Accessibility

A tile reads what the expert is for, their name and rating; Chat is its own button. A connector row reads its name and state.

## Source

Static rendition, hand-written from `Features/You/ExpertsConnectors.swift`. App marks are empty tiles here.
