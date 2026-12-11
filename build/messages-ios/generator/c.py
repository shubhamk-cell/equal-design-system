# CardsAndPolls (11 Dec 2026)
CARDCSS = TICKCSS + '''
  .kc { width: 280px; border-radius: var(--radius-role-bubble-own); overflow: hidden; font-family: var(--font-sans); box-sizing: border-box; text-align: left; }
  .kc.in { background: var(--component-chat-bubble-other-background); border: 1px solid var(--stroke-subtle); }
  .kc.out { background: var(--component-chat-bubble-user-background-own); }
  .kc .body { padding: 9px 12px 4px; display: grid; gap: 8px; }
  .kc .hd { font: 600 13px/20px var(--font-sans); color: var(--text-secondary); }
  .kc .tt { font: 400 16px/24px var(--font-sans); color: var(--text-primary); }
  .kc .rw { display: flex; justify-content: space-between; font: 400 15px/20px var(--font-sans); color: var(--text-secondary); }
  .kc .rw b { font-weight: 400; color: var(--text-primary); }
  .kc .meta { display: flex; justify-content: space-between; align-items: center; padding: 0 12px 9px; font: 400 12px/16px var(--font-sans); color: var(--text-secondary); gap: 8px; }
  .kc .meta .t { display: inline-flex; align-items: center; gap: var(--space-xs); margin-left: auto; }
  .kc .act { border-top: 1px solid var(--stroke-medium); min-height: 44px; display: grid; place-items: center; font: 600 15px/20px var(--font-sans); color: var(--text-action); }
  .kc .act.ink { color: var(--text-primary); font-weight: 500; font-size: 14px; }
  .pills { display: flex; gap: 8px; }
  .pl { height: 32px; padding: 0 16px; border-radius: 999px; display: inline-flex; align-items: center; font: 600 13px/18px var(--font-sans); color: var(--text-primary); background: var(--background-fill); }
  .out .pl, .pl.own { background: var(--component-chat-bubble-user-tile); }
  .pl.yes { background: var(--component-answer-yes-fill); color: var(--component-answer-yes-text); }
  .pl.other { background: var(--component-answer-other-fill); color: var(--component-answer-other-text); }
  .oat { background: var(--component-chat-bubble-user-background-own); padding: 12px; border-radius: 12px; }
  .po { position: relative; height: 44px; border-radius: var(--radius-s); overflow: hidden; display: flex; align-items: center; gap: 8px; padding: 0 12px; font: 400 15px/20px var(--font-sans); color: var(--text-primary); background: var(--background-fill); width: 236px; box-sizing: border-box; }
  .po i { position: absolute; left: 0; top: 0; bottom: 0; background: var(--fill-brand-medium); }
  .po.own { background: var(--component-chat-bubble-user-tile); }
  .po.own i { background: var(--component-chat-bubble-user-fill); }
  .po span, .po em { position: relative; }
  .po .rg { width: 18px; height: 18px; border-radius: 50%; border: 2px solid var(--text-secondary); box-sizing: border-box; flex: none; }
  .po .ck { width: 18px; height: 18px; border-radius: 50%; background: var(--text-action); flex: none; }
  .po em { margin-left: auto; font: 400 12px/16px var(--font-sans); color: var(--text-secondary); font-style: normal; }
'''
def pill(label, cls=''): return f'<span class="pl {cls}">{label}</span>'
def popt(label, share, n, cls='', mine=False):
    return f'<div class="po {cls}"><i style="width:{share}%"></i><span class="{"ck" if mine else "rg"}"></span><span>{label}</span><em>{n}</em></div>'
def kcard(side, inner, state, time, acts, tk=''):
    st = f'<span>{state}</span>' if state else ''
    a = ''.join(f'<div class="act {c}">{l}</div>' for l, c in acts)
    return f'<div class="kc {side}"><div class="body">{inner}</div><div class="meta">{st}<span class="t">{time} {tk}</span></div>{a}</div>'
