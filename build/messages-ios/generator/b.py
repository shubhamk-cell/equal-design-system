# GroupThread, Composer, Field, Selection, Toggle, SettingsCard, Sheet, ProfileCards, ExpertsAndConnectors

def grow(face, inner, cls=''):
    return f'<div class="grow {cls}" style="margin:0;width:100%">{face}{inner}</div>'

SLOT = '<span class="slot"></span>'
C3['GroupThread'] = dict(group='Chats', css=BUBCSS + AVCSS + TICKCSS + '''
  .stage .b, .runs .b { margin-top: 0; }
  .runs { width: 100%; } .runs .grow, .runs .sys { margin-top: 0; }
  .stage .sys { margin: 0; }
''', body='\n'.join([
    grid('Their message, by place in a run', [
        cell('first in a run', grow(av(32, 'KC'), bub('in first', '<span class="who">Kamla Chachi</span>You look into it')), 'face, name, square corner', 'start'),
        cell('later in the run', grow(SLOT, bub('in', 'You understand all this', '9:41 AM')), 'same indent, no face or name', 'start'),
    ], 'two'),
    grid('Sender', [
        cell('member', grow(av(32, 'GS', 'teal'), bub('in first', '<span class="who">Gaurav Saxena</span>Does anyone know?')), 'name in text-primary', 'start'),
        cell('expert', grow(av(32, 'AN', 'purple', True), bub('in first', '<span class="who expert">Anjali <small>· Health expert</small></span>Send the policy card')), 'name in text-action, role', 'start'),
    ], 'two'),
    grid('Other lines', [
        cell('mention', grow(av(32, 'GS', 'teal'), bub('in first', '<span class="who">Gaurav Saxena</span><span class="mention">@Anjali</span> can you help?')), '@Name, semibold, text-action', 'start'),
        cell('system line', '<div class="sys">Gaurav added Anjali</div>', 'centred, background-surface'),
        cell('yours', '<div style="width:100%;display:flex;justify-content:flex-end">' + bub('out first', 'I will send it', f'4:11 PM {ticks("read")}') + '</div>', 'no face or name', 'start'),
    ], 'two'),
    '<h4 class="sec">Spacing in a thread</h4>\n<div class="anat"><div class="stage block"><div class="thread runs">'
    + grow(av(32, 'GS', 'teal'), bub('in first', '<span class="who">Gaurav Saxena</span><span class="mention">@Anjali</span> can you help us?'))
    + gap(2, '2 · same sender') + grow(SLOT, bub('in', "It is for Papa's knee surgery", '9:44 AM'))
    + gap(16, '16 · sender changes') + grow(av(32, 'AN', 'purple', True), bub('in first', '<span class="who expert">Anjali <small>· Health expert</small></span>Send the policy card.', '9:46 AM'))
    + gap(16, '16') + '<div style="display:flex;justify-content:flex-end">' + bub('out first', 'I will send it', f'4:11 PM {ticks("read")}') + '</div></div></div></div>',
    anatomy(f'<div class="grow" style="margin:0">' + av(32, 'AN', f'purple {p(1)}', True) + f'<div class="b in first {p(2, "pr")}" style="max-width:none"><span class="who expert"><span class="{p(3)}">Anjali</span> <small class="{p(4, "pr")}">· Health expert</small></span>Send the policy card.<div class="meta">9:46 AM</div></div></div>', [
        ('Face', ['avatar-small = 32, at the top left', 'space-small = 8 to the bubble', 'first bubble of a run only']),
        ('Bubble', ['MessageBubble, tail corner at the top left']),
        ('Name', ['c:text-primary', 'c:text-action', 'chip = 15/20; text-action for an expert']),
        ('Role', ['c:text-secondary', 'helper = 13/18']),
    ]),
]), readme=readme('GroupThread', 'How messages from several people sit together in a group.',
    'drawn by `message_bubble` (`sender_name`, `first_in_run`), `system_line` and `mention_chip` (thread). This build moves the face to the first bubble of a run and draws a mention as text, not a chip.',
    [('sender', 'person', 'required', 'Name, face, and whether they are an expert'),
     ('first in run', 'Bool', 'worked out by the thread', 'Shows the face, the name and the tail corner'),
     ('mentions', 'list of people', 'none', 'Drawn as @Name in the text')],
    [('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Face | Avatar at `avatar-small` (32), at the top left, `space-small` (8) from the bubble |
| Indent of later bubbles | The face's width plus its gap, with nothing drawn |
| Name, member | `text-primary`, `chip` (15/20), on the bubble's first line |
| Name, expert | `text-action`, followed by "· role" in `helper`, `text-secondary`. No verified tick |
| Mention | "@Name" in the message's size, semibold, `text-action`, nothing behind it |
| System line | Centred, on `background-surface` with `radius-s`, in `text-secondary` |
| Gap inside a run | `layout-bubble-run-gap` (2) |
| Gap between senders | `layout-bubble-turn-gap` (16) |'''),
     ('Rules', '''
- The face and the name show once per run, on its first bubble. The square tail corner points at the face.
- Your own messages have no face or name and sit on the right, as in a direct chat.
- A mention is weight and colour only. No chip, no highlight.
- An expert has no verified badge: no seal on the face, no tick after the name.'''),
     ('Accessibility', 'Each bubble is read with its sender, whether or not the name is drawn. A mention is a link to the person.')],
    'Static rendition, hand-written from `Features/Chats/MessageViews.swift`, `ChatThreadView.swift` and `BubbleText.swift`.'))

MIC = '<svg width="18" height="18" viewBox="0 0 18 18"><rect x="6.5" y="2" width="5" height="9" rx="2.5" fill="currentColor"/><path d="M4 9a5 5 0 0010 0M9 14v2.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
SEND = '<svg width="18" height="18" viewBox="0 0 18 18"><path d="M3 9l12-6-4 6 4 6z" fill="currentColor"/></svg>'
C3['Composer'] = dict(group='Chats', css=OLD['Composer']['css'] + '''
  .stage .bar { margin: 0; width: 100%; }
''', body='\n'.join([
    grid('Stages', [
        cell('resting', f'<div class="bar"><span class="round">+</span><div class="fieldc"><span>Message Maa</span><i class="glyph"></i><i class="glyph"></i><i class="glyph"></i></div><span class="mic">{MIC}</span></div>', 'placeholder, tools in the field, mic'),
        cell('typing', f'<div class="bar"><span class="round">+</span><div class="fieldc typed"><span>On my way</span></div><span class="mic">{SEND}</span></div>', 'the mic becomes send; the tools leave'),
    ], 'one'),
    grid('Parts', [
        cell('attach', '<span class="round">+</span>', '40 disc'),
        cell('mic', f'<span class="mic">{MIC}</span>', 'button-primary'),
        cell('send', f'<span class="mic">{SEND}</span>', 'button-primary'),
    ], 'three'),
    anatomy(f'<div class="bar" style="margin:0"><span class="round {p(1)}">+</span><div class="fieldc {p(2)}"><span><span class="{p(3, "pb")}">Message Maa</span></span><i class="glyph {p(4)}"></i><i class="glyph"></i><i class="glyph"></i></div><span class="mic {p(5, "pr")}">{MIC}</span></div>', [
        ('Attach', ['c:background-raised', 'c:stroke-medium', '40 disc, icon-large = 24']),
        ('Field', ['c:background-raised', 'c:stroke-medium', 'radius-full = capsule', 'control-height-regular = 48']),
        ('Placeholder', ['c:text-placeholder', 'body = 17/22; typed text in text-primary']),
        ('Tools', ['c:text-primary', 'sticker, pay, camera at icon-large = 24', 'squares stand in here']),
        ('Mic or send', ['c:button-primary', 'c:text-on-action', '40 disc']),
    ], block=True),
]), readme=readme('Composer', 'The bar at the bottom of a chat.',
    '`chat_composer_bar` with `composer_circle` (composer, chat list and nav). The contract also covers holding, locked, recording and review, which are not drawn here.',
    [('hint', 'Text', 'required', 'The placeholder ("Message Maa")'),
     ('value', 'Text', 'empty', 'What has been typed'),
     ('stage', 'resting, typing, holding, locked, recording, review', 'resting', 'Typing swaps the mic for send'),
     ('action', 'mic, send, save edit', 'mic', 'The round green button')],
    [('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Attach | A 40 disc on `background-raised` with a `stroke-medium` edge; plus at `icon-large` (24) in `text-primary` |
| Field | A full capsule, `control-height-regular` (48), `background-raised` with a `stroke-medium` edge |
| Placeholder | `text-placeholder`, `body` (17/22) |
| Typed text | `text-primary`, `body` |
| Tools in the field | Sticker, pay, camera at `icon-large` (24) in `text-primary`, only while the field is empty |
| Mic or send | A 40 disc in `button-primary` with a `text-on-action` glyph |'''),
     ('Rules', '''
- The round button is the mic while the field is empty and send once there is text. Holding the mic records a voice note.
- Brand green stays on this button in both looks.
- Under the chat sits Equal's strip: Equal's mark and up to two suggestion Chips. Pulling the mark up brings Equal's sheet over the chat, with one handle.'''),
     ('Accessibility', 'The field is a text box labelled by its hint. Each round button has a spoken name (Attach, Record voice note, Send).')],
    'Static rendition, hand-written from `Features/Equal/Evolve/BarV3.swift` and `Features/Chats/VoiceComposer.swift`.'))

