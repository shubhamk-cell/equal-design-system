import os
D = '/private/tmp/claude-501/s/727231591249/scratchpad/ds'
FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400..700&display=swap" rel="stylesheet">'
BASE = '''
  html, body { margin: 0; background: var(--background-primary); }
  .themes { display: grid; grid-template-columns: 1fr 1fr; min-height: 100vh; }
  .pane { background: var(--background-primary); color: var(--text-primary); font-family: var(--font-sans); letter-spacing: -0.026em; -webkit-font-smoothing: antialiased; padding: var(--space-medium); box-sizing: border-box; min-width: 0; }
  .tag { margin: 0 0 var(--space-compact); font: 600 11px/13px var(--font-sans); letter-spacing: .06em; text-transform: uppercase; color: var(--text-secondary); }
  .wrap { display: flex; flex-wrap: wrap; gap: var(--space-compact) var(--space-small); align-items: center; }
  .note { flex-basis: 100%; margin: var(--space-xs) 0 var(--space-small); font: 400 12px/16px var(--font-sans); color: var(--text-secondary); }
  .sub { margin: var(--space-medium) 0 var(--space-small); font: 600 12px/16px var(--font-sans); color: var(--text-secondary); }
'''
def page(group, height, css, body):
    return f'''<!-- @dsCard group="{group}" height={height} subtitle="Static rendition, light and dark" -->
<!doctype html>
<html>
<head>
<meta charset="utf-8">
{FONT}
<style>{BASE}{css}</style>
</head>
<body>
<div class="themes">
<section class="pane" data-theme="light"><p class="tag">Light</p>
{body}
</section>
<section class="pane" data-theme="dark"><p class="tag">Dark</p>
{body}
</section>
</div>
</body>
</html>
'''
CHEV = '<svg class="chev" width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg width="14" height="14" viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def ticks(cls, double=True):
    d = 'M1 6.5l3 3 6-8' + ('M8 9.5l1 1 6-8' if double else '')
    return f'<svg class="tk {cls}" width="18" height="12" viewBox="0 0 18 12" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TICKCSS = '''
  .tk { color: var(--text-secondary); flex: none; }
  .tk.read { color: var(--component-chat-bubble-tick-read); }
  .own .tk.read, .tk.read.own { color: var(--text-action); }
'''
# Avatar tints are art colours in code (PersonAvatar.Tone), not tokens: light ground and ink, dark ground and ink.
AVCSS = '''
  .av { border-radius: 50%; display: inline-grid; place-items: center; font: 700 12px/1 var(--font-sans); letter-spacing: 0; flex: none; position: relative; background: var(--component-avatar-tone-green-ground); color: var(--component-avatar-tone-green-ink); }
  .av.blue { background: var(--component-avatar-tone-blue-ground); color: var(--component-avatar-tone-blue-ink); } .av.purple { background: var(--component-avatar-tone-purple-ground); color: var(--component-avatar-tone-purple-ink); }
  .av.orange { background: var(--component-avatar-tone-orange-ground); color: var(--component-avatar-tone-orange-ink); } .av.teal { background: var(--component-avatar-tone-teal-ground); color: var(--component-avatar-tone-teal-ink); }
  .av.pink { background: var(--component-avatar-tone-pink-ground); color: var(--component-avatar-tone-pink-ink); } .av.red { background: var(--component-avatar-tone-red-ground); color: var(--component-avatar-tone-red-ink); }
  .av.equal { background: var(--button-primary); }
  .seal { position: absolute; right: -2px; bottom: -2px; border-radius: 50%; background: var(--text-action); color: var(--background-surface); display: grid; place-items: center; box-shadow: 0 0 0 var(--stroke-width-thin) var(--background-surface); }
'''
def av(size, text, tone='', seal=False, extra=''):
    fs = max(7, round(size * 0.36))
    s = ''
    if False and seal:   # 11 Dec 2026: no verified badge on agents
        d = max(16, round(size * 0.36))
        s = f'<span class="seal" style="width:{d}px;height:{d}px"><svg width="{round(d*0.62)}" height="{round(d*0.62)}" viewBox="0 0 16 16"><path d="M3.5 8.5l3 3 6-7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
    return f'<span class="av {tone}" style="width:{size}px;height:{size}px;font-size:{fs}px;{extra}">{text}{s}</span>'
BTNCSS = '''
  .eq-btn { display: inline-flex; align-items: center; justify-content: center; gap: var(--space-small); border: 0; border-radius: var(--radius-full); height: var(--control-height-regular); padding: 0 var(--space-comfortable); font: 600 15px/20px var(--font-sans); letter-spacing: -0.026em; white-space: nowrap; }
  .eq-btn.small { height: var(--control-height-medium); padding: 0 var(--space-medium); }
  .eq-btn.large { height: var(--control-height-large); padding: 0 var(--space-large); font-size: 17px; line-height: 22px; }
  .eq-btn.full { display: flex; width: 100%; }
  .primary { background: var(--button-primary); color: var(--text-on-action); }
  .neutral { background: var(--text-primary); color: var(--background-surface); }
  .tonal { background: var(--background-fill); color: var(--text-primary); }
  .outline { background: var(--background-surface); color: var(--text-primary); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); }
  .textb { background: transparent; color: var(--text-primary); }
  .danger { background: var(--button-danger); color: var(--text-on-danger); }
  .disabled { background: var(--button-disabled); color: var(--text-on-action-disabled); }
'''
CHIPCSS = '''
  .eq-chip { display: inline-flex; align-items: center; gap: var(--space-optical6); border-radius: var(--radius-full); height: var(--control-height-small); padding: 0 var(--space-compact); font: 600 15px/20px var(--font-sans); letter-spacing: -0.026em; color: var(--text-primary); white-space: nowrap; }
  .filter { box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); }
  .filter.on { background: var(--background-fill); box-shadow: none; }
  .sugg { height: var(--control-height-medium); padding: 0 var(--space-medium); font-weight: 400; background: var(--background-surface); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); }
  .sugg.suggested { background: var(--fill-brand-tint); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--fill-brand-medium); color: var(--text-action); }
  .sugg.commit { background: var(--button-primary); box-shadow: none; color: var(--text-on-action); }
  .sugg.highlight { box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--text-action); color: var(--text-action); }
'''
PILLCSS = '''
  .pill { display: inline-flex; align-items: center; gap: var(--space-optical6); height: 36px; padding: 0 var(--space-optical14); border-radius: var(--radius-role-pill); background: var(--component-suggestion-pill-fill); color: var(--component-suggestion-pill-label); font: 500 15px/20px var(--font-sans); letter-spacing: -0.026em; white-space: nowrap; flex: none; }
  .pill .detail { font-weight: 400; opacity: var(--opacity-pressed); }
'''
BADGECSS = '''
  .badge { display: inline-grid; place-items: center; min-width: 20px; height: 20px; padding: 0 6px; box-sizing: border-box; border-radius: var(--radius-full); font: 400 11px/13px var(--font-sans); letter-spacing: 0; font-variant-numeric: tabular-nums; }
  .badge.action { background: var(--button-primary); color: var(--text-on-action); }
  .pane[data-theme="dark"] .badge.action { background: var(--fill-brand-medium); color: var(--text-action); }
  .badge.dangerb { background: var(--button-danger); color: var(--text-on-danger); }
  .badge.quiet { background: var(--background-fill); color: var(--text-primary); }
  .dot { width: 12px; height: 12px; border-radius: 50%; background: var(--button-primary); display: inline-block; }
  .lbl { display: inline-flex; align-items: center; height: 20px; padding: 0 var(--space-small); border-radius: var(--radius-full); font: 400 11px/13px var(--font-sans); color: var(--text-secondary); box-shadow: inset 0 0 0 var(--stroke-width-hairline) var(--stroke-medium); }