RS = '<div class="hd">Who\'s coming</div><div class="tt">Dinner at Toit</div>'
C3['CardsAndPolls'] = dict(group='Messages', css=CARDCSS, body='\n'.join([
    grid('Card order', [
        cell('incoming, two actions', kcard('in', '<div class="hd">Asks for your location</div><div class="tt">So Ravi finds your gate</div>', '', '11:04 AM', [('Allow', ''), ('Not now', 'ink')]), 'content, time, then actions'),
        cell('state and a link', kcard('in', '<div class="hd">Asks for your location</div><div class="tt">So Ravi finds your gate</div>', 'Shared', '11:09 AM', [('Manage', '')]), 'state left, time right; the link is the last action'),
        cell('yours', kcard('out', RS + '<div class="pills">' + pill('Yes', 'yes') + pill('Maybe') + pill('No') + '</div><div class="rw">When <b>Sun · 8 PM</b></div>', '2 yes · 0 maybe', '11:01 AM', [('Add to calendar', '')], ticks('read own')), 'time and ticks end the content'),
    ], 'one'),
    grid("Who's coming pills", [
        cell('not chosen', pill('Maybe'), 'background-fill'),
        cell('not chosen, your card', f'<span class="oat">{pill("Maybe", "own")}</span>', 'chat-bubble-user-tile'),
        cell('Yes, chosen', pill('Yes', 'yes'), 'answer-yes-fill, answer-yes-text'),
        cell('Maybe, chosen', pill('Maybe', 'other'), 'answer-other-fill, answer-other-text'),
        cell('No, chosen', pill('No', 'other'), 'answer-other-fill: never green'),
    ]),
    grid('Poll rows', [
        cell('incoming, not voted', popt('Maggi', 0, ''), 'track background-fill'),
        cell('incoming, share', popt('Biryani', 50, 2), 'share fill-brand-medium'),
        cell('yours, share', f'<span class="oat">{popt("Biryani", 50, 2, "own")}</span>', 'track user-tile, share user-fill'),
        cell('yours, your vote', f'<span class="oat">{popt("Dal-chawal", 50, 2, "own", True)}</span>', 'check text-action'),
    ], 'one'),
    grid('Poll in your bubble', [
        cell('voted', '<div class="kc out"><div class="body"><div class="hd">Poll</div><div class="tt" style="font-weight:600;font-size:15px">Dinner tonight?</div>' + popt('Biryani', 50, 2, 'own') + popt('Dal-chawal at home', 50, 2, 'own', True) + popt('Maggi', 0, 0, 'own') + '</div><div class="meta"><span>4 of 4 voted</span><span class="t">11:09 AM ' + ticks('read own') + '</span></div><div class="act">View votes</div></div>', 'count and time share a line; View votes is last'),
    ], 'one'),
]), readme=readme('CardsAndPolls', 'Thread cards, the Who\'s coming pills and the poll: where the time, status and actions sit, and which fills they use.',
    '`equal_card` version 2, `rsvp_answers` version 2, `message_poll` version 3.',
    [('direction', 'in, out', 'in', 'Whose card it is'),
     ('state', 'Text', 'none', 'At most three words; left of the time'),
     ('time', 'Text', 'required', 'Right of the meta line, with your ticks'),
     ('actions', 'up to 2, plus the link', 'none', 'Always at the bottom')],
    [('Order', '''
1. Header, then the body (text, custom parts, rows, a soft box).
2. One meta line ends the content: the state and its icon on the left when there is one, the time and your delivery ticks on the right.
3. Every action, each under a hairline. The card's link ("View", "Transcript", "See profile", "Manage") is the last action row.'''),
     ('Parts and tokens', '''
| Part | Token |
| --- | --- |
| Meta line | `caption` type, `text-secondary`; 4 above, 9 below |
| Action row | 44 tall, `text-action` (the next step) or `text-primary` |
| Pill, not chosen | `background-fill`; `component-chat-bubble-user-tile` on your own card |
| Pill, Yes chosen | `component-answer-yes-fill`, `component-answer-yes-text` |
| Pill, Maybe or No chosen | `component-answer-other-fill`, `component-answer-other-text` |
| Poll track | `background-fill`; `component-chat-bubble-user-tile` in your bubble |
| Poll share | `fill-brand-medium`; `component-chat-bubble-user-fill` in your bubble |
| Your vote | `text-action` check |'''),
     ('Rules', '''
- Actions are never above the time. A card with no state shows the time alone, with no clock.
- A No is never green. Green is for Yes and for the next step.
- Nothing green is laid on your own bubble as a fill: tracks and shares are tones of the bubble.
- A poll's count shares the time's line; View votes is the bubble's last row.'''),
     ('Accessibility', 'At 2.0x text the time drops under the state and the three pills stack. Every action row is at least 44 tall.')],
    'Static rendition, hand-written from `DesignSystem/EqualCard.swift`, `Features/Chats/LivingCardViews.swift` (RsvpChip) and `Features/Chats/MessageViews.swift` (PollView, PollVotesAction).'))

