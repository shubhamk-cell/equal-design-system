# Button, Chip, SuggestionPill, Badge, StatusTicks, Avatar, ChatRow, HeaderBackdrop, MessageBubble

def btn(cls, label, extra=''):
    return f'<button class="eq-btn {cls}" {extra}>{label}</button>'

SPIN = '<span class="spin"></span>'
C3['Button'] = dict(group='Actions', css=BTNCSS + '''
  .spin { width: 16px; height: 16px; border-radius: 50%; border: 2px solid currentColor; border-right-color: transparent; display: inline-block; }
''', body='\n'.join([
    grid('Variants', [
        cell('primary', btn('primary', 'Continue'), 'button-primary'),
        cell('neutral', btn('neutral', 'Continue'), 'text-primary'),
        cell('tonal', btn('tonal', 'Dial'), 'background-fill'),
        cell('outline', btn('outline', 'Email Support'), 'background-surface + stroke-medium'),
        cell('text', btn('textb', 'Not now'), 'no fill'),
        cell('danger', btn('danger', 'Delete'), 'button-danger'),
    ]),
    grid('States', [
        cell('enabled', btn('primary', 'Proceed')),
        cell('disabled', btn('disabled', 'Proceed', 'disabled'), 'button-disabled'),
        cell('loading', btn('primary', SPIN + '<span style="visibility:hidden;width:0">.</span>', 'style="min-width:104px"'), 'spinner in the label colour'),
    ], hint='shown on primary'),
    grid('Sizes', [
        cell('small', btn('primary small', 'Label'), '44 tall, 16 either side'),
        cell('regular', btn('primary', 'Label'), '48 tall, 20 either side'),
        cell('large', btn('primary large', 'Label'), '56 tall, 24 either side'),
    ]),
    anatomy(f'<button class="eq-btn primary large {p(1)}"><span class="{p(2, "pr")}">Confirm &amp; Logout</span></button>', [
        ('Container', ['c:button-primary', 'radius-full = capsule', 'control-height-regular = 48', 'space-comfortable = 20 either side']),
        ('Label', ['c:text-on-action', '15/20 semibold; 17/22 on large']),
    ]),
]), readme=readme('Button', 'The one button: a full capsule in six variants and three sizes.',
    '`equal_button` (controls and identity). Its `secondary` variant is `outline` here and `destructive` is `danger`.',
    [('label', 'Text', 'required', 'What the button does, in one to three words'),
     ('variant', 'primary, neutral, tonal, outline, text, danger', 'outline', 'How loud it is'),
     ('size', 'small, regular, large', 'regular', '44, 48 or 56 tall'),
     ('enabled', 'Bool', 'true', 'Off: `button-disabled` with `text-on-action-disabled`'),
     ('loading', 'Bool', 'false', 'Replaces the label with a spinner; the width does not change'),
     ('full width', 'Bool', 'false', 'Fills its container, as at the bottom of a sheet')],
    [('Parts and tokens', '''
| Part | Variant | Token |
| --- | --- | --- |
| Container | primary | `button-primary` |
| Container | neutral | `text-primary` |
| Container | tonal | `background-fill` |
| Container | outline | `background-surface` with a `stroke-medium` edge |
| Container | text | none |
| Container | danger | `button-danger` |
| Container | any filled, disabled | `button-disabled` |
| Label | primary | `text-on-action` |
| Label | neutral | `background-surface` |
| Label | tonal, outline, text | `text-primary` |
| Label | danger | `text-on-danger` |
| Label | disabled | `text-on-action-disabled` |
| Shape | all | `radius-full` |
| Height | small, regular, large | `control-height-medium` (44), `control-height-regular` (48), `control-height-large` (56) |
| Padding | small, regular, large | `space-medium` (16), `space-comfortable` (20), `space-large` (24) |

The label is 15/20 semibold; 17/22 on large.'''),
     ('Rules', '''
- A screen or sheet has at most one primary button. The way out beside it is a text button ("No, I want to stay").
- Danger is only for the action that deletes or cannot be undone.
- In dark the primary button is the bright green with a black label, and danger is a lighter red with a black label.'''),
     ('Accessibility', 'Role button, labelled by its label. Every size takes touches in at least 48. The label scales with Dynamic Type.')],
    'Static rendition, hand-written from `DesignSystem/Buttons.swift`.'))

def chip(cls, label):
    return f'<span class="eq-chip {cls}">{label}</span>'

