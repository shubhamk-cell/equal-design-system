# The two looks

The app can be shown in two looks. Both use the same tokens, type, spacing, components and layouts; the second changes a short list of things in a conversation so the app has a face of its own.

## What changes

| | Default look | Equal's own look |
| --- | --- | --- |
| Your bubble | `component-chat-bubble-user-background` (pale green) | `component-chat-bubble-user-background-own` (warm oat) |
| Bubble corners | 16 (`radius-role-bubble`) | 20 (`radius-role-bubble-own`) |
| Read ticks | `component-chat-bubble-tick-read` (blue) | `text-action` (green) |
| Quoted reply in your bubble | `fill-brand-medium` | `component-chat-bubble-user-tile` |

## What stays the same in both

- Brand green on every action, link and mention.
- Their bubble, the square tail corner on a run's first bubble, and the 2 and 16 gaps.
- Round faces everywhere.
- The doodle wallpaper behind a chat.
- Ticks for message status. Dots and faces were both tried in their place and dropped as unclear.
- The chat list as plain rows with dividers. A card per row was tried and dropped.
- Every screen outside a conversation.

## Rules for a look

- A look swaps token for token. It never brings a raw colour or size onto a screen.
- Anything tied to the bubble follows the bubble. When your bubble is oat, the quote, the tiles and the ticks on it must not stay green-on-green: check every inset surface when a bubble colour changes.
- Text on the oat bubble keeps the same roles: `text-primary` for the message, `text-secondary` for the time, `text-action` for links and mentions. All pass 4.5:1 on it in both themes.

## The switches

Three switches in Demo states decide what you see:

| Switch | Off | On |
| --- | --- | --- |
| Equal DS changes | The app as it was first copied | Everything on this page |
| Settings on their own page | One profile page with every setting | The profile alone, with a gear that opens Settings |
| Equal's own look | The default look | The table above |

The last two only apply while the first is on.

## Adding to the system

When a screen needs something the system doesn't have:

1. Look for a role that already fits. Most needs are an existing role.
2. If none fits, add a token next to the others it belongs with, named for what it is for, with a light and a dark value, and say "Messages addition" in its usage. Build it from the existing primitives (a ladder step, an existing radius) before adding a new number.
3. Use it through the token from the first screen on, and add it here.

Recent additions made this way: the oat bubble, the square tail corner, the 16 gap between senders, the ambient header glows's share of a face, a sheet's 90% cap.