# VoiceBars (11 Dec 2026): the two voice-first keyboards
import math as _m
def _wave(n, seed):
    return '<span class="wv">' + ''.join(f'<i style="height:{2 + 28 * min(1, abs(_m.sin(i * 0.9 + seed) * 0.6 + _m.sin(i * 2.3 + seed * 2) * 0.4)):.1f}px"></i>' for i in range(n)) + '</span>'
KBD = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><rect x="2" y="5" width="16" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M5 8h1M8 8h1M11 8h1M14 8h1M5 10.5h1M14 10.5h1M7.5 12.5h5M8 10.5h1M11 10.5h1" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>'
PLUSI = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 4v12M4 10h12" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'
STOPI = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="7.75" fill="none" stroke="currentColor" stroke-width="1.5"/><rect x="6.75" y="6.75" width="6.5" height="6.5" rx="1.25" fill="currentColor"/></svg>'
UPI = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 16V4.5M5 9l5-5 5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TRASHI = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M3.5 5.5h13M7.5 5.5V4c0-.6.4-1 1-1h3c.6 0 1 .4 1 1v1.5M5 5.5l.7 10.1c0 .8.7 1.400 1.500 1.400h5.600c.8 0 1.500-.6 1.500-1.400L15 5.500M8.300 8.500V14M11.700 8.500V14" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEV2 = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true"><path d="M7.5 3.5 3 8l4.5 4.500M13 3.500 8.500 8l4.500 4.500" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SPIN = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2.500a7.500 7.500 0 1 0 7.500 7.500" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round"/></svg>'
VBCSS = '''
  .vbw { width: 361px; max-width: 100%; }
  .vb { display: flex; align-items: center; gap: var(--space-small); width: 100%; font-family: var(--font-sans); }
  .vb .hit { width: 48px; height: 48px; display: grid; place-items: center; flex: none; }
  .vb .disc { width: 44px; height: 44px; border-radius: 50%; background: var(--background-surface); box-shadow: inset 0 0 0 1px var(--stroke-subtle); display: grid; place-items: center; color: var(--text-primary); }
  .vb .vn { position: relative; flex: 1; height: 52px; border-radius: 999px; display: flex; align-items: center; justify-content: center; gap: 8px; font: 600 16px/20px var(--font-sans); color: var(--text-action); overflow: hidden; }
  .vb .vn::before { content: ""; position: absolute; inset: 0; background: var(--button-primary); opacity: var(--opacity-soft); }
  .vb .vn > * { position: relative; }
  .vb .fld { flex: 1; min-width: 0; height: 44px; border-radius: 999px; background: var(--background-surface); box-shadow: inset 0 0 0 1px var(--stroke-subtle); display: flex; align-items: center; padding: 0 16px; font: 400 17px/22px var(--font-sans); color: var(--text-primary); white-space: nowrap; overflow: hidden; box-sizing: border-box; }
  .vb .fld.ph { color: var(--text-placeholder); }
  .vb .act { width: 44px; height: 44px; border-radius: 50%; background: var(--button-primary); color: var(--text-on-action); display: grid; place-items: center; flex: none; }
  .vb .act.stop { background: var(--background-elevated); box-shadow: inset 0 0 0 1px var(--stroke-subtle); color: var(--button-danger); }
  .ac { display: flex; align-items: center; gap: var(--space-compact); width: 100%; font-family: var(--font-sans); --g: linear-gradient(180deg, #A3EA56 0%, #8BD954 28.8%, #4FAE4F 100%); --red: #D22F27; }
  [data-theme="dark"] .ac { --g: linear-gradient(180deg, #00B140 0%, #36C739 28.8%, #BAFF29 100%); --red: #FF6B5E; }
  .ac .kd { width: 52px; height: 52px; border-radius: 50%; background: var(--background-raised); box-shadow: var(--elevation-level1); display: grid; place-items: center; color: var(--text-secondary); flex: none; }
  .ac .kd.del { background: var(--background-surface); color: var(--red); }
  .ac .pill { flex: 1; height: 52px; border-radius: 999px; background: var(--g); box-shadow: var(--elevation-level1); display: flex; align-items: center; justify-content: center; gap: 8px; font: 600 16px/20px var(--font-sans); color: var(--background-surface); }
  .ac .orb { width: 52px; height: 52px; border-radius: 50%; background: var(--g); box-shadow: var(--elevation-level1); display: grid; place-items: center; color: var(--background-surface); flex: none; }
  .ac .fld { flex: 1; min-width: 0; height: 52px; border-radius: 999px; background: var(--background-raised); box-shadow: inset 0 0 0 1px var(--stroke-medium), var(--elevation-level2); display: flex; align-items: center; padding: 0 20px; font: 400 17px/22px var(--font-sans); color: var(--text-placeholder); box-sizing: border-box; }
  .ac .fld.typed { color: var(--text-primary); }
  .ac .held { position: relative; flex: 1; min-width: 0; height: 52px; border-radius: 999px; background: var(--background-surface); display: flex; align-items: center; justify-content: space-between; padding: 0 20px; font: 400 13px/18px var(--font-sans); color: var(--text-secondary); box-sizing: border-box; overflow: hidden; }
  .ac .held::after { content: ""; position: absolute; inset: 0; border-radius: 999px; box-shadow: inset 0 0 0 1px var(--button-primary); opacity: var(--opacity-disabled); }
  .ac .held.cancel { color: var(--red); }
  .ac .held.cancel::after { box-shadow: inset 0 0 0 1px var(--red); opacity: var(--opacity-muted); }
  .ac .held .hint { display: inline-flex; align-items: center; gap: 8px; }
  .ac .held.rec { justify-content: flex-start; gap: 12px; }
  .ac .held.rec .wv { margin-left: auto; }
  .ac .tm { font: 400 17px/22px var(--font-sans); color: var(--text-primary); font-variant-numeric: tabular-nums; }
  .ac .wv { display: inline-flex; align-items: center; gap: 2px; height: 30px; color: var(--button-primary); }
  .ac .cancel .wv { color: var(--red); }
  .ac .wv i { width: 2.5px; border-radius: 2px; background: currentColor; flex: none; }
  .capw { display: grid; justify-items: center; gap: 8px; width: 100%; }
  .cap { padding: 4px 12px; border-radius: 999px; background: var(--background-surface); font: 400 13px/18px var(--font-sans); color: var(--text-secondary); }
  .cap.red { color: #D22F27; }
  [data-theme="dark"] .cap.red { color: #FF6B5E; }
'''
def _w(html): return f'<div class="vbw">{html}</div>'
_VF = f'<div class="vb"><span class="hit"><span class="disc">{PLUSI}</span></span><span class="hit"><span class="disc">{KBD}</span></span><span class="vn">{MIC}<span>Voice note</span></span></div>'
def _vtype(text, ph, act, cls=''): return f'<div class="vb"><div class="fld {"ph" if ph else ""}">{text}</div><span class="act {cls}">{act}</span></div>'
def _held(cancel):
    hint = (TRASHI.replace('width="20" height="20"', 'width="16" height="16"') + '<span>Release to delete</span>') if cancel else (CHEV2 + '<span>Slide left to cancel</span>')
    cap = '<span class="cap red">Release to delete</span>' if cancel else '<span class="cap">Release to send, slide left to cancel</span>'
    return f'<div class="capw">{cap}<div class="ac"><div class="held {"cancel" if cancel else ""}"><span class="hint">{hint}</span>{_wave(26, 2 if cancel else 1)}</div></div></div>'
