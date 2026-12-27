# Equal design system · component code for React

Starter code for the design system's components in React, for Claude prototypes of the Equal AI app (iOS and Android).
It is plain JSX in one ES module, with no build step. Every colour, size, radius, duration and text style comes from the
generated tokens. Old UI is the default style; Messages+revamp is the second (decision D8).

**Where it lives.** In the design system repository, in `code/react/`. Change it there. The equal-ds plugin keeps a
synced copy in its `kits/react/` folder, which every sync overwrites: never edit that copy. `code/README.md` in the
repository says how the code, the tokens and the plugin fit together.

**Which component is which code.** Each symbol carries a `// DS component: <name>` line. They are indexed in
`code/index.json` (in the plugin: `assets/code.json`, or `python3 scripts/ds_code.py "<component>"`). A component that is
not in the index has no code yet: build it from its spec, and add it here.

| File | What it is |
|---|---|
| `equal-kit.jsx` | The code: every component, the icons (inline SVG path data) and its stylesheet (injected at runtime). |
| `example.html` | A clickable demo: Chats → call thread, the You tab (settings, sheet, dialog, toasts), the Equal button's sheet with the voice-first composer, plus a Components view with every state. |
| `icons/ios/*.svg`, `icons/android/*.svg` | The repository's SVGs for the icons the code uses (50 meanings), with `fill="#111111"` changed to `fill="currentColor"` so they take the text colour. The `ICONS` table in the code holds the same paths. Every icon is in `assets/icons/` if you need more (for example `notificationsoffoutline` = bell.slash, `verified` = the seal). |
| `../generated/css/equal-tokens.css` | The token stylesheet. **Not part of this folder.** The equal-ds plugin writes it from the repository's tokens (`scripts/build.py`, into `kits/generated/css/`). It holds every `var(--eq-…)` of `dist/css/tokens.css`, plus the text classes (`.eq-text-…`) and shadow variables (`--eq-elevation-…`) the code uses, which the repository's own stylesheet does not have yet. |

## Open the demo

The page needs the token stylesheet next to it, at `../generated/css/equal-tokens.css`. The plugin's `kits/` folder has it, so open the demo there:

```bash
cd equal-ds/kits          # in the plugin: the folder that holds react/ and generated/
python3 -m http.server 8000
# open http://localhost:8000/react/example.html
```

In the repository there is no `code/generated/`: copy the plugin's `kits/generated/css/equal-tokens.css` to `code/generated/css/` first (do not commit it), or the page shows its "Tokens not found" banner.

Opening `example.html` straight from disk also works. The page then uses the inline copy of the kit embedded in it, because browsers block `fetch()` on `file://`. React 18, ReactDOM and Babel standalone load from unpkg, and DM Sans from Google Fonts, so the page needs a network connection. If `../generated/css/equal-tokens.css` is missing, a yellow banner says so.

In the demo you can:

- switch style, theme and platform in the left panel;
- set the screen state to default, empty, loading, error or offline (this applies to whichever screen is showing);
- tap a call to open its thread;
- tap the Equal button to open the Ask Equal sheet;
- **hold** the green pill to record: slide left to cancel, slide up to lock, release to send. Press Enter on the focused pill to start a locked recording without a pointer;
- tap the keyboard disc to type;
- in the You tab, flip the toggles (they show a toast), use Log out (opens an info sheet) and Delete account (opens a dialog).

## Use it in a prototype

### As one HTML file (the usual Claude prototype)