_fcss = OLD['Field']['css']
MAG = '<svg class="mag" width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="5.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M13.5 13.5L17 17" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
def fld(inner, label='', help_=''):
    l = f'<label>{label}</label>' if label else ''
    h = f'<span class="help">{help_}</span>' if help_ else ''
    return f'<div class="f" style="margin:0;width:100%">{l}{inner}{h}</div>'
C3['Field'] = dict(group='Inputs', css=_fcss, body='\n'.join([
    grid('States', [
        cell('empty', fld('<div class="box ph">Name this group</div>'), 'text-placeholder'),
        cell('filled', fld('<div class="box">Family</div>'), 'text-primary'),
        cell('focused', fld('<div class="box focus">Family</div>'), 'edge in text-primary'),
        cell('error', fld('<div class="box err">98765</div>', help_='Enter a 10-digit number'), 'feedback-error'),
    ], 'two'),
    grid('Kinds', [
        cell('with a label', fld('<div class="box ph">Name this group</div>', 'Group name'), 'label 15/20, text-secondary'),
        cell('search', fld(f'<div class="box search ph">{MAG}Search settings</div>'), '48 tall, 20 magnifier'),
        cell('several lines', fld('<div class="box multi ph">Add more detail (Optional)</div>'), 'radius-role-inner = 8'),
    ], 'one'),
    anatomy(f'<div class="f" style="margin:0"><label><span class="{p(1)}">Group name</span></label><div class="box err {p(2)}"><span class="{p(3, "pb")}">98765</span></div><span class="help"><span class="{p(4, "pb")}">Enter a 10-digit number</span></span></div>', [
        ('Label', ['c:text-secondary', '15/20, optional']),
        ('Container', ['c:background-raised', 'c:stroke-medium', 'c:text-primary', 'c:feedback-error', 'radius-full = capsule', 'control-height-large = 56, space-medium = 16 either side']),
        ('Text', ['c:text-primary', 'c:text-placeholder', 'input = 17/22']),
        ('Helper or error', ['c:feedback-error', 'helper = 13/18']),
    ], stage='on-sheet', block=True),
]), readme=readme('Field', 'A text field, and the search field built on it.',
    '`text_field` (controls and identity).',
    [('placeholder', 'Text', 'required', 'Shown while empty'),
     ('value', 'Text', 'empty', ''),
     ('kind', 'plain, search', 'plain', 'Search is 48 tall with a magnifier and a clear button'),
     ('label', 'Text', 'none', 'Above the field'),
     ('helper or error', 'Text', 'none', 'Under the field'),
     ('lines', 'Int', '1', 'More than one makes it a box with 8 corners'),
     ('enabled', 'Bool', 'true', '')],
    [('Parts and tokens', '''
| Part | State | Token |
| --- | --- | --- |
| Container | all | `background-raised`, `radius-full`, `control-height-large` (56), `space-medium` (16) either side |
| Edge | resting | `stroke-medium` |
| Edge | focused | `text-primary` |
| Edge | error | `feedback-error` |
| Text | filled | `text-primary`, `input` (17/22) |
| Text | empty | `text-placeholder` |
| Label | | `text-secondary`, 15/20 |
| Helper | | `text-secondary`, `helper` (13/18) |
| Error line | | `feedback-error`, `helper` |
| Search | | `control-height-regular` (48), `space-optical14` (14) either side, a 20 magnifier in `text-secondary` |
| Several lines | | `radius-role-inner` (8), `space-compact` (12) above and below |'''),
     ('Rules', '''
- A field sits on a sheet or card as a raised layer: lighter than what it is on.
- An error names what to fix ("Enter a 10-digit number"), under the field.
- Search shows a clear button once there is text.'''),
     ('Accessibility', 'Role text box, labelled by its label or placeholder. The error line is read with the field.')],
    'Static rendition, hand-written from `DesignSystem/TextFields.swift`.'))

