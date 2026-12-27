# Equal design system · component code for SwiftUI

Starter code for the design system's components in SwiftUI, built on the generated tokens. Each view follows its
component's spec (sizes, paddings, states, token bindings), and every value comes from the generated `EqualTokens`
enum. Copy the views you need, or use them to check a screen against the design system. It is starter code, not a
library, and it covers both styles: Equal AI with Old UI and Equal AI with Messages+revamp.

**Where it lives.** In the design system repository, in `code/swiftui/`. Change it there. The equal-ds plugin keeps a
synced copy in its `kits/swiftui/` folder, which every sync overwrites: never edit that copy. `code/README.md` in the
repository says how the code, the tokens and the plugin fit together.

**Which component is which code.** Each symbol carries a `// DS component: <name>` line. They are indexed in
`code/index.json` (in the plugin: `assets/code.json`, or `python3 scripts/ds_code.py "<component>"`). A component that is
not in the index has no code yet: build it from its spec, and add it here.

## Set up

1. Add the generated `EqualTokens.swift` for your style to the app target. In the repository:
   `dist/ios/EqualAI/EqualTokens.swift` (Old UI) or `dist/ios/Messages/EqualTokens.swift` (Messages+revamp). In the
   plugin: `kits/generated/swiftui/<Style>/EqualTokens.swift`, which `scripts/build.py` writes from the same tokens.
   Both hold the same names: `EqualTokens.*`, `EqualTokens.TextStyle`, `EqualTokens.Shadow`.
2. The code also calls two view helpers, `.equalTextStyle(_:)` and `.equalShadow(_:)`. The plugin's token file ends
   with them. The repository's file does not: with that file, add `code/support/swiftui/EqualTokensViewHelpers.swift`
   too. Never add it next to the plugin's token file; the two would clash, which is why the plugin has no copy of it.
3. Add the eight code files (including `Strings.swift`) to the **same target**. `EqualTokens.TextStyle.with(...)` in
   `Buttons.swift` calls the struct's memberwise initializer, which is only visible inside the module that holds the
   generated file.
4. Bundle DM Sans (and Noto Sans for the Indic scripts, decision D2) so `Font.custom("DM Sans", …)` resolves.
5. iOS 17 or later. `SettingsGroup` adds dividers between rows on iOS 18 and later; on iOS 17 put
   `SettingsGroupDivider()` between rows yourself. `DSGlassButtonStyle` uses Liquid Glass on iOS 26 and the material
   fallback before it.

The style comes from whichever generated file is in the target. `EqualKitBrand.current` reads it from
`brand.component.button.loading-shows-label`, and the Button, Icon button, Action chip, Toggle row and Skeleton use it
for what differs between Old UI and Messages+revamp.

## Files