'''
BUBCSS = '''
  .thread { display: flex; flex-direction: column; }
  .b { max-width: 82%; padding: var(--layout-bubble-padding-vertical) var(--layout-bubble-padding-horizontal); border-radius: var(--radius-role-bubble); font: 400 17px/22px var(--font-sans); letter-spacing: -0.026em; margin-top: var(--layout-bubble-run-gap); box-sizing: border-box; }
  .own .b { border-radius: var(--radius-role-bubble-own); }
  .b.turn { margin-top: var(--layout-bubble-turn-gap); }
  .in { align-self: flex-start; background: var(--component-chat-bubble-other-background); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); }
  .out { align-self: flex-end; background: var(--component-chat-bubble-user-background); }
  .own .out { background: var(--component-chat-bubble-user-background-own); }
  .in.first, .own .in.first { border-top-left-radius: var(--radius-role-bubble-tail); }
  .out.first, .own .out.first { border-top-right-radius: var(--radius-role-bubble-tail); }
  .meta { display: flex; justify-content: flex-end; align-items: center; gap: var(--space-xs); margin-top: var(--space-xxs); font: 400 12px/16px var(--font-sans); color: var(--text-secondary); }
  .quote { border-radius: var(--radius-s); padding: var(--space-xs) var(--space-optical10) var(--space-optical6) var(--space-small); margin-bottom: var(--space-xs); background: var(--fill-brand-medium); box-shadow: inset 3px 0 0 var(--text-action); font: 400 13px/18px var(--font-sans); color: var(--text-secondary); }
  .own .quote { background: var(--component-chat-bubble-user-tile); }
  .quote b { display: block; font: 600 13px/18px var(--font-sans); color: var(--text-action); }
  .mention { font-weight: 600; color: var(--text-action); }
  .who { display: block; font: 400 15px/20px var(--font-sans); color: var(--text-primary); margin-bottom: var(--space-xxs); }
  .who.expert { color: var(--text-action); }
  .who small { font: 400 13px/18px var(--font-sans); color: var(--text-secondary); }
  .sys { align-self: center; margin: var(--layout-bubble-turn-gap) 0 0; padding: var(--space-xs) var(--space-compact); border-radius: var(--radius-s); background: var(--background-surface); font: 600 13px/18px var(--font-sans); color: var(--text-secondary); }
  .grow { display: flex; align-items: flex-start; gap: var(--space-small); margin-top: var(--layout-bubble-run-gap); }
  .grow.turn { margin-top: var(--layout-bubble-turn-gap); }
  .grow .b { margin-top: 0; max-width: calc(100% - 40px); }
  .slot { width: 32px; flex: none; }
'''
C = {}

C['Button'] = dict(group='Actions', height=420, css=BTNCSS, body='''<div class="wrap">
  <button class="eq-btn primary">Confirm &amp; Logout</button>
  <button class="eq-btn neutral">Continue</button>
  <button class="eq-btn tonal">Dial</button>
  <button class="eq-btn outline">Email Support</button>
  <button class="eq-btn textb">No, I want to stay</button>
  <button class="eq-btn danger">Delete Account</button>
  <button class="eq-btn disabled" disabled>Proceed</button>
  <p class="note">Primary, neutral, tonal, outline, text, danger, and any filled button while it can't be used.</p>
  <button class="eq-btn primary small">Small 44</button>
  <button class="eq-btn primary">Regular 48</button>
  <button class="eq-btn primary large">Large 56</button>
</div>''', readme='''# Button

The one button: a full capsule in seven looks and three sizes.

**Use it for** any action a person commits to. A screen or sheet has at most one primary button; the way out beside it is a text button ("No, I want to stay").

**You supply** the label, the variant, the size and whether it fills the width.

| Variant | Fill | Label |
| --- | --- | --- |
| Primary | `button-primary` | `text-on-action` |
| Neutral | `text-primary` | `background-surface` |
| Tonal | `background-fill` | `text-primary` |
| Outline | `background-surface`, a `stroke-medium` edge | `text-primary` |
| Text | none | `text-primary` |
| Danger | `button-danger` | `text-on-danger` |
| Disabled (any filled) | `button-disabled` | `text-on-action-disabled` |

Sizes: small 44 tall with 16 either side, regular 48 with 20, large 56 with 24. The label is 15/20 semibold; 17/22 on large. Every size keeps a 48 touch area.

In dark the primary button is the bright green with a black label, and danger is a lighter red with a black label.

Danger is only for the action that deletes or cannot be undone. While loading, the label is replaced by a spinner in the label colour and the width does not change.

Static rendition, hand-written from `DesignSystem/Buttons.swift`.
''')

C['Chip'] = dict(group='Actions', height=300, css=CHIPCSS, body='''<div class="wrap">
  <span class="eq-chip filter on">Found a better option</span>
  <span class="eq-chip filter">Privacy concerns</span>
  <span class="eq-chip filter on">No longer need this service</span>
  <span class="eq-chip filter">Other</span>
  <p class="note">Filter chips, 32 tall, wrapping. Picked is the grey fill with no edge and no tick.</p>
  <span class="eq-chip sugg">Send dates</span>
  <span class="eq-chip sugg suggested">Book table</span>
  <span class="eq-chip sugg highlight">Remind me</span>
  <span class="eq-chip sugg commit">Pay ₹920</span>
  <p class="note">Suggestion chips, 44 tall: neutral, suggested, highlight, commit.</p>
</div>''', readme='''# Chip

A full capsule that narrows a list, picks an option or offers a next step.

**Use a filter chip** to narrow a list or pick options (All, Family, Work on the chat list; the reasons on Delete Account, where any number can be picked). It is 32 tall with 12 either side and a semibold 15/20 label. Unpicked is an outline in `stroke-medium`; picked is `background-fill` with no edge. Selection never adds a tick or turns green. A row of chips wraps onto the next line.

**Use a suggestion chip** for a reply or next step Equal offers. It is 44 tall with 16 either side and a regular 15/20 label.

| Emphasis | Fill | Edge | Label |
| --- | --- | --- | --- |
| Neutral | `background-surface` | `stroke-medium` | `text-primary` |
| Suggested | `fill-brand-tint` | `fill-brand-medium` | `text-action` |
| Highlight | `background-surface` | `text-action` | `text-action` |
| Commit | `button-primary` | none | `text-on-action` |

At most one chip on screen is not neutral.

**You supply** the label, the kind, and for filters whether it is picked.

Static rendition, hand-written from `DesignSystem/Chips.swift`.
''')

C['SuggestionPill'] = dict(group='Actions', height=150, css=PILLCSS + '''
  .row { background: var(--background-surface); border-radius: var(--radius-m); padding: var(--layout-card-padding); display: flex; gap: var(--space-small); overflow: hidden; box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); }
''', body='''<div class="row">
  <span class="pill">Send dates</span>
  <span class="pill">Pay <span class="detail">· ₹920</span></span>
  <span class="pill">Remind me to call</span>
</div>''', readme='''# SuggestionPill

The action pills under a chat row in the chat list: what Equal can do in that chat.

**Use it** only under a chat row. Elsewhere, use a suggestion Chip.

A squircle (`radius-role-pill`, 12), 36 tall with 14 either side: `component-suggestion-pill-fill`, with a `component-suggestion-pill-label` label in medium 15/20. The fill is a muted pale green in light and a muted dark green in dark, on purpose: a pure tint with the bright action green read as fluorescent. A detail after the label ("· ₹920") is the same colour at 75%. The row scrolls sideways; at most three chats show pills at once.

