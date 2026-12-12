# Chip

A full capsule that narrows a list, picks an option or offers a next step.

**Equalizer contract:** `equal_chip` (controls and identity). `highlight` is an emphasis added in this build.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `label` | Text | required | One or two words |
| `kind` | filter, suggestion | suggestion | Filter narrows or picks; suggestion offers a next step |
| `emphasis` | neutral, suggested, highlight, commit | neutral | Suggestion chips only |
| `selected` | Bool | false | Filter chips only |
| `enabled` | Bool | true |  |

## Parts and tokens

| Part | State | Token |
| --- | --- | --- |
| Container | filter, unselected | no fill, `stroke-medium` edge |
| Container | filter, selected | `background-fill`, no edge |
| Container | suggestion, neutral | `background-surface`, `stroke-medium` edge |
| Container | suggestion, suggested | `fill-brand-tint`, `fill-brand-medium` edge |
| Container | suggestion, highlight | `background-surface`, `text-action` edge |
| Container | suggestion, commit | `button-primary` |
| Label | filter; neutral | `text-primary` |
| Label | suggested, highlight | `text-action` |
| Label | commit | `text-on-action` |
| Shape | all | `radius-full` |
| Height | filter / suggestion | `control-height-small` (32) / `control-height-medium` (44) |
| Padding | filter / suggestion | `space-compact` (12) / `space-medium` (16) |

Filter labels are 15/20 semibold; suggestion labels are 15/20 regular.

## Rules

- Selection never adds a tick and never turns green.
- Any number of filter chips may be picked where the question allows it (the reasons on Delete Account).
- At most one chip on screen is not neutral.

## Accessibility

Role button; a filter chip also reads "selected". A 32 chip still takes touches in 44.

## Source

Static rendition, hand-written from `DesignSystem/Chips.swift`.
