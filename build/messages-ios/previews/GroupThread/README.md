# GroupThread

How messages from several people sit together in a group.

**Equalizer contract:** drawn by `message_bubble` (`sender_name`, `first_in_run`), `system_line` and `mention_chip` (thread). This build moves the face to the first bubble of a run and draws a mention as text, not a chip.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `sender` | person | required | Name, face, and whether they are an expert |
| `first in run` | Bool | worked out by the thread | Shows the face, the name and the tail corner |
| `mentions` | list of people | none | Drawn as @Name in the text |

## Parts and tokens

| Part | Token |
| --- | --- |
| Face | Avatar at `avatar-small` (32), at the top left, `space-small` (8) from the bubble |
| Indent of later bubbles | The face's width plus its gap, with nothing drawn |
| Name, member | `text-primary`, `chip` (15/20), on the bubble's first line |
| Name, expert | `text-action`, followed by "· role" in `helper`, `text-secondary`. No verified tick |
| Mention | "@Name" in the message's size, semibold, `text-action`, nothing behind it |
| System line | Centred, on `background-surface` with `radius-s`, in `text-secondary` |
| Gap inside a run | `layout-bubble-run-gap` (2) |
| Gap between senders | `layout-bubble-turn-gap` (16) |

## Rules

- The face and the name show once per run, on its first bubble. The square tail corner points at the face.
- Your own messages have no face or name and sit on the right, as in a direct chat.
- A mention is weight and colour only. No chip, no highlight.
- An expert has no verified badge: no seal on the face, no tick after the name.

## Accessibility

Each bubble is read with its sender, whether or not the name is drawn. A mention is a link to the person.

## Source

Static rendition, hand-written from `Features/Chats/MessageViews.swift`, `ChatThreadView.swift` and `BubbleText.swift`.