C3['Chip'] = dict(group='Actions', css=CHIPCSS, body='\n'.join([
    grid('Filter', [
        cell('unselected', chip('filter', 'Family'), 'stroke-medium edge'),
        cell('selected', chip('filter on', 'Family'), 'background-fill, no edge, no tick'),
    ], hint='kind: filter'),
    grid('Suggestion', [
        cell('neutral', chip('sugg', 'Send dates'), 'background-surface'),
        cell('suggested', chip('sugg suggested', 'Book table'), 'fill-brand-tint'),
        cell('highlight', chip('sugg highlight', 'Remind me'), 'text-action edge'),
        cell('commit', chip('sugg commit', 'Pay ₹920'), 'button-primary'),
    ], hint='kind: suggestion, by emphasis'),
    grid('Wrapping', [cell('a row of filter chips wraps onto the next line', '<div style="display:flex;flex-wrap:wrap;gap:var(--space-compact) var(--space-small)">' + chip('filter on', 'Found a better option') + chip('filter', 'Privacy concerns') + chip('filter on', 'No longer need this service') + chip('filter', 'Other') + '</div>', 'space-small across, space-compact down', 'start')], 'one'),
    anatomy(f'<span class="eq-chip filter {p(1)}" style="height:var(--control-height-small)"><span class="{p(2, "pr")}">Privacy concerns</span></span>', [
        ('Container', ['c:stroke-medium', 'c:background-fill', 'radius-full = capsule', 'control-height-small = 32', 'space-compact = 12 either side']),
        ('Label', ['c:text-primary', '15/20 semibold (filter); regular (suggestion)']),
    ]),
]), readme=readme('Chip', 'A full capsule that narrows a list, picks an option or offers a next step.',
    '`equal_chip` (controls and identity). `highlight` is an emphasis added in this build.',
    [('label', 'Text', 'required', 'One or two words'),
     ('kind', 'filter, suggestion', 'suggestion', 'Filter narrows or picks; suggestion offers a next step'),
     ('emphasis', 'neutral, suggested, highlight, commit', 'neutral', 'Suggestion chips only'),
     ('selected', 'Bool', 'false', 'Filter chips only'),
     ('enabled', 'Bool', 'true', '')],
    [('Parts and tokens', '''
| Part | State | Token |
| --- | --- | --- |
| Container | filter, unselected | no fill, `stroke-medium` edge |
| Container | filter, selected | `background-fill`, no edge |
| Container | suggestion, neutral | `background-surface`, `stroke-medium` edge |
| Container | suggestion, suggested | `fill-brand-tint`, `fill-brand-medium` edge |
| Container | suggestion, highlight | `background-surface`, `text-action` edge |
| Container | suggestion, commit | `button-primary` |
| Label | filter; neutral | `text-primary` |
| Label | suggested, highlight | `text-action` |
| Label | commit | `text-on-action` |
| Shape | all | `radius-full` |
| Height | filter / suggestion | `control-height-small` (32) / `control-height-medium` (44) |
| Padding | filter / suggestion | `space-compact` (12) / `space-medium` (16) |

Filter labels are 15/20 semibold; suggestion labels are 15/20 regular.'''),
     ('Rules', '''
- Selection never adds a tick and never turns green.
- Any number of filter chips may be picked where the question allows it (the reasons on Delete Account).
- At most one chip on screen is not neutral.'''),
     ('Accessibility', 'Role button; a filter chip also reads "selected". A 32 chip still takes touches in 44.')],
    'Static rendition, hand-written from `DesignSystem/Chips.swift`.'))