**You supply** the label and, if there is one, the detail. In the app a small emoji sits before the label.

Static rendition, hand-written from `Features/Chats/ChatsTab.swift` (RowPill).
''')

C['Badge'] = dict(group='Status', height=150, css=BADGECSS, body='''<div class="wrap">
  <span class="badge action">2</span><span class="badge action">24</span><span class="badge action">99+</span>
  <span class="badge dangerb">24</span>
  <span class="badge quiet">7</span>
  <span class="dot"></span>
  <span class="lbl">Muted</span>
  <p class="note">Unread on a chat row, unread on the tab bar, a quiet count, marked unread, a label.</p>
</div>''', readme='''# Badge

A count, a dot or a short label.

- **Unread on a chat row:** a capsule at least 20 across with the count in the `micro` role (11/13), 99+ at most. In light it is `button-primary` with `text-on-action`; in dark it is `fill-brand-medium` with `text-action` digits, because a solid bright green count shouted beside Equal's mark.
- **Unread on the tab bar:** `button-danger` with `text-on-danger`.
- **Quiet count:** `background-fill` with `text-primary`.
- **Dot (12):** a chat marked unread with nothing new in it.
- **Label:** an outlined capsule with `micro` text in `text-secondary`.

A count is read to VoiceOver as "N unread".

**You supply** the count or label and the tone.

Static rendition, hand-written from `DesignSystem/Theme.swift` (EqualBadge).
''')

C['StatusTicks'] = dict(group='Status', height=190, css=TICKCSS + '''
  .st { display: inline-flex; align-items: center; gap: var(--space-small); font: 400 13px/18px var(--font-sans); margin-right: var(--space-medium); }
  .clock { width: 14px; height: 14px; border-radius: 50%; box-sizing: border-box; border: 1.5px solid var(--text-secondary); position: relative; flex: none; }
  .clock::after { content: ""; position: absolute; left: 5px; top: 2.5px; width: 3px; height: 4px; border-left: 1.5px solid var(--text-secondary); border-bottom: 1.5px solid var(--text-secondary); box-sizing: border-box; }
  .fail { width: 14px; height: 14px; border-radius: 50%; box-sizing: border-box; border: 1.5px solid var(--feedback-error); color: var(--feedback-error); display: grid; place-items: center; font: 700 9px/1 var(--font-sans); flex: none; }
''', body=f'''<div class="wrap">
  <span class="st"><span class="clock"></span>Sending</span>
  <span class="st">{ticks('', False)}Sent</span>
  <span class="st">{ticks('')}Delivered</span>
  <span class="st">{ticks('read')}Read</span>
  <span class="st">{ticks('read own')}Read, Equal's own look</span>
  <span class="st"><span class="fail">!</span>Failed</span>
</div>''', readme='''# StatusTicks

What happened to a message you sent, beside its time.

| State | Glyph | Colour |
| --- | --- | --- |
| Sending, queued | A clock | `text-secondary` |
| Sent | One tick | `text-secondary` |
| Delivered | Two ticks | `text-secondary` |
| Read | Two ticks | `component-chat-bubble-tick-read` (blue); `text-action` (green) in Equal's own look |
| Failed | A ring with "!" | `feedback-error` |

The glyph sits in a 16 box on the time's baseline in a bubble and a 20 box before the preview in the chat list. On a picture it is white. Your voice note's ticks stay grey until it has been played.

Faces in place of ticks were tried and dropped as unclear: status is always ticks.

**You supply** the status.

Static rendition, hand-written from `Features/Chats/MessageViews.swift` (Ticks).
''')

C['Avatar'] = dict(group='People', height=300, css=AVCSS + '''
  .lab { display: inline-flex; flex-direction: column; align-items: center; gap: var(--space-xs); font: 400 11px/13px var(--font-sans); color: var(--text-secondary); letter-spacing: 0; }
  .cluster { position: relative; width: 60px; height: 60px; display: inline-block; }
  .cluster .av { position: absolute; box-shadow: 0 0 0 2px var(--background-primary); }
''', body=f'''<div class="wrap" style="align-items:flex-end">
  <span class="lab">{av(20,'M')}20</span>
  <span class="lab">{av(24,'M','blue')}24</span>
  <span class="lab">{av(32,'GS','teal')}32</span>
  <span class="lab">{av(40,'KC')}40</span>
  <span class="lab">{av(52,'RS','purple')}52</span>
  <span class="lab">{av(60,'NK','orange')}60</span>
  <span class="lab">{av(64,'SE','pink')}64</span>
  <span class="lab">{av(80,'A','blue')}80</span>
</div>
<p class="note">Sizes. A face is always a circle. Without a photo it is initials on one of six tints.</p>
<div class="wrap" style="align-items:center">
  {av(60,'AM','blue',True)}
  {av(32,'AN','purple',True)}
  <span class="cluster">{av(35,'GS','teal',extra='left:2px;top:4px')}{av(26,'KC',extra='left:30px;top:29px')}{av(22,'M','pink',extra='left:36px;top:2px')}</span>
  {av(40,'','equal')}
</div>
<p class="note">An expert's seal (Equal's own look), a group as its people, Equal's own disc (its glyph is not drawn here).</p>''', readme='''# Avatar

A person, an expert, a group or Equal as a circle.

**Sizes**

| Token | Size | Where |
| --- | --- | --- |
| `avatar-xxs` | 20 | Equal's mark beside its own messages |
| `avatar-xs` | 24 | Faces in a line (read by, source lines) |
| `avatar-small` | 32 | The sender beside a group message |
| `avatar-medium` | 40 | Rows, the chat header |
| `avatar-list` | 52 | Lists of people |
| (not a token yet) | 60 | A chat list row; 50 while its pills are scrolled |
| `avatar-large` | 64 | Large faces |
| (not a token yet) | 80 | Your photo on the profile |
| `avatar-xl` | 96 | Profile and group info heroes |

**Rules**

- A face is always a circle, in both looks.
- With a photo, the photo fills the circle. Without one, the initials (bold, 36% of the size) sit on one of six soft tints picked from the name; dark uses a deeper tint with pale initials. The tints are art colours in code, not tokens yet.
- **An expert** (Equal's own look) carries the expert seal at the bottom right: 36% of the face, at least 16, in `text-action` on a ring of the ground. It is the same seal that follows an expert's name in a group.
- **A group** is its people, most recently active first: faces at about 58%, 44% and 36% of the avatar's box, each with a 2 ring of the page colour and no overlap. Up to three in lists and headers (two faces and "+N" when there are more). Whoever is typing moves to the biggest slot. A group with its own picture shows that instead.
- **Equal** is its mark on a `button-primary` disc.

**You supply** the name or chat and the size.

Static rendition, hand-written from `DesignSystem/Avatars.swift`. Equal's glyph and the seal's starburst are not drawn here.
''')

