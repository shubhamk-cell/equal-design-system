# Profile, settings and sheets

Everything on the You tab and the flows that start from it.

## The profile

Two layouts, both built from the same parts:

- **One page.** Your photo and name, the two feature cards, what Equal noticed, then every settings group down the page.
- **Profile and Settings apart.** The profile keeps only what is about you: the header, the feature cards, About you. A gear at the top right opens Settings as its own page, with search and every group.

Parts, in order:

1. **Header.** Your photo (80), name and number; QR and, in the second layout, the gear at the top right as round icon buttons.
2. **Feature cards** (see ProfileCards): Equal on calls and Your plan side by side, then Equal noticed as a sideways carousel. None has a shadow.
3. **Settings groups** (see SettingsCard): an uppercased section header, then a card of rows. 32 between groups, 12 from a header to its card.

## A settings screen

- The page is `background-primary`; cards are `background-surface` with a `stroke-subtle` edge and 16 corners.
- A row has a 24 icon in `text-primary`, a `rowTitle`, an optional `rowDetail`, and at its end a chevron (goes somewhere), a Toggle (switches something) or a value.
- A description above the cards is plain text in `text-secondary`. No artwork.
- A destructive row keeps its words in ink; only its icon is `feedback-error`.

**Account & Data** follows this exactly: a line on what is stored, a card for your data (Privacy Policy, AI Data Sharing), a card for leaving (Logout, Delete Account).

## Sheets

One decision or one short flow, without leaving the screen. See Sheet for the anatomy; the rules:

- One handle. One primary or danger Button. A text Button as the way out.
- A flow stays in one sheet. The sheet is as tall as the step it shows, up to 90% of the screen, and changes height between steps.
- The step's icon sits on a 48 disc at the top left; "Step 2 of 3" is opposite it.
- Picking several short options is a wrapping row of filter Chips. A picked chip is the grey fill with no tick.
- Anything a person must agree to is a confirmation: a checkbox and its sentence in `caption`, inside a rounded outline, directly above the button it unlocks.
- Danger red is for the button that deletes, and for that flow's icon. Nothing else in the sheet turns red.

**Leaving flows.** Logout, Delete Account and turning off AI Data Sharing share their last steps: remove call forwarding ("One last step before you go"), a two-step progress, then done, or a failure state with Try Now and Email Support.

## Experts and Connectors

Two separate pages (see ExpertsAndConnectors). Experts is who works for you: a grid of equal tiles with a face, what the expert is for, a short line and a Chat button. Connectors is the apps they may use: rows grouped into Connected and Not connected, with a Connect pill or a tick.

No green status lines on expert cards. Green on these pages is the Connected tick only.

## The profile on its own, and the free plan (11 Dec 2026)

When Settings are on their own page, the profile also shows **Your life, recapped** (photo moments in a carousel), **Food you love** (two columns of dish photos) and **People** (rows led by a face), after Places and Your documents. Photo tiles use `radius-role-tile` (20) with white words over a black scrim (`component-media-content`, `component-media-ground`); a moment is 280 × 200 and a dish tile is 120 tall.

Someone who has not subscribed sees the plan card as a plain surface card: Equal's mark on an elevated disc, "Free plan", and "See plans" in the action green. No gold, no PRO badge, no sheen.

The two cards under Your Equal each end in their action with a caret, so they read as tappable: "Manage" on Equal on calls, "Change plan" on Pro, "See plans" on the free plan.

The blurred photo behind your picture fades into the page on an eased curve (`gradient-soft-fade`: solid for the first 20% of the cover, then a smoothstep to nothing), not a straight ramp, so no line shows where it ends. It runs on behind your picture to its bottom edge, so it is still fading at the picture's middle.