C3['Selection'] = dict(group='Inputs', css=SELCSS + '''
  .promise { font: 400 12px/16px var(--font-sans); }
''', body='\n'.join([
    grid('Radio', [
        cell('off', '<span class="radio"></span>', 'text-secondary ring'),
        cell('on', '<span class="radio on"></span>', 'text-primary ring and dot'),
        cell('in a row', '<span class="item"><span class="radio on"></span>8 hours</span>', 'the row owns the tap'),
    ], 'three'),
    grid('Checkbox', [
        cell('off', '<span class="cb"></span>', 'text-secondary square'),
        cell('on', f'<span class="cb on">{CHECK}</span>', 'text-primary, tick in the surface colour'),
        cell('in a row', f'<span class="item"><span class="cb on">{CHECK}</span>Ticked</span>', 'the row owns the tap'),
    ], 'three'),
    grid('Confirmation', [
        cell('not ticked', '<div class="promise"><span class="cb"></span><span>I understand that by deleting my account, all my data will be permanently deleted.</span></div>', 'the button under it stays disabled', 'on-sheet'),
        cell('ticked', f'<div class="promise"><span class="cb on">{CHECK}</span><span>I understand that by deleting my account, all my data will be permanently deleted.</span></div>', 'unlocks the button', 'on-sheet'),
    ], 'one'),
    anatomy(f'<div class="promise {p(1)}"><span class="cb on {p(2)}">{CHECK}</span><span><span class="{p(3, "pb")}">I confirm that I have removed call forwarding from my device.</span></span></div>', [
        ('Outline', ['c:stroke-medium', 'radius-m = 16', 'layout-row-padding = 12 above and below', 'layout-card-padding = 16 either side']),
        ('Checkbox', ['c:text-primary', 'c:text-secondary', 'icon-medium = 20, radius-xs = 4', 'layout-row-gap = 12 to the sentence']),
        ('Sentence', ['c:text-primary', 'caption = 12/16']),
    ], stage='on-sheet', block=True),
]), readme=readme('Selection', 'The radio, the checkbox, and the confirmation you tick before a button works.',
    '`radio` (controls and identity). The checkbox and the confirmation are new in this build.',
    [('selected', 'Bool', 'false', 'On or off'),
     ('enabled', 'Bool', 'true', ''),
     ('sentence', 'Text', 'required for a confirmation', 'What the person agrees to')],
    [('Parts and tokens', '''
| Part | State | Token |
| --- | --- | --- |
| Radio | off | a `text-secondary` ring, `icon-medium` (20), `stroke-width-thick` (2) |
| Radio | on | a `text-primary` ring with a 10 dot |
| Checkbox | off | a `text-secondary` square, `icon-medium` (20), `radius-xs` (4), `stroke-width-medium` (1.5) |
| Checkbox | on | filled `text-primary` with the tick in the surface colour |
| Confirmation outline | | `stroke-medium`, `radius-m` (16), 12 above and below, 16 either side |
| Confirmation sentence | | `text-primary`, `caption` (12/16), `layout-row-gap` (12) from the checkbox |'''),
     ('Rules', '''
- Neither control ever turns green: green is kept for the one action on the screen.
- Use a radio to pick one of a few options, a checkbox to agree to something. For picking several short options use filter Chips.
- A confirmation sits directly above the button it unlocks, and that button stays disabled until it is ticked. Logout, delete and revoke consent all use it.'''),
     ('Accessibility', 'Role radio or checkbox. The whole row or box is the touch area, at least 44 tall. A confirmation reads its sentence, then "ticked" or "not ticked".')],
    'Static rendition, hand-written from `DesignSystem/RowsCardsSheets.swift` (EqualRadio) and `Features/You/AccountData.swift` (Checkbox, Promise).'))