C3['VoiceBars'] = dict(group='Chats', css=VBCSS, body='\n'.join([
    grid('Equal bar · voice first (Messages)', [
        cell('voice first', _w(_VF), 'at rest: + · keyboard · Voice note'),
        cell('typing, empty', _w(_vtype('Type a message…', True, MIC)), 'keyboard tapped: field and a green mic'),
        cell('typing, text', _w(_vtype('Book a cab home', False, SEND)), 'the mic becomes send'),
        cell('listening', _w(_vtype('Book a cab home from Lucknow', False, STOPI, 'stop')), 'heard words in the field, red stop'),
    ], 'one', 'every Equal sheet'),
    anatomy(_w(f'<div class="vb"><span class="hit"><span class="disc {p(1)}">{PLUSI}</span></span><span class="hit"><span class="disc {p(2)}">{KBD}</span></span><span class="vn {p(3)}">{MIC}<span>Voice note</span></span></div>'), [
        ('Attach', ['c:background-surface', 'c:stroke-subtle', '44 disc in a 48 target, icon 20']),
        ('Keyboard', ['c:background-surface', 'c:stroke-subtle', 'c:text-primary']),
        ('Voice note', ['c:button-primary', 'opacity-soft = 0.16', 'c:text-action', '52 high, radius-full']),
    ], block=True),
    grid('Assistant composer · voice mode (Equal AI core)', [
        cell('voice, idle', _w(f'<div class="ac"><span class="kd">{KBD}</span><span class="pill">{MIC}<span>Send voice note</span></span></div>'), 'keyboard disc and the gradient pill'),
        cell('voice, sending', _w(f'<div class="ac"><span class="kd">{KBD}</span><span class="pill">{SPIN}<span>Sending…</span></span></div>'), 'a released clip uploading'),
        cell('held', _w(_held(False)), 'press and hold; slide left to cancel'),
        cell('held, cancel', _w(_held(True)), 'finger in the cancel zone'),
        cell('locked', _w(f'<div class="ac"><span class="kd del">{TRASHI}</span><div class="held rec"><span class="tm">0:07</span>{_wave(24, 3)}</div><span class="orb">{UPI}</span></div>'), 'delete · recording · send'),
        cell('text, empty', _w(f'<div class="ac"><div class="fld">Type a message…</div><span class="orb">{MIC}</span></div>'), 'the mic switches to voice'),
        cell('text, typing', _w(f'<div class="ac"><div class="fld typed">How much did I spend on food</div><span class="orb">{UPI}</span></div>'), 'the orb becomes send'),
    ], 'one', 'not in Messages; shown for reference'),
]), readme=readme('VoiceBars', 'The two voice-first keyboards: Equal\'s bar in Messages, and the Equal AI core app\'s assistant composer.',
    'none added. Main has `voice_hero`, `composer_circle` and `equal_voice_button`; this build does not change their structure.',
    [('state (Equal bar)', 'voice first, typing · empty, typing · text, listening', 'voice first', 'What the bar shows'),
     ('mode (Assistant composer)', 'voice, text', 'set by the host', 'Which layout'),
     ('state (Assistant composer)', 'idle, sending, held, held · cancel, locked; empty, typing', 'idle', 'Voice capture, or whether text is typed')],
    [('Equal bar · voice first (Messages)', '''
The bar at the bottom of every Equal sheet (home and inside a chat). `VoiceFirstComposer` with `flavor: .equal`.

| Part | Token |
| --- | --- |
| + and keyboard | 44 disc in a 48 target, `background-surface`, 1 `stroke-subtle`, icon 20 in `text-primary` |
| Voice note pill | 52 high, `button-primary` at `opacity-soft` (16%), label `button` type in `text-action` |
| Field | 44 capsule, `background-surface`, 1 `stroke-subtle`, 16 inside, `body` type, `text-placeholder` when empty |
| Mic or send | flat 44 disc in `button-primary`, icon 20 in `text-on-action` |
| Stop | 44 neutral glass disc (`background-elevated`, 1 `stroke-subtle`), icon in `button-danger` |

Controls are 8 apart. On iOS 26 the discs and pill are Liquid Glass; drawn flat here.'''),
     ('Assistant composer (Equal AI core)', '''
`AssistantComposer` with `SendVoiceNoteBar`. Every control is 52 high, 12 apart.

| Part | Token |
| --- | --- |
| Keyboard disc | `background-raised`, `elevation-level1`, icon 20 in `text-secondary` |
| Send voice note pill, orb, send disc | gradient (feature colour, raw), `elevation-level1`, content in `background-surface` |
| Held pill, recording pill | `background-surface`, 1 edge of `button-primary` at `opacity-disabled` |
| Waveform | bars 2.5 wide, 2 apart, up to 30 high, `button-primary` |
| Field | `background-raised`, 1 `stroke-medium`, `elevation-level2`, 20 inside |
| Cancel | red feature colour (raw): edge at `opacity-muted`, hint, caption and waveform |

Gradient: #A3EA56, #8BD954 at 0.288, #4FAE4F; dark #00B140, #36C739, #BAFF29. Cancel red: #D22F27; dark #FF6B5E.'''),
     ('Behaviour', '''
- Equal bar: Voice note listens and shows the words in the field. Stopping sends what was heard and puts the bar back to voice first. If you were typing first, it stays the field. Return sends.
- Assistant composer: the mic and the keyboard disc switch modes on one spring (the orb stretches into the pill, the field shrinks into the disc). Hold the pill to record, slide left to cancel, or lock to review.'''),
     ('Figma', 'Unified DS file, Inputs & composer page: `Equal bar · voice first (Messages)` (224:520) and `Assistant composer` (31:162).')],
    'Static rendition, hand-written from `Features/Chats/VoiceComposer.swift` (Messages, checked against the build) and the core app\'s `AssistantComposer.swift` and `SendVoiceNoteBar.swift` (checked against code only).'))