C['ChatRow'] = dict(group='Chats', height=440, css=AVCSS + PILLCSS + BADGECSS + TICKCSS + '''
  .list { margin: 0 calc(-1 * var(--space-small)); }
  .cr { display: flex; gap: 14px; padding: 10px var(--space-compact) 10px var(--space-small); position: relative; }
  .cr + .cr::before { content: ""; position: absolute; top: 0; left: 82px; right: 0; height: 1px; background: var(--stroke-medium); }
  .main { flex: 1; min-width: 0; }
  .top { display: flex; align-items: baseline; gap: var(--space-small); }
  .name { flex: 1; font: 600 16px/21px var(--font-sans); letter-spacing: -0.026em; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .time { font: 400 12px/16px var(--font-sans); color: var(--text-secondary); }
  .pv { display: flex; align-items: center; gap: var(--space-xs); margin-top: var(--space-xxs); font: 500 15px/20px var(--font-sans); color: var(--text-secondary); }
  .pv span.t { flex: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .pills { display: flex; gap: var(--space-small); margin-top: var(--space-small); overflow: hidden; }
''', body=f'''<div class="list">
  <div class="cr">{av(60,'AM','blue',True)}<div class="main"><div class="top"><span class="name">Arjun Money Expert</span><span class="time">2m</span></div><div class="pv"><span class="t">Working on it…</span><span class="badge action">1</span></div><div class="pills"><span class="pill">Recharge Maa ₹349</span><span class="pill">Pay Airtel ₹999</span></div></div></div>
  <div class="cr">{av(60,'M','pink')}<div class="main"><div class="top"><span class="name">Maa</span><span class="time">4:42 PM</span></div><div class="pv">{ticks('')}<span class="t">Maa, I'm coming on the evening flight</span><span class="badge action">2</span></div><div class="pills"><span class="pill">Find get-together dates</span></div></div></div>
  <div class="cr">{av(60,'SP','teal')}<div class="main"><div class="top"><span class="name">Sharma Parivar</span><span class="time">9:49 AM</span></div><div class="pv"><span class="t">Maa: Thank you beta</span><span class="badge action">3</span></div></div></div>
  <div class="cr">{av(60,'RS','purple')}<div class="main"><div class="top"><span class="name">Rohit Singh</span><span class="time">Yesterday</span></div><div class="pv">{ticks('read')}<span class="t">Toit at 8 works. I'll book the table</span></div></div></div>
</div>''', readme='''# ChatRow

One chat in the chat list.

- **Face:** 60, on the left, 14 from the text. An expert carries the seal in Equal's own look.
- **Name:** the `listTitle` role (16/21 semibold), one line.
- **Time:** `caption` in `text-secondary`, top right.
- **Preview:** the `chip` role (15/20) in medium weight, `text-secondary`, one line. For your own last message it starts with StatusTicks; in a group it starts with the sender's name.
- **Unread:** a Badge at the right of the preview.
- **Pills:** up to a row of SuggestionPills under the preview, scrolling sideways.
- **Divider:** `stroke-medium`, from the text column to the edge, none after the last row.
- **Spacing:** 10 above and below, 8 on the left, 12 on the right.

The row is plain on the page (`background-primary`); an open or selected row takes `background-fill`. A row per card was tried and dropped. Swipe left for Archive and Delete, right for Unread and Pin; long-press lifts a preview with its menu.

**You supply** the chat.

Static rendition, hand-written from `Features/Chats/ChatsTab.swift` (ChatRow, HomeRowStyle).
''')

MSG_DEFAULT = f'''<div class="thread">
  <div class="b in first">Is the new home set up? Are the curtains up yet?</div>
  <div class="b in">And invite everyone in November.<div class="meta">9:32 AM</div></div>
  <div class="b out turn first"><div class="quote"><b>Maa</b>The first batch is ready</div>Wow Maa, my mouth is watering<div class="meta">8:07 PM {ticks('read')}</div></div>
  <div class="b out">Coming on the 13th<div class="meta">4:42 PM {ticks('')}</div></div>
  <div class="b in turn first">Bring a jacket<div class="meta">4:43 PM</div></div>
</div>'''
C['MessageBubble'] = dict(group='Chats', height=900, css=BUBCSS + TICKCSS, body=f'''<p class="sub" style="margin-top:0">Default look</p>
{MSG_DEFAULT}
<p class="sub">Equal's own look</p>
<div class="own">{MSG_DEFAULT}</div>''', readme='''# MessageBubble

A message in a chat: theirs on the left, yours on the right.

**Runs.** One sender's messages in a row (the same day) are a run.

- **Tail:** the first bubble of a run has a square top corner (`radius-role-bubble-tail`, 0) on its sender's side: top left for theirs, top right for yours. The rest of the run has no tail.
- **Spacing:** `layout-bubble-run-gap` (2) inside a run, `layout-bubble-turn-gap` (16) when the sender changes, so whose messages are whose is clear at a glance.

**The two looks**

| | Default look | Equal's own look |
| --- | --- | --- |
| Yours | `component-chat-bubble-user-background` (pale green) | `component-chat-bubble-user-background-own` (warm oat) |
| Theirs | `component-chat-bubble-other-background` with a `stroke-subtle` edge | The same |
| Corners | `radius-role-bubble` (16) | `radius-role-bubble-own` (20) |
| Read ticks | Blue | Green |
| Quoted reply in yours | The green tint (`fill-brand-medium`) | `component-chat-bubble-user-tile` |

Both sit on the doodle wallpaper over the chat surface.

**Inside:** 8 above and below, 12 either side; the message in `body` (17/22). Time and StatusTicks are `caption` in `text-secondary`, bottom right. A quoted reply has a 3 rule and the sender's name in `text-action`. A tile inside your own bubble (a call, a file) is `component-chat-bubble-user-tile`; inside theirs it is `background-elevated`.

Bubbles take at most 80% of the width.

**You supply** the text, whose it is, the time and the delivery state. The thread says which bubble is first in its run.

Static rendition, hand-written from `Features/Chats/MessageViews.swift`. The wallpaper is left out.
''')

C['GroupThread'] = dict(group='Chats', height=560, css=BUBCSS + AVCSS + TICKCSS, body=f'''<div class="thread">
  <div class="grow">{av(32,'KC')}<div class="b in first"><span class="who">Kamla Chachi</span>You look into it, you understand all this<div class="meta">9:41 AM</div></div></div>
  <div class="sys">Gaurav added Anjali</div>
  <div class="grow turn">{av(32,'GS','teal')}<div class="b in first"><span class="who">Gaurav Saxena</span><span class="mention">@Anjali</span> can you help us with the pre-auth?</div></div>
  <div class="grow"><span class="slot"></span><div class="b in">It is for Papa's knee surgery<div class="meta">9:44 AM</div></div></div>
  <div class="grow turn">{av(32,'AN','purple',True)}<div class="b in first"><span class="who expert">Anjali ✓ <small>· Health expert</small></span>Send the policy card and I'll fill it today.<div class="meta">9:46 AM</div></div></div>
  <div class="b out turn first">I will send the policy card<div class="meta">4:11 PM {ticks('read')}</div></div>
</div>''', readme='''# GroupThread

How messages from several people sit together in a group.

- **Face and name once per run.** The sender's face (32) and name show on the first bubble of their run only. The face sits at the top left, where the bubble's square tail corner points. Later bubbles in the run keep the same indent and show neither.
- **Name:** the `chip` role (15/20) in `text-primary` on the bubble's first line. An expert's name is `text-action` followed by the expert seal (16) and "· role" in `helper`, `text-secondary`.
- **Gaps:** 2 inside a run, 16 when the sender changes.
- **Mentions:** "@Name" in the message's size, semibold, in `text-action`, with nothing behind it. No chip or highlight.
- **System lines** ("Gaurav added Anjali") are centred on `background-surface` with `radius-s`, in `text-secondary`.
- **Yours** have no face or name and sit on the right, as in a direct chat.

In Equal's own look an expert's face also carries the seal at its bottom right.

**You supply** the messages; the thread works out the runs.

Static rendition, hand-written from `Features/Chats/MessageViews.swift` and `ChatThreadView.swift`.
''')

