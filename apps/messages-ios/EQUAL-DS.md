# Equal DS in Equal Messages (iOS)

Local branch `local/equal-ds`. The Equal AI app's design system is applied to this app through a copy that lives here and can grow on its own. The original, in `myequal-ai-ios-app/Packages/Infrastructure/DesignSystem`, is not touched.

## The switch

Demo states (the ⋮ menu on the chat list) has an **Equal DS changes** toggle, on by default.

- **On:** the app as changed on this branch: the Equal DS copy, the surface rules, the accessible greens and Edit group.
- **Off:** the app as it was cloned (`ios/chat-list-pills`, `b5e3c4c`): Plus Jakarta Sans and the original tokens. Checked against a build of that commit: settings, privacy, language, profile, group info and a group chat match pixel for pixel in light, and settings and group info in dark.

How it works: `DesignSystem/Original/` keeps the original token values and font loader (`OriginalTokens.swift`, `OriginalFont.swift`), and `EqualDSMode.on` picks between them and the Equal DS in every bridge name. Flipping it closes Demo states and rebuilds the screens. A screen change that is not a token must carry its original too: use `EqualDSMode.color(changed, original)`, `EqualDSMode.value(changed, original)`, or the `original:` argument of `.raisedLayer`, `.elevatedLayer` and `.bubbleTile`. The launch argument `-equalDSOn NO` starts the app in the off state.

Not switched: the notification pills and the Live Activity (separate extensions) stay on the Equal DS values.

## Two more switches

Both are in Demo states under "Equal DS changes", off by default, and do nothing while that switch is off (`DesignSystem/EqualOptions.swift`).

- **Settings on their own page** (`ProfileLayout`, `-profileSplitOn YES`). Off: the You tab is one page, profile and every setting. On: the profile keeps what is about you (the header, Equal on calls and your plan, what Equal noticed, places, documents) with a gear at its top right beside the QR button; the gear opens Settings as its own page (search, Equal's settings, Privacy and chats, App, Help and account, the demo switches). Both are `ProfileHubPage`, by its `part`.
- **Equal's own look** (`EqualLook`, `-equalLookOn YES`). Off: the look so far. On: the same screens and everything they do, set apart from other messengers without swapping green for black. The chat list keeps its rows (cards per chat were tried and dropped). Brand green stays where it was (send and mic, unread counts, Equal's mark) and faces stay round.

| Piece | The look so far | Equal's own look |
| --- | --- | --- |
| Your bubble | `component.chatBubble.userBackground` (pale green) | `component.chatBubble.userBackgroundOwn` (a warm oat; a deep warm brown in dark) |
| Bubble shape | 16, with a square tail corner on the first of a run | `DSLayout.bubbleRadiusOwn` (20), with the same square tail corner |
| Delivery | One or two ticks, blue once read | The same ticks, `text.action` (green) once read |
| A quoted reply in your bubble | The green tint (`fill.brandMedium`) | `component.chatBubble.userTile`, the bubble's own tile wash |
| An expert's face | No mark | The expert seal (`checkmark-starburst`, `text.action`) at its bottom-right corner, `DSLayout.faceBadgeRatio` of the face, on a ring of the ground (`ExpertSeal`): in the chat list, chat headers and beside an expert's message in a group |

Not changed by it: the doodle wallpaper, layouts inside a chat, Equal's pane, the feature cards and every flow.


## Where things are

- **The copy:** `EqualMessenger/DesignSystem/EqualDS/`. Token files copied from the Equal AI app's `DSFoundation` at commit `03a3164a`: colours, type, spacing, radius, stroke, size, opacity, elevation, motion, roles, fonts.
- **Messages additions:** `EqualDS/Foundation/DSTokens+Messages.swift`, plus three text roles in `DSRoles.swift`. New tokens go here.
- **The bridge:** `ColorTokens.swift`, `TypeTokens.swift`, `RadiusTokens.swift`, `SpacingTokens.swift`, `SizeTokens.swift` and `Theme.swift`. The app's own names (`EqualPalette`, `EQ`, `EqualType`, `EqualRadius`, `Space`, `EqualSize`) now resolve to Equal DS tokens, so screens did not have to be rewritten.
- **Extensions:** `EqualExtensionKit/ExtKit.swift` carries the same values by hand (extensions can't see the app's sources).

The five token files were generated from `design-tokens/*.json`. On this branch they are hand-written: don't run `design-tokens/generate.py ios…` over them. Android, the JSON files and the `EqualDesignSystem` Swift package are unchanged.

## Not copied

