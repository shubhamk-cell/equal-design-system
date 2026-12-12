# CardsAndPolls

Thread cards, the Who's coming pills and the poll: where the time, status and actions sit, and which fills they use.

**Equalizer contract:** `equal_card` version 2, `rsvp_answers` version 2, `message_poll` version 3.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `direction` | in, out | in | Whose card it is |
| `state` | Text | none | At most three words; left of the time |
| `time` | Text | required | Right of the meta line, with your ticks |
| `actions` | up to 2, plus the link | none | Always at the bottom |

## Order

1. Header, then the body (text, custom parts, rows, a soft box).
2. One meta line ends the content: the state and its icon on the left when there is one, the time and your delivery ticks on the right.
3. Every action, each under a hairline. The card's link ("View", "Transcript", "See profile", "Manage") is the last action row.

## Parts and tokens

| Part | Token |
| --- | --- |
| Meta line | `caption` type, `text-secondary`; 4 above, 9 below |
| Action row | 44 tall, `text-action` (the next step) or `text-primary` |
| Pill, not chosen | `background-fill`; `component-chat-bubble-user-tile` on your own card |
| Pill, Yes chosen | `component-answer-yes-fill`, `component-answer-yes-text` |
| Pill, Maybe or No chosen | `component-answer-other-fill`, `component-answer-other-text` |
| Poll track | `background-fill`; `component-chat-bubble-user-tile` in your bubble |
| Poll share | `fill-brand-medium`; `component-chat-bubble-user-fill` in your bubble |
| Your vote | `text-action` check |

## Rules

- Actions are never above the time. A card with no state shows the time alone, with no clock.
- A No is never green. Green is for Yes and for the next step.
- Nothing green is laid on your own bubble as a fill: tracks and shares are tones of the bubble.
- A poll's count shares the time's line; View votes is the bubble's last row.

## Accessibility

At 2.0x text the time drops under the state and the three pills stack. Every action row is at least 44 tall.

## Source

Static rendition, hand-written from `DesignSystem/EqualCard.swift`, `Features/Chats/LivingCardViews.swift` (RsvpChip) and `Features/Chats/MessageViews.swift` (PollView, PollVotesAction).