C['Composer'] = dict(group='Chats', height=230, css='''
  .bar { display: flex; align-items: center; gap: var(--space-small); margin-bottom: var(--space-compact); }
  .round { width: 40px; height: 40px; border-radius: 50%; background: var(--background-raised); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); display: grid; place-items: center; flex: none; font: 400 24px/1 var(--font-sans); }
  .fieldc { flex: 1; min-width: 0; height: var(--control-height-regular); border-radius: var(--radius-full); background: var(--background-raised); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); display: flex; align-items: center; gap: var(--space-compact); padding: 0 var(--space-medium); font: 400 17px/22px var(--font-sans); color: var(--text-placeholder); }
  .fieldc.typed { color: var(--text-primary); }
  .fieldc span { flex: 1; white-space: nowrap; overflow: hidden; }
  .glyph { width: 20px; height: 20px; border-radius: var(--radius-xs); background: var(--text-primary); flex: none; }
  .mic { width: 40px; height: 40px; border-radius: 50%; background: var(--button-primary); color: var(--text-on-action); display: grid; place-items: center; flex: none; }
''', body='''<div class="bar"><span class="round">+</span><div class="fieldc"><span>Message Maa</span><i class="glyph"></i><i class="glyph"></i><i class="glyph"></i></div><span class="mic"><svg width="18" height="18" viewBox="0 0 18 18"><rect x="6.5" y="2" width="5" height="9" rx="2.5" fill="currentColor"/><path d="M4 9a5 5 0 0010 0M9 14v2.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></span></div>
<div class="bar"><span class="round">+</span><div class="fieldc typed"><span>On my way</span></div><span class="mic"><svg width="18" height="18" viewBox="0 0 18 18"><path d="M3 9l12-6-4 6 4 6z" fill="currentColor"/></svg></span></div>
<p class="note">Resting, and with text typed (the mic becomes send). The squares stand in for the sticker, pay and camera icons.</p>''', readme='''# Composer

The bar at the bottom of a chat.

- **Plus:** a 40 disc on `background-raised` with a `stroke-medium` edge that opens the attach sheet.
- **Field:** a full capsule, 48 tall, on `background-raised` with a `stroke-medium` edge. The placeholder ("Message Maa") is `text-placeholder` in `body`; what you type is `text-primary`. Sticker, pay and camera sit at its right while it is empty.
- **Mic and send:** a 40 disc in `button-primary` with a `text-on-action` glyph. It is the mic while the field is empty and send once there is text. Holding the mic records a voice note.

Brand green stays on this button in both looks.

Under the chat, Equal's strip holds Equal's mark and up to two suggestion chips; tapping the mark pulls Equal's sheet up from behind the chat.

**You supply** the chat; the bar keeps its own draft.

Static rendition, hand-written from `Features/Equal/Evolve/BarV3.swift` and `Features/Chats/VoiceComposer.swift`.
''')

C['Field'] = dict(group='Inputs', height=470, css='''
  .f { display: flex; flex-direction: column; gap: var(--space-optical6); margin-bottom: var(--space-compact); }
  .f label { font: 400 15px/20px var(--font-sans); color: var(--text-secondary); padding-left: var(--space-xs); }
  .box { display: flex; align-items: center; gap: var(--space-optical10); min-height: var(--control-height-large); padding: 0 var(--space-medium); border-radius: var(--radius-full); background: var(--background-raised); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); font: 400 17px/22px var(--font-sans); letter-spacing: -0.026em; color: var(--text-primary); }
  .box.ph { color: var(--text-placeholder); }
  .box.focus { box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--text-primary); }
  .box.err { box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--feedback-error); }
  .box.search { min-height: var(--control-height-regular); padding: 0 var(--space-optical14); }
  .box.multi { align-items: flex-start; border-radius: var(--radius-role-inner); padding: var(--space-compact) var(--space-medium); min-height: 66px; }
  .help { font: 400 13px/18px var(--font-sans); color: var(--feedback-error); padding-left: var(--space-xs); }
  .mag { color: var(--text-secondary); flex: none; }
''', body='''<div class="f"><label>Group name</label><div class="box ph">Name this group</div></div>
<div class="f"><div class="box focus">Family</div></div>
<div class="f"><div class="box err">98765</div><span class="help">Enter a 10-digit number</span></div>
<div class="f"><div class="box search ph"><svg class="mag" width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><circle cx="9" cy="9" r="5.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M13.5 13.5L17 17" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>Search settings</div></div>
<div class="f"><div class="box multi ph">Add more detail (Optional)</div></div>''', readme='''# Field

A text field, and the search field built on it.

**Use it** wherever a person types: a name, a number, more detail, a search.

A single-line field is a full capsule, 56 tall with 16 either side, on `background-raised` with a `stroke-medium` edge. The text is 17/22 in `text-primary`; the placeholder is `text-placeholder`. Focused, the edge turns `text-primary`. With an error, the edge and the line under the field are `feedback-error`.

A multi-line field keeps the same ground and edge with `radius-role-inner` (8) corners and 12 above and below.

Search is 48 tall with 14 either side and a 20 magnifier in `text-secondary`. A clear button appears once there is text.

**You supply** the placeholder and the text; optionally a label above (15/20, `text-secondary`), a helper or error line under it (13/18), a prefix, and the number of lines.

Static rendition, hand-written from `DesignSystem/TextFields.swift`.
''')

SELCSS = '''
  .item { display: inline-flex; align-items: center; gap: var(--layout-row-gap); font: 400 15px/20px var(--font-sans); }
  .radio { width: var(--icon-medium); height: var(--icon-medium); border-radius: 50%; box-sizing: border-box; border: var(--stroke-width-thick) solid var(--text-secondary); display: grid; place-items: center; flex: none; }
  .radio.on { border-color: var(--text-primary); }
  .radio.on::after { content: ""; width: 10px; height: 10px; border-radius: 50%; background: var(--text-primary); }
  .cb { width: var(--icon-medium); height: var(--icon-medium); border-radius: var(--radius-xs); box-sizing: border-box; border: var(--stroke-width-medium) solid var(--text-secondary); display: grid; place-items: center; flex: none; }
  .cb.on { border: 0; background: var(--text-primary); color: var(--background-sheet); }
  .promise { display: flex; align-items: flex-start; gap: var(--layout-row-gap); padding: var(--layout-row-padding) var(--layout-card-padding); border-radius: var(--radius-m); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); font: 400 13px/18px var(--font-sans); letter-spacing: -0.026em; }
'''
C['Selection'] = dict(group='Inputs', height=330, css=SELCSS + '''
  .pane { background: var(--background-sheet); }
''', body=f'''<div class="wrap">
  <span class="item"><span class="radio on"></span>8 hours</span>
  <span class="item"><span class="radio"></span>1 week</span>
  <span class="item"><span class="cb on">{CHECK}</span>Ticked</span>
  <span class="item"><span class="cb"></span>Not ticked</span>
</div>
<p class="note">Radio and checkbox are ink, never green.</p>
<div class="promise" style="margin-bottom:var(--space-small)"><span class="cb on">{CHECK}</span><span>I understand that by deleting my account, all my data will be permanently deleted.</span></div>
<div class="promise"><span class="cb"></span><span>I confirm that I have successfully removed call forwarding from my device and I am ready to proceed with account logout</span></div>''', readme='''# Selection

The radio, the checkbox, and the confirmation you tick before a button works.

**Use a radio** to pick one of a few options and **a checkbox** to agree to something. For picking several short options, use filter Chips instead.

Both are 20. On is `text-primary`: a ring with a dot for the radio, a filled square with the tick in the surface colour for the checkbox (radius 4). Off is a `text-secondary` ring or square. Neither ever turns green: green is kept for the one action on the screen.

**A confirmation** is a checkbox beside its sentence in the `helper` role (13/18), inside a rounded outline (`radius-m`, a `stroke-medium` edge, 12 above and below, 16 either side). The whole box is tappable. It sits directly above the button it unlocks, and that button stays disabled until it is ticked. Logout, delete and revoke consent all use it.

**You supply** the sentence or label and the on state. The row around a radio or checkbox owns the tap.

Static rendition, hand-written from `DesignSystem/RowsCardsSheets.swift` (EqualRadio) and `Features/You/AccountData.swift` (Checkbox, Promise).
''')

