# StatusTicks

What happened to a message you sent, beside its time.

**Equalizer contract:** `read_ticks` (thread).

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `state` | sending, sent, delivered, read, failed | required | Queued messages show as sending |
| `on bubble` | Bool | true | 16 in a bubble; 20 in the chat list |

## States and tokens

| State | Glyph | Token |
| --- | --- | --- |
| Sending, queued | A clock | `text-secondary` |
| Sent | One tick | `text-secondary` |
| Delivered | Two ticks | `text-secondary` |
| Read | Two ticks | `component-chat-bubble-tick-read` (blue); `text-action` (green) in Equal's own look |
| Failed | A ring with "!" | `feedback-error` |

## Rules

- Status is always ticks. Dots and faces were both tried in their place and dropped as unclear.
- On a picture the glyph is white. Your voice note's ticks stay grey until it has been played.

## Accessibility

Read as its state ("Delivered", "Read"). Read and delivered differ in colour only, so the spoken label carries it.

## Source

Static rendition, hand-written from `Features/Chats/MessageViews.swift` (Ticks, StatusGlyph).