C3['SuggestionPill'] = dict(group='Actions', css=PILLCSS, body='\n'.join([
    grid('Variants', [
        cell('label', '<span class="pill">Send dates</span>'),
        cell('label and detail', '<span class="pill">Pay <span class="detail">· ₹920</span></span>', 'detail at 80%'),
    ], 'two'),
    grid('In a row', [cell('under a chat row, scrolling sideways', '<div style="display:flex;gap:var(--space-small);overflow:hidden"><span class="pill">Recharge Maa ₹349</span><span class="pill">Pay Airtel ₹999</span><span class="pill">Remind me to call</span></div>', 'space-small = 8 between', 'start')], 'one'),
    anatomy(f'<span class="pill {p(1)}"><span class="{p(2, "pb")}">Pay</span> <span class="detail {p(3, "pr")}">· ₹920</span></span>', [
        ('Container', ['c:component-suggestion-pill-fill', 'radius-role-pill = 12, squircle', 'pill-height = 36', 'space-optical14 = 14 either side']),
        ('Label', ['c:component-suggestion-pill-label', '15/20 medium']),
        ('Detail', ['c:component-suggestion-pill-label', '15/20 regular at opacity-pressed = 80%']),
    ]),
]), readme=readme('SuggestionPill', 'The action pills under a chat row: what Equal can do in that chat.',
    '`suggestion_pill`, size `list` (composer, chat list and nav).',
    [('label', 'Text', 'required', 'The action, in a few words'),
     ('detail', 'Text', 'none', 'An amount or time after the label'),
     ('on tap', 'Route', 'required', 'What it starts')],
    [('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Container | `component-suggestion-pill-fill`, `radius-role-pill` (12, continuous), `pill-height` (36), `space-optical14` (14) either side |
| Label | `component-suggestion-pill-label`, 15/20 medium |
| Detail | the label colour at `opacity-pressed` (80%), 15/20 regular |
| Gap between pills | `space-small` (8) |'''),
     ('Rules', '''
- Only under a chat row. Elsewhere use a suggestion Chip.
- At most three chats show pills at once.
- The fill is a muted pale green in light and a muted dark green in dark, on purpose: a pure tint with the bright action green read as fluorescent.'''),
     ('Accessibility', 'Role button, labelled by the label and detail. The row scrolls sideways; each pill takes touches in 44.')],
    'Static rendition, hand-written from `Features/Chats/ChatsTab.swift` (RowPill).'))

C3['Badge'] = dict(group='Status', css=BADGECSS + '''
  .pane[data-theme="dark"] .dot { background: var(--fill-brand-medium); }
''', body='\n'.join([
    grid('Tones', [
        cell('action', '<span class="badge action">2</span>', 'unread on a chat row'),
        cell('danger', '<span class="badge dangerb">24</span>', 'unread on the tab bar'),
        cell('neutral', '<span class="badge quiet">7</span>', 'a quiet count'),
    ]),
    grid('Forms', [
        cell('one digit', '<span class="badge action">2</span>', 'at least 20 by 20'),
        cell('two digits', '<span class="badge action">24</span>', '6 either side'),
        cell('capped', '<span class="badge action">99+</span>', '99+ at most'),
        cell('dot', '<span class="dot"></span>', "12, the action tone's fill"),
        cell('label', '<span class="lbl">Muted</span>', 'outlined'),
    ]),
    anatomy(f'<span class="badge action {p(1)}" style="min-width:60px;height:60px;padding:0 18px;font-size:33px;line-height:39px"><span class="{p(2, "pr")}">24</span></span>', [
        ('Container', ['c:button-primary', 'c:fill-brand-medium', 'radius-full = capsule', 'min 20 by 20, 6 either side']),
        ('Count', ['c:text-on-action', 'c:text-action', 'micro = 11/13, tabular digits']),
    ], title='Anatomy, drawn at three times its size'),
]), readme=readme('Badge', 'A count, a dot or a short label.',
    '`badge` (controls and identity).',
    [('count', 'Int', 'none', 'Shown as 99+ past 99'),
     ('tone', 'action, danger, neutral', 'action', 'Where it is and how loud'),
     ('label', 'Text', 'none', 'A short word in place of a count')],
    [('Parts and tokens', '''
| Part | Tone | Light | Dark |
| --- | --- | --- | --- |
| Container | action | `button-primary` | `fill-brand-medium` |
| Count | action | `text-on-action` | `text-action` |
| Container | danger | `button-danger` | `button-danger` |
| Count | danger | `text-on-danger` | `text-on-danger` |
| Container | neutral | `background-fill` | `background-fill` |
| Count | neutral | `text-primary` | `text-primary` |
| Dot | action | `button-primary`, 12 | `fill-brand-medium`, 12 |
| Label | | `text-secondary` in `micro`, a `stroke-medium` hairline edge | the same |

The count is the `micro` role (11/13) with tabular digits, in a capsule at least 20 by 20 with 6 either side.'''),
     ('Rules', '''
- In dark the unread count on a chat row is a tinted capsule with green digits: a solid bright green count shouted beside Equal's mark.
- The dot is for a chat marked unread with nothing new in it.'''),
     ('Accessibility', 'Read as "N unread". Never the only sign of state: the row also says it.')],
    'Static rendition, hand-written from `DesignSystem/Theme.swift` (EqualBadge).'))

C3['StatusTicks'] = dict(group='Status', css=TICKCSS + '''
  .clock { width: 14px; height: 14px; border-radius: 50%; box-sizing: border-box; border: 1.5px solid var(--text-secondary); position: relative; flex: none; display: inline-block; }
  .clock::after { content: ""; position: absolute; left: 5px; top: 2.5px; width: 3px; height: 4px; border-left: 1.5px solid var(--text-secondary); border-bottom: 1.5px solid var(--text-secondary); box-sizing: border-box; }
  .fail { width: 14px; height: 14px; border-radius: 50%; box-sizing: border-box; border: 1.5px solid var(--feedback-error); color: var(--feedback-error); display: inline-grid; place-items: center; font: 700 9px/1 var(--font-sans); flex: none; }
  .ctx { display: inline-flex; align-items: center; gap: var(--space-xs); font: 400 12px/16px var(--font-sans); color: var(--text-secondary); }
  .ctx.list { font: 500 15px/20px var(--font-sans); }
  .big { transform: scale(1.25); margin: 0 2px; }
''', body='\n'.join([
    grid('States', [
        cell('sending', '<span class="clock"></span>', 'text-secondary'),
        cell('sent', ticks('', False), 'text-secondary'),
        cell('delivered', ticks(''), 'text-secondary'),
        cell('read', ticks('read'), 'chat-bubble-tick-read'),
        cell("read, Equal's own look", ticks('read own'), 'text-action'),
        cell('failed', '<span class="fail">!</span>', 'feedback-error'),
    ]),
    grid('Sizes', [
        cell('in a bubble', f'<span class="ctx">4:42 PM {ticks("")}</span>', '16 box, on the time\'s baseline'),
        cell('in the chat list', f'<span class="ctx list"><span class="big">{ticks("")}</span> On my way</span>', '20 box, before the preview'),
    ], 'two'),
]), readme=readme('StatusTicks', 'What happened to a message you sent, beside its time.',
    '`read_ticks` (thread).',
    [('state', 'sending, sent, delivered, read, failed', 'required', 'Queued messages show as sending'),
     ('on bubble', 'Bool', 'true', '16 in a bubble; 20 in the chat list')],
    [('States and tokens', '''
| State | Glyph | Token |
| --- | --- | --- |
| Sending, queued | A clock | `text-secondary` |
| Sent | One tick | `text-secondary` |
| Delivered | Two ticks | `text-secondary` |
| Read | Two ticks | `component-chat-bubble-tick-read` (blue); `text-action` (green) in Equal's own look |
| Failed | A ring with "!" | `feedback-error` |'''),
     ('Rules', '''
- Status is always ticks. Dots and faces were both tried in their place and dropped as unclear.
- On a picture the glyph is white. Your voice note's ticks stay grey until it has been played.'''),
     ('Accessibility', 'Read as its state ("Delivered", "Read"). Read and delivered differ in colour only, so the spoken label carries it.')],
    'Static rendition, hand-written from `Features/Chats/MessageViews.swift` (Ticks, StatusGlyph).'))

