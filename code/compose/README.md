# Equal design system · component code for Jetpack Compose

Starter code for the design system's components in Kotlin and Jetpack Compose (Material 3 base), built on the generated
tokens through the Compose theme `EqualTheme` (package `in.equal.ds`). Android follows iOS: the same sizes, shapes,
states and behaviour; only type (the Android scale, in DM Sans) and icons (Material) differ. Copy the files you need
into the app module. It is starter code, not a published library, and it covers both styles: Equal AI with Old UI and
Equal AI with Messages+revamp.

**Where it lives.** In the design system repository, in `code/compose/`. Change it there. The equal-ds plugin keeps a
synced copy in its `kits/compose/` folder, which every sync overwrites: never edit that copy. `code/README.md` in the
repository says how the code, the tokens and the plugin fit together.

**Which component is which code.** Each symbol carries a `// DS component: <name>` line. They are indexed in
`code/index.json` (in the plugin: `assets/code.json`, or `python3 scripts/ds_code.py "<component>"`). A component that is
not in the index has no code yet: build it from its spec, and add it here.

## Set up

1. Add the Compose theme `EqualTheme.kt` and the DM Sans font resources it names (`dm_sans_regular`,
   `dm_sans_semibold`, `dm_sans_bold`, `dm_sans_black`). Add Noto Sans for Indic scripts (decision D2).
   The equal-ds plugin writes `EqualTheme.kt` from the repository's tokens: `kits/generated/compose/EqualTheme.kt`
   (`scripts/build.py`). The repository itself holds the same tokens as Android resources
   (`dist/android/<style>/res`), not as a Compose theme yet, so take the theme file from the plugin.
2. Add these files (package `in.equal.ds.kit`) and `res/values/equal_kit_strings.xml`.
3. Dependencies: `androidx.compose.material3` (1.3+, for `LocalMinimumInteractiveComponentSize` as a Dp),
   `androidx.compose.material:material-icons-extended` (Keyboard, Mic, ChatBubbleOutline, WifiOff…),
   `androidx.compose.ui:ui-tooling-preview`.
4. Wrap screens in `EqualKitTheme(brand = EqualBrand.EqualAi, darkTheme = isSystemInDarkTheme()) { … }`
   (`EqualBrand.EqualAi` is Old UI, `EqualBrand.Messages` is Messages+revamp). It is `EqualTheme` plus the style and
   dark locals the code needs, and it sets Material's minimum touch size to `size.control.min-tap-target` (44 dp on
   both platforms, decision D4) instead of 48.

```kotlin
EqualKitTheme {
    Column(Modifier.background(EqualTheme.colors.bgPrimary)) {
        TopBar("Call preferences", onBack = nav::popBackStack)
        SettingsGroup(header = "Preferences") {
            SettingRow("Notifications", onClick = {}, icon = Icons.Outlined.Notifications)
        }
        EqualButton("Continue", onClick = {}, fullWidth = true, size = EqualButtonSize.Large)
    }
}
```

## Files and components

