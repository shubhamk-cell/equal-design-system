#!/usr/bin/env python3
"""Colour roles (decision D21, change 2026-12-17-colour-roles): every component and documentation example exported
from Figma uses each colour token for its job.

    python3 scripts/colour_roles.py               every violation, one per line, then the counts per rule and per page
    python3 scripts/colour_roles.py --out FILE    the same list written to FILE (the counts still print)

check_sync.py runs it as the check 'colour-roles'. It reads only what an export leaves in this repository: the layer
tree of every documentation section (figma/snapshot/layers/, from figma/scripts/export-layers.js), the variables
(figma/snapshot/variables.raw.json), the pages and components (figma/snapshot/structure.raw.json) and the
$deprecated flags in tokens/. Each line reads

    page | component(s) the layer sits in | layer path | property: variable | rule N: what the rule says

sorted by page, in the order of the Figma file, then by section and layer.

A layer breaks a rule when:
  1  it is a bottom sheet (colour_roles_map.json, "sheets") and its own fill isn't bg/sheet
  2  it is text coloured with a bg/*, fill/*, button/* or stroke/* variable
  3  it is a frame, rectangle, component or instance filled with a text/* variable (glyph shapes may be: vector,
     boolean, ellipse, star, polygon, line; an ink fill is bg/inverse)
  4  it is filled with a stroke/* variable and isn't a divider (named divider, separator, rule or hairline, or one
     unit thick or less)
  5  it binds a deprecated colour variable ($deprecated in tokens/: the "Retired" tag in Figma)
  6  it is filled with bg/raised or bg/elevated and has no visible stroke
  7  it is text faded by hand: a text/* fill on a text layer below 100% opacity, or a text fill paint below its
     variable's own alpha (a run at 0% is an invisible spacer, not faded text)
  8  it binds a component/<group>/* variable outside that group's components (colour_roles_map.json, "componentGroups")
  9  it binds a brand/* variable outside the call surfaces, Brand/ and Illustration/ components, illustrations and
     iconography (colour_roles_map.json, "brand")
 10  it is an icon coloured with a fill/*, bg/*, button/* or stroke/* variable (D35: an icon takes a text/* colour)
 11  it is a grabber inside an Old UI sheet (D36: only the old assistant chat sheet, the global MYA sheet, has one)
 12  it is a toast or a snackbar filled with a red or any other status colour (D38: always the dark capsule)

Exceptions are listed in scripts/colour_roles_allow.json, each with the layer's path and a one-line reason.

Rules 1 and 8, divider names, Brand/ and Illustration/ components and the variables inside layers drawn as one SVG
(icons, vectors) need the fields export-layers.js writes since 17 Dec 2026: layer names (n), Figma types (ty),
components (mc, mi) and bindings inside SVG layers (bv). On an older export those parts are skipped, the result says
"needs a fresh export", and a layer is shown by its position in its section instead of its path.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ingest_core as core  # noqa: E402

P = core.P
MAP_FILE = os.path.join(HERE, 'colour_roles_map.json')
ALLOW_FILE = os.path.join(HERE, 'colour_roles_allow.json')

WHY = {
    1: 'a bottom sheet is filled with bg/sheet',
    2: 'text takes a text/* token (text/on-* on a fill, feedback/* for status), never bg/*, fill/*, button/* or stroke/*',
    3: 'a text token fills an area: use bg/*, fill/* or button/* (an ink fill is bg/inverse)',
    4: 'stroke/* is for edges and dividers, not fills',
    5: 'deprecated: use its replacement',
    6: 'a raised or elevated layer has an edge: stroke/medium on controls, stroke/subtle on option cards and tiles',
    7: 'text faded by hand: use text/secondary or text/placeholder at 100%',
    8: 'a component token outside its component',
    10: 'an icon takes a text/* token (row arrows and close icons text/secondary; feedback/* for status), never fill/*, bg/*, button/* or stroke/*',
    11: 'Old UI sheets have no grabber; only the old assistant chat sheet (the global MYA sheet) keeps one',
    12: 'no toast has a red background, or any status colour: the dark capsule, with an icon and words that say how it went',
    9: 'brand/* is only for art, logos, illustrations, iconography and the call surfaces',
}
USUAL_TYPE = {'F': 'FRAME', 'S': 'VECTOR', 'T': 'TEXT', 'R': 'RECTANGLE', 'E': 'ELLIPSE', 'A': 'INSTANCE'}
KIND_WORD = {'F': 'frame', 'S': 'vector', 'T': 'text', 'R': 'rectangle', 'E': 'ellipse', 'A': 'illustration'}
GLYPH = {'VECTOR', 'BOOLEAN_OPERATION', 'STAR', 'POLYGON', 'LINE'}   # rule 10
AREA = {'FRAME', 'RECTANGLE', 'COMPONENT', 'INSTANCE'}       # rule 3; glyph shapes may take text/*
NOT_FOR_TEXT = ('bg', 'fill', 'button', 'stroke')             # rule 2
DIVIDER = re.compile(r'divider|separator|hairline|\brule\b', re.I)
FADE = 0.006   # Figma copies a variable's alpha into the paint's opacity, rounded (as in build_site.py)


def pattern(p, flags=0):
    """'*' matches anything; nothing else is special (names hold brackets and dots)."""
    return re.compile('^' + '.*'.join(re.escape(x) for x in p.split('*')) + '$', re.S | flags)


def short(s, n=48):
    s = ' '.join(s.split())
    return s if len(s) <= n else s[:n - 1] + '…'


def bound_to(paint):
    """The variables a paint is bound to: a solid colour's, or a gradient's stops'."""
    if 'v' in paint:
        return [paint['v']]
    return [s[3] for s in paint.get('s', []) if s[3]] if 'g' in paint else []