C3['Avatar'] = dict(group='People', css=AVCSS + '''
  .cluster { position: relative; width: 60px; height: 60px; display: inline-block; }
  .cluster .av { position: absolute; box-shadow: 0 0 0 2px var(--background-primary); }
''', body='\n'.join([
    grid('Sizes', [
        cell('20', av(20, 'M'), 'avatar-xxs'), cell('24', av(24, 'M', 'blue'), 'avatar-xs'),
        cell('32', av(32, 'GS', 'teal'), 'avatar-small'), cell('40', av(40, 'KC'), 'avatar-medium'),
        cell('52', av(52, 'RS', 'purple'), 'avatar-list'), cell('60', av(60, 'NK', 'orange'), 'avatar-chat-list'),
        cell('64', av(64, 'SE', 'pink'), 'avatar-large'), cell('80', av(80, 'A', 'blue'), 'avatar-profile'),
        cell('96', av(96, 'SP', 'teal'), 'avatar-xl'),
    ]),
    grid('Tones', [cell(t, av(40, 'AB', '' if t == 'green' else t), 'avatar-tone-' + t) for t in ('green', 'blue', 'purple', 'orange', 'teal', 'pink')] + [cell('red', av(40, 'AB', 'red'), 'a likely-spam caller only')], hint='no photo: initials on a tone picked from the name'),
    grid('Kinds', [
        cell('person', av(60, 'M', 'pink'), 'photo, or initials'),
        cell('group', f'<span class="cluster">{av(35, "GS", "teal", extra="left:2px;top:4px")}{av(26, "KC", extra="left:30px;top:29px")}{av(22, "M", "pink", extra="left:36px;top:2px")}</span>', 'its people, 2 ring'),
        cell('Equal', av(60, '', 'equal'), 'mark on button-primary'),
    ]),
    anatomy(av(96, f'<span class="{p(2)}">AM</span>', f'blue {p(1)}', False), [
        ('Ground', ['c:component-avatar-tone-blue-ground', 'circle, always; a tone, or the photo']),
        ('Initials', ['c:component-avatar-tone-blue-ink', 'bold, 36% of the face']),
    ]),
]), readme=readme('Avatar', 'A person, an expert, a group or Equal as a circle.',
    '`person_avatar`, `expert_avatar`, `group_avatar_cluster` and `equal_avatar` (controls and identity). An expert\'s face carries no badge (the seal was removed on 11 Dec 2026).',
    [('name', 'Text', 'required', 'Picks the initials and the tint'),
     ('size', 'xxs, xs, small, medium, list, large, xl', 'list', '20, 24, 32, 40, 52, 64, 96'),
     ('photo', 'Image', 'none', 'Fills the circle when there is one')],
    [('Sizes', '''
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
| `avatar-xl` | 96 | Profile and group info heroes |'''),
     ('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Ground | A circle. The photo, or one of six tones picked from the name: `component-avatar-tone-<hue>-ground`. Red is for a likely-spam caller only |
| Initials | Bold at 36% of the face, in `component-avatar-tone-<hue>-ink` |
| Group | Faces at about 58%, 44% and 36% of the box, each with a 2 ring of the page colour, no overlap; "+N" in `micro` when there are more |
| Equal | Equal's mark on `button-primary` |'''),
     ('Rules', '''
- A face is always a circle, in both looks.
- A group shows its most recently active people; whoever is typing moves to the biggest slot. A group with its own picture shows that instead.
- An agent (an expert) has no verified badge: no seal on the face and no tick after the name.'''),
     ('Accessibility', 'Role image, labelled by the name. Decorative when the name is right beside it.')],
    'Static rendition, hand-written from `DesignSystem/Avatars.swift`. Equal\'s glyph is not drawn here.'))