C3['Toggle'] = dict(group='Inputs', css=SWCSS + '''
  .trow { display: flex; align-items: center; gap: var(--layout-row-gap); width: 100%; font: 600 15px/20px var(--font-sans); }
  .trow span.l { flex: 1; }
  .sw { display: inline-block; vertical-align: middle; }
''', body='\n'.join([
    grid('States', [
        cell('off', '<span class="sw"></span>', 'component-toggle-track'),
        cell('on', '<span class="sw on"></span>', 'button-primary'),
    ], 'two'),
    grid('In a row', [cell('the whole row toggles', '<div class="trow"><span class="l">Allow AI Data Sharing</span><span class="sw on"></span></div>', 'the switch only shows the state', 'on-surface')], 'one'),
    anatomy(f'<span class="sw on {p(1)}"><span class="{p(2, "pr")}" style="position:absolute;top:2px;left:22px;width:27px;height:27px;border-radius:50%"></span></span>', [
        ('Track', ['c:button-primary', 'c:component-toggle-track', '51 by 31, capsule']),
        ('Thumb', ['white, 27', 'the system\'s own']),
    ]),
]), readme=readme('Toggle', "The phone's own switch, tinted with the action green when on.",
    '`equal_switch`, and `switch_row` for the row around it.',
    [('checked', 'Bool', 'false', 'On or off'),
     ('enabled', 'Bool', 'true', ''),
     ('title', 'Text', 'required on the row', "The row's label; an optional line under it")],
    [('Parts and tokens', '''
| Part | State | Token |
| --- | --- | --- |
| Track | on | `button-primary` |
| Track | off | `component-toggle-track` |
| Thumb | both | white, the system's own |
| Row title | | `text-primary`, `rowTitle` (15/20 semibold) |'''),
     ('Rules', '''
- For something that is on or off right away, in a settings row.
- If turning it off has consequences (AI Data Sharing), ask first with a dialog and only then change it.'''),
     ('Accessibility', 'Role switch. The whole row toggles and reads its title, then "On" or "Off".')],
    'Static rendition of the native iOS switch, hand-written from `Features/You/YouUi.swift` (YouToggleRow, EqualSwitch).'))

_sccss = OLD['SettingsCard']['css']
def srow(title, detail='', trail=CHEV, ic='', extra=''):
    d = f'<span>{detail}</span>' if detail else ''
    return f'<div class="r {extra}"><span class="ic {ic}"></span><div class="t"><b>{title}</b>{d}</div>{trail}</div>'
