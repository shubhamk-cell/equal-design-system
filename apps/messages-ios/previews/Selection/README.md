# Selection

The radio, the checkbox, and the confirmation you tick before a button works.

**Equalizer contract:** `radio` (controls and identity). The checkbox and the confirmation are new in this build.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `selected` | Bool | false | On or off |
| `enabled` | Bool | true |  |
| `sentence` | Text | required for a confirmation | What the person agrees to |

## Parts and tokens

| Part | State | Token |
| --- | --- | --- |
| Radio | off | a `text-secondary` ring, `icon-medium` (20), `stroke-width-thick` (2) |
| Radio | on | a `text-primary` ring with a 10 dot |
| Checkbox | off | a `text-secondary` square, `icon-medium` (20), `radius-xs` (4), `stroke-width-medium` (1.5) |
| Checkbox | on | filled `text-primary` with the tick in the surface colour |
| Confirmation outline | | `stroke-medium`, `radius-m` (16), 12 above and below, 16 either side |
| Confirmation sentence | | `text-primary`, `caption` (12/16), `layout-row-gap` (12) from the checkbox |

## Rules

- Neither control ever turns green: green is kept for the one action on the screen.
- Use a radio to pick one of a few options, a checkbox to agree to something. For picking several short options use filter Chips.
- A confirmation sits directly above the button it unlocks, and that button stays disabled until it is ticked. Logout, delete and revoke consent all use it.

## Accessibility

Role radio or checkbox. The whole row or box is the touch area, at least 44 tall. A confirmation reads its sentence, then "ticked" or "not ticked".

## Source

Static rendition, hand-written from `DesignSystem/RowsCardsSheets.swift` (EqualRadio) and `Features/You/AccountData.swift` (Checkbox, Promise).
