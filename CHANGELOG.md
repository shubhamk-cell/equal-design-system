# Changelog

Versions follow [semantic versioning](https://semver.org): major when a token or component is removed or renamed, minor when one is added, patch when a value changes.

## 3.0.0 (2026-12-24)

From the Figma export of 2026-12-24T11:51:38Z. A major release, because 61 components and 2 pages are renamed. Nothing is added or removed, and no value changes: 750 tokens, 62 text styles, 310 icons. Decision D27, approved by the owner on 24 Dec 2026.

- **The two styles have new names:** *Equal AI with Old UI* and *Equal AI with Messages+revamp*, where they were Equal AI and Messages. In short: Old UI and Messages+revamp.
- **Figma:** the Product modes carry the full names. Components and pages that named a style use the short one, for example `Chat row (Old UI)`, `Empty state · Messages+revamp`, `Chat timeline · Old UI`. Variant values follow, such as `App=Old UI` on Action chip. Component keys are unchanged, so existing copies keep working and take the new names with the library update.
- **Descriptions and documentation** use the new names throughout. Tags read `[Old UI]` and `[Messages+revamp · NEW]`.
- **Left as they are:** the Equal AI logo, the Equal AI chat, the "Equal AI" sender label and other app copy inside example components, and code names.
- **Nothing in code moves.** The ids stay `equal-ai` and `messages`: token names, platform names, `dist/ios/EqualAI`, `dist/ios/Messages`, the Android resource folders and the CSS selectors are the same.
- **If you kept a link** to a component page by its old name, such as `chat-row-equal-ai`, it now ends in the new name, `chat-row-old-ui`.
- The change log on the site can show what each change looked like, from and to.

## 2.7.0 (2026-12-23)

From the Figma export of 2026-12-23T10:39:52Z. A minor release: Action chip and Suggestion chip become one component (D25). Three variants added, one component retired. No token added, changed or removed; 750 tokens, 62 text styles, 310 icons.

- **Action chip** is the one chip for a next step Equal offers, in both apps, each in its own style. Both are 44 high, a capsule, emoji first with 8 to the label, in Role/chip. Its Highlight on/off setting is now Style.
- **Equal AI:** raised, with a 1.5 edge and the card shadow. Neutral and Suggested (was Highlight on); labels in `color.text.primary`. The drawing was 40 high; the app already builds 44.
- **Messages:** flat, with a 1 edge. Neutral, Suggested, Highlight and Commit, exactly as the Suggestion chip looked.
- **Suggestion chip** is retired: use Action chip with App=Messages. It stays in the Figma file so existing copies keep working.
- **The 32 high outlined Messages chip is gone.** Under a chat row use Row pill; on a row in a sheet use a small Tonal button (D22). Copies of it in other files take the new 44 high look when they accept the library update.
- Row pill and Suggestion pill are unchanged. The apps change on their own schedule.

## 2.6.1 (2026-12-23)

From the Figma export of 2026-12-23T07:00:45Z. A patch release: four components change size to match the element rules (D23). No token added, changed or removed; 750 tokens, 62 text styles, 310 icons.

- **Setting row** (and the Settings group built from it): the leading icon is 24 (`size.layout.row-icon`; it drew 21) and the chevron 16 (`size.icon.small`; it drew 13).
- **Filter chip:** 36 high (was 32), 16 at the sides (was 12), icon 20 (was 16), 6 between icon and label. The label is Role/chip whether the chip is selected or not (selected was SemiBold), so selecting a chip never changes its width. The Filter row is taller to fit.
- **Text field:** all four types are a capsule 48 high (Pill was 50, Field 56, Address 52 with radius 16), input in Role/input, helper and error in Role/helper, 8 below the field. The page no longer lists a Disabled state, which the component never had.
- **Tag and Badge · Label:** one shape, 20 high, 6 at the sides, radius 8, Role/micro. Tag · Outline and Tag · New keep their colours.
- In Figma, files that use these components get the new sizes when they accept the library update. The apps change on their own schedule.

## 2.6.0 (2026-12-21)

From the Figma export of 2026-12-21T09:24:12Z. A minor release: six tokens and two components added, nothing removed or renamed. 750 tokens, 62 text styles, 310 icons. Decision D23, approved by the owner on 21 Dec 2026.

- **One look per element** (both apps, iOS and Android). The new guide page *Element contract & placement* gives each element one text role, one spacing set and one size: top bar title, screen title, section header, row, card, sheet, sheet close, state, chip, tag and badge, field, small text, icons by place and chat. Every text is a role (no raw type steps, no weight or bold on a role); DM Sans only through the DS font cascade; each app reaches the DS through one token layer.
- **Placement rules:** a fixed order per surface (screen, sheet, row, card, state); gaps by how related things are (4, 8, 12, 16, 24, 32; a gap inside a group is smaller than the gap between groups); leading alignment unless the surface leads with art; one focal point; actions by job (a decision step pins its action at the bottom, a content screen puts actions after what they act on, the top bar is for navigation only, with no text buttons); back leading, close trailing.
- **New tokens:** `spacing.layout.sheet-top` (24) and `spacing.layout.block-gap` (24); `size.layout.state-art` (160), `size.layout.state-text-width` (320), `size.layout.tag-height` (20) and `size.layout.field-height` (48).
- **New components:** *State* (Kind: Empty, Error, No internet, Permission × Size: Full, Inline), the one look for empty and error states; *Sheet close* (iOS, Android), the one close control for content sheets. The seven earlier empty and error sets stay as records of what the apps ship, tagged Retired by D23.
- **Fixed:** `text.role.appBarTitle` is the top bar title on both platforms (iOS sets it on the navigation bar, so bar titles are DM Sans). Section headers are `color.text.secondary` (the Settings group header was text/primary at 80%, which no token gives). Settings rows take the 24 row icon like every row.
- Not in this release: the orb (dark lime orb, Orb component, glyph contrast; D24) and the iOS 26 bar heights, which wait for a measurement.

## 2.5.0 (2026-12-18)

From the Figma export of 2026-12-18T09:25:17Z. A minor release: six tokens added, none removed or deprecated; Button and Sheet action lose the kinds the rule retires. 744 tokens, 62 text styles, 310 icons. Decision D22, approved by the owner on 18 Dec 2026.

- **The button kind follows the action's job, everywhere** (both brands, iOS and Android). Primary is the main action: one per screen, sheet, dialog or card that asks for an action, reversible confirmations and upsells included (log out, mute, turn off, Join). Outline is only the middle action of three. Tonal is an action on one row or card. Text is the way out (Not now, Cancel, Keep, Maybe later, help, links). Destructive is only for what can't be undone, with a Text Cancel under it.
- **Two actions are always Primary + Text**, never Outline (the owner's rule): Call myself under Let Equal call, Don't allow under Allow, Cancel under Save. Never two filled buttons in one stack; a sheet that asks for a choice always has a Text way out.
- **Order and layout:** stacked full width, Primary, then Outline, then Text centred; side by side only in native system dialogs. A one-line irreversible confirmation uses the native dialog (iOS `confirmationDialog`, Android `AlertDialog`); when the user needs to know what's lost, an Info sheet with Destructive and a Text Cancel.
- **Size by place:** Large 56 full width at the bottom of a screen and for every stacked sheet action; Regular 48 fit, centred, in content (empty and error states, custom dialogs); Small 44 fit in rows, cards and banners. Touch targets stay 44 pt (48 dp; Messages 48).
- **States and labels:** Default, Pressed, Disabled and Loading for every kind. Loading keeps the width and shows the progress verb ("Unmuting…"); Disabled only with a visible reason. Labels are outcome verbs in sentence case, 20 characters at most, no "!".
- **Button:** five kinds, Primary, Outline, Tonal, Text and Destructive. Outline (Messages) is now Outline, for both apps. Tonal takes Equal AI's 8% action wash through the new `color.component.button.tonal` and `color.component.button.on-tonal` (Messages keeps its neutral fill and `text.primary`). Removed: Primary subtle (use Tonal), Neutral (use Primary, or Text for a way out), Mini · 40 (use Small).
- **Sheet action · Equal AI:** Primary, Outline (was Secondary), Text and Destructive, all 56 tall. Primary gains Loading and Disabled (the §9 #34 draft, merged). Removed: Outlined (primary) and Outlined (error); use Primary for reversible actions and Destructive for ones that can't be undone.
- **Library examples follow the rule:** Choice sheet "Call myself" and Not on Equal "Call with Equal" are Text; the Delete chat and Revoke consent sheets get a Text Cancel; the Messages Mute sheet is Primary "Mute" + Text "Cancel", stacked; the Messages Load failed retry is Primary; the Share and Snooze error sheet actions are Large.
- In Figma, files that use the removed variants keep them until they accept the library update; then swap them as above.
- The apps change on their own schedule; the list per app is in the D22 proposal. Paywall and plan screens follow once monetization is final.

## 2.4.0 (2026-12-17)

From the Figma export of 2026-12-17T12:05:08Z. A minor release: two tokens added, six deprecated (removed in 3.0.0). 738 tokens, 62 text styles, 310 icons. Decision D21, approved by the owner on 17 Dec 2026.

- **One token per job.** Every colour family now has rules for what it may colour: areas take `bg/*`, `fill/*` or `button/*`; text and icons take `text/*`; edges take `stroke/*`; status takes `feedback/*`; a `component/*` token stays in its component; `brand/*` is for art and the call surfaces. Every semantic colour token says "Use for / Never for" in its description.
- **Surfaces stack by what they sit on.** The page is `color.bg.primary`; cards, settings groups and dialogs are `color.bg.surface` with a `color.stroke.subtle` edge; every bottom sheet, in both brands, is `color.bg.sheet`; controls on the page and anything inside a card or sheet is `color.bg.raised`; anything on that is `color.bg.elevated`.
- **Every raised or elevated layer has an edge**, in both themes: `color.stroke.medium` on controls (fields, search, chips, outline buttons, the composer), `color.stroke.subtle` on option cards and tiles.
- **New:** `color.bg.inverse` and `color.text.on-inverse`, for ink pills (Snackbar, Copied, the Neutral button, the voice pill).
- **Deprecated:** `color.component.sheet.opaque` (use `color.bg.sheet`; `color.component.sheet.plain` was already retired and goes the same way), `color.component.sheet-action.secondary` (use `color.bg.raised`), `color.component.field.edge` (use `color.stroke.medium`), `color.bg.nav-bottom` (use `color.bg.glass`), `color.state.chat-pressed` (use `color.fill.subtle`), `color.text.muted` (use `color.text.secondary`, or `color.text.placeholder` for disabled text).
- **What you'll see:** Messages sheets move to `color.bg.sheet` (dark #000000 becomes #1A1A1A); layers on sheets and controls on the page become `color.bg.raised` (dark #222222), the Messages composer field, the Equal bar field, the time pill on emoji-only messages and the date and system pills in a thread included, with `color.stroke.medium` edges; the Equal AI sheet secondary button is #222222 in dark; the skeleton is `color.component.skeleton.fill`; the progress track is `color.fill.medium`; empty and error descriptions are `color.text.secondary`; text faded by hand is solid; the Setting row title stays `color.text.primary`.
- **A new check** in `check_sync.py` fails the sync when an exported component breaks a rule (`scripts/colour_roles.py`). Exceptions sit in `scripts/colour_roles_allow.json`, each with a reason.
- The Color page, Surfaces & layering and the Token usage map are redrawn around the rules.

## 2.3.1 (2026-12-16)

From the Figma export of 2026-12-16T07:47:20Z. A patch: no token changed. 736 tokens, 62 text styles, 310 icons.

- **An icon on a button takes its label's colour** (both brands, both platforms), from the same token, in every kind and state: `color.text.on-action` on Primary, `color.text.on-danger` on Destructive, `color.component.sheet-action.on-destructive` on the Delete sheet action, `color.text.on-action-disabled` when disabled. The loading spinner does the same. The rule is on the Buttons and Bottom sheets pages and in the descriptions of `Button` and `Sheet action · Equal AI`.
- **The trash icon on Delete chat is white**, like its label. It was near-black on red in light. It was the only button in the system that broke the rule; the app already draws it this way.
- In Figma, don't pick the trash again in `Icon glyph` on a Sheet action: it's the default there, and picking it drops the colour. Only switch `Icon` on.

## 2.3.0 (2026-12-16)

Values are those of the Figma export of 2026-12-16T06:57:50Z. A minor version: two tokens added, nothing else changed. 736 tokens, 62 text styles, 310 icons.

- **The onboarding orb's two greens are tokens** (Messages extension), from the orb onboarding in the Messages app. `color.component.orb-onboarding.orb-lit` (#00B140 light, #1FD661 dark) is the lit side, the halo, the ripples and the sparks. `color.component.orb-onboarding.orb-deep` (#007A2C light, #00B140 dark) is the shaded side. The orb's gradient runs from the first to the second, (0.35, 0) to (0.62, 1); it is composed in code (`DSGradient.orb`).
- `orb-lit` is opaque. `color.component.ambient.glow` is the same greens at 8%: don't swap one for the other.
- Still not tokens: the onboarding's art colours (call tiles, confetti, voice tints, celebration) and its five motion curves.
- `apps/messages-ios` is refreshed from the app, so the check against the build now covers both colours.

## 2.2.2 (2026-12-16)

Values are those of the Figma export of 2026-12-16T05:43:31Z. A patch version: two components look different, with the same keys and variants; no token or icon changed. 734 tokens, 62 text styles, 310 icons.

- **The Equal AI chat never has a verified badge** (the owner's rule, for every version, brand, theme and platform). Chat row (Equal AI), `State=Assistant`, light and dark: the seal after the name is gone, so the name stands alone. It had been copied from the shipped app. The rule is in the Chat row (Equal AI) and Chat row descriptions and on Cards & banners. The icon `DSIcon.verified` stays in the library.
- **Saved contacts show a contact icon, not a tick** (the owner's rule). Contact avatar, `In contacts=true`, in all three sizes: SF Symbol `person.crop.circle.fill` on iOS, Material `account_circle` (Filled) on Android, in `color.text.action` on a `color.bg.surface` disc. The badge is 0.36 of the avatar (24 at most) and sits inside its frame, as `DSContactAvatarView` draws it. Chat row (Equal AI) and Green Card · Android show it through their avatar.
- App work needed: the Equal AI iOS app still draws the seal (`ConversationItemView`, when `callLog.isAssistant`). Its contact badge is already right.

## 2.2.1 (2026-12-15)

Values are those of the Figma export of 2026-12-15T08:49:45Z. A patch version: text only; no token value, component or icon changed. 734 tokens, 62 text styles, 310 icons.

- **Values quoted in text match the tokens again.** The 2.0.0 contrast fixes (D13) changed values but not the text that quotes them. Corrected: the descriptions of `palette.direct.field-edge-light` and `checkbox-edge-light` (#949494), `field-edge-dark` and `checkbox-edge-dark` (#666666), `palette.messages.avatar-green-ink-light` (#1F7945) and `avatar-orange-ink-light` (#A1551C), and `color.component.toast.error` (#C50000 in both themes, the destructive red; #FF0000 before 2.0.0). The Text field, Checkbox and Toast · Equal AI descriptions quote the same values. On the Color page 21 value cells and on the Token usage map 11 rows now show the live values (also `text.placeholder`, `fill.strong`, `feedback.error` dark, `component.suggestion-pill.fill`, `component.timeline.sender-caller` and `timestamp`).

## 2.2.0 (2026-12-15)

Values are those of the Figma export of 2026-12-15T08:34:35Z. A minor version: two component sets gain properties and one icon is added; no token changed. 734 tokens, 62 text styles, 310 icons.

- **AI actions lead with an emoji, not an icon** (decision D17, the owner's rule for now). Action chip and Suggestion chip get a text property `Emoji` and a boolean `Emoji lead` (on by default); `Icon` is now off by default. The emoji sits in the icon slot (14 in 18 on Equal AI, 13 in 16 on Messages), untinted, the same on iOS and Android, and is skipped by VoiceOver and TalkBack when the label says the same. One emoji per meaning: call back 📞, add to calendar 🗓️, mute 🔕, add to DND 🛑, update or add instruction ✏️, set reminder 🔔, reply on WhatsApp 💬. Row pill and Suggestion pill already used emoji. Everything else keeps SF Symbols on iOS and Material on Android. The Chat row (Equal AI) chips show 📞.
- **Added: DSIcon.block** (iOS SF Symbol `nosign`, Android Material `block`, Filled) for blocking a caller or adding them to DND outside AI actions; AI action chips use 🛑. The two drafts were promoted from Drafts · design review with the same keys. Closes RECONCILIATION §9 #33. Cover counts corrected to 310 icons and 734 variables.
- Also in this export, with no recorded reason: the Lock Screen · Dark stage behind the Live Activity on Call surfaces (308:117) is #BEBEBE instead of #1F1F1F, and the Green Card header frames no longer clip. Reason needed.

## 2.1.2 (2026-12-14)

Values are those of the Figma export of 2026-12-14T17:10:44Z. A patch: one component looks different, with the same key, variants and tokens. 734 tokens, 62 text styles.

- **Green Card · Android** now follows the Green Card frames in the EQAI Android file (Notification flow · v3, 2987:3994), which replace Green Card v2 as its source: a black card with a soft lime glow, the caller (avatar and name) and the Equal logo, one line from Equal fading into lime, and below it a black View in app footer. With actions adds one tinted lime pill with a lime key line and one grey pill. The live header (dot, status, timer) is gone.
- Kept from the DS where the frames differ: the contact avatar instead of a photo, and View in app in `labelLarge` (14) where the frame uses 13.

## 2.1.1 (2026-12-14)

Values are those of the Figma export of 2026-12-14T16:08:41Z. A patch: the two call-surface components look different, with the same keys, variants and tokens. 734 tokens, 62 text styles.

- **Live Activity · iOS** now looks like the cards on the EQAI iOS Notifications page: a timer chip with the call direction, a status line that fades into the brand colour, a tinted Join pill with a brand key line, a soft brand glow on the Lock Screen (light and dark), and the Equal mark in Compact and Minimal. Compact is drawn as one 230 × 36 pt pill.
- **Green Card · Android** now looks like Green Card v2 in the EQAI Android file: a frosted near-black shell with a soft lime glow, a glowing live dot, a glossy lime panel and 32 dp action chips.
- Kept from the DS where the product cards differ: the category avatar (iOS) and contact avatar (Android) instead of photos, the copy "Equal is on the call…" and the action Join (decision 47), and no 12 pt italic style for the expanded footer line.

## 2.1.0 (2026-12-14)

Values are those of the Figma export of 2026-12-14T15:44:43Z. A minor version: two components added, no token changed. 734 tokens, 62 text styles, 30 pages.

- New page **Call surfaces** (decision D15): what Equal shows outside the app while it handles a call.
- **Live Activity · iOS**: Apple's four presentations, Compact, Minimal, Expanded (Dynamic Island) and Lock Screen in light and dark. It follows Apple's Live Activity rules: the Dynamic Island is always black with the lime key line, only the Lock Screen view takes a background, there is at most one button, Join (decision 47: one verb for stepping into a call on every surface), and it is at most 160 pt tall. Drawn from the EQAI iOS file (Notifications, Live activity for Review).
- **Green Card · Android**: with actions (up to three, suggested from the call, one primary) or without. Black shell with a live header, a lime panel and a footer with the logo and View in app. It never replaces the system Answer and Decline. Drawn from the EQAI Android file (Notification flow · v3, Green Card v2).
- Both are bound to existing tokens and text styles; no token was added. The Core → Messages changelog page has a row for them, so its images and layers were taken again.

## 2.0.0 (2026-12-14)

Values are those of the Figma export of 2026-12-14T06:52:21Z. A major version because two tokens were removed. 734 tokens (719 before), 62 text styles, 509 components on 29 pages (496 on 28).

- Colours: 14 values changed to fix contrast, among them placeholder text, the strong fill, dark-mode error, field and checkbox edges, the green and orange avatar ink in Messages, the error toast and two chat-timeline greys.
- 17 new tokens: five colour primitives behind the contrast fixes (placeholder light and dark, dark-mode error, black at 43% and white at 34%), the size, weight and line height of the card-label type role, and nine web tokens for breakpoints, content width and the two display sizes.
- Removed: the red avatar tone, `color.component.avatar-tone.red.*` (`.ground` and `.ink`), and its two rows on the Color page.
- Deprecated: `color.button.secondary`. It will be removed in the next major version.
- Text styles: the sheet title is now SemiBold; the card label is bound to its new type tokens; the button label's weight now comes from the brand (Bold in Equal AI, SemiBold in Messages). A text style's family and weight may now differ by brand: its token refers to the bound token, and `dist/tokens.json` lists the other brand's values under `brands` (see `TOKENS.md`).
- Icons: seven new Android icons (exclamation mark in a circle, thumbs up and down with filled versions, phone down, filled star) and a redrawn Android "done all". 308 icons now.
- Components: the Verified seal is gone and the Skeleton row's avatar is 60 pt. A new Drafts group page (`Drafts · design review`) holds draft components for design review (three sets and four single components, all marked `[DRAFT]`); it has no documentation frame, so the site does not show it or list its drafts in search.
- Descriptions and the text on most documentation pages were updated, so every page's images and layers were taken again.

## 1.1.1 (2026-12-12)

- The sample person's name in the text-field, typography and chat-timeline examples is now a made-up one ("Karan Mehta"), in Figma and here. No token or component changed.
- `ingest.py docs` can retake the images of named pages only.

## 1.1.0 (2026-12-12)

- The layers of every documentation section are now part of the export (`figma/snapshot/layers/`). The website draws the documentation live from them with the tokens; it no longer shows pictures of Figma.
- Every Figma variable shows its token name in Dev Mode (Web code syntax). A check fails if Figma and the repository disagree.

## 1.0.0 (2026-12-12)

The repository now follows the W3C Design Tokens format.

- Tokens are in `tokens/` as W3C design token files, in four sets (core, brand, theme, platform) combined by `tokens/equal.resolver.json`.
- Every token has one platform-neutral name, such as `color.bg.surface`. Earlier keys such as `Color/bg/surface` are gone.
- New outputs: Swift for iOS, resource XML for Android, CSS, and flat JSON, for each brand.
- "Product" is now called "brand" (`equal-ai`, `messages`).
- iOS and Android share every token. Only the `platform` set differs between them.
- `SCHEMA.md` and `AUDIT.md` are replaced by `TOKENS.md` and `STATUS.md`. `build/messages-ios` moved to `apps/messages-ios`.

Values are those of the Figma export of 2026-12-11T13:31:36Z.

## 0.3.0 (2026-12-11)

- In Figma: origin tags added to 188 variables; the two Outlined variants of Sheet action restored.

## 0.2.0 (2026-12-11)

- Units on every number, exact alpha on every colour, resolved values for every combination.
- Schema, reference, asset and manifest checks.

## 0.1.0 (2026-12-11)

- First export of the Figma file: tokens, components, icons, illustrations and the website.