C3['SettingsCard'] = dict(group='Lists', css=_sccss + '''
  .stage.row { display: block; padding: 0; background: var(--background-surface); }
  .stage .head { margin: 0; }
  .val { font: 400 15px/20px var(--font-sans); color: var(--text-secondary); }
''', body='\n'.join([
    grid('Row variants', [
        cell('goes somewhere', srow('Privacy Policy', 'How your data is used and protected'), 'chevron', 'row'),
        cell('title only', srow('Language'), 'no detail line', 'row'),
        cell('switches something', srow('AI Data Sharing', 'Manage data sharing', '<span class="sw on"></span>'), 'Toggle', 'row'),
        cell('destructive', srow('Delete Account', 'Permanently delete account data', ic='red'), 'only the icon is feedback-error', 'row'),
    ], 'one'),
    grid('Section header', [cell('above a card', '<p class="head">Privacy and security</p>', 'sectionHeader, uppercased', 'start')], 'one'),
    anatomy('<p class="head ' + p(1) + '" style="margin:0 0 var(--layout-section-header-gap);display:inline-block">Privacy and security</p><div class="card ' + p(2) + '">'
            + f'<div class="r"><span class="ic {p(3)}"></span><div class="t"><b><span class="{p(4)}">Privacy Policy</span></b><span><span class="{p(5, "pb")}">How your data is used and protected</span></span></div><span class="{p(6, "pr")}" style="display:inline-flex">{CHEV}</span></div>'
            + srow('AI Data Sharing', 'Manage data sharing', '<span class="sw on"></span>')
            + '</div>', [
        ('Section header', ['c:text-secondary', 'sectionHeader = 15/20 semibold, uppercased', 'layout-section-header-gap = 12 to the card']),
        ('Card', ['c:background-surface', 'c:stroke-subtle', 'radius-role-card = 16, no shadow']),
        ('Icon', ['c:text-primary', 'icon-large = 24', 'layout-row-gap = 12 to the text']),
        ('Title', ['c:text-primary', 'rowTitle = 15/20 semibold']),
        ('Detail', ['c:text-secondary', 'rowDetail = 12/16', 'layout-row-text-gap = 4 under the title']),
        ('Trailing', ['c:text-secondary', 'chevron, Toggle or value']),
    ], block=True),
]), readme=readme('SettingsCard', 'A card of rows under a section header: the profile page and every settings screen.',
    '`equal_section_header`, `card`, `equal_list_row` and `switch_row` (rows, surfaces and states).',
    [('header', 'Text', 'none', 'The uppercased label above the card'),
     ('rows', 'list', 'required', 'Each: icon, title, optional detail, trailing'),
     ('trailing', 'chevron, toggle, value, none', 'chevron', 'What the row ends with'),
     ('destructive', 'Bool', 'false', "Turns the row's icon red")],
    [('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Section header | `text-secondary`, `sectionHeader` (15/20 semibold, uppercased), on the screen margin; `layout-section-spacing` (32) above, `layout-section-header-gap` (12) below |
| Card | `background-surface`, `radius-role-card` (16), a `stroke-subtle` edge, no shadow |
| Row | `layout-card-padding` (16) either side, `layout-row-padding` (12) above and below, at least 56 tall |
| Icon | `text-primary`, `icon-large` (24), `layout-row-gap` (12) to the text; `feedback-error` on a destructive row |
| Title | `text-primary`, `rowTitle` (15/20 semibold) |
| Detail | `text-secondary`, `rowDetail` (12/16), `layout-row-text-gap` (4) under the title |
| Trailing | A chevron in `text-secondary`, a Toggle, or a value in `text-secondary` |
| Divider | `stroke-medium` at `stroke-width-divider`, inset 16 on both sides, on every row but the first |'''),
     ('Rules', '''
- Group related rows in one card; start a new card with its own header for a new subject.
- A destructive row keeps its words in ink and turns only its icon red.
- A description above the cards is plain text in `text-secondary`. No artwork.'''),
     ('Accessibility', 'Each row is one button reading title, detail and state. Rows are at least 56 tall.')],
    'Static rendition, hand-written from `Features/You/YouUi.swift` (YouCard, YouRow, YouSectionTitle, YouRowDivider). Squares stand in for icons.'))

_shcss = strip_rules(OLD['Sheet']['css'], '.pane {', '.tag {')
TRASH = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h14M10 7V5h4v2M7 7l1 12h8l1-12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TICK24 = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
OUT24 = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M10 5H6v14h4M14 8l4 4-4 4M9 12h9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WARN24 = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4l9 16H3zM12 10v5M12 17.5v.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
C3['Sheet'] = dict(group='Overlays', css=SELCSS + BTNCSS + _shcss + '''
  .backdrop { background: linear-gradient(var(--background-overlay), var(--background-overlay)), var(--background-primary); padding: var(--space-large) var(--space-small) 0; width: 100%; box-sizing: border-box; }
  .backdrop .sheet { margin-top: 0; }
  .mark.ink { color: var(--text-primary); } .mark.ok { color: var(--feedback-success); }
  .promise { font: 400 12px/16px var(--font-sans); }
''', body='\n'.join([
    grid('Mark', [
        cell('a flow', f'<span class="mark ink">{OUT24}</span>', 'text-primary', 'on-sheet'),
        cell('destructive', f'<span class="mark">{TRASH}</span>', 'feedback-error', 'on-sheet'),
        cell('done', f'<span class="mark ok">{TICK24}</span>', 'feedback-success', 'on-sheet'),
        cell('failed', f'<span class="mark">{WARN24}</span>', 'feedback-error', 'on-sheet'),
    ], hint='48 disc at the top left'),
    anatomy(f'<div class="backdrop"><div class="sheet {p(1)}"><div class="grab {p(2)}"></div><div class="topr"><span class="mark {p(3)}">{TRASH}</span><span class="step {p(4, "pr")}">Step 2 of 3</span></div>'
            f'<h2><span class="{p(5)}">Delete Account</span></h2><p class="subl"><span class="{p(6, "pr")}">This will permanently remove your account and all its data</span></p>'
            f'<div class="chips {p(7)}"><span class="chip-f on">Found a better option</span><span class="chip-f">Privacy concerns</span><span class="chip-f">Other</span></div>'
            f'<div class="promise {p(8)}"><span class="cb on">{CHECK}</span><span>I understand that all my data will be permanently deleted.</span></div>'
            f'<button class="eq-btn danger full {p(9)}" style="margin-top:var(--space-compact)">Delete Account</button><button class="eq-btn textb full {p(10)}">No, I want to stay</button></div></div>', [
        ('Sheet', ['c:background-sheet', 'radius-role-sheet = 28 top corners', 'layout-sheet-margin = 24 either side', 'ratio-sheet-max-height = 90% of the screen']),
        ('Handle', ["the system's own drag indicator", 'one only']),
        ('Mark', ['c:background-raised', 'c:stroke-subtle', '48 disc, icon-large = 24']),
        ('Step', ['c:text-secondary', 'caption = 12/16, when more than one step']),
        ('Title', ['c:text-primary', 'sheetTitle = 22/28 bold, space-medium = 16 under the mark']),
        ('Line', ['c:text-secondary', 'rowBody = 15/20, layout-title-gap = 8 under the title']),
        ('Content', ['filter Chips, raised cards or a Field', 'space-comfortable = 20 above']),
        ('Confirmation', ['Selection, directly above the button']),
        ('Action', ['Button: primary, or danger when it deletes']),
        ('Way out', ['Button: text']),
    ], stage='flush', block=True),
]), readme=readme('Sheet', 'A bottom sheet for one decision or one short flow.',
    '`bottom_sheet` (rows, surfaces and states). The mark disc, the step counter and the confirmation are new in this build.',
    [('title', 'Text', 'required', ''),
     ('line', 'Text', 'none', 'One or two lines under the title'),
     ('icon', 'Icon', 'required', 'On the mark disc'),
     ('tone', 'neutral, danger, done, failed', 'neutral', "The mark's colour"),
     ('step', 'n of m', 'none', 'Shown when the flow has more than one step'),
     ('content', 'view', 'none', 'Chips, cards or a Field'),
     ('actions', 'one Button and a way out', 'required', '')],
    [('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Sheet | `background-sheet`, `radius-role-sheet` (28) top corners, `layout-sheet-margin` (24) either side; the system's own sheet, no shadow token |
| Backdrop | `background-overlay` |
| Handle | The system's own drag indicator, centred |
| Mark | A 48 disc, `background-raised` with a `stroke-subtle` edge; the icon at 24 in `text-primary`, `feedback-error` (destructive, failed) or `feedback-success` (done) |
| Step | `text-secondary`, `caption` |
| Title | `text-primary`, `sheetTitle` (22/28 bold), `space-medium` (16) under the mark |
| Line | `text-secondary`, `rowBody` (15/20), `layout-title-gap` (8) under the title |
| Content | `space-comfortable` (20) under the line; raised cards are `background-raised` with `radius-role-card` |
| Height | As tall as the step it shows, up to `ratio-sheet-max-height` (90% of the screen); past that the content scrolls |'''),
     ('Rules', '''
- One handle. One primary or danger Button. A text Button as the way out.
- A flow with several steps stays in one sheet that changes height; it does not swap sheets.
- Layers on a sheet are lighter than the sheet.
- While you type, the sheet goes full height.
- Logout, Delete Account and revoking AI data sharing end on the same steps: remove call forwarding, a two-step progress, then done, or the failure state with Try Now and Email Support.'''),
     ('Accessibility', 'Role dialog, labelled by its title. Focus moves into the sheet; swiping down or the way-out button closes it.')],
    'Static rendition, hand-written from `Features/You/AccountData.swift` (AccountFlowSheet). The anatomy puts the reasons and the confirmation in one step to show both; in the app they are steps 1 and 2.'))

