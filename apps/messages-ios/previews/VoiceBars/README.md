# VoiceBars

The two voice-first keyboards: Equal's bar in Messages, and the Equal AI core app's assistant composer.

**Equalizer contract:** none added. Main has `voice_hero`, `composer_circle` and `equal_voice_button`; this build does not change their structure.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `state (Equal bar)` | voice first, typing · empty, typing · text, listening | voice first | What the bar shows |
| `mode (Assistant composer)` | voice, text | set by the host | Which layout |
| `state (Assistant composer)` | idle, sending, held, held · cancel, locked; empty, typing | idle | Voice capture, or whether text is typed |

## Equal bar · voice first (Messages)

The bar at the bottom of every Equal sheet (home and inside a chat). `VoiceFirstComposer` with `flavor: .equal`.

| Part | Token |
| --- | --- |
| + and keyboard | 44 disc in a 48 target, `background-surface`, 1 `stroke-subtle`, icon 20 in `text-primary` |
| Voice note pill | 52 high, `button-primary` at `opacity-soft` (16%), label `button` type in `text-action` |
| Field | 44 capsule, `background-surface`, 1 `stroke-subtle`, 16 inside, `body` type, `text-placeholder` when empty |
| Mic or send | flat 44 disc in `button-primary`, icon 20 in `text-on-action` |
| Stop | 44 neutral glass disc (`background-elevated`, 1 `stroke-subtle`), icon in `button-danger` |

Controls are 8 apart. On iOS 26 the discs and pill are Liquid Glass; drawn flat here.

## Assistant composer (Equal AI core)

`AssistantComposer` with `SendVoiceNoteBar`. Every control is 52 high, 12 apart.

| Part | Token |
| --- | --- |
| Keyboard disc | `background-raised`, `elevation-level1`, icon 20 in `text-secondary` |
| Send voice note pill, orb, send disc | gradient (feature colour, raw), `elevation-level1`, content in `background-surface` |
| Held pill, recording pill | `background-surface`, 1 edge of `button-primary` at `opacity-disabled` |
| Waveform | bars 2.5 wide, 2 apart, up to 30 high, `button-primary` |
| Field | `background-raised`, 1 `stroke-medium`, `elevation-level2`, 20 inside |
| Cancel | red feature colour (raw): edge at `opacity-muted`, hint, caption and waveform |

Gradient: #A3EA56, #8BD954 at 0.288, #4FAE4F; dark #00B140, #36C739, #BAFF29. Cancel red: #D22F27; dark #FF6B5E.

## Behaviour

- Equal bar: Voice note listens and shows the words in the field. Stopping sends what was heard and puts the bar back to voice first. If you were typing first, it stays the field. Return sends.
- Assistant composer: the mic and the keyboard disc switch modes on one spring (the orb stretches into the pill, the field shrinks into the disc). Hold the pill to record, slide left to cancel, or lock to review.

## Figma

Unified DS file, Inputs & composer page: `Equal bar · voice first (Messages)` (224:520) and `Assistant composer` (31:162).

## Source

Static rendition, hand-written from `Features/Chats/VoiceComposer.swift` (Messages, checked against the build) and the core app's `AssistantComposer.swift` and `SendVoiceNoteBar.swift` (checked against code only).
