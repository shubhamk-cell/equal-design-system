# Composer

The bar at the bottom of a chat.

**Equalizer contract:** `chat_composer_bar` with `composer_circle` (composer, chat list and nav). The contract also covers holding, locked, recording and review, which are not drawn here.

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `hint` | Text | required | The placeholder ("Message Maa") |
| `value` | Text | empty | What has been typed |
| `stage` | resting, typing, holding, locked, recording, review | resting | Typing swaps the mic for send |
| `action` | mic, send, save edit | mic | The round green button |

## Parts and tokens

| Part | Token |
| --- | --- |
| Attach | A 40 disc on `background-raised` with a `stroke-medium` edge; plus at `icon-large` (24) in `text-primary` |
| Field | A full capsule, `control-height-regular` (48), `background-raised` with a `stroke-medium` edge |
| Placeholder | `text-placeholder`, `body` (17/22) |
| Typed text | `text-primary`, `body` |
| Tools in the field | Sticker, pay, camera at `icon-large` (24) in `text-primary`, only while the field is empty |
| Mic or send | A 40 disc in `button-primary` with a `text-on-action` glyph |

## Rules

- The round button is the mic while the field is empty and send once there is text. Holding the mic records a voice note.
- Brand green stays on this button in both looks.
- Under the chat sits Equal's strip: Equal's mark and up to two suggestion Chips. Pulling the mark up brings Equal's sheet over the chat, with one handle.

## Accessibility

The field is a text box labelled by its hint. Each round button has a spoken name (Attach, Record voice note, Send).

## Source

Static rendition, hand-written from `Features/Equal/Evolve/BarV3.swift` and `Features/Chats/VoiceComposer.swift`.