SWCSS = '''
  .sw { width: 51px; height: 31px; border-radius: var(--radius-full); background: var(--component-toggle-track); position: relative; flex: none; }
  .sw::after { content: ""; position: absolute; top: 2px; left: 2px; width: 27px; height: 27px; border-radius: 50%; background: #ffffff; box-shadow: 0 1px 2px #0000000d, 0 2px 6px #00000029; }
  .sw.on { background: var(--button-primary); }
  .sw.on::after { left: 22px; }
'''
C['Toggle'] = dict(group='Inputs', height=170, css=SWCSS + '''
  .item { display: flex; align-items: center; gap: var(--layout-row-gap); font: 600 15px/20px var(--font-sans); margin-bottom: var(--space-compact); }
''', body='''<span class="item"><span class="sw on"></span>Allow AI Data Sharing</span>
<span class="item"><span class="sw"></span>Read receipts</span>''', readme='''# Toggle

The phone's own switch, tinted `button-primary` when on.

**Use it** in a settings row for something that is on or off right away. If turning it off has consequences (AI Data Sharing), ask first with a dialog and only then change it.

On is `button-primary`; off and disabled are the system's own look. The whole row toggles, so the switch itself only shows the state. The row reads its title, then "On" or "Off", to VoiceOver.

**You supply** the row's title, an optional line under it, and the state.

Static rendition of the native iOS switch, hand-written from `Features/You/YouUi.swift` (YouToggleRow, EqualSwitch).
''')

C['SettingsCard'] = dict(group='Lists', height=330, css=SWCSS + '''
  .head { margin: 0 0 var(--layout-section-header-gap); font: 600 15px/20px var(--font-sans); letter-spacing: -0.026em; text-transform: uppercase; color: var(--text-secondary); }
  .card { background: var(--background-surface); border-radius: var(--radius-role-card); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); }
  .r { display: flex; align-items: center; gap: var(--layout-row-gap); padding: var(--layout-row-padding) var(--layout-card-padding); min-height: 56px; box-sizing: border-box; position: relative; }
  .r + .r::before { content: ""; position: absolute; top: 0; left: var(--layout-card-padding); right: var(--layout-card-padding); height: 1px; background: var(--stroke-medium); }
  .ic { width: var(--icon-large); height: var(--icon-large); border-radius: var(--radius-s); background: var(--text-primary); flex: none; }
  .ic.red { background: var(--feedback-error); }
  .t { flex: 1; display: flex; flex-direction: column; gap: var(--layout-row-text-gap); min-width: 0; }
  .t b { font: 600 15px/20px var(--font-sans); letter-spacing: -0.026em; }
  .t span { font: 400 12px/16px var(--font-sans); letter-spacing: -0.026em; color: var(--text-secondary); }
  .chev { color: var(--text-secondary); flex: none; }
''', body=f'''<p class="head">Privacy and security</p>
<div class="card">
  <div class="r"><span class="ic"></span><div class="t"><b>Privacy Policy</b><span>How your data is used and protected</span></div>{CHEV}</div>
  <div class="r"><span class="ic"></span><div class="t"><b>AI Data Sharing</b><span>Manage data sharing</span></div><span class="sw on"></span></div>
  <div class="r"><span class="ic red"></span><div class="t"><b>Delete Account</b><span>Permanently delete account data</span></div>{CHEV}</div>
</div>''', readme='''# SettingsCard

A card of rows under a section header: the profile page and every settings screen.

**Use it** for any list of settings or destinations. Group related rows in one card; start a new card with its own header for a new subject.

- **Header:** the `sectionHeader` role, uppercased, on the screen margin, 32 above and 12 below.
- **Card:** `background-surface`, `radius-role-card` (16), a `stroke-subtle` edge, no shadow.
- **Row:** 16 either side, 12 above and below, at least 56 tall. A 24 icon in `text-primary`, 12 to the text, `rowTitle` over `rowDetail` with 4 between.
- **Trailing:** a chevron in `text-secondary` if the row goes somewhere, a Toggle if it switches something.
- **Divider:** `stroke-medium`, inset 16 on both sides, on every row but the first, in whole pixels.

A destructive row keeps its words in ink and turns only its icon `feedback-error`.

The profile can be one page with every setting, or the profile alone with a gear that opens Settings as its own page; both use these cards.

**You supply** each row's icon, title, optional detail and what its trailing edge holds. The squares here stand in for icons.

Static rendition, hand-written from `Features/You/YouUi.swift` (YouCard, YouRow, YouSectionTitle, YouRowDivider).
''')

C['Sheet'] = dict(group='Overlays', height=560, css=SELCSS + BTNCSS + '''
  .pane { background: linear-gradient(var(--background-overlay), var(--background-overlay)), var(--background-primary); padding: var(--space-large) var(--space-small) 0; display: flex; flex-direction: column; }
  .tag { color: #ffffff; }
  .sheet { margin-top: auto; background: var(--background-sheet); border-radius: var(--radius-role-sheet) var(--radius-role-sheet) 0 0; padding: var(--space-small) var(--layout-sheet-margin) var(--space-large); box-shadow: var(--elevation-level3); }
  .grab { width: 36px; height: 5px; border-radius: var(--radius-full); background: var(--stroke-strong); margin: 0 auto var(--space-comfortable); }
  .topr { display: flex; align-items: center; justify-content: space-between; }
  .mark { width: 48px; height: 48px; border-radius: 50%; background: var(--background-raised); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); display: grid; place-items: center; color: var(--feedback-error); }
  .step { font: 400 12px/16px var(--font-sans); color: var(--text-secondary); }
  h2 { margin: var(--space-medium) 0 0; font: 700 22px/28px var(--font-sans); letter-spacing: -0.026em; color: var(--text-primary); }
  .subl { margin: var(--layout-title-gap) 0 0; font: 400 15px/20px var(--font-sans); color: var(--text-secondary); }
  .chips { display: flex; flex-wrap: wrap; gap: var(--space-compact) var(--space-small); margin-top: var(--space-comfortable); }
  .chip-f { display: inline-flex; align-items: center; height: var(--control-height-small); padding: 0 var(--space-compact); border-radius: var(--radius-full); font: 600 15px/20px var(--font-sans); color: var(--text-primary); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); }
  .chip-f.on { background: var(--background-fill); box-shadow: none; }
  .promise { margin-top: var(--space-comfortable); color: var(--text-primary); }
  .eq-btn.full { margin-top: var(--space-small); }
''', body=f'''<div class="sheet">
  <div class="grab"></div>
  <div class="topr"><span class="mark"><svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h14M10 7V5h4v2M7 7l1 12h8l1-12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span class="step">Step 2 of 3</span></div>
  <h2>Delete Account</h2>
  <p class="subl">This action will permanently remove your account and all data associated with it</p>
  <div class="chips"><span class="chip-f on">Found a better option</span><span class="chip-f">Privacy concerns</span><span class="chip-f">Other</span></div>
  <div class="promise"><span class="cb on">{CHECK}</span><span>I understand that by deleting my account, all my data will be permanently deleted.</span></div>
  <button class="eq-btn danger full" style="margin-top:var(--space-compact)">Delete Account</button>
  <button class="eq-btn textb full">No, I want to stay</button>
</div>''', readme='''# Sheet

A bottom sheet for one decision or one short flow.

**Use it** to confirm something, collect a little input, or walk through a few steps without leaving the screen. A flow with several steps stays in one sheet that changes height; it does not swap sheets.

Every sheet has the same parts, top to bottom:

1. **Handle**, centred. Only one.
2. **Mark and place:** the flow's icon on a 48 disc (`background-raised` with a `stroke-subtle` edge), red for a destructive flow, a tick when done, a warning if it failed. "Step 2 of 3" sits opposite while there is more than one step.
3. **Title** in `sheetTitle`, 16 under the mark, and **a line under it** in `rowBody`, `text-secondary`, 8 below.
4. **What there is to do**, 20 below: raised cards (`background-raised`, `radius-role-card`), a Field, or a wrapping row of filter Chips (the reasons on Delete Account, any number of them).
5. **Buttons at the bottom:** a confirmation to tick (see Selection) directly above the one primary or danger Button, then a text Button as the way out.

The sheet is `background-sheet` with `radius-role-sheet` (28) top corners and 24 either side. It is exactly as tall as the step it shows, up to `ratio-sheet-max-height` (90%) of the screen; past that its content scrolls. While you type it goes full height. Layers on a sheet are lighter than the sheet.

Logout, Delete Account and revoking AI data sharing all end on the same last step ("One last step before you go": remove call forwarding), then a two-step progress, then done or the failure state with Try Now and Email Support.

**You supply** the icon, title, line, content and buttons for each step.

Static rendition, hand-written from `Features/You/AccountData.swift` (AccountFlowSheet). The preview puts the reasons and the confirmation in one step to show both; in the app they are steps 1 and 2.
''')

