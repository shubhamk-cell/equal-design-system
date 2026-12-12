# SettingsCard

A card of rows under a section header: the profile page and every settings screen.

**Equalizer contract:** `equal_section_header`, `card`, `equal_list_row` and `switch_row` (rows, surfaces and states).

## Fields

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `header` | Text | none | The uppercased label above the card |
| `rows` | list | required | Each: icon, title, optional detail, trailing |
| `trailing` | chevron, toggle, value, none | chevron | What the row ends with |
| `destructive` | Bool | false | Turns the row's icon red |

## Parts and tokens

| Part | Token |
| --- | --- |
| Section header | `text-secondary`, `sectionHeader` (15/20 semibold, uppercased), on the screen margin; `layout-section-spacing` (32) above, `layout-section-header-gap` (12) below |
| Card | `background-surface`, `radius-role-card` (16), a `stroke-subtle` edge, no shadow |
| Row | `layout-card-padding` (16) either side, `layout-row-padding` (12) above and below, at least 56 tall |
| Icon | `text-primary`, `icon-large` (24), `layout-row-gap` (12) to the text; `feedback-error` on a destructive row |
| Title | `text-primary`, `rowTitle` (15/20 semibold) |
| Detail | `text-secondary`, `rowDetail` (12/16), `layout-row-text-gap` (4) under the title |
| Trailing | A chevron in `text-secondary`, a Toggle, or a value in `text-secondary` |
| Divider | `stroke-medium` at `stroke-width-divider`, inset 16 on both sides, on every row but the first |

## Rules

- Group related rows in one card; start a new card with its own header for a new subject.
- A destructive row keeps its words in ink and turns only its icon red.
- A description above the cards is plain text in `text-secondary`. No artwork.

## Accessibility

Each row is one button reading title, detail and state. Rows are at least 56 tall.

## Source

Static rendition, hand-written from `Features/You/YouUi.swift` (YouCard, YouRow, YouSectionTitle, YouRowDivider). Squares stand in for icons.