| File | Components |
|---|---|
| `Buttons.swift` | Kit helpers: `DSIcon` (SF Symbol per DSIcon meaning, from `assets/icons.json`; `Image(dsIcon:)`), `EqualKitBrand`, `EqualTokens.TextStyle.with(...)` / `.kitFont`. `EqualButton`, `EqualButtonStyle`, `EqualButtonFace`, `EqualButtonLabel`, `PrimaryButtonStyle`, `EqualIconButton`, `DSGlassButtonStyle`, `EqualGlassButton` |
| `Controls.swift` | `EqualToggle` (+ `DSToggleStyle`, `SettingsToggleStyle`, native), `EqualCheckbox`, `EqualRadio`, `EqualTextField`, `FilterChip`, `ActionChip` (one chip, the look follows the style, D25), `EqualBadge`, `EqualTag`, `EqualAvatar` (`inContacts` for the saved-contact badge, D19), `EqualGlyph` (the six-dot mark as a Shape) |
| `Rows.swift` | `SettingRow`, `SettingsGroup`, `SettingsGroupDivider`, `ToggleRow`, `EntryCard`, `TimelineMessage`, `TimelineBubbleShape` |
| `Sheets.swift` | `EqualBottomSheet` (on `bg.sheet`), `.equalSheet(isPresented:sizing:)` (sizes to content by default; `.mediumLarge` for medium / large detents), `SheetAction`, `InfoSheet`, `InfoSheet.unmute(name:…)`, `EqualDialog`, `EqualSheetClose` (D23: content sheets only) |
| `Feedback.swift` | `EqualToast`, `.equalToast(_:)`, `EqualStateView` (D23: Kind empty, error, noInternet, permission × Size full, inline; new screens use this), `EmptyStateView`, `ErrorView` (legacy, prominent, search, consent denied), `ErrorScreen`, `EqualSpinner`, `EqualSkeleton`, `EqualSkeletonRow`, `MultiStepProgressBar` |
| `Composer.swift` | `AssistantComposer` (text: empty, typing; voice: idle, sending, held, held · cancel, locked), `SendVoiceNotePill`, `AssistantVoiceGradient` |
| `Navigation.swift` | `TopBar`, `EqualTabBar`, `EqualTabButton` (the "Equal button (Old UI)") |
| `Strings.swift` | `EqualKitStrings`: every user-facing string as `String(localized:defaultValue:table: "EqualKit")` with a stable key (Xcode extracts them into a String Catalog), and `ComposerStrings` for the composer. Components take strings as parameters with these as defaults (for example `SendVoiceNotePill(title:sendingTitle:accessibilityLabel:)`, `AssistantComposer(strings:)`). |

Every state of every component has a `#Preview`, with dark previews for the main ones.

## API notes

- **`EqualButton(_:variant:size:fullWidth:loading:leadingIcon:trailingIcon:action:)`** has the same shape as the
  Messages app's `EqualButton`. Variants follow the action's job (D22): `primary` (the default; the main action),
  `outline` (only the middle of three), `tonal` (an action on a row or card), `text` (the way out), `destructive`
  (can't be undone). Two actions are `primary` + `text`. Sizes by place: `small` (rows, cards), `regular` (in
  content), `large` (bottom of a screen and sheets, full width). Icons take DSIcon
  meanings instead of asset names. `forcePressed:` draws the Pressed state for previews and docs.
- **`PrimaryButtonStyle(size:kind:fullWidth:loading:)`**: the DS names `PrimaryButtonStyle(size:)`. The Equal AI app
  today ships `PrimaryButtonStyle(fullWidth:density:kind:)` and reads the size from `.controlSize` and loading from
  `\.isLoading`; map `.controlSize(.small)` to `size: .small`.
- **`DSGlassButtonStyle(diameter:)`** matches the app's API: the hit region grows to 44 without changing the size the
  control reports.
- **`EqualTabButton`** matches the app's `GlobalMYAButton` (size, canHoldToTalk, onTap, onHoldBegan,
  onHoldEnded(cancelled:), onCancelArmedChanged). The kit has no AvatarAssistant raster, so it draws a stand-in
  (DSGradient.brand from colour tokens with the six-dot glyph); pass `art:` to use the real art.
- **`TopBar`**: inside a `NavigationStack`, use the native bar (`.toolbarTitleDisplayMode(.inline)`,
  `.tint(EqualTokens.Color.textAction)`). `TopBar` is for custom hosts.
- **Icons:** SF Symbols only, named by DSIcon meaning. No Material glyphs.

## Accessibility

- Tap targets: every control is at least `size.control.min-tap-target` (44, decision D4), using `.frame(minWidth:minHeight:)`
  and `contentShape`, including the 28 icon button, the 40 Mini button and the 42 glass button.
- Labels, traits and values on everything interactive (toggle On/Off, checkbox Checked, selected tabs and chips,
  loading buttons read "Loading"). Toasts and the error screen post VoiceOver announcements.
- Dynamic Type: text goes through `.equalTextStyle`. Fixed glyph and control sizes use `@ScaledMetric`. The error
  screen caps its art at 120 at accessibility sizes.