```html
<link rel="stylesheet" href="…/kits/generated/css/equal-tokens.css">   <!-- or paste its contents into a <style> -->
<script src="https://unpkg.com/react@18.3.1/umd/react.development.js"></script>
<script src="https://unpkg.com/react-dom@18.3.1/umd/react-dom.development.js"></script>
<script src="https://unpkg.com/@babel/standalone@7.26.4/babel.min.js"></script>
<div id="root"></div>
<script type="text/babel" data-type="module" data-presets="react">
  /* 1. Paste the whole of equal-kit.jsx here and delete its `import * as React from "react";` line. */
  /* 2. Then write the screen: */
  function App() {
    return (
      <EqualProvider brand="equal-ai" theme="light" platform="ios">
        <DeviceFrame>
          <Screen top={<TopBar title="Call preferences" onBack={() => {}} />}>
            <SettingsGroup header="Preferences">
              <SettingRow icon="bell" title="Notifications" detail="Calls, reminders and summaries" />
            </SettingsGroup>
          </Screen>
        </DeviceFrame>
      </EqualProvider>
    );
  }
  ReactDOM.createRoot(document.getElementById("root")).render(<App />);
</script>
```

Pin Babel to 7.x. Babel 8 defaults to the automatic JSX runtime, which needs a bundler.

### As a module (Vite, Next or any JSX toolchain)

```jsx
import "…/kits/generated/css/equal-tokens.css";
import { EqualProvider, Button } from "./equal-kit.jsx";
```

## Strings

Every user-facing string comes from `STRINGS` (exported), keyed like the SwiftUI and Compose kits (`"equal.composer.voice.send": "Send voice note"`). Override any of them with `<EqualProvider strings={{ "equal.composer.voice.sending": "…" }}>`, or pass a component prop (`AssistantComposer voiceLabel / sendingLabel / voiceAriaLabel / sendingAriaLabel / voiceHint / placeholder`, `TopBar backLabel`, `TabBar chatsLabel / youLabel`, `BottomSheet closeLabel`, `UnmuteSheet title / body / actionLabel`, `ErrorScreen title / message / retryLabel`, and so on). `useStrings()` gives `t(key, vars)` for your own screens.

## Theming

`<EqualProvider brand theme platform>` puts `data-brand`, `data-theme` and `data-platform` on one wrapper `div`. That is where the generated CSS switches every token. It also injects the kit stylesheet and the font link: DM Sans plus Noto Sans Devanagari, Bengali, Gujarati, Tamil, Telugu and Kannada (decision D2). Indic text gets 0 tracking from the generated CSS when an ancestor has a matching `lang`, so set `lang="hi"` (or similar) on Indic copy.

- `useEqual()` returns `{ brand, theme, platform, setBrand, setTheme, setPlatform }`.
- `<ThemeSwitcher/>` draws the three switches.
- `<StateSwitcher value onChange/>` toggles default / empty / loading / error / offline. You own the state and render the matching screen, for example `<EmptyState>`, `<SkeletonRow>`, `<ErrorScreen>` or `<ErrorScreen offline>`.

Text uses the generated classes (`className="eq-text-role-body"`, `eq-text-role-screenTitle`, …). They switch to the Android type scale on `data-platform="android"`. In your own markup, write `var(--eq-…)` for values. Never write hex values.

## Components

Every component's doc comment names its DS spec (`assets/components/<slug>.json`). A `state` prop forces a look for specs and galleries. Components still react live without it.