def crow(face, name, time, preview, badge='', tk='', pills='', cls=''):
    b = f'<span class="badge action">{badge}</span>' if badge else ''
    pl = f'<div class="pills">{pills}</div>' if pills else ''
    return f'<div class="cr {cls}">{face}<div class="main"><div class="top"><span class="name">{name}</span><span class="time">{time}</span></div><div class="pv">{tk}<span class="t">{preview}</span>{b}</div>{pl}</div></div>'

_crcss = OLD['ChatRow']['css']
C3['ChatRow'] = dict(group='Chats', css=_crcss + '''
  .stage.row { display: block; padding: 0; }
  .cr.open { background: var(--background-fill); }
  .rule { height: 1px; background: var(--stroke-medium); margin-left: 82px; }
''', body='\n'.join([
    grid('Variants', [
        cell('read', crow(av(60, 'RS', 'purple'), 'Rohit Singh', 'Yesterday', 'See you at 8'), 'nothing new', 'row'),
        cell('unread', crow(av(60, 'M', 'pink'), 'Maa', '4:42 PM', 'Bring a jacket', '2'), 'Badge, tone action', 'row'),
        cell('your last message', crow(av(60, 'RS', 'purple'), 'Rohit Singh', '8:07 PM', "I'll book the table", tk=ticks('read')), 'StatusTicks lead the preview', 'row'),
        cell('group', crow(av(60, 'SP', 'teal'), 'Sharma Parivar', '9:49 AM', 'Maa: Thank you beta', '3'), "the sender's name leads the preview", 'row'),
        cell('expert', crow(av(60, 'AM', 'blue', True), 'Arjun Money Expert', '2m', 'Working on it…'), "a plain face, no badge", 'row'),
        cell('with pills', crow(av(60, 'M', 'pink'), 'Maa', '4:42 PM', 'Coming on the 13th', pills='<span class="pill">Find dates</span><span class="pill">Remind me to call</span>'), 'SuggestionPills under the preview', 'row'),
        cell('open or selected', crow(av(60, 'RS', 'purple'), 'Rohit Singh', 'Yesterday', 'See you at 8', cls='open'), 'background-fill', 'row'),
    ], 'one'),
    anatomy(f'<div class="cr {p(1, "pb")}">' + av(60, 'M', f'pink {p(2)}') + f'<div class="main"><div class="top"><span class="name {p(3)}">Maa</span><span class="time {p(4, "pr")}">4:42 PM</span></div><div class="pv"><span class="{p(5)}" style="display:inline-flex">{ticks("")}</span><span class="t"><span class="{p(6, "pb")}">Coming on the 13th</span></span><span class="badge action {p(7, "pr pb")}">2</span></div><div class="pills"><span class="pill {p(8, "pb")}">Find get-together dates</span></div></div></div><div class="rule {p(9, "pr")}"></div>', [
        ('Row', ['10 above and below, 8 left, 12 right', 'c:background-primary']),
        ('Face', ['avatar-chat-list = 60', 'space-optical14 = 14 from the text']),
        ('Name', ['c:text-primary', 'listTitle = 16/21 semibold, one line']),
        ('Time', ['c:text-secondary', 'caption = 12/16']),
        ('Status', ['StatusTicks in a 20 box', 'only on your own last message']),
        ('Preview', ['c:text-secondary', 'chip = 15/20, medium, one line']),
        ('Unread', ['Badge, tone action']),
        ('Pills', ['SuggestionPill, space-small = 8 above']),
        ('Divider', ['c:stroke-medium', 'from the text column to the edge; none after the last row']),
    ], block=True),
]), readme=readme('ChatRow', 'One chat in the chat list.',
    '`chat_list_row` with `chat_row_preview` (composer, chat list and nav).',
    [('title', 'Text', 'required', "The person's or group's name"),
     ('time', 'Text', 'required', 'Of the last message'),
     ('preview', 'Text', 'none', 'The last message; in a group it starts with the sender'),
     ('status', 'tick state', 'none', 'Only when the last message is yours'),
     ('unread', 'Int', '0', 'Shows the Badge'),
     ('pills', 'list', 'none', 'Up to a row of SuggestionPills'),
     ('on tap', 'Route', 'required', 'Opens the chat')],
    [('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Row | `background-primary`; `background-fill` when open or selected. 10 above and below, 8 on the left, 12 on the right |
| Face | Avatar at `avatar-chat-list` (60), `space-optical14` (14) from the text |
| Name | `text-primary`, `listTitle` (16/21 semibold), one line |
| Time | `text-secondary`, `caption` (12/16) |
| Status | StatusTicks in a 20 box, before the preview |
| Preview | `text-secondary`, `chip` (15/20) in medium weight, one line |
| Unread | Badge, tone action, at the right of the preview |
| Pills | SuggestionPills, 8 under the preview, scrolling sideways |
| Divider | `stroke-medium`, from the text column to the edge; none after the last row |'''),
     ('Rules', '''
- Rows are plain on the page. A card per row was tried and dropped.
- Swipe left for Archive and Delete, right for Unread and Pin. Long-press lifts a preview with its menu.
- The face shrinks to 50 while the row's pills are scrolled sideways.'''),
     ('Accessibility', 'One button per row, read as name, unread count, preview and time. Swipe actions are also in the long-press menu.')],
    'Static rendition, hand-written from `Features/Chats/ChatsTab.swift` (ChatRow, ChatRowMetrics, HomeRowStyle).'))