def deprecated_colours():
    """The Figma ids of every colour token marked $deprecated in tokens/."""
    out = set()

    def walk(t):
        if not isinstance(t, dict):
            return
        if '$value' in t:
            if t.get('$deprecated') and t.get('$type') == 'color':
                fid = t.get('$extensions', {}).get(core.EXT, {}).get('figmaId')
                if fid:
                    out.add(fid)
            return
        for k, v in t.items():
            if not k.startswith('$'):
                walk(v)
    for d, _, files in os.walk(P('tokens')):
        for f in sorted(files):
            if f.endswith('.tokens.json'):
                walk(core.read(os.path.join(d, f)))
    return out


class Check:
    def __init__(self):
        raw = core.read(P('figma/snapshot/variables.raw.json'))
        self.V = core.Variables(raw)
        self.var = {v[0]: v[1] for v in raw['vars']}
        self.colour = {v[0] for v in raw['vars'] if v[3] == 'C'}
        self.deprecated = deprecated_colours()
        self.alphas = {}
        st = core.read(P('figma/snapshot/structure.raw.json'))
        self.stamp = st['exportedAt']
        self.page_index = {p['name']: i for i, p in enumerate(st['pages'])}
        self.component = {c['id']: (c['name'], p['name']) for p in st['pages'] for c in p['components']}
        self.section = {}
        for p in st['pages']:
            i = 0
            for d in p['docs']:
                for s in d['sections']:
                    self.section[s['id']] = (i, s['title'])
                    i += 1
        self.problems = []      # problems with the map or the allow-list, not with Figma
        self.found = []
        self.layers = self.sections = 0
        self.load_map()
        self.load_allow()

    # ---- configuration
    def load_map(self):
        m = core.read(MAP_FILE)
        names = {n for n, _ in self.component.values()}
        pages = set(self.page_index)
        self.groups = {}
        for g, e in m['componentGroups'].items():
            pats = [pattern(x) for x in e.get('components', [])]
            cpages = set(e.get('componentPages', []))
            for x, pat in zip(e.get('components', []), pats):
                if not any(pat.match(n) for n in names):
                    self.problems.append('colour_roles_map.json: component/%s lists "%s", which is no component in the Figma file' % (g, x))
            for x in sorted(cpages - pages):
                self.problems.append('colour_roles_map.json: component/%s lists page "%s", which is not in the Figma file' % (g, x))
            home = set(cpages) | {pg for n, pg in self.component.values() if any(p.match(n) for p in pats)}
            self.groups[g] = (pats, cpages, home, e.get('components', []) + ['every component on ' + x for x in sorted(cpages)])
        for vid in sorted(self.colour, key=lambda v: self.var[v]):
            name = self.var[vid]
            if name.startswith('component/') and name.split('/')[1] not in self.groups:
                self.problems.append('colour_roles_map.json has no entry for %s: say which components it belongs to' % name)
                self.groups[name.split('/')[1]] = None
        b = m['brand']
        self.brand_pages, self.brand_comps = set(b['pages']), [pattern(x) for x in b['components']]
        s = m['sheets']
        self.sheet_pages, self.sheet_word = set(s['pages']), s['nameContains'].lower()
        self.sheet_except = [pattern(x, re.I) for x in s.get('except', [])]
        self.bg = {n: vid for vid, n in self.var.items() if n in ('bg/sheet', 'bg/raised', 'bg/elevated') and vid in self.colour}

    def load_allow(self):
        a = core.read(ALLOW_FILE)
        self.allow = []
        for i, e in enumerate(a.get('allow', [])):
            if not all(isinstance(e.get(k), str) and e[k].strip() for k in ('page', 'path', 'reason')):
                self.problems.append('colour_roles_allow.json entry %d needs a page, a path and a reason' % (i + 1))
                continue
            rules = e.get('rule')
            rules = None if rules is None else set(rules if isinstance(rules, list) else [rules])
            self.allow.append({'n': i + 1, 'page': pattern(e['page']), 'path': pattern(e['path']), 'rules': rules,
                               'var': pattern(e['variable']) if e.get('variable') else None, 'used': 0})

    # ---- the walk
    def run(self):
        comp = core.read(P('components/components.json'))
        trees = []
        for p in comp['pages']:
            path = P('figma/snapshot/layers', p['slug'] + '.json')
            if os.path.exists(path):
                for sid, tree in core.read(path)['sections'].items():
                    trees.append((p['name'], sid, tree))
        self.fresh = bool(trees) and all('n' in t for _, _, t in trees)
        for page, sid, tree in trees:
            si, title = self.section.get(sid, (999, sid))
            ctx = {'page': page, 'pi': self.page_index.get(page, 999), 'si': si, 'title': title}
            self.sections += 1
            self.visit(tree, ctx, [self.name(tree)] if self.fresh else [], [], 0, 0)
        self.found.sort(key=lambda v: (v['pi'], v['si'], v['seq']))
        kept = []
        for v in self.found:
            hit = next((a for a in self.allow if a['page'].match(v['page']) and a['path'].match(v['path'])
                        and (a['rules'] is None or v['rule'] in a['rules']) and (a['var'] is None or a['var'].match(v['var']))), None)
            if hit:
                hit['used'] += 1
            else:
                kept.append(v)
        self.allowed = len(self.found) - len(kept)
        self.found = kept
        if self.fresh:
            for a in self.allow:
                if not a['used']:
                    self.problems.append('colour_roles_allow.json entry %d matches nothing any more: remove it' % a['n'])
        return self

    def name(self, n):
        if 'n' in n:
            return short(n['n'])
        if n['k'] == 'T':
            return short(''.join(s['t'] for s in n['s']))
        return KIND_WORD[n['k']]

    def visit(self, n, ctx, segs, owners, ox, oy):
        self.layers += 1
        if n['k'] == 'A':          # an illustration: art, drawn from assets/illustrations
            return
        if 'mc' in n:
            owners = owners + [(n['mc'], n.get('mi'))]
        self.rules(n, ctx, segs, owners, ox, oy)
        kids = n.get('c', [])
        names = [self.name(c) for c in kids] if self.fresh else []
        seen = {}
        for i, c in enumerate(kids):
            if self.fresh:
                nm = names[i]
                seen[nm] = seen.get(nm, 0) + 1
                seg = nm + ('[%d]' % seen[nm] if names.count(nm) > 1 else '')
            else:
                seg = str(i)
            self.visit(c, ctx, segs + [seg], owners, ox + c['x'], oy + c['y'])

    def where(self, n, ctx, segs, ox, oy):
        if self.fresh:
            return ' / '.join(segs)
        if n['k'] == 'T':
            label = 'text "%s"' % short(''.join(s['t'] for s in n['s']), 36)
        else:
            first = self.first_text(n)
            label = KIND_WORD[n['k']] + (' "%s"' % short(first, 30) if first else '')
        return '%s / #%s (%s, %g×%g at %g,%g)' % (ctx['title'], '.'.join(segs) or 'section', label, n['w'], n['h'], ox, oy)

    def first_text(self, n):
        if n['k'] == 'T':
            return ''.join(s['t'] for s in n['s'])
        for c in n.get('c', []):
            t = self.first_text(c)
            if t:
                return t
        return ''

    def alpha_ok(self, vid, a):
        """Is a the variable's own alpha in some brand, theme and platform (so nobody faded it by hand)?"""
        if vid not in self.alphas:
            got = set()
            for c in core.CONTEXTS:
                try:
                    v, mode = self.V.terminal(vid, c)
                except SystemExit:
                    continue
                got.add((v[9] if len(v) > 9 else {}).get(mode, 1))
            self.alphas[vid] = got or {1}
        return any(abs(a - x) < FADE for x in self.alphas[vid])

    def rules(self, n, ctx, segs, owners, ox, oy):
        k = n['k']
        ty = n.get('ty') or USUAL_TYPE[k]
        added = set()

        def add(rule, prop, var, why=None):
            key = (rule, prop, var)
            if key in added:
                return
            added.add(key)
            self.found.append({'page': ctx['page'], 'pi': ctx['pi'], 'si': ctx['si'], 'seq': len(self.found),
                               'component': ' › '.join(o[0] for o in owners) or ('—' if self.fresh else '?'),
                               'path': self.where(n, ctx, segs, ox, oy), 'prop': prop, 'var': var, 'rule': rule,
                               'why': why or WHY[rule]})

        def label(x):
            return self.var.get(x['v'], x['v']) if 'v' in x else ('raw #%s' % x['h'] if 'h' in x else 'image' if 'im' in x else 'gradient')

        # every colour binding of this layer: (property, variable, layer type, layer name, thickness)
        own = n.get('n', '')
        thick = min(n['w'], n['h'])
        binds = []
        if k == 'T':
            for s in n['s']:
                binds += [('text fill', vid, 'TEXT', own, thick) for vid in bound_to(s.get('f', {}))]
        else:
            for prop, paints in (('fill', n.get('f', [])), ('stroke', n.get('st', {}).get('c', []))):
                for x in paints:
                    binds += [(prop, vid, ty, own, thick) for vid in bound_to(x)]
        for vid, p, t, nm, th in n.get('bv', []):
            prop = ('text fill' if t == 'TEXT' and p == 'f' else 'fill' if p == 'f' else 'stroke') + (' of "%s"' % short(nm, 30) if nm != own else '')
            binds.append((prop, vid, t, nm, th))

        for prop, vid, t, nm, th in binds:
            name = self.var.get(vid)
            if name is None or vid not in self.colour:      # a missing variable is check 'layers'' business
                continue
            fam = name.split('/')[0]
            if vid in self.deprecated:
                add(5, prop, name)
            if fam == 'component' and self.fresh:
                g = name.split('/')[1]
                rule = self.groups.get(g)
                if rule and not (any(self.owns(o, rule[0], rule[1]) for o in owners) or ctx['page'] in rule[2]):
                    add(8, prop, name, 'component/%s/* belongs to %s' % (g, ', '.join(rule[3]) or 'no component in the DS file yet'))
            if t in GLYPH and fam in NOT_FOR_TEXT and any(o[0].startswith('Icon') for o in owners):
                add(10, prop, name)
            if fam == 'brand' and not (ctx['page'] in self.brand_pages or any(p.match(o[0]) for o in owners for p in self.brand_comps)):
                add(9, prop, name)
            if prop.startswith('text fill'):
                if fam in NOT_FOR_TEXT:
                    add(2, prop, name, 'a %s/* token colours text: use a text/* token (text/on-* on a fill, feedback/* for status)' % fam)
            elif prop.startswith('fill'):
                if fam == 'text' and t in AREA:
                    add(3, prop, name)
                if fam == 'stroke' and not (th <= 1 or (self.fresh and DIVIDER.search(nm or ''))):
                    add(4, prop, name)

        # rule 11: a grabber in an Old UI sheet
        if own == 'Grabber' and any('sheet' in o[0].lower() and 'Old UI' in o[0] and 'MYA' not in o[0] for o in owners):
            add(11, 'layer', 'Grabber')

        # rule 12: a toast is always the dark capsule
        if re.match(r'(Toast|Snackbar)\b', n.get('mc', '')):
            for x in n.get('f', []):
                nm = self.var.get(x.get('v'), '')
                if not nm or nm.startswith(('feedback/', 'button/', 'state/', 'component/toast/error', 'component/sheet-action/')):
                    add(12, 'fill', label(x))

        # rule 6: a raised or elevated layer has an edge
        if k != 'S' and 'st' not in n:
            for x in n.get('f', []):
                if 'v' in x and x['v'] in (self.bg.get('bg/raised'), self.bg.get('bg/elevated')):
                    add(6, 'fill, no stroke', self.var[x['v']])

        # rule 7: text faded by hand
        if k == 'T':
            for s in n['s']:
                f = s.get('f')
                if not f:
                    continue
                name = self.var.get(f.get('v'), '')
                if n.get('o', 1) < 1 and name.startswith('text/'):
                    add(7, 'layer opacity %g%%' % round(n['o'] * 100, 1), name)
                a = f.get('a', 1)
                if a < 0.01:               # an invisible run (a spacer that makes room for the time in a bubble), not faded text
                    continue
                if 'v' in f and f['v'] in self.colour and not self.alpha_ok(f['v'], a):
                    add(7, 'text fill at %g%%' % round(a * 100, 1), name)
                elif 'v' not in f and a < 1:
                    add(7, 'text fill at %g%%' % round(a * 100, 1), label(f))

        # rule 1: a bottom sheet's own fill is bg/sheet
        if self.fresh and 'mc' in n and self.is_sheet(n['mc'], n.get('mi')):
            fills = n.get('f', [])
            if not fills:
                add(1, 'fill', 'none')
            for x in fills:
                if x.get('v') != self.bg.get('bg/sheet'):
                    add(1, 'fill', label(x))

    def owns(self, owner, pats, cpages):
        name, cid = owner
        return any(p.match(name) for p in pats) or self.component.get(cid, (None, None))[1] in cpages

    def is_sheet(self, name, cid):
        if any(p.match(name) for p in self.sheet_except):
            return False
        return self.component.get(cid, (None, None))[1] in self.sheet_pages or self.sheet_word in name.lower()

    # ---- output
    def lines(self):
        return ['%s | %s | %s | %s: %s | rule %d: %s' % (v['page'], v['component'], v['path'], v['prop'], v['var'], v['rule'], v['why'])
                for v in self.found]

    def counts(self):
        by_rule, by_page = {}, {}
        for v in self.found:
            by_rule[v['rule']] = by_rule.get(v['rule'], 0) + 1
            by_page[v['page']] = by_page.get(v['page'], 0) + 1
        return dict(sorted(by_rule.items())), dict(sorted(by_page.items(), key=lambda x: self.page_index.get(x[0], 999)))

    def skipped(self):
        if self.fresh:
            return ''
        return ('needs a fresh export: this layer export (%s) has no layer names, Figma types or component names, so rules 1 and 8, '
                'divider names, Brand/ and Illustration/ components and the variables inside SVG layers are not checked, and layers are shown '
                'by position; run figma/scripts/export-layers.js and ingest the layers (figma/README.md, step 4)' % self.stamp[:10])


