# Chats and messages

How the chat list and a conversation are put together. Each piece named here has its own entry under Components.

## The chat list

Top to bottom:

1. **Header.** Equal's wordmark, then one line: the weather where you are, or "See today's weather" until location is shared, with the date after it. Behind it sits the HeaderBackdrop: a sky when the weather is shown, three slow green glows when it isn't. It fades out by the bottom of the filter chips.
2. **Filter chips.** All, Family, Work and the rest as filter Chips. The picked one is `background-fill` with no edge.
3. **Rows.** One ChatRow per chat, plain on the page, with a `stroke-medium` divider that starts at the text column. No cards around rows.

A row reads left to right: the face (60), the name over the preview, the time, and the unread Badge. If the last message is yours, the preview starts with StatusTicks. Up to three chats show a row of SuggestionPills under the preview: what Equal can do in that chat.

The chrome above the rows (header, search, chips) has 16 on both sides. Rows have 8 on the left and 12 on the right.

## A conversation

The chat sits on `background-sheet` with the doodle wallpaper over it, in both looks.

### Runs

One sender's messages in a row, on the same day, are a **run**. Everything about a bubble's position follows from where it is in its run.

| | First in a run | Later in the run |
| --- | --- | --- |
| Gap above | 16 (`layout-bubble-turn-gap`) | 2 (`layout-bubble-run-gap`) |
| Tail | The top corner on the sender's side is square | None |
| In a group, theirs | The sender's face (32) at the top left and their name on the first line | Neither; the bubble keeps the same indent |

The square corner is the tail. It is at the top left for their messages, where it points at the face in a group, and at the top right for yours.

### Inside a bubble

- 8 above and below, 12 either side. At most 80% of the width.
- The message in `body`. Time in `caption`, `text-secondary`, at the bottom right, with StatusTicks after it on your own messages.
- **A quoted reply** sits above the message: a 3 rule and the sender's name in `text-action`, the quoted line in `helper`. In their bubble its ground is the page colour. In your own bubble it follows the bubble: the green tint on a green bubble, `component-chat-bubble-user-tile` on the oat one.
- **A mention** is "@Name" in the message's size, semibold, `text-action`. Nothing is drawn behind it.
- **A tile inside a bubble** (a call, a file, a contact) is `background-elevated` in theirs and `component-chat-bubble-user-tile` in yours.

### Groups

- Their name is `text-primary`. An expert's name is `text-action`, followed by "· Health expert" in `helper`.
- System lines ("Gaurav added Anjali") are centred, on `background-surface`.
- Your own messages have no face or name.

### Status

Clock while sending, one tick sent, two ticks delivered, two coloured ticks read. Blue in the default look, green in Equal's own look. A failed message shows a red ring with "!". The same glyphs lead the preview in the chat list.

### The bar

The Composer: a round plus, the message field (a full capsule, 48 tall) and a round green button that is the mic while the field is empty and send once there is text.

Under the chat is Equal's strip: Equal's mark and up to two suggestion Chips. Pulling the mark up brings Equal's sheet over the chat. That sheet has one handle.
