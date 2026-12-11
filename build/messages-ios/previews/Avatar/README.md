# Avatar

A person, an expert, a group or Equal as a circle.

**Equalizer contract:** `person_avatar`, `expert_avatar`, `group_avatar_cluster` and `equal_avatar` (controls and identity). An expert's face carries no badge (the seal was removed on 11 Dec 2026).

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `name` | Text | required | Picks the initials and the tint |
| `size` | xxs, xs, small, medium, list, large, xl | list | 20, 24, 32, 40, 52, 64, 96 |
| `photo` | Image | none | Fills the circle when there is one |

## Sizes

| Token | Size | Where |
| --- | --- | --- |
| `avatar-xxs` | 20 | Equal's mark beside its own messages |
| `avatar-xs` | 24 | Faces in a line (read by, source lines) |
| `avatar-small` | 32 | The sender beside a group message |
| `avatar-medium` | 40 | Rows, the chat header |
| `avatar-list` | 52 | Lists of people |
| `avatar-chat-list` | 60 | A chat list row; `avatar-chat-list-compact` (50) while its pills are scrolled |
| `avatar-large` | 64 | Large faces |
| `avatar-profile` | 80 | Your photo on the profile |
| `avatar-xl` | 96 | Profile and group info heroes |

## Parts and tokens

| Part | Token |
| --- | --- |
| Ground | A circle. The photo, or one of six tones picked from the name: `component-avatar-tone-<hue>-ground`. Red is for a likely-spam caller only |
| Initials | Bold at 36% of the face, in `component-avatar-tone-<hue>-ink` |
| Group | Faces at about 58%, 44% and 36% of the box, each with a 2 ring of the page colour, no overlap; "+N" in `micro` when there are more |
| Equal | Equal's mark on `button-primary` |

## Rules

- A face is always a circle, in both looks.
- A group shows its most recently active people; whoever is typing moves to the biggest slot. A group with its own picture shows that instead.
- An agent (an expert) has no verified badge: no seal on the face and no tick after the name.

## Accessibility

Role image, labelled by the name. Decorative when the name is right beside it.

## Source

Static rendition, hand-written from `DesignSystem/Avatars.swift`. Equal's glyph is not drawn here.
