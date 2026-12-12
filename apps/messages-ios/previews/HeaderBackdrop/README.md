# HeaderBackdrop

The quiet picture behind the top of the chat list.

**Equalizer contract:** none. The ambient picture is new in this build; the weather header exists only in the app.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `weather shown` | Bool | follows location | True: a sky. False: the ambient picture |
| `kind` | clear, sunny, breezy, cloudy, rain, night | follows the weather | Sky only |

## Parts and tokens

| Part | Token | Strength |
| --- | --- | --- |
| Wash | `component-ambient-wash` | green at 2% |
| Glows, two | `component-ambient-glow` | green at 8%, soft edged |
| Cool glow | `component-ambient-glow-cool` | teal at 4% |
| Sky (weather shown) | `component-weather-*` | per kind |
| Fade | none | to nothing at the bottom of the filter chips, on an eased curve |

The glows drift side to side over a minute or two and swell very slightly.

## Rules

- Everything here is very faint, on purpose: if you notice it before the logo, it is too strong.
- It sits behind the list's rows and scrolls away with them.
- With the weather shown: a blue wash with a soft sun when clear, gold when breezy, grey when cloudy, thin rain when raining, indigo with a crescent at night.

## Accessibility

Decoration: hidden from VoiceOver, never takes a touch, and holds still under Reduce Motion.

## Source

Static rendition of the ambient picture, hand-written from `Features/Chats/WeatherSky.swift`. The logo is plain text here, not the wordmark, and nothing moves.