| File | Components (DS name → Compose) |
|---|---|
| `Buttons.kt` | Button → `EqualButton` (Kind × Size × State, D22: Primary, Outline, Tonal, Text, Destructive · Small 44, Regular 48, Large 56 · Default, Pressed, Disabled, Loading); Icon button → `EqualIconButton` (Control, Tonal, Secondary, Text · 28/32/44/48 · Default, Pressed, Selected, Disabled); Glass button → `EqualGlassButton` (42, 48, 44) |
| `Controls.kt` | Toggle → `EqualToggle` (DS, Settings, Native); Checkbox → `EqualCheckbox` (Square, Square ink); Radio → `EqualRadio`; Text field → `EqualTextField` (Pill, Field, Search, Address · Default, Filled, Focused, Error); Filter chip → `FilterChip`; Action chip → `ActionChip` (Old UI: Neutral, Suggested; Messages+revamp: Neutral, Suggested, Highlight, Commit; the look follows the style, D25); Badge → `EqualBadge`; Tag → `EqualTag` (Outline, New); Avatar → `EqualAvatar` (initials, photo, Equal mark; tone from the name; `inContacts` for the saved-contact badge, D19) |
| `Rows.kt` | Setting row → `SettingRow`; Settings group → `SettingsGroup` + `SettingsGroupDivider`; Toggle row → `ToggleRow`; Entry card → `EntryCard`; Timeline message · Old UI → `TimelineMessage` (Caller, Old UI in call, You in call, Old UI after call · First, Rest) |
| `Sheets.kt` | Sheet surface → `EqualBottomSheetSurface`, `EqualModalBottomSheet`; Sheet action → `SheetAction` (6 kinds); Info sheet → `InfoSheetContent`, `InfoSheet` (Delete chat, Permission, Unmute, Revoke consent), `UnmuteSheet`; Choice sheet → `ChoiceSheet`; Dialog → `EqualDialogCard`, `EqualDialog`, `EqualDialogScrim`; Sheet close → `EqualSheetClose` (D23) |
| `Feedback.kt` | State → `EqualState` (D23: `EqualStateKind` × `EqualStateSize`; new screens use this); Toast · Old UI → `EqualToast`, `EqualToastHost` (Default, Success, Error); Spinner → `EqualSpinner`; Skeleton → `EqualSkeleton` (Bar, Circle, Block, Shimmer bar), `SkeletonRow`; Progress bar → `MultiStepProgressBar`; Empty state → `EmptyState`, `StateIconArt`; Error view → `ErrorView` (Legacy, Prominent, Search, Consent denied); Error screen → `ErrorScreen` (Something went wrong, No internet) |
| `Composer.kt` | Assistant composer → `AssistantComposer` (Text: Empty, Typing · Voice: Idle, Sending, Held, Held · cancel, Locked) |
| `Navigation.kt` | Top bar (Old UI) → `TopBar` (44, centred title; not Material's 64 TopAppBar); Tab bar (Old UI) → `EqualTabBar` (Chats, You); Equal button (Old UI) → `EqualTabButton` (70, tap opens, hold records) |
| `Strings.kt`, `res/values/equal_kit_strings.xml` | `EqualKitStrings`: every user-facing string as a constant mirrored by a string resource (`COMPOSER_VOICE_SEND` ↔ `equal_composer_voice_send`); `ComposerStrings` for the composer. Components take strings as `String` parameters with these as defaults, so you pass `stringResource(R.string.…)`. Text uses Android roles (`text.role.*`, `text.scale-android.*`), never `scale-ios`. |
| `KitFoundation.kt` | `capsule()`, `Modifier.minTapTarget()`, `rememberReduceMotion()`, `rememberPressed()`, `EqualGlyph`, `@KitPreviews`, `KitPreviewSurface` |
| `EqualKitBridge.kt` | The only assumptions the kit makes beyond the generated theme (see below) |

Names mirror the SwiftUI and React kits. API shapes follow the app types the spec names: `EqualButton` matches
Messages' `EqualButton(text, variant, size, fullWidth, loading, leadingIcon, trailingIcon, action)` with `kind`
for the DS Kind axis; `EqualGlassButton` matches `DSGlassButtonStyle(diameter:)` (fixed diameter, 44 hit area).

## Rules the kit follows

- **Tokens only.** Every colour, length, type style and duration reads `EqualTheme.colors / dimens / values / text /
  motion`. A literal appears only where the DS has no token, marked `// DS: no token (…)`, or as a DS ratio
  (`// DS ratio`). The voice gradient and the cancel red are raw feature art (the DS keeps them out of the tokens).
- **D3, the voice button.** `Composer.kt` follows the DS (“Send voice note”, 3-stop gradient, light
  `#A3EA56 → #8BD954 (28.8%) → #4FAE4F`, dark `#00B140 → #36C739 → #BAFF29`, label and glyph in
  `text.on-inverse`, the same value `bg.surface` gave it, elevation.level1). The original brief's fixed rule differs; the conflict is commented at the gradient. Design decides.
- **D21, colour roles: one token per job.** The token family matches what it colours: areas take `bg`, `fill` or
  `button` tokens; text, icons and action-coloured edges take `text` tokens; edges and dividers take `stroke`.
  Every bottom sheet is `bg.sheet`, and the sheet and dialog scrim is `bg.overlay`. Fields, search, the composer
  field and discs, outline buttons, secondary icon buttons and neutral chips are `bg.raised` with a `stroke.medium`
  edge. Cards, settings groups and dialogs are `bg.surface` with a `stroke.subtle` edge; rows have no fill. Ink pills
  (Neutral button, ink checkbox and radio) are `bg.inverse` with `text.on-inverse`. Text is never faded by hand:
  supporting copy is `text.secondary`, placeholders `text.placeholder`, glyphs on their own (chevrons, close)
  `text.secondary`. Destructive text and its icon are `feedback.error`. Skeletons are `component.skeleton.fill` in
  both styles; the unfilled progress track is `fill.medium`. Android draws the glass tab bar as a solid `bg.surface`
  slab. No deprecated tokens (`component.sheet.*`, `sheet-action.secondary`, `field.edge`, `text.muted`).
- **D4, tap targets.** 44 dp everywhere (`size.control.min-tap-target`), not Material's 48. Controls drawn smaller
  (Mini button 40, 28/32 icon buttons, checkboxes, radios, toggles, the 42 glass button) sit inside a 44 box.
- **Icons.** Material Icons only, by the Android `compose` names in `assets/icons.json`. No SF Symbols. Meanings
  with an Android gap (thumbs, star.fill, phone.down, exclamationmark.circle) are not used.
- **Accessibility.** `Modifier.semantics`: content descriptions on icon-only controls, `Role` on every
  clickable, `stateDescription` for Loading / Selected, `toggleable` / `selectable` for switches, checkboxes,
  radios, chips and tabs, `heading()` on titles, live regions on the toast and the error screen, error semantics on
  fields, progress range on the progress bar.
- **Remove animations.** `rememberReduceMotion()` reads `ANIMATOR_DURATION_SCALE == 0`; pressed scale, shimmer,
  pulse, thumb slide and the composer spring are skipped (snap or cross-fade) when it is on.
- **Shadows** use the DS layers (`EqualElevation` + `Modifier.equalShadow`), not Material tonal elevation.
- **Previews.** Every component has `@KitPreviews` (light and dark) with a `PreviewParameterProvider` over its
  states, so each state renders on its own, in Old UI (and Messages+revamp where the component is shared).

## EqualKitBridge.kt (assumptions)

`EqualTheme.kt` keeps its style and theme locals private and emits no elevation or non-numeric style flags. The
bridge adds, once each:

| Bridge symbol | Stands for |
|---|---|
| `EqualKitTheme`, `LocalKitBrand`, `LocalKitDarkTheme` | the active style and light/dark |
| `KitBrand.buttonLoadingShowsLabel` | `brand.component.button.loading-shows-label` (Old UI true, Messages+revamp false) |
| `KitBrand.buttonLabelWeightRegular / Large` | `brand.component.button.label-style-regular / -large` (700 / 600) |
| `EqualElevation`, `Modifier.equalShadow` | `elevation.level1/2/3`, `.toast`, `.thumb`, `.chat-pill` |

When `build.py` emits any of these, delete it from the bridge and point the call sites at the generated name.

## Known gaps

- The Equal button's art (AvatarAssistant, light/dark) is not an Android drawable yet; `EqualTabButton` draws
  DSGradient.brand from `color.brand.lime → color.brand.green` with the Equal glyph until it is.
- 3D illustrations (empty, error, info sheet art) are slots: pass the illustration composable; the previews use a
  Material glyph tinted `text.secondary`.
- 23 Dec 2026 (plugin 3.14.0, DS 2.7.0, one `ActionChip`, D25): `:compileDebugKotlin` passes with 0 errors. Not looked at on a
  screen.
- 23 Dec 2026 (plugin 3.14.0, DS 2.6.1: field, chip, tag, label badge and setting row at the contract sizes):
  `:compileDebugKotlin` passes with 0 errors and the same 9 deprecation warnings.
- 17 Dec 2026 (plugin 3.11.0, DS 2.4.0, after the D21 colour-role changes): `:compileDebugKotlin` passes against the
  regenerated `EqualTheme.kt` with 0 errors and 9 deprecation warnings (`asFrameworkPaint`, `Icons.Filled.Chat` and
  `VolumeOff`, `quadraticBezierTo`), the same 9 as the build of 16 Dec 2026.
- Compiled (14 Dec 2026, before the D21 colour-role changes of 17 Dec 2026) as an Android library with AGP 9.4.1, Kotlin 2.4.21, Compose BOM 2026.09.00, compileSdk 36,
  minSdk 26: `:compileDebugKotlin` passes with 0 errors and 0 warnings, previews included. The module used
  `android.namespace = "in.equal.ds"` and `res/font/dm_sans_{regular,semibold,bold,black}.ttf`, which the generated
  `EqualTheme.kt` expects (its `EqualFonts` reads `R.font.*`). Dependencies: compose ui, foundation, material3,
  material-icons-extended, ui-tooling-preview.
