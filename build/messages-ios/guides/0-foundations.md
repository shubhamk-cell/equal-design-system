# Equal Messages

The design system of the Equal Messages iOS app, as it is built today. The app keeps its own copy of the Equal design system and extends it with what a messenger needs: bubbles and runs, chat rows and pills, faces, sheets, the profile's feature cards, the header behind the chat list. Every value on this page is read from the app's code.

One rule runs through all of it: **a screen picks a role, never a raw value.** "This is a row title", not "15 semibold". "This is the card's padding", not "16". If no role fits, add one to the system (a "Messages addition") instead of writing a number on the screen.

## How to read this page

- **This page** is the foundations: principles, colour, type, spacing, shape, icons.
- **The guide sections after it** say how the pieces go together: Chats and messages; Profile, settings and sheets; The two looks; Sizes; Component contracts; Motion.
- **Components** shows eighteen components. Each is a spec sheet in light and dark: every variant, state and size drawn alone and named, then a numbered anatomy with the token behind each part. Its guidelines list its fields, a part-to-token table, rules and accessibility.
- **Colors, Typography, Spacing** and the sections after them list every token with what it is for.

## Principles

- **One green, readable in both themes.** `button-primary` and `text-action` are `#007A2C` in light and `#1FD661` in dark. Both pass 4.5:1 as text and under their labels. `brand-green` (`#00B140`) is for artwork only; the app does not use lime.
- **Green is the brand, not decoration.** It is kept for the one action on a screen, for links and mentions, and for Equal itself. It never marks selection.
- **A surface on top is never darker than its parent.** Page, then card or sheet, then raised layer, then elevated tile: each step is lighter. In light, where white can't get lighter, the layer keeps white and takes a `stroke-subtle` edge.
- **Edges, not shadows.** A card on the page has no shadow: it is `background-surface` with a `stroke-subtle` edge. Shadows are for things that float (`elevation-level2`) and for sheets.
- **Selection is ink.** Radios, checkboxes and selected chips use `text-primary` or the grey `background-fill`.
- **Faces are circles.** People, experts, groups and Equal, at every size.
- **No raw values.** A screen never types a colour, a spacing, a stroke, a radius, an opacity or a shadow. A check in the app's repo fails if one appears.
- **Very subtle.** Glows, weather and blooms carry their own low alpha. If a decorative layer is the first thing you notice, it is too strong.
- **Whose message is whose, at a glance.** Messages from one person sit close together; a change of sender opens a clear gap, and the first bubble of a run points at who sent it.

## Colour

Two themes, light first. Read colours by what they are for.

| Layer | Token | Used for |
| --- | --- | --- |
| Page | `background-primary` | Every screen |
| Card | `background-surface` + `stroke-subtle` | Cards on the page |
| Sheet | `background-sheet` | Every sheet; the chat's own surface |
| Raised | `background-raised` + `stroke-subtle` | The first layer on a sheet or card; fields and search (with `stroke-medium`) |
| Elevated | `background-elevated` | Tiles, icon wells, pills and inner cards on any surface |

`background-fill` is not a surface. Use it for skeletons, tracks, tonal buttons and selected states.

Text is `text-primary` and `text-secondary`. `text-placeholder` is below 4.5:1 on purpose and is only for placeholders and disabled text. `text-action` is for links, mentions, an expert's name and the read ticks in Equal's own look.

Actions: `button-primary` with `text-on-action` (white in light, black in dark). A filled button that can't be used yet is `button-disabled` with `text-on-action-disabled`. `button-danger` is for the action that deletes; everything else that confirms is primary.

Feedback: `feedback-error`, `feedback-warning`, `feedback-success`. A destructive row keeps its words in ink and turns only its icon red.

Messages: `component-chat-bubble-*`. Their bubble is `other-background`; yours is `user-background` (pale green) or `user-background-own` (warm oat) depending on the look. `user-tile` is anything inset in your own bubble.

Tokens whose usage starts "Messages addition" exist only in this app. The rest come from the Equal DS unchanged, apart from the green.

## Type

DM Sans, with Noto Sans behind it for Devanagari, Bengali, Gujarati, Kannada, Tamil and Telugu. Latin text is tracked at -2.6% of its size; Indic scripts take no tracking. Sizes scale with Dynamic Type.

Use the **Roles** group. The **Scale** group is the eleven steps the roles are built from.