C['ProfileCards'] = dict(group='Profile', height=560, css='''
  .two { display: grid; grid-template-columns: 1fr 1fr; gap: var(--layout-card-spacing); }
  .pc { border-radius: var(--radius-role-card); padding: var(--layout-card-padding); min-height: 150px; box-sizing: border-box; border: var(--stroke-width-medium) solid transparent; position: relative; overflow: hidden; }
  .calls { background: radial-gradient(120px 120px at 100% 0%, var(--fill-brand-medium), transparent 70%) padding-box, linear-gradient(var(--background-surface), var(--background-surface)) padding-box, linear-gradient(135deg, var(--button-primary), var(--fill-brand-medium), var(--brand-green), var(--button-primary)) border-box; }
  .plan { background: linear-gradient(135deg, var(--component-plan-card-tint), var(--background-surface), var(--component-plan-card-tint)) padding-box, linear-gradient(135deg, var(--component-plan-card-gold-deep), var(--component-plan-card-gold-pale), var(--component-plan-card-gold), var(--component-plan-card-gold-deep)) border-box; }
  .disc { width: 36px; height: 36px; border-radius: 50%; background: var(--button-primary); display: inline-block; }
  .plan .disc { background: linear-gradient(135deg, var(--component-plan-card-gold-pale), var(--component-plan-card-gold)); }
  .tp { display: flex; justify-content: space-between; align-items: flex-start; }
  .on { display: inline-flex; align-items: center; gap: var(--space-xs); height: 24px; padding: 0 var(--space-small); border-radius: var(--radius-full); background: var(--fill-brand-subtle); color: var(--text-action); font: 600 13px/18px var(--font-sans); }
  .on i { width: 8px; height: 8px; border-radius: 50%; background: var(--text-action); }
  .pro { display: inline-flex; align-items: center; height: 24px; padding: 0 var(--space-small); border-radius: var(--radius-full); background: linear-gradient(135deg, var(--component-plan-card-gold-pale), var(--component-plan-card-gold)); color: #111111; font: 600 12px/16px var(--font-sans); letter-spacing: 0; }
  .pc h3 { margin: var(--space-compact) 0 var(--space-xxs); font: 600 16px/21px var(--font-sans); letter-spacing: -0.026em; }
  .plan h3 { font: 600 20px/25px var(--font-sans); }
  .pc p { margin: 0; font: 400 13px/18px var(--font-sans); color: var(--text-secondary); }
  .plan .renew { margin-top: var(--space-compact); font: 600 13px/18px var(--font-sans); color: var(--component-plan-card-gold-text); }
  .voice { margin-top: var(--space-compact); font: 600 13px/18px var(--font-sans); color: var(--text-primary); }
  .noticed { margin-top: var(--layout-card-spacing); border-radius: var(--radius-role-card); padding: var(--layout-card-padding); background: radial-gradient(160px 120px at 50% 60%, var(--fill-brand-subtle), transparent 70%), var(--background-surface); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); }
  .nh { display: flex; align-items: center; gap: var(--space-small); font: 600 15px/20px var(--font-sans); color: var(--text-secondary); }
  .nh .disc { width: 24px; height: 24px; }
  .nh .kind { margin-left: auto; width: 32px; height: 32px; border-radius: 50%; background: var(--background-elevated); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); }
  .noticed .bd { margin: var(--space-compact) 0 var(--space-xs); font: 400 17px/22px var(--font-sans); letter-spacing: -0.026em; color: var(--text-primary); }
  .noticed .src { font: 400 12px/16px var(--font-sans); color: var(--text-secondary); }
  .acts { display: flex; gap: var(--space-small); margin-top: var(--space-medium); }
  .rem { display: inline-flex; align-items: center; height: var(--control-height-small); padding: 0 var(--space-compact); border-radius: var(--radius-full); background: var(--background-elevated); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); font: 600 15px/20px var(--font-sans); }
  .x { width: var(--control-height-small); height: var(--control-height-small); border-radius: 50%; background: var(--background-elevated); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); display: grid; place-items: center; color: var(--text-secondary); font: 400 14px/1 var(--font-sans); }
''', body='''<div class="two">
  <div class="pc calls"><div class="tp"><span class="disc"></span><span class="on"><i></i>On</span></div><h3>Equal on calls</h3><p>On · answers unknown calls</p><div class="voice">Voice: Meera</div></div>
  <div class="pc plan"><div class="tp"><span class="disc"></span><span class="pro">PRO</span></div><p style="margin-top:var(--space-compact)">Your plan</p><h3 style="margin-top:0">Equal Pro</h3><div class="renew">Renews 12 Dec</div></div>
</div>
<div class="noticed"><div class="nh"><span class="disc"></span>Equal noticed<span class="kind"></span></div><p class="bd">Your usual orders: Meghana's biryani (4 times), Filter coffee (every morning).</p><span class="src">From your orders</span><div class="acts"><span class="rem">✓ Remember</span><span class="x">✕</span></div></div>''', readme='''# ProfileCards

The three feature cards on the profile. They are the only cards that stand apart from the settings rows.

**Equal on calls**
- `background-surface` with a soft `text-action` glow in the top right corner and a gradient edge in the primary green (`button-primary`, a faint pass of it, `brand-green`, `button-primary`).
- Equal's mark, an On or Paused pill, what it answers, and the voice beside a small level meter that moves while Equal is on.
- Paused: no glow and a plain `stroke-subtle` edge.

**Your plan**
- A champagne ground (`component-plan-card-tint` to the surface and back) with a gold foil edge (`component-plan-card-gold-deep`, `-gold-pale`, `-gold`).
- A foil seal with Equal's mark, a PRO badge, fine rings in the corner, and a band of light (`component-plan-card-sheen`) that crosses every six seconds; still under Reduce Motion.
- Light in light mode; deep and warm in dark. "Renews" is `component-plan-card-gold-text`.

**Equal noticed**
- `background-surface` with three soft blurred blooms. Equal's mark and "Equal noticed" at the top, a round chip for the kind opposite.
- The words as one paragraph in `body`, with where Equal got it under them in `caption`, `text-secondary`.
- Remember and a round ✕ along the bottom. Cards are 320 wide and all one height, in a sideways carousel.

None of the three has a shadow under it.

**You supply** the state for each; tapping the first two opens their settings.

Static rendition, hand-written from `Features/You/ProfileHubCards.swift`. Equal's glyph, the meter, the rings, the sheen and the bloom hues are not drawn here.
''')

