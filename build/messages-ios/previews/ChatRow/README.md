# ChatRow

One chat in the chat list.

**Equalizer contract:** `chat_list_row` with `chat_row_preview` (composer, chat list and nav).

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `title` | Text | required | The person's or group's name |
| `time` | Text | required | Of the last message |
| `preview` | Text | none | The last message; in a group it starts with the sender |
| `status` | tick state | none | Only when the last message is yours |
| `unread` | Int | 0 | Shows the Badge |
| `pills` | list | none | Up to a row of SuggestionPills |
| `on tap` | Route | required | Opens the chat |

## Parts and tokens

| Part | Token |
| --- | --- |
| Row | `background-primary`; `background-fill` when open or selected. 10 above and below, 8 on the left, 12 on the right |
| Face | Avatar at `avatar-chat-list` (60), `space-optical14` (14) from the text |
| Name | `text-primary`, `listTitle` (16/21 semibold), one line |
| Time | `text-secondary`, `caption` (12/16) |
| Status | StatusTicks in a 20 box, before the preview |
| Preview | `text-secondary`, `chip` (15/20) in medium weight, one line |
| Unread | Badge, tone action, at the right of the preview |
| Pills | SuggestionPills, 8 under the preview, scrolling sideways |
| Divider | `stroke-medium`, from the text column to the edge; none after the last row |

## Rules

- Rows are plain on the page. A card per row was tried and dropped.
- Swipe left for Archive and Delete, right for Unread and Pin. Long-press lifts a preview with its menu.
- The face shrinks to 50 while the row's pills are scrolled sideways.

## Accessibility

One button per row, read as name, unread count, preview and time. Swipe actions are also in the long-press menu.

## Source

Static rendition, hand-written from `Features/Chats/ChatsTab.swift` (ChatRow, ChatRowMetrics, HomeRowStyle).