_hbcss = strip_rules(OLD['HeaderBackdrop']['css'], '.pane {', '.tag {')
C3['HeaderBackdrop'] = dict(group='Chats', css=_hbcss + '''
  .hb { position: relative; overflow: hidden; height: 230px; width: 100%; }
  .hb .hd { padding-top: var(--space-large); }
  .layer { width: 100%; height: 96px; }
  .l-wash { background: var(--component-ambient-wash); }
  .l-glow { background: radial-gradient(70px 70px at 50% 50%, var(--component-ambient-glow), transparent 70%); }
  .l-cool { background: radial-gradient(70px 70px at 50% 50%, var(--component-ambient-glow-cool), transparent 70%); }
''', body='\n'.join([
    grid('In place', [cell('ambient: location not shared', '<div class="hb"><div class="sky"></div><div class="hd"><div class="logo">equal ai</div><div class="line">See today\'s weather <span>· Wed, Dec 9</span></div><div class="chips"><span class="fc on">All</span><span class="fc">Family</span><span class="fc">Work</span></div></div></div>', 'fades out by the bottom of the filter chips', 'flush')], 'one'),
    grid('Layers', [
        cell('wash', '<div class="layer l-wash"></div>', 'component-ambient-wash, 2%', 'flush'),
        cell('glow', '<div class="layer l-glow"></div>', 'component-ambient-glow, 8%, two of these', 'flush'),
        cell('cool glow', '<div class="layer l-cool"></div>', 'component-ambient-glow-cool, 4%', 'flush'),
    ], 'three', hint='each alone, at its real strength'),
]), readme=readme('HeaderBackdrop', 'The quiet picture behind the top of the chat list.',
    'none. The ambient picture is new in this build; the weather header exists only in the app.',
    [('weather shown', 'Bool', 'follows location', 'True: a sky. False: the ambient picture'),
     ('kind', 'clear, sunny, breezy, cloudy, rain, night', 'follows the weather', 'Sky only')],
    [('Parts and tokens', '''
| Part | Token | Strength |
| --- | --- | --- |
| Wash | `component-ambient-wash` | green at 2% |
| Glows, two | `component-ambient-glow` | green at 8%, soft edged |
| Cool glow | `component-ambient-glow-cool` | teal at 4% |
| Sky (weather shown) | `component-weather-*` | per kind |
| Fade | none | to nothing at the bottom of the filter chips, on an eased curve |

The glows drift side to side over a minute or two and swell very slightly.'''),
     ('Rules', '''
- Everything here is very faint, on purpose: if you notice it before the logo, it is too strong.
- It sits behind the list's rows and scrolls away with them.
- With the weather shown: a blue wash with a soft sun when clear, gold when breezy, grey when cloudy, thin rain when raining, indigo with a crescent at night.'''),
     ('Accessibility', 'Decoration: hidden from VoiceOver, never takes a touch, and holds still under Reduce Motion.')],
    'Static rendition of the ambient picture, hand-written from `Features/Chats/WeatherSky.swift`. The logo is plain text here, not the wordmark, and nothing moves.'))

