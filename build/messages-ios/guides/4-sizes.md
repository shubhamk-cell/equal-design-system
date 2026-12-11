# Sizes

The fixed sizes the app uses, in points.

## Faces

| Size | Token | Where |
| --- | --- | --- |
| 20 | `avatar-xxs` | Equal's mark beside its own messages |
| 24 | `avatar-xs` | Faces in a line: read by, where Equal got something |
| 32 | `avatar-small` | The sender beside the first bubble of their run in a group |
| 40 | `avatar-medium` | Rows of people, the chat header |
| 52 | `avatar-list` | Lists of people |
| 60 | `avatar-chat-list` | A chat list row (`avatar-chat-list-compact`, 50, while its pills are scrolled) |
| 64 | `avatar-large` | Large faces |
| 80 | `avatar-profile` | Your photo on the profile |
| 96 | `avatar-xl` | Profile and group info heroes |

- Initials are bold at 36% of the face.
- In a group's face the people are about 58%, 44% and 36% of the box, each with a 2 ring of the page colour.

## Icons

| Size | Token | Where |
| --- | --- | --- |
| 12 | `icon-xs` | A rating star, tiny marks |
| 16 | `icon-small` | Inline with small text; ticks in a bubble |
| 20 | `icon-medium` | Buttons, the search magnifier, radio and checkbox, ticks in the chat list |
| 24 | `icon-large` | Settings rows, the composer |
| 32 | `icon-xl` | In the system; no Messages screen uses it yet |
| 48 | `icon-xxl` | In the system; no Messages screen uses it yet |

## Controls

| Height | Token | Where |
| --- | --- | --- |
| 32 | `control-height-small` | Filter chips, small round buttons |
| 36 | `pill-height` | SuggestionPill under a chat row; the chips on an Equal noticed card |
| 44 | `control-height-medium` | Small buttons, suggestion chips; the least any touch area may be |
| 48 | `control-height-regular` | Regular buttons, search, the message field |
| 56 | `control-height-large` | Large buttons, text fields |

A control that looks smaller than 44 (a 32 chip, a 20 checkbox) still takes touches in a 44 area, usually through its row.

## Messages

| What | Value | Token |
| --- | --- | --- |
| Inside a bubble | 8 by 12 | `layout-bubble-padding-vertical`, `-horizontal` |
| Between bubbles in a run | 2 | `layout-bubble-run-gap` |
| Between senders | 16 | `layout-bubble-turn-gap` |
| Bubble corners | 16; 20 in Equal's own look | `radius-role-bubble`, `radius-role-bubble-own` |
| Tail corner | 0 | `radius-role-bubble-tail` |
| Widest a bubble gets | 80% of the chat | `ratio-bubble-max-width` |
| Unread badge | At least 20 by 20 | |
| Chat row | 10 above and below, 14 from face to text | |

## Sheets and cards

| What | Value | Token |
| --- | --- | --- |
| Sheet corners | 28 | `radius-role-sheet` |
| Sheet margin | 24 | `layout-sheet-margin` |
| Tallest a content-sized sheet gets | 90% of the screen | `ratio-sheet-max-height` |
| Card corners | 16 | `radius-role-card` |
| Card padding | 16 | `layout-card-padding` |
| Settings row | At least 56 tall | |
| Expert tile | At least 200 tall | |
| Equal noticed card | 320 wide | |