- Reduce Motion: no press scale, no springs (modes cross-fade), the skeleton shimmer and pulse stop, and the spinner
  fades in place instead of turning.
- VoiceOver can't hold a press. The voice pill offers a "Record voice note" action that goes straight to Locked, where
  delete and send are buttons. The Equal button opens the hub.

## Decisions carried in the code

- **D3 (voice button):** `AssistantVoiceGradient` follows the DS (Assistant composer 31:162): light #A3EA56 → #8BD954
  (28.8%) → #4FAE4F, dark #00B140 → #36C739 → #BAFF29, full radius, Elevation level1, label "Send voice note" in
  `color.text.on-inverse` (the same value as `color.bg.surface`; a label takes a text token, D21). A `D3 CONFLICT`
  comment at the gradient names the brief's different rule. Design decides.
- **D4:** 44 tap target (`size.control.min-tap-target`), not `platform.min-tap-target`.
- **D21 (colour roles, one token per job):**
  - Every bottom sheet is `bg.sheet`; sheet and dialog scrims are `bg.overlay`. Cards, settings groups and dialogs are
    `bg.surface` with a `stroke.subtle` edge. Rows have no fill.
  - Fields, search, the composer field and discs, outline buttons, the secondary icon button and neutral chips are
    `bg.raised` with a `stroke.medium` edge, on the page, a card or a sheet.
  - Ink pills (Neutral button, ink checkbox, ink radio) are `bg.inverse` with `text.on-inverse`.
  - No faded text: supporting copy is `text.secondary`, placeholders are `text.placeholder`, at 100%. Chevrons and the
    sheet close glyph are `text.secondary`.
  - Destructive text and its icon are `feedback.error`. Skeletons are `component.skeleton.fill` in both styles. The
    progress track is `fill.medium`. Unchecked rings are `component.selection.edge`. Focus edges are `text.action`
    (Old UI) or `text.primary` (Messages+revamp).
  - No deprecated tokens (`component.sheet.*`, `component.sheet-action.secondary`, `component.field.edge`,
    `text.muted`), and component tokens stay inside their own component.

## Values with no token (`// DS: no token`)

Shown as component, property and value.

| File | Component and property | Value |
|---|---|---|
| Buttons | Button: Mini height | 40 |
| Buttons | Button: pressed scale (Old UI / Messages+revamp) | 0.95 / 0.97 |
| Buttons | Button: label line limit (Old UI / Messages+revamp) | 1 / 2 |
| Buttons | Icon button: Control size | 28 |
| Buttons | Glass button: pressed scale (glass / material) | 1.1 / 0.95 |
| Buttons | Glass button: pressed opacity | 0.7 |
| Buttons | Glass button: Old UI size | 42 |
| Buttons | Glass button: glyph size | 18 semibold |
| Controls | DS toggle: track, thumb | 58 × 34, 26 |
| Controls | Settings toggle: track, thumb, disabled opacity | 44 × 24, 20, 50% |
| Controls | Checkbox (Old UI): box, check ratio | 18, 0.55 |
| Controls | Radio: dot | 10 |
| Controls | Text field (Address): height | 52 |
| Controls | Badge: count cap (kit choice) | 99+ |
| Controls | Equal glyph: path geometry (brand SVG) | 20.71 × 18.15 box, lobes 3.49 × 3.63 |
| Controls | Avatar: initials size, Equal-mark glyph size | .36, .42 of the avatar |
| Rows | Setting row: icon glyph, icon slot, chevron | ≈21, 36, 13 |
| Rows | Settings group: header size and tracking | 14, +0.84 (role sectionHeader is 15 on iOS) |
| Rows | Entry card: title size and tracking | 14, −0.364 |
| Rows | Timeline message: max width ratio; tail reach | 0.80 of the screen; 10 |
| Sheets | Sheet action: leading glyph | 18 |
| Sheets | Info sheet: art | 80 |
| Sheets | Dialog: max width | 360 |
| Feedback | Toast: glyph size; duration | 14; 2.5 s |
| Feedback | Empty state (No results): symbol size | 60 |
| Feedback | Error view: legacy symbol; prominent art; search symbol and top inset; consent art | 60; 180; 30 light and 60; 220 |
| Feedback | Error screen: art; glow opacity, size, blur, offset | 192; 28%, 272, 150, 136 |
| Feedback | Spinner: arc trim, arc size, speed | 0.72, 18, 1 turn/s |
| Feedback | Skeleton (Old UI): shimmer band width, band opacity, sweep | 0.7 of the width, 85% / 14%, 1.3 s |
| Feedback | Skeleton row: bar width and height | 140, 10 |
| Composer | Voice gradient stops (light, dark) and cancel red (light, dark) | feature art: #A3EA56 / #8BD954 / #4FAE4F; #00B140 / #36C739 / #BAFF29; #D22F27 / #FF6B5E |
| Composer | Every control height | 52 |
| Composer | Waveform bar width and max height | 2.5, 30 |
| Composer | Cancel and lock drag distances (kit choice; the spec gives none) | 80, 60 |
| Navigation | Equal button box; disc; glyph; tab | 70 (the Navigation page says 72); 56; 20; 89 × 54 |