def bub(cls, inner, meta=''):
    m = f'<div class="meta">{meta}</div>' if meta else ''
    return f'<div class="b {cls}">{inner}{m}</div>'

QUOTE = '<div class="quote"><b>Maa</b>The first batch is ready</div>'
C3['MessageBubble'] = dict(group='Chats', css=BUBCSS + TICKCSS + '''
  .stage .b { margin-top: 0; max-width: 100%; }
  .stage.own, .own { }
  .runs { width: 100%; }
  .runs .b { margin-top: 0; }
  .in .quote { background: var(--background-primary); }
''', body='\n'.join([
    grid('Side and place in a run', [
        cell('theirs, first in a run', bub('in first', 'Is the new home set up?'), 'square top left corner'),
        cell('theirs, later', bub('in', 'Are the curtains up?', '9:32 AM'), 'no tail'),
        cell('yours, first in a run', bub('out first', 'Coming on the 13th'), 'square top right corner'),
        cell('yours, later', bub('out', 'Evening flight', f'4:42 PM {ticks("")}'), 'no tail'),
    ], 'two'),
    grid("Equal's own look", [
        cell('yours, first in a run', '<div class="own">' + bub('out first', 'Coming on the 13th') + '</div>', 'chat-bubble-user-background-own'),
        cell('yours, later', '<div class="own">' + bub('out', 'Evening flight', f'4:42 PM {ticks("read")}') + '</div>', 'corners 20, read ticks green'),
    ], 'two', hint='theirs does not change'),
    grid('Content', [
        cell('quoted reply in theirs', bub('in first', QUOTE.replace('Maa', 'You') + 'Save me some', '8:09 PM'), 'background-primary'),
        cell('quoted reply in yours', bub('out first', QUOTE + 'My mouth is watering', f'8:07 PM {ticks("read")}'), 'fill-brand-medium'),
        cell("in yours, Equal's own look", '<div class="own">' + bub('out first', QUOTE + 'My mouth is watering', f'8:07 PM {ticks("read")}') + '</div>', 'chat-bubble-user-tile'),
        cell('mention', bub('in first', '<span class="mention">@Anjali</span> can you help?'), 'semibold, text-action, no background'),
        cell('time and status', bub('out first', 'On my way', f'4:42 PM {ticks("")}'), 'caption, text-secondary'),
    ], 'two'),
    '<h4 class="sec">Spacing in a thread</h4>\n<div class="anat"><div class="stage block"><div class="thread runs">'
    + bub('in first', 'Is the new home set up?') + gap(2, '2 · layout-bubble-run-gap') + bub('in', 'And invite everyone in November.', '9:32 AM')
    + gap(16, '16 · layout-bubble-turn-gap') + bub('out first', 'Coming on the 13th') + gap(2, '2') + bub('out', 'Evening flight', f'4:42 PM {ticks("")}')
    + gap(16, '16') + bub('in first', 'Bring a jacket', '4:43 PM') + '</div></div></div>',
    anatomy(f'<div class="b out first {p(1)}" style="margin:0;max-width:none"><div class="quote {p(3, "pr pb")}"><b>Maa</b>The first batch is ready</div><span class="{p(4)}">My mouth is watering</span><div class="meta"><span class="{p(5, "pb")}">8:07 PM</span> <span class="{p(6, "pr pb")}" style="display:inline-flex">{ticks("read")}</span></div><span class="{p(2, "pr")}" style="position:absolute;top:0;right:0;width:10px;height:10px;outline-style:dotted"></span></div>', [
        ('Container', ['c:component-chat-bubble-user-background', 'c:component-chat-bubble-user-background-own', 'c:component-chat-bubble-other-background', 'radius-role-bubble = 16', 'radius-role-bubble-own = 20', '8 above and below, 12 either side']),
        ('Tail corner', ['radius-role-bubble-tail = 0', 'first bubble of a run, on the sender\'s side']),
        ('Quoted reply', ['c:fill-brand-medium', 'c:component-chat-bubble-user-tile', 'c:background-primary', 'c:text-action', 'radius-s = 8', 'stroke-width-heavy = 3, the rule', 'helper = 13/18']),
        ('Message', ['c:text-primary', 'body = 17/22']),
        ('Time', ['c:text-secondary', 'caption = 12/16']),
        ('Status', ['StatusTicks in a 16 box', 'yours only']),
    ]),
]), readme=readme('MessageBubble', 'A message in a chat: theirs on the left, yours on the right.',
    '`message_bubble` with `reply_quote` and `read_ticks` (thread). This build changes four things the contract binds: the tail is on the first bubble of a run (it was the last), the turn gap is 16 (it was 8), a mention is text (it was `mention_chip`), and your bubble has a second colour for Equal\'s own look.',
    [('side', 'incoming, outgoing', 'incoming', 'Theirs or yours'),
     ('text', 'Text', 'none', 'The message'),
     ('time', 'Text', 'required', ''),
     ('tick', 'tick state', 'none', 'Yours only'),
     ('first in run', 'Bool', 'true', 'Squares the tail corner; in a group, shows the face and name'),
     ('reply to', 'message', 'none', 'Shows the quoted reply above the text'),
     ('look', "default, Equal's own", 'default', 'Set for the whole app, not per bubble')],
    [('Parts and tokens', '''
| Part | Default look | Equal's own look |
| --- | --- | --- |
| Your container | `component-chat-bubble-user-background` | `component-chat-bubble-user-background-own` |
| Their container | `component-chat-bubble-other-background`, `stroke-subtle` edge | the same |
| Corners | `radius-role-bubble` (16) | `radius-role-bubble-own` (20) |
| Tail corner | `radius-role-bubble-tail` (0) | the same |
| Padding | `layout-bubble-padding-vertical` (8), `-horizontal` (12) | the same |
| Message | `text-primary`, `body` (17/22) | the same |
| Mention | `text-action`, semibold, no background | the same |
| Time | `text-secondary`, `caption` (12/16) | the same |
| Read ticks | `component-chat-bubble-tick-read` | `text-action` |
| Quoted reply in yours | `fill-brand-medium` | `component-chat-bubble-user-tile` |
| Quoted reply in theirs | `background-primary` | the same |
| Quote rule and name | `text-action`; the name in `status` (13/18 semibold), the line in `helper` (13/18) | the same |
| Tile inside yours | `component-chat-bubble-user-tile` | the same |
| Tile inside theirs | `background-elevated` | the same |
| Gap inside a run | `layout-bubble-run-gap` (2) | the same |
| Gap between senders | `layout-bubble-turn-gap` (16) | the same |'''),
     ('Rules', '''
- One sender's messages in a row, on the same day, are a run. The first bubble of a run has the square corner: top left for theirs, top right for yours.
- A bubble takes at most `ratio-bubble-max-width` (80%) of the width.
- Anything inset in your bubble follows the bubble's colour: never green on the oat bubble.
- Both looks sit on the doodle wallpaper over `background-sheet`.'''),
     ('Accessibility', 'Read as sender, message, time and status. Text scales with Dynamic Type without a cap. Long-press opens the message menu.')],
    'Static rendition, hand-written from `Features/Chats/MessageViews.swift` (Bubble, EqUnevenRect.bubble, BubbleQuote). The wallpaper is left out.'))
