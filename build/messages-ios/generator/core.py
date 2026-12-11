import os, re
HERE = '/private/tmp/claude-501/s/025184336913/scratchpad/dsys'
_src = open(HERE + '/gen2.py').read()
exec(_src[:_src.index('for name, c in C.items():')])   # FONT, CSS blocks, av(), ticks(), C (the old pages: css reused)
OLD = C

SPEC = '''
  html, body { margin: 0; background: var(--background-primary); }
  .themes { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); }
  .pane { background: var(--background-primary); color: var(--text-primary); font-family: var(--font-sans); letter-spacing: -0.026em; -webkit-font-smoothing: antialiased; padding: var(--space-comfortable); box-sizing: border-box; min-width: 0; }
  .tag { margin: 0; font: 600 11px/13px var(--font-sans); letter-spacing: .06em; text-transform: uppercase; color: var(--text-secondary); }
  .sec { margin: var(--space-large) 0 var(--space-small); font: 600 13px/18px var(--font-sans); letter-spacing: 0; color: var(--text-primary); }
  .tag + .sec { margin-top: var(--space-compact); }
  .sec small { font: 400 12px/16px var(--font-sans); color: var(--text-secondary); margin-left: 6px; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(132px, 1fr)); gap: var(--space-small); }
  .grid.one { grid-template-columns: 1fr; } .grid.two { grid-template-columns: 1fr 1fr; } .grid.three { grid-template-columns: 1fr 1fr 1fr; }
  .cell { margin: 0; border-radius: var(--radius-s); border: 1px solid var(--stroke-medium); overflow: hidden; display: flex; flex-direction: column; min-width: 0; }
  .stage { flex: 1; min-height: 64px; padding: var(--space-medium) var(--space-compact); display: flex; align-items: center; justify-content: center; gap: var(--space-small); box-sizing: border-box; min-width: 0; }
  .stage.on-surface { background: var(--background-surface); } .stage.on-sheet { background: var(--background-sheet); }
  .stage.block { display: block; } .stage.flush { padding: 0; } .stage.start { justify-content: flex-start; }
  .cell figcaption { padding: 6px var(--space-small) 7px; border-top: 1px solid var(--stroke-medium); display: flex; flex-direction: column; gap: 1px; font: 600 11px/14px var(--font-sans); letter-spacing: 0; color: var(--text-primary); }
  .cell figcaption span { font: 400 10.5px/14px ui-monospace, SFMono-Regular, Menlo, monospace; color: var(--text-secondary); overflow-wrap: anywhere; }
  .anat { border-radius: var(--radius-s); border: 1px solid var(--stroke-medium); overflow: hidden; }
  .anat > .stage { padding: 34px 30px; min-height: 0; }
  .pinwrap { position: relative; display: inline-block; max-width: 100%; } .pinwrap.block { display: block; width: 100%; }
  .part { position: relative; outline: 1px dashed var(--stroke-strong); outline-offset: 2px; overflow: visible !important; }
  .part::before, .legend .n { width: 16px; height: 16px; border-radius: 50%; background: var(--text-primary); color: var(--background-primary); font: 700 10px/16px var(--font-sans); letter-spacing: 0; text-align: center; text-indent: 0; text-transform: none; flex: none; }
  .part::before { content: attr(data-n); position: absolute; top: -13px; left: -13px; box-shadow: 0 0 0 2px var(--background-primary); z-index: 3; }
  .part.pr::before { left: auto; right: -13px; } .part.pb::before { top: auto; bottom: -13px; }
  .legend { list-style: none; margin: 0; padding: 0 var(--space-small); border-top: 1px solid var(--stroke-medium); }
  .legend li { display: grid; grid-template-columns: 16px minmax(64px, .7fr) 1.8fr; gap: var(--space-small); align-items: start; padding: 7px 0; font: 600 12px/18px var(--font-sans); letter-spacing: 0; color: var(--text-primary); }
  .legend li + li { border-top: 1px solid var(--stroke-subtle); }
  .legend .toks { display: flex; flex-direction: column; gap: 2px; min-width: 0; }
  .legend code { display: flex; align-items: center; gap: 6px; font: 400 10.5px/16px ui-monospace, SFMono-Regular, Menlo, monospace; color: var(--text-secondary); overflow-wrap: anywhere; }
  .legend code em { font-style: normal; color: var(--text-primary); }
  .swt { width: 12px; height: 12px; border-radius: 3px; box-shadow: inset 0 0 0 1px var(--stroke-strong); flex: none; display: inline-block; }
  .gapmark { position: relative; background: repeating-linear-gradient(135deg, var(--stroke-strong) 0 1px, transparent 1px 4px); }
  .gapmark span { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); padding: 0 6px; background: var(--background-primary); font: 600 10.5px/14px ui-monospace, SFMono-Regular, Menlo, monospace; letter-spacing: 0; color: var(--text-primary); white-space: nowrap; border-radius: 3px; box-shadow: 0 0 0 1px var(--stroke-medium); z-index: 2; }
'''

def cell(label, html, note='', stage=''):
    n = f'<span>{note}</span>' if note else ''
    return f'<figure class="cell"><div class="stage {stage}">{html}</div><figcaption>{label}{n}</figcaption></figure>'

def grid(title, cells, cols='', hint=''):
    h = f'<small>{hint}</small>' if hint else ''
    return f'<h4 class="sec">{title}{h}</h4>\n<div class="grid {cols}">\n' + '\n'.join(cells) + '\n</div>'

def _tok(t):
    if t.startswith('c:'):
        n = t[2:]
        return f'<code><i class="swt" style="background:var(--{n})"></i>{n}</code>'
    if ' = ' in t:
        a, b = t.split(' = ', 1)
        return f'<code><span>{a} <em>{b}</em></span></code>'
    return f'<code><span>{t}</span></code>'

def p(n, pos=''):
    return f'part {pos}" data-n="{n}'

def anatomy(html, legend, stage='', block=False, title='Anatomy'):
    li = ''.join(f'<li><span class="n">{i+1}</span><span>{name}</span><span class="toks">{"".join(_tok(t) for t in toks)}</span></li>' for i, (name, toks) in enumerate(legend))
    return (f'<h4 class="sec">{title}</h4>\n<div class="anat"><div class="stage {stage}"><div class="pinwrap{" block" if block else ""}">{html}</div></div>'
            f'<ol class="legend">{li}</ol></div>')

def gap(px, label):
    return f'<div class="gapmark" style="height:{px}px"><span>{label}</span></div>'

def page(group, height, css, body):
    return f'''<!-- @dsCard group="{group}" height={height} subtitle="Variants, states and anatomy, light and dark" -->
<!doctype html>
<html>
<head>
<meta charset="utf-8">
{FONT}
<style>{SPEC}{css}</style>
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

def strip_rules(css, *starts):
    return '\n'.join(l for l in css.split('\n') if not any(l.strip().startswith(s) for s in starts))

def readme(name, summary, contract, fields, sections, source):
    out = [f'# {name}', '', summary, '']
    out += [f'**Equalizer contract:** {contract}', '']
    if fields:
        out += ['## Fields', '', '| Field | Type | Default | What it does |', '| --- | --- | --- | --- |']
        out += [f'| `{a}` | {b} | {c} | {d} |' for a, b, c, d in fields] + ['']
    for title, text in sections:
        out += [f'## {title}', '', text.strip(), '']
    out += ['## Source', '', source, '']
    return '\n'.join(out)

C3 = {}
