# SuggestionPill

The action pills under a chat row: what Equal can do in that chat.

**Equalizer contract:** `suggestion_pill`, size `list` (composer, chat list and nav).

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `label` | Text | required | The action, in a few words |
| `detail` | Text | none | An amount or time after the label |
| `on tap` | Route | required | What it starts |

## Parts and tokens

| Part | Token |
| --- | --- |
| Container | `component-suggestion-pill-fill`, `radius-role-pill` (12, continuous), `pill-height` (36), `space-optical14` (14) either side |
| Label | `component-suggestion-pill-label`, 15/20 medium |
| Detail | the label colour at `opacity-pressed` (80%), 15/20 regular |
| Gap between pills | `space-small` (8) |

## Rules

- Only under a chat row. Elsewhere use a suggestion Chip.
- At most three chats show pills at once.
- The fill is a muted pale green in light and a muted dark green in dark, on purpose: a pure tint with the bright action green read as fluorescent.

## Accessibility

Role button, labelled by the label and detail. The row scrolls sideways; each pill takes touches in 44.

## Source

Static rendition, hand-written from `Features/Chats/ChatsTab.swift` (RowPill).
