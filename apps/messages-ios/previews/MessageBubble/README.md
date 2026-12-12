# MessageBubble

A message in a chat: theirs on the left, yours on the right.

**Equalizer contract:** `message_bubble` with `reply_quote` and `read_ticks` (thread). This build changes four things the contract binds: the tail is on the first bubble of a run (it was the last), the turn gap is 16 (it was 8), a mention is text (it was `mention_chip`), and your bubble has a second colour for Equal's own look.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `side` | incoming, outgoing | incoming | Theirs or yours |
| `text` | Text | none | The message |
| `time` | Text | required |  |
| `tick` | tick state | none | Yours only |
| `first in run` | Bool | true | Squares the tail corner; in a group, shows the face and name |
| `reply to` | message | none | Shows the quoted reply above the text |
| `look` | default, Equal's own | default | Set for the whole app, not per bubble |

## Parts and tokens

| Part | Default look | Equal's own look |
| --- | --- | --- |
| Your container | `component-chat-bubble-user-background` | `component-chat-bubble-user-background-own` |
| Their container | `component-chat-bubble-other-background`, `stroke-subtle` edge | the same |
| Corners | `radius-role-bubble` (16) | `radius-role-bubble-own` (20) |
| Tail corner | `radius-role-bubble-tail` (0) | the same |
| Padding | `layout-bubble-padding-vertical` (8), `-horizontal` (12) | the same |
| Message | `text-primary`, `body` (17/22) | the same |
| Mention | `text-action`, semibold, no background | the same |
| Time | `text-secondary`, `caption` (12/16) | the same |
| Read ticks | `component-chat-bubble-tick-read` | `text-action` |
| Quoted reply in yours | `fill-brand-medium` | `component-chat-bubble-user-tile` |
| Quoted reply in theirs | `background-primary` | the same |
| Quote rule and name | `text-action`; the name in `status` (13/18 semibold), the line in `helper` (13/18) | the same |
| Tile inside yours | `component-chat-bubble-user-tile` | the same |
| Tile inside theirs | `background-elevated` | the same |
| Gap inside a run | `layout-bubble-run-gap` (2) | the same |
| Gap between senders | `layout-bubble-turn-gap` (16) | the same |

## Rules

- One sender's messages in a row, on the same day, are a run. The first bubble of a run has the square corner: top left for theirs, top right for yours.
- A bubble takes at most `ratio-bubble-max-width` (80%) of the width.
- Anything inset in your bubble follows the bubble's colour: never green on the oat bubble.
- Both looks sit on the doodle wallpaper over `background-sheet`.

## Accessibility

Read as sender, message, time and status. Text scales with Dynamic Type without a cap. Long-press opens the message menu.

## Source

Static rendition, hand-written from `Features/Chats/MessageViews.swift` (Bubble, EqUnevenRect.bubble, BubbleQuote). The wallpaper is left out.
