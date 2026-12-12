# Button

The one button: a full capsule in six variants and three sizes.

**Equalizer contract:** `equal_button` (controls and identity). Its `secondary` variant is `outline` here and `destructive` is `danger`.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `label` | Text | required | What the button does, in one to three words |
| `variant` | primary, neutral, tonal, outline, text, danger | outline | How loud it is |
| `size` | small, regular, large | regular | 44, 48 or 56 tall |
| `enabled` | Bool | true | Off: `button-disabled` with `text-on-action-disabled` |
| `loading` | Bool | false | Replaces the label with a spinner; the width does not change |
| `full width` | Bool | false | Fills its container, as at the bottom of a sheet |

## Parts and tokens

| Part | Variant | Token |
| --- | --- | --- |
| Container | primary | `button-primary` |
| Container | neutral | `text-primary` |
| Container | tonal | `background-fill` |
| Container | outline | `background-surface` with a `stroke-medium` edge |
| Container | text | none |
| Container | danger | `button-danger` |
| Container | any filled, disabled | `button-disabled` |
| Label | primary | `text-on-action` |
| Label | neutral | `background-surface` |
| Label | tonal, outline, text | `text-primary` |
| Label | danger | `text-on-danger` |
| Label | disabled | `text-on-action-disabled` |
| Shape | all | `radius-full` |
| Height | small, regular, large | `control-height-medium` (44), `control-height-regular` (48), `control-height-large` (56) |
| Padding | small, regular, large | `space-medium` (16), `space-comfortable` (20), `space-large` (24) |

The label is 15/20 semibold; 17/22 on large.

## Rules

- A screen or sheet has at most one primary button. The way out beside it is a text button ("No, I want to stay").
- Danger is only for the action that deletes or cannot be undone.
- In dark the primary button is the bright green with a black label, and danger is a lighter red with a black label.

## Accessibility

Role button, labelled by its label. Every size takes touches in at least 48. The label scales with Dynamic Type.

## Source

Static rendition, hand-written from `DesignSystem/Buttons.swift`.
