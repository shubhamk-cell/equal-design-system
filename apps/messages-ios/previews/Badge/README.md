# Badge

A count, a dot or a short label.

**Equalizer contract:** `badge` (controls and identity).

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `count` | Int | none | Shown as 99+ past 99 |
| `tone` | action, danger, neutral | action | Where it is and how loud |
| `label` | Text | none | A short word in place of a count |

## Parts and tokens

| Part | Tone | Light | Dark |
| --- | --- | --- | --- |
| Container | action | `button-primary` | `fill-brand-medium` |
| Count | action | `text-on-action` | `text-action` |
| Container | danger | `button-danger` | `button-danger` |
| Count | danger | `text-on-danger` | `text-on-danger` |
| Container | neutral | `background-fill` | `background-fill` |
| Count | neutral | `text-primary` | `text-primary` |
| Dot | action | `button-primary`, 12 | `fill-brand-medium`, 12 |
| Label | | `text-secondary` in `micro`, a `stroke-medium` hairline edge | the same |

The count is the `micro` role (11/13) with tabular digits, in a capsule at least 20 by 20 with 6 either side.

## Rules

- In dark the unread count on a chat row is a tinted capsule with green digits: a solid bright green count shouted beside Equal's mark.
- The dot is for a chat marked unread with nothing new in it.

## Accessibility

Read as "N unread". Never the only sign of state: the row also says it.

## Source

Static rendition, hand-written from `DesignSystem/Theme.swift` (EqualBadge).