| You are writing | Role |
| --- | --- |
| A sheet's title | `sheetTitle` |
| A card's title | `cardTitle` |
| A chat's name in a list | `listTitle` |
| A settings row | `rowTitle` over `rowDetail` |
| A message | `body` |
| A sender's name in a group, a chat's preview line, a chip or pill | `chip` |
| The label over a group of rows | `sectionHeader` (uppercased) |
| A quoted reply, an expert's role, legal lines | `helper` |
| A timestamp, a confirmation you tick, a step counter | `caption` |
| A count in a badge | `micro` |

A mention in a message is the message's own size in semibold and `text-action`: weight and colour, never a background.

## Spacing and layout

A ladder from 2 to 96 (`space-xxs` to `space-hero`), plus four in-between steps the chat layouts were tuned with (`space-optical6/10/14/28`).

On a screen use the layout roles:

- Screen margin `layout-screen-margin` (16); sheet margin `layout-sheet-margin` (24).
- Between sections `layout-section-spacing` (32); header to its card `layout-section-header-gap` (12); card to card `layout-card-spacing` (12).
- Inside a card `layout-card-padding` (16). A row is `layout-row-padding` (12) above and below, `layout-row-gap` (12) between icon and text, `layout-row-text-gap` (4) between its two lines.
- A bubble is 8 by 12 inside. Bubbles are `layout-bubble-run-gap` (2) apart inside one sender's run and `layout-bubble-turn-gap` (16) apart when the sender changes.

Every touchable area is at least 44 (`control-height-medium`).

## Shape

Cards and bubbles are 16, tiles 20, sheets 28, tags and inner fields 8, checkboxes 4. Buttons, chips, pills, badges and the message field are full capsules. Faces are circles.

A bubble has one square corner (`radius-role-bubble-tail`, 0): the top corner on the sender's side of the first bubble in a run. In Equal's own look a bubble's other corners are 20 (`radius-role-bubble-own`).

Dividers are `stroke-medium` at `stroke-width-divider`, inset by the card's padding on both sides. In the app the width snaps to whole pixels so every row draws the same line.

## Icons

Fluent UI System Icons, filled, at 16, 20 and 24. Call icons are Tabler solid. The few outline actions in the chat list header are Lucide. A row icon is 24 in `text-primary`. Message status is always ticks (see StatusTicks).

## Components

The app keeps its own SwiftUI components and draws them with these tokens. The Components section specifies eighteen of them the same way: fields, variants and states, parts and tokens, accessibility (see Component contracts).

- **Actions:** Button, Chip, SuggestionPill.
- **Status:** Badge, StatusTicks.
- **People:** Avatar.
- **Chats:** ChatRow, HeaderBackdrop, MessageBubble, GroupThread, Composer, VoiceBars.
- **Inputs:** Field, Selection, Toggle.
- **Lists:** SettingsCard.
- **Overlays:** Sheet.
- **Profile:** ProfileCards, ExpertsAndConnectors.

## Wording

Seen across the app, not a full voice guide: sentence case for body text, short labels on buttons, and plain words for what will happen ("You'll be logged out of your Equal AI account"). Equal speaks in the first person in its own pane ("Here's what I can do for you in Maa's chat"). For anything beyond this, the Equal brand and copy playbook is the source.

## Not synced

- **Components** are static renditions, hand-written in HTML from the SwiftUI views named in each component's guidelines. They are drawn with this page's tokens, not captured from the app, and show the look and the tokens, not behaviour. Toast, dialog, the tab bar, calls, the weather skies and Equal's own pane are not shown.
- **Icons and photos** are not copied. Row icons are plain squares, faces are initials, app marks are empty tiles, and Equal's mark is a plain disc.
- **The doodle wallpaper** behind a chat is not drawn in the previews.
- **Fonts:** DM Sans is named, not uploaded; previews load it from Google Fonts. The Noto Sans fallbacks are not listed.
- **Motion** is described in the Motion guide section; this page has no motion tokens to list. Haptics and sounds are not here.
- **Gradients:** the AI gradient, the plan foil and the Equal edge are described by their colour stops only. The Equal noticed bloom hues are not listed as tokens.
- **`background-scrim`** is 85% opaque in the code; it is written here with that alpha.
- Built from the app's working tree on the `local/equal-ds` branch, by reading the code. The group chat, a direct chat and the chat list were also checked in the running app.