_pccss = OLD['ProfileCards']['css']
CALLS = '<div class="pc calls{x}"><div class="tp"><span class="disc"></span><span class="on{o}"><i></i>{s}</span></div><h3>Equal on calls</h3><p>{d}</p><div class="see">Manage ›</div></div>'
PLAN = '<div class="pc plan"><div class="tp"><span class="disc"></span><span class="pro">PRO</span></div><p style="margin-top:var(--space-compact)">Your plan</p><h3 style="margin-top:0">Equal Pro</h3><p style="margin:2px 0 0">Renews 12 Dec</p><div class="see" style="color:var(--component-plan-card-gold-text)">Change plan ›</div></div>'
PLANFREE = '<div class="pc free"><div class="tp"><span class="disc fdisc"></span></div><p style="margin-top:var(--space-compact)">Your plan</p><h3 style="margin-top:0">Free plan</h3><div class="see">See plans ›</div></div>'
NOTICED = '<div class="noticed" style="margin:0"><div class="nh"><span class="disc"></span>Equal noticed<span class="kind"></span></div><p class="bd">Your usual orders: Meghana\'s biryani (4 times), Filter coffee (every morning).</p><span class="src">From your orders</span><div class="acts"><span class="rem">✓ Remember</span><span class="x">✕</span></div></div>'
C3['ProfileCards'] = dict(group='Profile', css=_pccss + '''
  .stage .pc, .stage .noticed { width: 100%; box-sizing: border-box; }
  .pc.paused { background: var(--background-surface); border-color: var(--stroke-subtle); border-width: var(--stroke-width-thin); }
  .on { background: var(--component-suggestion-pill-fill); } .on i { background: var(--feedback-success); }
  .on.off { background: var(--background-fill); color: var(--text-secondary); } .on.off i { background: var(--text-secondary); }
  .plan h3 { font: 700 22px/28px var(--font-sans); }
  .pc.free { background: var(--background-surface); border: var(--stroke-width-thin) solid var(--stroke-subtle); } .free h3 { font: 700 22px/28px var(--font-sans); }
  .fdisc { background: var(--background-elevated) !important; box-shadow: inset 0 0 0 1px var(--stroke-subtle); }
  .see { margin-top: var(--space-large); font: 600 13px/18px var(--font-sans); color: var(--text-action); }
  .nh { color: var(--text-primary); }
  .nh .kind, .rem, .x { background: var(--background-surface); }
  .nh .kind, .x { width: 36px; height: 36px; } .rem { height: 36px; }
''', body='\n'.join([
    grid('Equal on calls', [
        cell('on', CALLS.format(x='', o='', s='On', d='On · answers unknown calls'), 'green edge and corner glow'),
        cell('paused', CALLS.format(x=' paused', o=' off', s='Paused', d='Paused · calls ring as usual'), 'plain edge, no glow'),
    ], 'two'),
    grid('Your plan', [cell('Pro', PLAN, 'champagne ground, gold foil edge'), cell('Free plan, not subscribed', PLANFREE, 'background-surface, stroke-subtle, See plans in text-action')], 'two'),
    grid('Equal noticed', [cell('a memory to confirm', NOTICED, '320 wide in a sideways carousel')], 'one'),
    anatomy(NOTICED.replace('class="noticed"', f'class="noticed {p(1)}"').replace('<span class="disc"></span>Equal noticed', f'<span class="disc {p(2)}"></span>Equal noticed').replace('<span class="kind">', f'<span class="kind {p(3, "pr")}">').replace('<p class="bd">', f'<p class="bd {p(4)}">').replace('<span class="src">', f'<span class="src {p(5, "pb")}">').replace('<span class="rem">', f'<span class="rem {p(6, "pb")}">').replace('<span class="x">', f'<span class="x {p(7, "pr pb")}">'), [
        ('Card', ['c:background-surface', 'c:stroke-subtle', 'radius-role-card = 16, no shadow', 'three soft blooms behind the words']),
        ('Header', ['c:text-primary', "Equal's mark at 24, rowTitle"]),
        ('Kind', ['c:background-surface', 'c:stroke-subtle', '36 chip with the kind\'s icon']),
        ('Words', ['c:text-primary', 'body = 17/22, one paragraph']),
        ('Source', ['c:text-secondary', 'caption = 12/16']),
        ('Remember', ['c:background-surface', 'c:stroke-subtle', '36 tall']),
        ('Dismiss', ['c:background-surface', 'c:stroke-subtle', '36 round']),
    ], block=True, title='Anatomy: Equal noticed'),
]), readme=readme('ProfileCards', 'The three feature cards on the profile: Equal on calls, Your plan, Equal noticed.',
    'none. These are native cards of this build.',
    [('calls: on', 'Bool', 'true', 'Off shows Paused, a plain edge and no glow'),
     ('action', 'Text', 'Manage / Change plan / See plans', 'The card\'s last line, with a caret, so it reads as tappable'),
     ('plan: name, renews', 'Text', 'required', ''),
     ('noticed: words, source, kind', 'Text', 'required', 'What Equal noticed and where it got it')],
    [('Parts and tokens', '''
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
| All three | Shape | `radius-role-card` (16), `layout-card-padding` (16), no shadow |'''),
     ('Rules', '''
- These are the only cards that stand apart from the settings rows. None has a shadow under it.
- Equal on calls and Your plan sit side by side and open their settings on tap.
- Equal noticed cards are 320 wide and all one height, in a sideways carousel.
- The sheen holds still under Reduce Motion.'''),
     ('Accessibility', 'Each of the first two cards is one button reading its title and state. Remember and dismiss are separate buttons.')],
    'Static rendition, hand-written from `Features/You/ProfileHubCards.swift`. Equal\'s glyph, the plan\'s rings, the sheen and the bloom hues are not drawn here.'))

