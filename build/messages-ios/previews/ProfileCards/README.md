# ProfileCards

The three feature cards on the profile: Equal on calls, Your plan, Equal noticed.

**Equalizer contract:** none. These are native cards of this build.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `calls: on` | Bool | true | Off shows Paused, a plain edge and no glow |
| `action` | Text | Manage / Change plan / See plans | The card's last line, with a caret, so it reads as tappable |
| `plan: name, renews` | Text | required |  |
| `noticed: words, source, kind` | Text | required | What Equal noticed and where it got it |

## Parts and tokens

| Card | Part | Token |
| --- | --- | --- |
| Equal on calls | Ground | `background-surface` with a soft `fill-brand-medium` glow in the top right corner |
| Equal on calls | Edge | A gradient of `button-primary`, a faint pass of it, `brand-green`, `button-primary` |
| Equal on calls | State pill | `component-suggestion-pill-fill` with `text-action` and a `feedback-success` dot; `background-fill` with `text-secondary` when paused |
| Equal on calls, paused | Ground and edge | `background-surface`, a `stroke-subtle` edge, no glow |
| Your plan | Ground | `component-plan-card-tint` to the surface and back |
| Your plan | Edge | A foil of `component-plan-card-gold-deep`, `-gold-pale`, `-gold` |
| Your plan | Renews | `helper` in `text-secondary`, under the name |
| Every card | Action | `status` (13/18 semibold) with a caret: `text-action` on Equal on calls and the free plan, `component-plan-card-gold-text` on Pro |
| Your plan | Sheen | `component-plan-card-sheen`, a band of light that crosses every six seconds |
| Your plan, free | All of it | `background-surface` with a `stroke-subtle` edge; the mark on `background-elevated`; "See plans" in `text-action`. No gold, badge or sheen |
| Equal noticed | Ground | `background-surface` with a `stroke-subtle` edge and three soft blooms |
| Equal noticed | Words | `text-primary`, `body`; the source in `caption`, `text-secondary` |
| Equal noticed | Actions | Remember and a round dismiss on `background-surface` with a `stroke-subtle` edge, 36 tall |
| All three | Shape | `radius-role-card` (16), `layout-card-padding` (16), no shadow |

## Rules

- These are the only cards that stand apart from the settings rows. None has a shadow under it.
- Equal on calls and Your plan sit side by side and open their settings on tap.
- Equal noticed cards are 320 wide and all one height, in a sideways carousel.
- The sheen holds still under Reduce Motion.

## Accessibility

Each of the first two cards is one button reading its title and state. Remember and dismiss are separate buttons.

## Source

Static rendition, hand-written from `Features/You/ProfileHubCards.swift`. Equal's glyph, the plan's rings, the sheen and the bloom hues are not drawn here.