Some numbers are bound to a token with the same value but a different name, because the DS has no dedicated token:
the timeline bubble radius 12 uses `radius.layout.pill`, badge and radio sizes of 20 and the 12 dot use `size.icon.*`,
and the progress capsule height 4 uses `spacing.scale.xs` (as the spec binds it). Text is never faded with
`opacity.*` (D21).

Off-token in the app and flagged by the DS: the legacy Error view's Retry capsule (system red) is drawn with
`color.fill.danger-subtle` behind a `color.feedback.error` edge, label and icon (D21: status colours are `feedback.*`;
`sheet-action.*` stays inside Sheet action); the search error glyph (ships #858484 / #B8B8B8) uses
`color.text.secondary`; the progress bar's trailing action is a system `.bordered` button tinted `color.text.action`.

## Verified

- 23 Dec 2026 (plugin 3.14.0, DS 2.7.0, one `ActionChip`, D25): typechecked all eight files the same way against each style's
  tokens, no errors or warnings. The chip was looked at on an iPhone 17 Pro simulator in both styles, light and dark.
- 23 Dec 2026 (plugin 3.14.0, DS 2.6.1: field, chip, tag, label badge and setting row at the contract sizes): typechecked all
  eight files with `xcrun swiftc -typecheck` for the iOS simulator SDK, target iOS 17, against each style's
  `EqualTokens.swift`. No errors or warnings. The changed controls were looked at on an iPhone 17 Pro simulator, light and dark
  (Old UI).
- 21 Dec 2026 (plugin 3.13.0, DS 2.6.0, after D23: `EqualStateView`, `EqualSheetClose`, chip 36, field 48):
  typechecked all eight files with `xcrun swiftc -typecheck` for the iOS 27.2 simulator SDK, target iOS 17, against
  each style's `EqualTokens.swift`. No errors. Not rendered.
- 17 Dec 2026 (plugin 3.11.0, DS 2.4.0, after the D21 colour-role changes): typechecked all eight files with
  `xcrun swiftc -typecheck` for the iOS 27.2 simulator SDK, target iOS 17, once against each style's
  `kits/generated/swiftui/<brand>/EqualTokens.swift`. No errors or warnings.
- Before D21 (plugin 3.9.0): typechecked all eight files, previews included, with `xcrun swiftc -typecheck` for the
  iOS 17 simulator SDK against `kits/generated/swiftui/EqualAI/EqualTokens.swift` and
  `kits/generated/swiftui/Messages/EqualTokens.swift`. No errors or warnings. Every `EqualTokens.*` reference was
  checked against the `swift` names in `assets/tokens.index.json`, plus the text-style and elevation names.
- Every SF Symbol checked against `assets/icons.json` (`core.<meaning>.ios.sfSymbol`).
- Not run in a simulator or rendered.