| Group | Components |
|---|---|
| Buttons | `Button` (kind by the action's job, D22: `primary · outline · tonal · text · destructive`; size by place `small · regular · large`; state `default · pressed · disabled · loading`; leading and trailing icons; `fullWidth`). Press and loading follow the style tokens: Old UI uses 80% opacity, a .95 press and a spinner before the label; Messages+revamp uses an overlay, a .97 press and a spinner that replaces the label.<br>`IconButton` (`control · tonal · secondary · text`; 28 · 32 · 44 · 48; `selected`)<br>`GlassButton` (42 · 48 · 44) |
| Controls | `Toggle` (type `ds · settings · native`), `Checkbox` (`equal · ink`), `Radio`, `TextField` (type `pill · field · search · address`; state `default · filled · focused · error`; `helper`, `error`) |
| Chips | `FilterChip`, `ActionChip` (Old UI `neutral · suggested`, Messages+revamp also `highlight · commit`; the look follows the style, D25), `Badge` (`count · dot · label`; `action · danger`), `Tag` (`outline · new`) |
| Avatars | `Avatar` (`initials · photo · equal`; 20 · 24 · 32 · 40 · 50 · 52 · 60 · 96; `inContacts` adds the saved-contact badge on people, 40 and up, D19). The tone comes from a name hash shared with the SwiftUI and Compose kits. |
| Rows | `SettingRow` (`default · destructive`, `newBadge`), `SettingsGroup`, `ToggleRow`, `EntryCard` |
| Navigation | `TopBar` (44, centred title: Apple's inline title `text.scale-ios.body.emphasized` on iOS, `text.role.appBarTitle` on Android; back and one trailing icon), `TabBar` (a floating pill with Chats and You, the selected tab on its chip, and the `EqualTabButton` floating to its right: tap calls `onEqualPress`, hold calls `onEqualHold`; `avatarSrc` or `avatarName` fills the You tab, otherwise it is the person placeholder) |
| Sheets | `BottomSheet` (on `bg/sheet`, every sheet in both styles; `component/sheet/plain` and `opaque` are deprecated), `SheetAction` (`primary · secondary · text · destructive · outlinedPrimary · outlinedError`), `InfoSheet` (`largeArt` for the 120 slot), `UnmuteSheet` (Info sheet Kind=Unmute: "Unmute Ravi?", one primary action, `state="pressed"`), `Dialog` (a close x unless `showClose={false}`), `SheetClose` (D23: the trailing close on content sheets). Each takes `inline` to draw only the surface. Close is 16 from the top and trailing edges. |
| Feedback | `State` (D23: `kind` empty · error · noInternet · permission × `size` full · inline; new screens use this), `Toast` (`default · success · error`, 2.5 s), `EmptyState`, `ErrorView` (`legacy · search · prominent`; `pattern` draws the Prominent band), `ErrorScreen` (`offline`), `Spinner` (`arc` = EqualSpinner, `system` = ProgressView), `Skeleton` (`bar · circle · block · shimmer`), `SkeletonRow`, `ProgressBar` |
| Composer | `AssistantComposer`: voice-first pill plus keyboard disc. Mode `voice · text`; state `empty · typing · idle · sending · held · held-cancel · locked`; `onSendVoice`, `onSendText`. |
| Timeline | `TimelineMessage` (speaker `caller · equalInCall · youInCall · equalAfterCall`; run `first · rest`) |
| Prototype chrome | `DeviceFrame` (iOS 393 × 852 or Android 412 × 915 from `platform.screen.*`, with a native status bar and home indicator), `Screen` (`top`, `bottom`, `overlay` around a scrolling body), `StateSwitcher`, `ThemeSwitcher`, `Icon` (by DSIcon meaning), `EqualGlyph` |

Sheets, dialogs and toasts position themselves in the nearest positioned ancestor. Put them in `Screen`'s `overlay` slot, or anywhere inside `DeviceFrame`.

## Rules the kit follows

- **Tokens only.** Every `var(--eq-…)` the kit uses exists in the generated CSS (checked by script, 17 Dec 2026, DS 2.4.0; three names the kit builds from a prefix, such as `--eq-size-icon-` + size, are checked by hand). A value the DS has no token for carries a `DS: no token` comment. The list is below.
- **Colour roles (D21).** One token per job, picked by what it colours, never by hex. Sheets are `bg/sheet`. Fields, search, chips, outline buttons and the composer controls are `bg/raised` with a `stroke/medium` edge; cards and the dialog are `bg/surface` with a `stroke/subtle` edge. Ink pills are `bg/inverse` with `text/on-inverse`. No text is faded: supporting copy is `text/secondary`, placeholders `text/placeholder`. Destructive text is `feedback/error`. The dialog scrim is `bg/overlay`. Skeletons are `component/skeleton/fill` in both styles. Rules: `references/foundations/color.md`.
- **Icons.** Inline SVG, chosen by platform: iOS draws the SF Symbol SVG and Android the Material SVG, from `assets/icons.json`. There is no icon font. Meanings with an Android gap fall back to the iOS SVG with a console warning.
- **Tap target 44 on both platforms (D4).** Small controls get an invisible 44 hit area (`size.control.min-tap-target`).
- **Voice button (D3).** The pill follows the DS Assistant composer: the 3-stop gradient (light `#A3EA56 → #8BD954 @ 28.8% → #4FAE4F`, dark `#00B140 → #36C739 → #BAFF29`), height 52, full radius, the level-1 shadow, and the label "Send voice note" in `color.text.on-inverse` (the same value as `color.bg.surface`; D21). The brief's fixed rule ("Speak to Equal", `#8CEA35 → #00B140`, inset highlight, white label) conflicts with this. A `D3 CONFLICT` comment sits at `--eqk-voice-gradient`, and design decides.
- **Copy.** Sample copy follows the playbook: "Equal", not "Old UI" or "assistant", in running text, and no exclamation marks. `TimelineMessage` labels Equal's lines "Equal", although the DS draws "Old UI" (decision D9).
- **Motion.** Durations are `motion.duration.*`. With `prefers-reduced-motion`, there are no scale, slide or shimmer effects: things cross-fade or stay still.

## Values with no token

| Component | Property | Value |
|---|---|---|
| Button | Mini height; pressed scale (Old UI / Messages+revamp) | 40; .95 / .97 |
| IconButton | Control size | 28 |
| GlassButton | Old UI size; glyph; press; blur | 42; 18; .95 and 70%; 20 |
| Toggle | DS track and thumb; Settings disabled | 58 × 34 and 26; 50% |
| Checkbox | Old UI box; check | 18; 0.55 of the box |
| Radio | dot | 10 |
| Badge | count cap | 99+ |
| Avatar | initials; Equal glyph | .36 and .42 of the size |
| SettingRow | icon slot | 36 (the row is 56) |
| EntryCard | title size | 14 |
| TabBar, EqualTabButton | row and button box; disc; tab; hold delay; glass blur; stand-in art gradient | 70; 56; 89 × 54; 400 ms; 20; `#76E136 → #00B140`, dark `#5ACE31 → #BAFF29` |
| SheetAction | glyph; Bold label; press | 18; 700; .95 |
| InfoSheet | art | 80 |
| Dialog | max width | 360 |
| Toast | glyph; Medium label; duration | 14; 500; 2.5 s |
| EmptyState, ErrorView, ErrorScreen | art and icon sizes; search top; Prominent band; glow | 60, 30, 180, 96 (stand-in for the 192 3D art); 60; 442; 272, 28%, blur 75 (Figma's layer blur 150) |
| Tag | New gradient | `#29C75C → #008D38` |
| Spinner | turn | 1 s |
| Skeleton | shimmer band, period, white; row bars | 0.7 width, 1.3 s, 85% / 14%; 140 and 10 |
| ProgressBar | step height | 4 |
| AssistantComposer | controls; waveform; gradient; cancel red; gestures | 52; bars 2.5 and ≤30, 120 ms; the D3 gradient; `#D22F27` / `#FF6B5E`; cancel 80, lock 60, tap < 300 ms |
| TimelineMessage | max width; tail | 0.80 of the row; 10 × 16 |
| DeviceFrame | bezel, display corners, Dynamic Island, home indicator, gesture bar | 64/40, 54/30, 124 × 36, 134 × 5, 108 × 4 |

## After you edit `equal-kit.jsx`

Edit it in the repository (`code/react/`), never in the plugin's copy. Over http, the demo loads the live file. To refresh the inline copy used on `file://`, run this from `code/react`, then `python3 scripts/code_index.py` and `python3 scripts/ingest.py manifest` from the repository root:

```bash
python3 - <<'EOF'
import re
kit = open("equal-kit.jsx").read(); html = open("example.html").read()
assert "</script" not in kit and "<!--" not in kit
html = re.sub(r'(<script type="text/plain" id="equal-kit-inline">)(.*?)(</script>)', lambda m: m.group(1) + kit + m.group(3), html, count=1, flags=re.S)
open("example.html", "w").write(html)
EOF
```

To test the inline copy over http, add `?inline` to the URL.
