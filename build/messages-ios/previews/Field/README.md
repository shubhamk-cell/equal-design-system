# Field

A text field, and the search field built on it.

**Equalizer contract:** `text_field` (controls and identity).

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `placeholder` | Text | required | Shown while empty |
| `value` | Text | empty |  |
| `kind` | plain, search | plain | Search is 48 tall with a magnifier and a clear button |
| `label` | Text | none | Above the field |
| `helper or error` | Text | none | Under the field |
| `lines` | Int | 1 | More than one makes it a box with 8 corners |
| `enabled` | Bool | true |  |

## Parts and tokens

| Part | State | Token |
| --- | --- | --- |
| Container | all | `background-raised`, `radius-full`, `control-height-large` (56), `space-medium` (16) either side |
| Edge | resting | `stroke-medium` |
| Edge | focused | `text-primary` |
| Edge | error | `feedback-error` |
| Text | filled | `text-primary`, `input` (17/22) |
| Text | empty | `text-placeholder` |
| Label | | `text-secondary`, 15/20 |
| Helper | | `text-secondary`, `helper` (13/18) |
| Error line | | `feedback-error`, `helper` |
| Search | | `control-height-regular` (48), `space-optical14` (14) either side, a 20 magnifier in `text-secondary` |
| Several lines | | `radius-role-inner` (8), `space-compact` (12) above and below |

## Rules

- A field sits on a sheet or card as a raised layer: lighter than what it is on.
- An error names what to fix ("Enter a 10-digit number"), under the field.
- Search shows a clear button once there is text.

## Accessibility

Role text box, labelled by its label or placeholder. The error line is read with the field.

## Source

Static rendition, hand-written from `DesignSystem/TextFields.swift`.
