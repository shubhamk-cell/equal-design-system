# Component contracts

Every component in this system is written up the same way, in the shape production's server-driven UI (Equalizer) uses for a component contract: what it takes, which variants it has, and one token for each visual part. That is why each component's page has the same four blocks.

## How a component is specified

| Block | What it answers | Where it is |
| --- | --- | --- |
| Fields | What the component takes: text, state, variant, action | The table at the top of its guidelines |
| Variants and states | Every value of every variant, each drawn alone and named | The labelled cells in its preview, light and dark |
| Parts and tokens | One token per visual part: ground, text colour, type role, shape, size, padding, gap | The numbered anatomy in its preview, and the table in its guidelines |
| Accessibility | Its role, what is read out, its touch area | The last section of its guidelines |

Rules that follow from this:

- **Every visual part is bound to a token.** If a part has no token, that is a gap to name, not a number to leave on the screen. The gaps this page once listed (the 60 and 80 faces, the avatar tones, the 36 pill, the 80% bubble width) are tokens now.
- **A variant is a named value,** not a one-off. A new look or state is added as a value of a variant, bound part by part.
- **Type is bound by role.** No contract names a font family or a size.

## Where each component sits in Equalizer

The Equal Messages repo holds 160 Equalizer contracts for the app as first built. The components documented here map onto them like this.

| Here | Equalizer contract | What this build changes |
| --- | --- | --- |
| Button | `equal_button` | `secondary` is drawn as outline; nothing else |
| Chip | `equal_chip` | Adds the `highlight` emphasis; a selected filter chip has no tick |
| SuggestionPill | `suggestion_pill` | Its own muted fill and label tokens |
| Badge | `badge` | In dark, the action tone is a tinted capsule with green digits |
| StatusTicks | `read_ticks` | Read is green in Equal's own look |
| Avatar | `person_avatar`, `expert_avatar`, `group_avatar_cluster`, `equal_avatar` | None: an expert's face has no badge |
| ChatRow | `chat_list_row`, `chat_row_preview` | Token values only |
| MessageBubble | `message_bubble`, `reply_quote` | Tail on the first bubble of a run, not the last; 16 between senders, not 8; a second colour for your bubble; the quote follows the bubble |
| GroupThread | `message_bubble`, `system_line`, `mention_chip` | Face and name on the first bubble of a run; a mention is text, not a chip |
| Composer | `chat_composer_bar`, `composer_circle` | Token values only |
| Field | `text_field` | Token values only |
| Selection | `radio` | Adds the checkbox and the confirmation |
| Toggle | `equal_switch`, `switch_row` | Token values only |
| SettingsCard | `equal_section_header`, `card`, `equal_list_row`, `switch_row` | Token values only |
| Sheet | `bottom_sheet` | Adds the mark disc, the step counter, content-sized height |
| HeaderBackdrop | none | New |
| ProfileCards | none | New |
| ExpertsAndConnectors | `expert_portrait`, `equal_list_row` | The tile and the connector row are new |

## Tokens: where this build stands

The contracts list the token values that would change if the app's first tokens replaced production's. This build uses the Equal design system's values, so most of those now match production instead.

| Token | Production's Equal pack | The app as first built | This build |
| --- | --- | --- | --- |
| Font | DM Sans | Plus Jakarta Sans | DM Sans |
| Page, light | #F7F7F7 | #F4F4F4 | #F7F7F7 |
| Primary text, light | #111111 | #0A0A0A | #111111 |
| Secondary text, light | #555555 | #595959 | #555555 |
| Danger, light | #C50000 | #C5221F | #C50000 |
| Card corners | 16 | 20 | 16 |
| Message text | 17/22 | 16/24 | 17/22 |
| Caption | 12/16 | 13/18 | 12/16 |
| Action green, light / dark | #00B140 / #BAFF29 | #006E2C / #3DDC84 | #007A2C / #1FD661 |
| Sheet corners | 24 | 32 | 28 |

The last two rows still differ from production: the action green (this build keeps one green that passes 4.5:1 as text in both themes) and the sheet's corners.

## Tokens this build adds

Each of these fills a gap the contracts mark as "proposed": a part that had no token of its own.

| Gap named in the contracts | Token here |
| --- | --- |
| No token for your bubble's fill | `component-chat-bubble-user-background`, `component-chat-bubble-user-background-own` |
| No run-gap tokens | `layout-bubble-run-gap` (2), `layout-bubble-turn-gap` (16) |
| No token for the tail | `radius-role-bubble-tail` (0) |
| No token for the read tick colour | `component-chat-bubble-tick-read` |
| No token for the quote's wash | `component-chat-bubble-user-tile`, `fill-brand-medium` |

## Contracts written for this build

The app's repo now holds contracts for what this build changes or adds, in Equalizer's grammar, at `ios/equalizer-ds/`: 18 contracts and the token map they bind, with this build's values for light and dark.

| Kind | Contracts |
| --- | --- |
| Changed (version 2) | `message_bubble`, `reply_quote`, `read_ticks`, `badge`, `equal_chip` |
| New: thread | `mention_text` (retires `mention_chip`) |
| New: selection and sheets | `checkbox`, `confirmation_row`, `flow_sheet`, `flow_sheet_mark`, `chip_wrap_row` |
| New: chat list and profile | `ambient_header`, `equal_on_calls_card`, `plan_card`, `noticed_card`, `expert_tile`, `connector_row` |

They pass the repo's contract checker. Equalizer's own parser has not been run on them, and they are local: nothing has been written back into the 160 contracts on the main branch.
