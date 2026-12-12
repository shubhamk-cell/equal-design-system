# Toggle

The phone's own switch, tinted with the action green when on.

**Equalizer contract:** `equal_switch`, and `switch_row` for the row around it.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `checked` | Bool | false | On or off |
| `enabled` | Bool | true |  |
| `title` | Text | required on the row | The row's label; an optional line under it |

## Parts and tokens

| Part | State | Token |
| --- | --- | --- |
| Track | on | `button-primary` |
| Track | off | `component-toggle-track` |
| Thumb | both | white, the system's own |
| Row title | | `text-primary`, `rowTitle` (15/20 semibold) |

## Rules

- For something that is on or off right away, in a settings row.
- If turning it off has consequences (AI Data Sharing), ask first with a dialog and only then change it.

## Accessibility

Role switch. The whole row toggles and reads its title, then "On" or "Off".

## Source

Static rendition of the native iOS switch, hand-written from `Features/You/YouUi.swift` (YouToggleRow, EqualSwitch).