_excss = OLD['ExpertsAndConnectors']['css'].replace('  .grid {', '  .tiles {')
def tile(face, title, name, line):
    return f'<div class="tile" style="width:100%"><div class="tp">{face}<span class="rate">★ 4.8</span></div><h3>{title}</h3><div class="nm">{name}</div><p>{line}</p><button class="eq-btn outline small full">Chat</button></div>'
def conn(name, sub, trail):
    return f'<div class="cr" style="width:100%"><span class="app"></span><div class="ct"><b>{name}</b><span>{sub}</span></div>{trail}</div>'
C3['ExpertsAndConnectors'] = dict(group='Profile', css=AVCSS + BTNCSS + _excss + '''
  .stage.row { display: block; padding: 0; background: var(--background-surface); }
  .cr { box-sizing: border-box; }
''', body='\n'.join([
    grid('Expert tile', [
        cell('an expert', tile(av(48, 'S', 'blue'), 'Food', 'Sameer', 'Your usual, a table for four, or lunch for the team.'), 'at least 200 tall, all one height'),
        cell('another', tile(av(48, 'M', 'orange'), 'Money', 'Meera', 'Bills, recharges and renewals, on time.'), 'two columns'),
    ], 'two'),
    grid('Connector row', [
        cell('connected', conn('Swiggy', 'Order food · Used by Food', '<span class="ok">✓ Connected</span>'), 'a tick; a menu to disconnect', 'row'),
        cell('not connected', conn('Google Calendar', 'See your day · Used by Plans', '<button class="eq-btn outline small">Connect</button>'), 'an outline Connect pill', 'row'),
    ], 'one'),
    anatomy('<div class="tile ' + p(1) + '" style="max-width:220px"><div class="tp">' + av(48, 'S', f'blue {p(2)}') + f'<span class="rate {p(3, "pr")}">★ 4.8</span></div><h3><span class="{p(4)}">Food</span></h3><div class="nm"><span class="{p(5, "pr")}">Sameer</span></div><p><span class="{p(6, "pb")}">Your usual, a table for four, or lunch for the team.</span></p><button class="eq-btn outline small full {p(7, "pb")}">Chat</button></div>', [
        ('Tile', ['c:background-surface', 'c:stroke-subtle', 'radius-role-card = 16', 'layout-card-padding = 16, at least 200 tall']),
        ('Face', ['48, the expert\'s portrait']),
        ('Rating', ['c:text-secondary', 'caption = 12/16, star at icon-xs = 12']),
        ('What for', ['c:text-primary', 'listTitle = 16/21 semibold']),
        ('Name', ['c:text-secondary', 'helper = 13/18']),
        ('Line', ['c:text-secondary', 'rowDetail = 12/16, two lines']),
        ('Chat', ['Button: outline, small, full width']),
    ], title='Anatomy: expert tile'),
]), readme=readme('ExpertsAndConnectors', 'Two pages off the profile: who works for you, and the apps they may use.',
    '`expert_portrait` and `equal_list_row` cover the parts; the tile and the connector row are native to this build.',
    [('expert: what for, name, line, rating', 'Text', 'required', 'The tile'),
     ('connector: name, what for, used by', 'Text', 'required', 'The row'),
     ('connected', 'Bool', 'false', 'A tick and a menu, or a Connect pill')],
    [('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Expert tile | `background-surface`, `radius-role-card` (16), a `stroke-subtle` edge, `layout-card-padding` (16), at least 200 tall |
| Face | 48 |
| Rating | `text-secondary`, `caption`, with a star at `icon-xs` (12) |
| What the expert is for | `text-primary`, `listTitle` (16/21 semibold) |
| Name | `text-secondary`, `helper` (13/18) |
| Line | `text-secondary`, `rowDetail` (12/16), two lines |
| Chat | Button: outline, small, full width |
| Connector row | A SettingsCard row: the app's mark on a `background-elevated` tile with `radius-s`, the name in `rowTitle`, what it is for and who uses it in `rowDetail` |
| Connected | A tick and "Connected" in `text-action` |
| Not connected | Button: outline, small ("Connect") |'''),
     ('Rules', '''
- Experts: a line on what experts are, then "Always on" with the Call Expert as its own card, then the grid of tiles.
- No green status lines on expert cards. Green on these pages is the Connected tick only.
- Connectors: a line on what they are for, search, filter Chips (All, Connected, Everyday, Payments), then a Connected group and a Not connected group.'''),
     ('Accessibility', 'A tile reads what the expert is for, their name and rating; Chat is its own button. A connector row reads its name and state.')],
    'Static rendition, hand-written from `Features/You/ExpertsConnectors.swift`. App marks are empty tiles here.'))