C['HeaderBackdrop'] = dict(group='Chats', height=300, css='''
  .pane { padding: 0; position: relative; overflow: hidden; }
  .tag { position: relative; margin: var(--space-medium); }
  .sky { position: absolute; inset: 0 0 auto 0; height: 220px; background: radial-gradient(170px 170px at 82% -10%, var(--component-ambient-glow), transparent 70%), radial-gradient(130px 130px at 22% 30%, var(--component-ambient-glow-cool), transparent 70%), radial-gradient(110px 110px at 55% 55%, var(--component-ambient-glow), transparent 70%), var(--component-ambient-wash); -webkit-mask-image: linear-gradient(#000 20%, transparent); mask-image: linear-gradient(#000 20%, transparent); }
  .hd { position: relative; padding: var(--space-xl) var(--space-medium) 0; }
  .logo { font: 700 28px/34px var(--font-sans); letter-spacing: -0.026em; color: var(--text-action); }
  .line { margin-top: var(--space-xs); font: 600 15px/20px var(--font-sans); color: var(--text-action); }
  .line span { font-weight: 400; color: var(--text-secondary); }
  .chips { display: flex; gap: var(--space-small); margin-top: var(--space-large); }
  .fc { display: inline-flex; align-items: center; height: var(--control-height-small); padding: 0 var(--space-compact); border-radius: var(--radius-full); font: 600 15px/20px var(--font-sans); color: var(--text-primary); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-medium); }
  .fc.on { background: var(--background-fill); box-shadow: none; }
''', body='''<div class="sky"></div>
<div class="hd"><div class="logo">equal ai</div><div class="line">See today's weather <span>· Wed, Dec 9</span></div>
<div class="chips"><span class="fc on">All</span><span class="fc">Family</span><span class="fc">Work</span><span class="fc">Friends</span></div></div>''', readme='''# HeaderBackdrop

The quiet picture behind the top of the chat list.

It runs from the status bar down through the header and fades to nothing at the bottom of the filter chips, on an eased curve so it never ends on a line. It sits behind the list's rows and scrolls away with them.

- **With the weather shown** (location shared): a sky. A blue wash, a soft sun with slow rays and a drifting cloud when clear or sunny; gold and more cloud when breezy; grey with a dim sun when cloudy; a darker wash, darker clouds and thin rain when raining; indigo, a crescent and twinkling stars at night. Colours are `component-weather-*`.
- **Without it:** Equal's own picture. A `component-ambient-wash` of green at 2% and three soft glows, two in `component-ambient-glow` and one in `component-ambient-glow-cool`, that drift side to side over a minute or two and swell very slightly.

Everything here is very faint, on purpose: if you notice it before the logo, it is too strong. It is decoration: hidden from VoiceOver, never takes a touch, and holds still under Reduce Motion.

**You supply** nothing; it follows the hour, the weather and whether location is shared.

Static rendition of the no-location picture, hand-written from `Features/Chats/WeatherSky.swift`. The logo is plain text here, not the wordmark, and nothing moves.
''')

C['ExpertsAndConnectors'] = dict(group='Profile', height=470, css=AVCSS + BTNCSS + '''
  .tile { background: var(--background-surface); border-radius: var(--radius-role-card); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); padding: var(--layout-card-padding); }
  .grid { display: grid; grid-template-columns: 1fr 1fr; gap: var(--layout-card-spacing); margin-bottom: var(--layout-card-spacing); }
  .tile .tp { display: flex; justify-content: space-between; align-items: flex-start; }
  .rate { font: 400 12px/16px var(--font-sans); color: var(--text-secondary); }
  .tile h3 { margin: var(--space-compact) 0 0; font: 600 16px/21px var(--font-sans); letter-spacing: -0.026em; }
  .tile .nm { font: 400 13px/18px var(--font-sans); color: var(--text-secondary); }
  .tile p { margin: var(--space-xs) 0 var(--space-compact); font: 400 12px/16px var(--font-sans); color: var(--text-secondary); min-height: 32px; }
  .cr { display: flex; align-items: center; gap: var(--layout-row-gap); padding: var(--layout-row-padding) var(--layout-card-padding); position: relative; }
  .cr + .cr::before { content: ""; position: absolute; top: 0; left: var(--layout-card-padding); right: var(--layout-card-padding); height: 1px; background: var(--stroke-medium); }
  .app { width: 40px; height: 40px; border-radius: var(--radius-s); background: var(--background-elevated); box-shadow: inset 0 0 0 var(--stroke-width-thin) var(--stroke-subtle); flex: none; }
  .ct { flex: 1; min-width: 0; display: flex; flex-direction: column; gap: var(--layout-row-text-gap); }
  .ct b { font: 600 15px/20px var(--font-sans); }
  .ct span { font: 400 12px/16px var(--font-sans); color: var(--text-secondary); }
  .ok { color: var(--text-action); font: 600 13px/18px var(--font-sans); }
''', body=f'''<div class="grid">
  <div class="tile"><div class="tp">{av(48,'S','blue')}<span class="rate">★ 4.8</span></div><h3>Food</h3><div class="nm">Sameer</div><p>Your usual, a table for four, or lunch for the team.</p><button class="eq-btn outline small full">Chat</button></div>
  <div class="tile"><div class="tp">{av(48,'M','orange')}<span class="rate">★ 4.8</span></div><h3>Money</h3><div class="nm">Meera</div><p>Bills, recharges and renewals, on time.</p><button class="eq-btn outline small full">Chat</button></div>
</div>
<div class="tile" style="padding:0">
  <div class="cr"><span class="app"></span><div class="ct"><b>Swiggy</b><span>Order food · Used by Food</span></div><span class="ok">✓ Connected</span></div>
  <div class="cr"><span class="app"></span><div class="ct"><b>Google Calendar</b><span>See your day · Used by Plans</span></div><button class="eq-btn outline small">Connect</button></div>
</div>''', readme='''# ExpertsAndConnectors

Two separate pages off the profile: who works for you, and the apps they may use.

**Experts**
- A line on what experts are, then "Always on" with the Call Expert as its own card, then a two-column grid of tiles.
- **Tile:** `background-surface`, `radius-role-card`, a `stroke-subtle` edge, at least 200 tall, all the same height. Face (48) and rating, what the expert is for in `listTitle`, their name in `helper`, a two-line tagline in `rowDetail`, and an outline Chat button across the bottom.
- No status lines in green on the cards.

**Connectors**
- A line on what connectors are for, search, and filter Chips (All, Connected, Everyday, Payments).
- A Connected group and a Not connected group. Each row: the app's mark on an elevated tile, its name in `rowTitle`, what it is for and which experts use it in `rowDetail`.
- **Trailing:** connected rows show a tick and a menu to disconnect; the rest show an outline Connect pill.

**You supply** the experts and the apps; connecting is a switch per app.

Static rendition, hand-written from `Features/You/ExpertsConnectors.swift`. App marks are empty tiles here.
''')

for name, c in C.items():
    d = f'{D}/project/components/{name}'
    os.makedirs(d, exist_ok=True)
    open(d + '/preview.html', 'w').write(page(c['group'], c['height'], c['css'], c['body']))
    open(d + '/README.md', 'w').write(c['readme'])
print(len(C), list(C))