def check():
    """For check_sync.py: (problems, detail)."""
    if not os.path.isdir(P('figma/snapshot/layers')):
        return [], 'no layer export yet: run figma/scripts/export-layers.js (figma/README.md, step 4)'
    c = Check().run()
    by_rule, _ = c.counts()
    detail = '%d layers in %d sections against the 9 rules of D21: %d violations%s; %d allowed by scripts/colour_roles_allow.json; full list: python3 scripts/colour_roles.py' % (
        c.layers, c.sections, len(c.found), ' (%s)' % ', '.join('rule %d: %d' % x for x in by_rule.items()) if by_rule else '', c.allowed)
    if c.skipped():
        detail += '; ' + c.skipped()
    return c.problems + c.lines(), detail


def main():
    c = Check().run()
    out = c.problems + c.lines()
    if '--out' in sys.argv:
        with open(sys.argv[sys.argv.index('--out') + 1], 'w', encoding='utf-8') as f:
            f.write(''.join(x + '\n' for x in out))
    else:
        for x in out:
            print(x)
    by_rule, by_page = c.counts()
    print('\n%d violations in %d layers (%d sections); %d allowed by scripts/colour_roles_allow.json' % (len(c.found), c.layers, c.sections, c.allowed))
    for r, n in by_rule.items():
        print('  rule %d  %4d  %s' % (r, n, WHY[r]))
    for p, n in by_page.items():
        print('  %4d  %s' % (n, p))
    if c.skipped():
        print('\n' + c.skipped())
    sys.exit(1 if out else 0)


if __name__ == '__main__':
    main()