- `DSColors+Features.swift` (the Equal AI app's feature art colours), `DSLocalization.swift` (this app has its own `L10n`) and the preview helpers.
- `DSComponents`, `DSAssets`, `DSShared`, `DSLottie`: this app keeps its own components, now drawn with DS tokens.
- The SwiftLint `ds_*` rules.

## Changes to the copy

Edits needed to run here:

| File | Change |
| --- | --- |
| `FontLoader.swift` | Fonts load from the app bundle; the preview screen is removed |
| `DSFontCascade.swift` | Gujarati added to the Indic cascade; `DSLanguageState` is a plain class (iOS 15 has no `@Observable`) |
| `DSTextStyle.swift` | View tracking only on iOS 16 and later |
| `DSTokens+Completion.swift` | `glide` and `snap` fall back to springs before iOS 17 |
| `DSRoles.swift` | Three Messages text roles added (below) |
| `DSColors.swift`, `DSTokens+Completion.swift` | The action green is re-valued for contrast, and dark mode no longer uses lime (below) |

The action green (8 Dec). The Equal DS uses brand green `#00B140` in light and lime `#BAFF29` in dark. Here both are replaced by shades of the same green that pass 4.5:1:

| Mode | Value | Contrast |
| --- | --- | --- |
| Light | `#007A2C` | As text: 5.5:1 on white, 5.1:1 on the page, 4.6:1 on `bg/fill`. White label on it: 5.5:1. Brand green was 2.9:1 |
| Dark | `#1FD661` | As text: 10.9:1 on black, 9.0:1 on the surface, 6.5:1 on `bg/fill`. Black label on it: 10.9:1 |

Tokens that changed value: `text.action`, `button.primary`, `feedback.success`, `fill.brandSubtle`, `fill.brandMedium`, `action.stroke.unread`, `action.fill.unread`. `brand.green` and `brand.lime` keep their values; this app no longer reads `brand.lime`.

Messages additions:

| Token | Value | For |
| --- | --- | --- |
| `brand.greenBright` | #1FD661 in both modes | Glows and brand moments on dark; used where the Equal DS has lime |
| `text.actionOnDark` | #1FD661 in both modes | Tinted text on a surface that is always dark (the call screen) |
| `button.primaryOnDark` | #007A2C in both modes | A green fill that keeps a white glyph in both modes (call answer buttons) |
| `background.fill` | #EBEBEB / #333333 | Solid neutral fill: message box, search, chips, tiles, skeletons |
| `component.suggestionPill.fill` | #E1EFE5 / #16261C | The action pills under a chat row: a muted green, not a pure tint. Light was #EAF3EC until 11 Dec 2026; a step deeper so the pill reads as tappable with no edge (a stroke was tried and dropped) |
| `DSLayout.pillRadius` | 12 (`radius.s` + `radius.xs`), continuous | The pill's corner: a squircle, between the tag (8) and the card (16). It was a full capsule |
| `component.suggestionPill.label` | #007A2C / #86D4A4 | Their label: 4.6:1 in light, 9.3:1 in dark; softer than `text.action` in dark |
| `component.planCard.*`, `DSGradient.planFoil` | tint #FFF3D1 / #2E2610, gold #FFD040, deep #C9972B, pale #FFF1C2, gold text #8A5A00 / #FFD040 | The profile's plan card and its foil |
| `component.noticedCard.hues` | green; cyan #96EFFF, indigo #2900B1, sky #0076B1; pink #FF5E9C, red #B10000, purple #9600B1 | The blooms behind an Equal noticed card |
| `component.weather.*` | sky, sun, moon, cloud, rain and star colours, each with its own alpha | The weather drawn behind the chat list's header (`WeatherSky`) |
| `component.ambient.wash/glow/glowCool` | green 2%; green 8%; teal 4% (#0EA5A4 / #4FD1C5) | The quiet picture behind the chat list's header when the weather isn't shown |
| `DSStroke.divider(scale:)` | 2 px on 3x, 1 px on 2x | The divider width in whole pixels. `DSStroke.divider` is 0.5 pt, which is 1.5 px on a 3x phone and drew the same line 1 px on some rows and 2 px on others |
| `background.elevated` | #FFFFFF / #333333 | A tile, icon well, pill or inner card on top of any other surface; drawn with `.elevatedLayer(shape)` |
| `component.chatBubble.userTile` | white 60% / white 8% | A tile inside your own bubble |
| `component.chatBubble.userFill` | black 8% / white 20% | The filled part of something in your own bubble (a poll option's share): a deeper tone of the bubble |
| `component.answer.yesFill` / `yesText` | `button.primary` / `text.onAction` | A chosen Yes on a "Who's coming" card |
| `component.answer.otherFill` / `otherText` | `text.primary` / `background.surface` | A chosen Maybe or No: the ink, never green |
| `background.split` | #DDDDDD / #333333 | The band between the chat card and Equal's sheet |
| `text.onActionSecondary` | white 80% / black 60% | Time and ticks on a primary fill |
| `component.chatBubble.otherBackground` | #FFFFFF / #222222 | Incoming bubble |
| `component.chatBubble.tickRead` | #137ACE / #4DA3F0 | Read ticks |
| `component.attach.blue/green/yellow/red/teal` | as shipped | The + sheet's tile icons |
| `component.aiGradient.*`, `DSGradient.ai` | as shipped | Equal's AI gradient |
| `DSSpacing.optical6/10/14/28` | ladder step + 2 or 4 | In-between gaps the chat layouts were tuned with |
| `DSSize.avatar.xxs/xs` | 20 / 24 | Equal's mark, faces in a line |
| `DSSize.control.heightRegular` | 48 | Regular buttons, search, list touch area |
| `DSLayout.bubbleRadius/bubbleTailRadius` | 16 / 0 | Bubble corners; the tail is the square top corner on the sender's side of a run's first bubble |
| `DSLayout.bubblePaddingVertical/Horizontal` | 8 / 12 | Inside a bubble |
| `DSLayout.bubbleRunGap/bubbleTurnGap` | 2 / 16 | Between bubbles in a run; between senders |
| `DSLayout.pillPadding` | 16 | Inside pills and capsule buttons |
| `DSLayout.innerRadius/tagRadius` | 8 / 8 | Tiles and fields inside a card; tags |
| `DSLayout.sheetMaxHeight` | 0.9 | How much of the screen a sheet sized to its content may take; past that its content scrolls |
| `component.chatBubble.userBackgroundOwn` | #F5EBDA / #3A3020 | Equal's own look: your bubble in a warm oat. On it: `text.primary` 15:1, `text.secondary` 6.3:1, `text.action` 4.6:1 in light; 12:1, 6.7:1, 6.7:1 in dark |
| `DSLayout.bubbleRadiusOwn` | 20 | Equal's own look: a bubble's corners, all four the same |
| `DSLayout.faceBadgeRatio` | 0.36 | Equal's own look: the expert seal as a share of the face's size |
| `DSTextRole.listTitle` | callout, semibold | Chat row names, compact sheet and dialog titles |
| `DSTextRole.rowBody` | subhead | List and settings rows, row previews |
| `DSTextRole.status` | footnote, semibold | A live status in a row or card |

## The mapping

Colour:

| Messages name | Was (light / dark) | Equal DS token | Now (light / dark) |
| --- | --- | --- | --- |
| `textPrimary` | #0A0A0A / #F5F5F5 | `text.primary` | #111111 / #F7F7F7 |
| `textSecondary` | #595959 / #B4B4B4 | `text.secondary` | #555555 / #BBBBBB |
| `textDisabled` | #8F8F8F / #6E6E6E | `text.placeholder` | #AAAAAA / #777777 |
| `textGreen` | #006E2C / #3DDC84 | `text.action` | #007A2C / #1FD661 |
| `textDanger` | #C5221F / #FF5A4E | `feedback.error` | #C50000 / #FF6666 |
| `textOnAction` | #FFFFFF / #0A0A0A | `text.onAction` | #FFFFFF / #000000 |
| `textOnDanger` | #FFFFFF / #FFFFFF | `text.onDanger` | #FFFFFF / #000000 |
| `bgPage` | #F4F4F4 / #000000 | `background.primary` | #F7F7F7 / #000000 |
| `bgCard` | #FFFFFF / #1C1C1C | `background.surface` | #FFFFFF / #1A1A1A |
| `bgFill` | #EAEAEA / #2C2C2C | `background.fill` (Messages) | #EBEBEB / #333333 |
| `bgSplit` | #D9D9D9 / #2E2E2E | `background.split` (Messages) | #DDDDDD / #333333 |
| `bgSplitSurface`, `EQ.sheet` | #F4F4F4 / #1A1A1A | `background.sheet` | #F7F7F7 / #1A1A1A |
| `bgSplitRaised` | #FFFFFF / #262626 | `background.raised` | #FFFFFF / #222222 |
| `pressed` | ink 6% / white 8% | `fill.subtle` | black 5% / white 8% |
| `scrim`, `EQ.scrim` | black 40% / 60% | `background.overlay` | #1E1E1E 40% / #545454 40% |
| `borderHairline` | #E2E2E2 / #3C3C3C | `stroke.medium` | black 8% / white 16% |
| `borderBubbleIn`, `EQ.border` | ink 8% / none | `stroke.subtle` | black 5% / white 8% |
| `actionPrimary` | #009036 / #70E032 | `button.primary` | #007A2C / #1FD661 |
| `actionPrimaryTint` | action 16% | `fill.brandMedium` | green 16% / lime 16% |
| `fillDanger` | #D93025 | `button.danger` | #C50000 / #FF6666 |
| `brandGreen` | #00B140 | `brand.green` | #00B140 |
| `brandLime` | #8CEC2F | `brand.greenBright` (Messages) | #1FD661 |
| `EQ.bubbleOut` | #DCF5E3 / #16352A | `component.chatBubble.userBackground` | #E8FFED / #1E2C22 |
| `EQ.bubbleOutSecondary` | #4F6B58 / #A3C2AE | `text.secondary` | #555555 / #BBBBBB |
| `EQ.brandTint` | #EAF6EE / #0E1A13 | `fill.brandTint` | #E9FFEA / #1E3A24 |
| `EQ.brandTintBorder` | #CDE7D7 / #1E3326 | `fill.brandMedium` | green 16% / lime 16% |
| `EQ.voicePlay` | #006E2C / #1F8A4C | `button.primary` | #007A2C / #1FD661 |

Type (Plus Jakarta Sans became DM Sans; tracking is the DS's -2.6% on every Latin style, 0 for Indic scripts):

| Messages style | Was | Equal DS role | Now |
| --- | --- | --- | --- |
| `display` | 32/38 bold | `hero` | 34/41 bold |
| `amount` | 28/34 bold | `screenTitle`, tabular | 28/34 bold |
| `title1` | 26/32 semibold | `screenTitle` | 28/34 bold |
| `title2` | 22/28 semibold | `sheetTitle` | 22/28 bold |
| `title3` | 18/24 semibold | `cardTitle` | 20/25 semibold |
| `headline` | 16/22 semibold | `listTitle` (Messages) | 16/21 semibold |
| `bodyLarge` | 16/24 | `body` | 17/22 |
| `body` | 15/21 | `rowBody` (Messages) | 15/20 |
| `bodyStrong` | 15/21 semibold | `rowTitle` | 15/20 semibold |
| `button` | 15/20 semibold | subhead, semibold | 15/20 semibold |
| `buttonLarge` | 16/20 semibold | body, semibold | 17/22 semibold |
| `callout` | 14/20 medium | `chip` | 15/20 |
| `caption` | 13/18 | `helper` | 13/18 |
| `captionStrong` | 13/18 semibold | `status` (Messages) | 13/18 semibold |
| `footnote` | 12/16 | `caption`, tabular | 12/16 |
| `overline` | 11/14 semibold | `label` | 12/16 semibold |
| `micro` | 11/14 medium | `micro`, tabular | 11/13 |

Radius, spacing and size:

| Messages name | Was | Equal DS | Now |
| --- | --- | --- | --- |
| `EqualRadius.small` | 8 | `tagRadius` | 8 |
| `EqualRadius.medium` | 12 | `innerRadius` | 8 |
| `EqualRadius.large` | 20 | `cardRadius` | 16 |
| `EqualRadius.xlarge` | 32 | `sheetRadius` | 28 |
| `EqualRadius.bubble` | 18 | `bubbleRadius` | 16 |
| `Space.xxs … x4` | 2, 4, 8, 12, 16, 20, 24, 32, 40 | the DS ladder | unchanged |
| `space6/10/14/28` | 6, 10, 14, 28 | `optical6/10/14/28` | unchanged |
| `screenGutter` | 12 | `screenMargin` | 16 |
| `sectionGap` | 24 | `sectionSpacing` | 32 |
| `avatarGap` | 14 | `rowGap` | 12 |
| `bubblePaddingVertical` | 9 | `bubblePaddingVertical` | 8 |
| `iconLarge` | 22 | `icon.large` | 24 |
| `controlLarge` | 52 | `control.heightLarge` | 56 |
| Opacity subtle / soft / tint / glass | 6 / 12 / 24 / 85% | faint / soft / light / pressed | 5 / 16 / 20 / 80% |

Icons 16 and 20, avatars 32, 40, 52 and 96, controls 32, 44 and 48 keep their values.

## Rules carried over

- Every page is `background.primary`; cards on it are `background.surface` with a `stroke.subtle` edge.
- Fields, search and outline buttons have a `stroke.medium` edge.
- A surface on top is never darker than its parent, in light or dark. Page → card or sheet → raised layer → elevated tile each step lighter; in light, where white can't get lighter, the layer keeps white and takes a `stroke.subtle` edge.
- Sheets are `background.sheet` (all of them, including the shared sheet scaffold). First layers on a sheet use `.raisedLayer(shape)`.
- Tiles, icon wells, pills and inner cards use `.elevatedLayer(shape)`; inside a message bubble, `.bubbleTile(shape, mine:mineFill:)`.
- The grey `background.fill` stays only for things that are not surfaces: skeletons, tracks, the unread band, tonal and not-ready buttons, and selected states (chips, tabs, pickers).
- Fields and search are `background.raised` with the `stroke.medium` edge.
- Floating chrome uses `DSLayout.floatingElevation`.
- Disabled filled buttons are `button.disabled` with `text.onActionDisabled`.
- Equal's mark is the action green with its on-action glyph: white on `#007A2C` in light, black on `#1FD661` in dark.

## The weather header

With the weather shown (location shared), the chat list's header has a faint animated sky behind it (`Features/Chats/WeatherSky.swift`): a blue wash, a soft sun with slow rays and a drifting cloud when clear or sunny; gold and more cloud when breezy; grey with a dim sun when cloudy; a darker wash, darker clouds and thin rain when raining; indigo, a crescent and twinkling stars at night. On iOS 18 and later it sits behind the list's rows (`WeatherSkyBackdrop`), runs from the status bar down through the header to the bottom of the filter pills, and moves with the list as it scrolls; its sun, clouds, rain and stars are scaled up to fill that depth. It is at full strength past the logo, then eases out on a smootherstep curve so it never ends on a line. Before iOS 18 it stays within the header. The picture is always drawn at one size and laid out for one depth; opening the search field moves only where the fade ends (it eases down to the pills), so the clouds, rain and stars never jump. Clouds sit about 30 below the status bar so they can be seen. Reduce Motion holds it still.

The forecast is simulated by the hour (clear, sunny, breezy, night), so cloudy and rain only appear through Demo states › Weather, which picks any of the six.

Without the weather (location not shared) the same layer draws Equal's own quiet picture instead (`WeatherSky(ambient:)`): a faint brand-green wash and three soft glows, two green and one in the AI gradient's teal, that drift side to side over a minute or two and swell very slightly as they go (kept very faint: the user asked for it to be more subtle). It has the same reach, fade and scrolling as the sky and holds still under Reduce Motion. Its colours are `component.ambient.wash/glow/glowCool`.

## The profile page

With the switch on, the You tab is one page (`Features/You/ProfileHub.swift`): there is no separate Settings screen and no gear. In order: you (cover, photo, name, number, city, QR code), a settings search, Your Equal (the calls and plan tiles, then voice, languages, what Equal knows, experts and apps), About you (what Equal noticed, places, documents), Privacy and chats, App, Help and account, the prototype's demo switches, the footer. Your life recapped, Food you love and People are not on it. The page colour covers the status bar once the cover has scrolled away. With the switch off the app shows the original `ProfilePage` with `YouSettingsView` behind its gear.

Its feature cards (`Features/You/ProfileHubCards.swift`):

- **Equal on calls:** Equal's mark, an On or Paused pill, what it answers, and the voice beside a small level meter that moves while Equal is on; on the surface with a soft green glow in the corner and a gradient edge in the primary green (`DSGradient.equalEdge`), matching the plan card's foil edge; a plain edge while paused.
- **Your plan:** a membership card with no shadow under it, as the Equal on calls card has none (`component.planCard.*`, `DSGradient.planFoil`): a champagne ground, a gold foil edge and PRO badge, a foil seal with Equal's mark, fine rings in the corner, and a band of light that crosses it every six seconds (still under Reduce Motion). Light in light mode, deep and warm in dark. The gold is the Equal AI paywall's `#FFD040`.
- **Equal noticed:** drawn as the Equal AI app draws its About you cards: Equal's mark and "Equal noticed" at the top with a round chip for the kind opposite; the words as one paragraph (a grouped card's repeats folded into the sentence) with the source under it in smaller, lighter type; Remember and a round ✕ along the bottom. The card is the surface with three soft blurred blooms (`component.noticedCard.hues`: this app's greens, then that app's cyan/indigo/sky and pink/red/purple). 320 wide, one height (228, growing with text size).

Settings rows (the profile page and every settings screen, `YouUi.swift`) keep this app's own row and card, drawn with existing Equal DS tokens and roles only:

| Part | Equal DS |
| --- | --- |
| Card | `background.surface`, `cardRadius`, a `stroke.subtle` edge, on `screenMargin` |
| Row | `cardPadding` (16) each side, `rowPadding` (12) above and below, `rowIcon` (24), `rowGap` (12), `rowTextGap` (4) |
| Row text | `rowTitle` and `rowDetail` |
| Divider | `stroke.medium` at `DSStroke.divider(scale:)`, inset `cardPadding` on both sides on every row |
| Section header | `sectionHeader` role, uppercase, `sectionSpacing` (32) above and `sectionHeaderGap` (12) below |

## Account & Data, Experts, Connectors

- **Account & Data** (`Features/You/AccountData.swift`): every option, step and line of the Equal AI app's Account & Data, drawn with this app's own pieces (`YouPage`, `YouCard`, `YouRow`, `EqualButton`, `EqualRadio`) on DS tokens, with no artwork. The page: the trust line as text; Privacy and Security (Privacy Policy and Terms & Conditions in the in-app browser, AI Data Sharing as one switch with its description and a revoke confirmation); Account (Logout, Delete Account). With the switch off the app shows the original account page (change number, export, delete).
- **The account flow sheet** (`AccountFlowSheet`, same file): logout, delete and revoke consent each run in one sheet that is exactly as tall as the step it shows (up to `DSLayout.sheetMaxHeight` of the screen, then its cards scroll; full height while typing). Every step has the same parts: the flow's icon on a raised disc (red for delete, the tick once done, the warning if it failed) with "Step n of m" beside it, the title and a line under it, what there is to do on raised cards, and the buttons at the bottom with any promise you tick right above them. Steps: Logout (confirm, last step), Delete Account (reasons as a row of pills that wraps onto the next line, any number of them, with optional detail; the checkbox confirmation; last step). The pills are the app's filter `EqualChip`: an outline, or the grey fill once picked (no tick), revoke (last step). The last step is "One last step before you go": one card with Dial, the fallback code `##002#` with Copy, and "Why do I need to remove call forwarding?" (opens the help centre), then the promise and the confirm button worded per flow. Then the two-step progress, done and the prototype's signed-out screen; with the network off (Demo states, or `-offline`) the failure state instead: Try Now and Email Support. Delete's commit buttons are the danger variant; everything else is primary. The checkboxes are ink, never green, as the app's `EqualRadio` is. Every promise (delete's two and logout's and revoke's one) is the `footnote` text in a rounded outline (`cardRadius`, `stroke.medium`). Dial is simulated (a toast); the prototype never dials a carrier code.
- **Experts** and **Connectors** are two rows on the profile and two pages (`Features/You/ExpertsConnectors.swift`); the original is one "Experts & connectors" page. Experts: the Call Expert as its own card, then a two-column grid of equal-height tiles (face, rating, what it is for, name, tagline, Chat); no status lines in green on the cards. Connectors: a line on what they are for, search, filter chips (All, Connected, Everyday, Payments), a Connected group and a Not connected group; each row says what the app is for and which experts use it, with a Connect pill or a tick and a menu to disconnect. Its structure follows connector pages on Mobbin (Perplexity, Mesh, Claude).

## No raw values in screens

Screens read every colour, spacing, stroke, radius, opacity and shadow through a token. `python3 ios/tools/check_raw_values.py` fails on a hand-typed one in `Features/` or `App/`; it runs with `ios/tools/test_rules.sh`.

- **Same value in both looks:** use the token (`EqualSpacing.space8`, `DSStroke.thin`, `EQ.onMedia`).
- **The original look needs a different number:** say both on the line: `EqualDSMode.value(DSSpacing.xs, 3)`, `EqualDSMode.number(DSOpacity.pressed, 0.75)`, `EqualDSMode.color(...)`.
- **One-off art:** end the line with `// raw: <why>`. Four lines do (a photo's own tint, a confetti piece, a message's own gradient).
- **Whole files left alone:** Discover (hidden) and the experiments chat (other brands' marks, games, stickers).
- A mask's black is alpha, not a colour, and is not flagged. Widths and heights are not checked.

Tokens added for this (all Messages additions, in `DSTokens+Messages.swift`):

| Token | Value | Use |
|---|---|---|
| `DSColors.Component.media.content` / `.ground` | white / black, both themes | Anything over a photo, video, the camera or a call (`EQ.onMedia`, `EQ.mediaGround`) |
| `DSColors.Component.call.*` | the call screen's two grounds and its tile | `EQ.callGroundTop` and the rest |
| `DSColors.Component.AvatarTone.*` | six hues and red, a ground and an ink each | Faces with no photo |
| `DSLayout.chatListAvatar` / `chatListAvatarCompact` / `profileAvatar` | 60 / 50 / 80 | Faces |
| `DSLayout.pillHeight` | 36 | The pill under a chat row, the chips on an Equal noticed card |
| `DSLayout.bubbleMaxWidth` | 0.8 | The widest a bubble gets |
| `DSLayout.quoteRule` | 3 | A quoted reply's rule |

What moves with the switch on, where a hand-typed number was off the DS scale: spacing 1 to 2; 3 and 5 to 4; 7 to 6 or 8; 18 to 16; 26 to 24; 30 to 32; 60 to 64. Radii 14, 26 and 2 to 16, 28 and 4. Opacity 0.75 and 0.7 to 0.8; 0.35 to 0.3. Equal's glass panel takes its inks, strokes and surfaces from the DS (`EqualGlassStyle.ds`), and its two shadows are `elevation/level3` and `level1`. On the end-call buttons the label is `text/on-danger`. The original look is unchanged.

## Motion

`EqualMotion` (MotionBridge.swift) is what screens read. With the switch on:

| Role | Original | Equal DS |
|---|---|---|
| quick | 120 ms, ease in | `DSMotion.accelerate(duration.fast)`, 150 ms |
| fade | 200 ms | `DSMotion.quick`, 200 ms |
| enter | 220 ms, ease out | `DSMotion.decelerate(duration.quick)`, 200 ms |
| rise | 260 ms, ease out | `DSMotion.decelerate(duration.standard)`, 250 ms |
| resize | 280 ms, ease out | `DSMotion.decelerate(duration.moderate)`, 300 ms |
| calm, pill, swipe springs | response 0.3, damping 1.0 | `DSMotion.springSnappy` (0.3, 0.9) |
| pop | 0.38, 0.45 | `DSMotion.springBouncy` (0.5, 0.6) |
| sheet spring, press, and the app's own choreography (swirl, dissolve, shimmer, confetti and the rest) | as generated | the same values, kept in the DS as `DSMotion.Messages.*` |

The sheet's spring stays critically damped because the drawer behind a chat is tuned to it. `OriginalMotion` (MotionTokens.swift) is the generated original set; the generator still writes the enum as `EqualMotion`, so rename it after regenerating.

## Equalizer contracts

`ios/equalizer-ds/` holds Equalizer contracts for what this build changes or adds, in the grammar and conventions of main's `design-system/equalizer/`: 5 changed contracts (version 2), 13 new ones, and the token map with this build's values. See its README. Check them with `python3 ios/equalizer-ds/check_contracts.py`. Local only.

When a component here changes, change its contract and the map with it.

## Message bubbles and runs

One sender's messages in a row are a run (the same day; the original also ended a run after five minutes).

- **Tail:** the first bubble of a run has a square top corner on its sender's side: top left for theirs, top right for yours. The rest of the run has no tail. Originally the bottom corner of the run's last bubble.
- **Face and name in a group:** shown once, on the first bubble of a run. The face is at the top left, where the tail points; later bubbles in the run keep the same indent. Originally the face sat beside the last bubble.
- **Spacing:** 2 inside a run, 16 when the sender changes (`bubbleRunGap`, `bubbleTurnGap`).
- **Mentions:** "@Name" in the message's size, semibold, in `text.action`, with nothing behind it. Originally the name alone on a tinted capsule.

The run position reaches every bubble through the environment (`\.bubbleFirst`, set by the thread).

## Cards, polls and answers (11 Dec 2026)

Asked for by the owner: "use more appropriate colours for polls and pills", and "the sent time and status should come like this, and actions have to be at the bottom for all the messages". All of it applies only with the switch on.

- **Order of a card** (`EqualCard`): header, body, then one meta line that ends the content (the state and its icon on the left when there is one, the time and your ticks on the right), then every action at the bottom, each under a hairline. The footer's link ("View", "Transcript", "See profile", "Manage") is the last action row. With no state the meta line is the time alone. Original: actions, then a footer row with a clock, the state and the time.
- **Poll** (`PollView`, `PollVotesAction`): "N of M voted" shares the bubble's time line; View votes is the action row at the bottom of the bubble. In your own bubble the row's track is `chatBubble.userTile` and the share is `chatBubble.userFill`, so nothing green is laid on the oat (or pale green) bubble but the check and the action. In an incoming bubble the track is `bg/fill` and the share the green tint, as before.
- **Who's coming pills** (`RsvpChip`): chosen Yes is `answer.yesFill`; chosen Maybe or No is `answer.otherFill` (the ink), so a No is never green. Not chosen is `bg/fill` on an incoming card and `chatBubble.userTile` on yours.
- **Left as it was:** the contact card (its time already sits in the content, above its actions) and the experiments chat (art, exempt).
- `-screen flatpoll` opens Flat 302 with a voted poll of your own, for checking.

## No verified badge on agents (11 Dec 2026)

Owner: "remove the verified badge for agents". With the switch on, an agent (an expert persona) carries no badge: no seal on its face (chat list, group sender face), no starburst tick after its name (group bubbles, the group's expert list, the expert's profile title), and no tick in a card's header (expert intro, asks from an expert). One switch, `AgentBadge.shown` in `Avatars.swift`. Left as they were: the "expert added / removed" system line's icon, and the "Verified by" row on an expert's profile, which is a statement and not a badge. With the switch off the original app's ticks stay. `DSLayout.faceBadgeRatio` is now unused.

## The profile on its own: sections back, and the free plan (11 Dec 2026)

Owner: "in the separate profile page (with DS) version, bring back the removed menus that are in the original version", and "add a state of profile where user has not subscribed to any plan".

- **Back on the profile when Settings are on their own page** (`ProfileHubPage(part: .profile)`): **Your life, recapped** (a carousel of photo moments, each opening its recap sheet), **Food you love** (two columns of dish photos) and **People** (rows led by the person's face). The one-page version still leaves them out. Order as the original: Your Equal, Your life recapped, About you (Equal noticed, Places, Your documents, Food you love, People).
- **How they are drawn:** photo tiles at `DSLayout.tileRadius` (20, continuous) with the words in `component.media.content` over a `component.media.ground` scrim; sizes `DSLayout.recapWidth` / `recapHeight` (280 × 200) and `DSLayout.foodTileHeight` (120); People in the same `YouCard` rows as Places, with a 32 face. Food and People have their own titles (`hub_food`, `hub_people`, in all eight languages), as the original's keys have no strings.
- **Cards end in their action** (11 Dec 2026; the owner found the two cards "not looking clickable"): `HubCardAction`, the action in `captionStrong` with a caret as the card's last line. Equal on calls: "Manage" in `text.action` (the "Voice: Meera" line and its level meter are gone). Pro: "Change plan" in the plan card's gold text, with "Renews 12 Dec" moved under the name in `text.secondary`. Free: "See plans" in `text.action`.
- **The cover's fade** (11 Dec 2026; the owner asked for "a better, smoother fading effect" behind the profile photo): `DSGradient.softFade()`, a mask on an eased curve (a smoothstep at nine stops) that holds solid for the first 20% and then fades over the rest, where it was a straight ramp over the last 40%. The picture is drawn half a photo taller than the cover's place in the layout, so it runs on behind your photo to its bottom edge and is still fading at the photo's middle; the layout height is unchanged. The blur is opaque, so the picture's edges don't thin out.
- **Free plan** (`plan_tier` = free; Demo states › "Free plan (not subscribed)", or `-plan_tier free`): the plan card is a plain `background.surface` card with a `stroke.subtle` edge, Equal's mark on an elevated disc, "Free plan", and "See plans" in `text.action` (the next step). No gold, no PRO badge, no sheen. The plan screen and the Settings row already had a free state and are unchanged.

## The voice bar

Equal's sheet in a chat has one grab handle, the dock's (the one you drag), in the row above the pane. The original also draws the pane's own grabber under it, so two showed; `V3EqualPane(grabber:)` turns the pane's off with the switch on.

Dragging that handle (switch on, iOS 17 and later; `PaneRide` in `DockMotion.swift`, `settleRiding` in `EvolveDock.swift`):

- **The pane rides the divider.** While the handle is dragged, and while it settles, Equal's header stays under the handle and the talk is drawn as it will be laid out at that height: it stays on the bar with the header coming down over it, or shows earlier lines as the pane grows. Transforms and a mask only. The original moved only the chat card and the handle, so the header was covered on the way down, left behind on the way up, and jumped into place on release.
- **The talk is sized to the pane** (`maxHeight` is the pane's own room), so it scrolls inside the pane. The original sized it to 68% of the screen, and a shorter pane let its cards run on behind the bar.
- **The divider stays in range:** from the bar to the tallest step, with a little give past the top.
- **Release:** the spring to the nearest step starts in the frame the finger lifts, in the finger's direction, and the layout takes the new height once the divider rests. The original changed the layout first and started the spring two frames later (a pause), and counted every downward release as moving away from the step (a kick back up).
- **No redraws mid-drag:** the 5% step counter lives in the clock box instead of the dock's state (it redrew the whole dock at every step), and the chat's glass is not held for a handle drag (holding it redrew the chat and the dock as the drag began; in the simulator the first 40 frames of a drag ran at about 20 a second with it, and at 60 without). Not measured on a phone: if glass under a moving chat costs more there, put the hold back in `moveDivider`.
- Opening and closing by tap are unchanged.

Debug launch options for checking this (with `-evolveOpen`): `-evolveDrag <pt>`, `-evolveFlick <pt>`, `-evolveSlow <pt>` drag the divider and let go; `-evolveHold <pt>` drags and holds; `-dockFrameLog` prints each frame's gap.

In Equal's sheet, tapping Voice note from the voice-first bar, speaking, and stopping now sends what was heard and puts the bar back as it was (+ · keyboard · Voice note). Originally it stayed on the text field with a send button. If you started from the typing field, or tapped into the field to edit while talking, it stays the field.

### The two voice-first keyboards in Figma (11 Dec 2026)

Both are now drawn on the unified DS file's "Inputs & composer" page. No token and no Swift changed for this.

- **Equal bar · voice first (Messages)**, component set `224:520`: Voice first (`+` and keyboard as 44 discs on `background.surface` with a `stroke.subtle` edge, then the 52 "Voice note" pill in `button.primary` at `DSOpacity.soft` with its label in `text.action`), Typing · empty, Typing · text and Listening. It is `VoiceFirstComposer` with `flavor: .equal`. Checked against the build in light and dark (resting and typing; listening in light only). The glass controls are drawn as flat fills.
- **Assistant composer (Equal AI core)**, component set `31:162`: voice mode added (idle, sending, held, held · cancel, locked) beside the two text states, which were corrected to the code (field edge `stroke.medium`, no keyboard glyph inside the field, three-stop gradient). Checked against the core app's code (`AssistantComposer`, `SendVoiceNoteBar`), not a running build. Its gradient and cancel red are feature colours and stay raw.
- Translucent fills and edges there are separate layers (`Tint`, `Edge`) whose layer opacity is bound to the opacity token: a bound paint's own opacity did not render inside the documentation frames.
- No Equalizer contract was added: main already has `voice_hero`, `composer_circle` and `equal_voice_button`, and this build does not change their structure.

## Not on the DS yet

- Motion, haptics and sounds stay on this app's own tokens (`MotionTokens.swift`, `FeedbackTokens.swift`).
- Screens still hold raw numbers and colours: paddings and gaps written as numbers, `lineWidth:` values, about 200 uses of plain white or black (mostly over photos, on the call screen and in the media editor), and art colours in Discover, avatars and Equal's panel.
- Brand green `#00B140` is still written directly in art: the Discover illustrations, Equal's thinking animation, the old Equal panel and one game tile.
- Red buttons and menu items (`destructive`) are kept; the Equal AI app's rule that confirmations use the primary style is not applied here.

## Contrast fixes from the unified DS (14 Dec 2026)

Brought in from the unified Figma DS the same day, so the build and Figma agree (all values now pass WCAG 2.2 AA):

| Token | Was (light / dark) | Now |
|---|---|---|
| `text.placeholder` | grey10 #AAAAAA / grey07 #777777 | #717171 / #9B9B9B (4.5:1) |
| `fill.strong` | black 20% / white 30% | black 43% / white 34% (3:1, the sheet close glyph) |
| `feedback.error` (dark) | red12 #FF6666 | #FF6A6A |
| `component.selection.edge` | #D1D1D1 / #5E5E5E | #949494 / #666666 (3:1) |
| `component.field.edge` | #D0D0D0 / #424242 | #949494 / #666666 (3:1) |
| Avatar tone green ink (light) | #1F7A45 | #1F7945 |
| Avatar tone orange ink (light) | #A2561C | #A1551C |

These change pixels with "Equal DS changes" on; the off state (originals) is untouched. The toggle track keeps its colour (exempt by decision).
Red destructive buttons are now the unified rule too: irreversible deletions use the Destructive kind in both brands.

## Orb onboarding (14 Dec 2026)

The Equal AI app's orb onboarding (V9, from that app's local build) runs here in place of `OnboardingView` for a new
user, in this app's look: `Features/OrbOnboarding/`. Only with "Equal DS changes" on and Demo states › "Orb onboarding"
on (the default), on iOS 17 or later; otherwise the original onboarding shows. Signing in again keeps the short
number-and-code steps of `OnboardingView`.

How it wears the Messages look (all through the Messages tokens, `OrbTheme.swift`):

| Part | Equal AI app | Here |
|---|---|---|
| Page | white, three drifting pools (green, lime, teal), film grain, doodles fading by mid-screen | `EQ.chatBackground` + `DoodleTexture` (the chat wallpaper), `fill.brandTint` washed down from the top on `DSGradient.softFade` (30% in dark), breathing 5% |
| The orb's messages | white comic bubble with a pointed tail, two shadows; 20, 18 or 16 pt text by screen | above the big orb: the original bubble with its pointer down at the orb; beside a small orb: an incoming chat bubble with its corner on the orb's side square (`bubbleTailRadius`). Both in `EQ.bubbleIn` + `bubbleInBorder` 1 pt, no shadow. Every line in one style (`OrbLine`): `EqualType.title3` (DS `cardTitle`), 16 / 12 padding. The chat's own `TypingDots` |
| The person's own message (instruction step) | white bubble, tail right | `EQ.bubbleOut` (oat), top-trailing corner square; its tile `bubbleTile(mine:)` |
| Main button | 52 pt brand-green capsule with a green shadow | `EqualButtonStyle(.primary)`, full width |
| Fields, chips, small controls | frosted glass + shadow | `bg/elevated` + `stroke.subtle` (the `elevatedLayer` rule), flat |
| Answer field | white pill, green rim and glow when typed | the composer: elevated capsule, send disc in `EQ.brandDeep` |
| Choice cards (gender, voice, picks, languages) | frosted glass, sheen, green glow when picked | `bg/elevated`, `fill.brandTint` + green edge when picked, no lift |
| Back, Skip, close | 48 pt glass circles, glass capsule | caret / cross in a 44 pt target; Skip a text button in `text.secondary` |
| Green text and accents | `#00B140`, lime in dark | `text.action` (#007A2C / #1FD661); no lime |
| The orb | lime-to-green glass, teal-shadowed white marks, lime sparks | `DSGradient.orb` (`orb-lit` to `orb-deep`): brand green to action green in light, bright green to brand green in dark; marks in `text/on-action` (white / black), as on the Equal button in a chat; halo, ripples and sparks in `orb-lit` |
| Splash | lime to green | brand green to `button/primary-on-dark` (#007A2C) in both modes |
| Shadows, toast, scrim | card, toast and glow shadows; frosted toast and scrim | flat (sheets keep `DSElevation.sheet`); `component/toast/*`; `EQ.scrim` |

One step this app asks that the Equal AI flow doesn't, asked by the orb (`OrbMessagesSteps.swift`): **should experts
use your context** after the voice (`onb_consent_*`). (A year-of-birth step was tried and removed, 14 Dec.) The App Tracking Transparency ask after the code is dropped (this app doesn't track
and has no tracking usage description).

DS pass (14 Dec, round 3): text is all `eqType(EqualType.*)` (the 83 `dsText` calls mapped to the app's roles);
icons are the app's `Icon(...)` set (no `Image(dsIcon:)` or SF Symbols, except the drawn iPhone's status bar);
`bg/glass` fills and `.glass` are `bg/elevated` / `elevatedLayer`; white on art and the splash is `EQ.onMedia`;
dims are `EQ.scrim`; confetti lime is `brand/green-bright`; every control has a 44 pt target
(`DSSize.control.minimumTapTarget`); every literal string goes through `Strings.get` (`Text(l10n:)`); copy has no "!",
"Equal AI" or "assistant" outside the recorded call lines; the splash says "The power of AI in every message" under
the app's own lockup (`EqualLogoLockup`).

Open gaps: Equal's recorded call lines say "assistant" (the audio has to be re-recorded to change them); the
choreography's 26 delays have no DS sequence-timing token; there are no previous/next-track icons (carets used); the
splash uses the campaign tagline on a product surface (Brand to confirm).

New in the DS copy (`DSTokens+Messages.swift`):
- `DSColors.component.orbOnboarding.*`: the onboarding's feature-art colours (call tiles, confetti, voice tints,
  celebration), ported from the Equal AI build's generated `DSColors+Features.swift`. Art, not interface colours.
- `DSColors.component.orbOnboarding.orbLit` / `orbDeep` and `DSGradient.orb`: the orb's body, halo and ripples.
- `DSMotion.orbPush(_:)`, `orbEase(_:)`, `orbPop(_:)`, `orbOvershoot(_:)`, `orbSpin`: the onboarding's own curves.

Also: the Lottie Swift package (airbnb/lottie-spm, 4.5+) is linked to the app target for the voicemail walkthrough; the
drawn iPhone keypad (`OrbForwardingWalkthrough.swift`) and the orb (`Orb.swift`) are listed as art in
`tools/check_raw_values.py`.
