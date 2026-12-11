#!/usr/bin/env python3
"""Turn the raw Figma export into the files this repository serves. SCHEMA.md defines every field written here.

    python3 scripts/ingest.py all                       regenerate everything that comes from figma/snapshot/*.raw.json
    python3 scripts/ingest.py vectors DATE FILE...      decoded icon / illustration exports -> assets/icons, assets/illustrations
    python3 scripts/ingest.py docs DATE DIR             page screenshots (<doc-id>.png) -> assets/figma/<page>/<section>.png
    python3 scripts/ingest.py manifest                  rewrite MANIFEST.json (done by every command above)

DATE is the day the icons or screenshots were taken from Figma (YYYY-MM-DD). Python 3.9+, standard library only;
`vectors` and `docs` also use macOS `sips`.
"""
import base64, hashlib, html, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
SCHEMA = 2
GENERATED_DIRS = ('tokens', 'dist', 'components', 'assets', 'figma/snapshot')


def read(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def dumps(data):
    return json.dumps(data, ensure_ascii=False, indent=1) + '\n'


def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(data if isinstance(data, str) else dumps(data))


def slug(s):
    s = s.replace('→', 'to').replace('&', 'and')
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s.lower())).strip('-')


def clean(s):
    """Figma returns descriptions with HTML entities, sometimes escaped twice."""
    return html.unescape(html.unescape(s or '')).strip()


def num(v):
    """Figma stores numbers as 32-bit floats; 6 decimal places removes that noise (0.4000000059604645 -> 0.4)."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return v
    r = round(float(v), 6)
    return int(r) if r == int(r) else r


# ---------------------------------------------------------------------------------------------------------------
# variables

TYPES = {'C': 'color', 'F': 'number', 'S': 'string', 'B': 'boolean'}
PRODUCTS = [('core', 'Equal AI (core)'), ('messages', 'Messages (extension)')]
THEMES = [('light', 'Light'), ('dark', 'Dark')]
PLATFORMS = [('ios', 'iOS'), ('android', 'Android')]
AXES = [('product', 'Product', PRODUCTS), ('theme', 'Color', THEMES), ('platform', 'Platform', PLATFORMS)]
CONTEXTS = [{'product': p, 'theme': t, 'platform': l} for p, _ in PRODUCTS for t, _ in THEMES for l, _ in PLATFORMS]
ctx_key = lambda c: '%s.%s.%s' % (c['product'], c['theme'], c['platform'])
# what a unit is called on each platform, and in CSS
UNIT_NAMES = {'length': {'ios': 'pt', 'android': 'dp'}, 'text-length': {'ios': 'pt', 'android': 'sp'}, 'percent': {'ios': '%', 'android': '%'},
              'milliseconds': {'ios': 'ms', 'android': 'ms'}, 'seconds': {'ios': 's', 'android': 's'},
              'percent-of-font-size': {'ios': '%', 'android': '%'}, None: {'ios': None, 'android': None}}
WEIGHTS = {'Thin': 100, 'ExtraLight': 200, 'Light': 300, 'Regular': 400, 'Medium': 500, 'SemiBold': 600, 'Bold': 700, 'ExtraBold': 800, 'Black': 900}


def unit_of(collection, name, typ, scopes):
    """The unit of a number token. Every number must match a rule: a number without a unit would be ambiguous."""
    if typ != 'number':
        return None
    s = set(scopes)
    if s & {'FONT_SIZE', 'LINE_HEIGHT'}:
        return 'text-length'
    if s & {'GAP', 'WIDTH_HEIGHT', 'CORNER_RADIUS', 'STROKE_FLOAT'}:
        return 'length'
    if 'OPACITY' in s:
        return 'percent'
    if collection == 'Motion' and name.startswith('spring/') and name.endswith('-response'):
        return 'seconds'
    if collection == 'Motion' and (name.startswith('duration/') or name.startswith('messages/')):
        return 'milliseconds'
    if collection == 'Typography' and name.startswith('tracking/') and name.endswith('-percent'):
        return 'percent-of-font-size'
    raise SystemExit('No unit rule for number token %s/%s (scopes %s). Add one to unit_of() and SCHEMA.md.' % (collection, name, scopes))


def varies_by(resolved):
    """The axes (product, theme, platform) along which a token's resolved value changes."""
    out = []
    for axis, opts in (('product', PRODUCTS), ('theme', THEMES), ('platform', PLATFORMS)):
        if any(resolved[ctx_key(c)] != resolved[ctx_key(dict(c, **{axis: o}))] for c in CONTEXTS for o, _ in opts):
            out.append(axis)
    return out


def split_description(desc):
    """'[Core · Proposed] Text · iOS: X · Android: Y' -> tags, summary, the text after 'iOS:' and after 'Android:'."""
    tags = []
    m = re.match(r'\s*\[([^\]]+)\]\s*', desc)
    if m:
        tags = [t.strip() for t in m.group(1).split('·')]
        desc = desc[m.end():]
    ios = android = None
    keep = []
    for part in re.split(r'(?:^|\s)·\s', desc):
        p = part.strip()
        if p.startswith('iOS:') and ios is None:
            ios = p[4:].strip()
        elif p.startswith('Android:') and android is None:
            android = p[8:].strip()
        elif p:
            keep.append(p)
    return tags, ' · '.join(keep), ios, android


def origin_of(tags):
    if not tags:
        return None
    return {'Core': 'core', 'Messages extension': 'messages', 'Platform': 'platform'}.get(tags[0])


class Variables:
    def __init__(self, raw):
        self.raw = raw
        self.cols = raw['collections']
        self.rows = {v[0]: v for v in raw['vars']}
        self.mode_name = {m[0]: m[1] for c in self.cols for m in c['modes']}
        self.axis = {}
        for key, cname, opts in AXES:
            for i, c in enumerate(self.cols):
                if c['name'] == cname:
                    by = {m[1]: m[0] for m in c['modes']}
                    self.axis[i] = (key, {k: by[label] for k, label in opts})

    def key(self, vid):
        v = self.rows.get(vid)
        return None if v is None else self.cols[v[2]]['name'] + '/' + v[1]

    def literal(self, v, mode):
        """The value a variable holds in one of its own modes: an alias or a literal in this repository's form."""
        val = v[4][mode]
        if isinstance(val, str) and val.startswith('@'):
            return {'alias': self.key(val[1:])}
        if v[3] == 'C':
            alpha = (v[9] if len(v) > 9 else {}).get(mode, 1)
            return {'hex': '#' + val[1:7].upper(), 'alpha': num(alpha)}
        return num(val)

    def terminal(self, vid, ctx, depth=0):
        """Follow aliases in a context; return the variable row and mode that finally hold a literal."""
        v = self.rows.get(vid)
        if v is None or depth > 12:
            raise SystemExit('Alias chain from %s does not end in a value' % vid)
        if v[2] in self.axis:
            key, modes = self.axis[v[2]]
            mode = modes[ctx[key]]
        else:
            mode = self.cols[v[2]]['default']
        val = v[4].get(mode)
        if isinstance(val, str) and val.startswith('@'):
            return self.terminal(val[1:], ctx, depth + 1)
        return v, mode

    def resolve(self, vid, ctx):
        v, mode = self.terminal(vid, ctx)
        return self.literal(v, mode)

    def resolve_raw(self, vid, ctx):
        """The exported form (8-digit hex for colours), for comparing with Figma's own resolver."""
        v, mode = self.terminal(vid, ctx)
        return v[4][mode]


def js_str(v):
    if v is True:
        return 'true'
    if v is False:
        return 'false'
    if v is None:
        return 'undefined'
    if isinstance(v, float) and v == int(v) and abs(v) < 1e21:
        return str(int(v))
    return str(v)


def fnv(s):
    x = 2166136261
    b = s.encode('utf-16-le')
    for i in range(0, len(b), 2):
        x ^= b[i] | (b[i + 1] << 8)
        x = (x * 16777619) & 0xFFFFFFFF
    digits, out = '0123456789abcdefghijklmnopqrstuvwxyz', ''
    while x:
        out = digits[x % 36] + out
        x //= 36
    return out or '0'


def fingerprint(raw):
    """The same algorithm as figma/scripts/fingerprint.js, computed from the snapshot."""
    byid = {v[0]: v for v in raw['vars']}
    prim = next(i for i, c in enumerate(raw['collections']) if c['name'] == 'Primitives')

    def res(val, depth):
        if isinstance(val, str) and val.startswith('@') and depth < 8:
            t = byid.get(val[1:])
            return 'missing' if t is None else res(next(iter(t[4].values())), depth + 1)
        if isinstance(val, str) and re.fullmatch(r'#[0-9a-f]{8}', val):
            return ','.join(str(int(val[i:i + 2], 16)) for i in (1, 3, 5, 7))
        return js_str(val)

    out = {}
    for v in raw['vars']:
        if v[2] != prim:
            out[v[0]] = fnv(v[1] + '|' + '|'.join(res(v[4][m], 0) for m in sorted(v[4])) + '|' + (v[6][0] or ''))
    prims = [v for v in raw['vars'] if v[2] == prim]
    compact = lambda o: json.dumps(o, separators=(',', ':'), ensure_ascii=False)
    styles = {fnv(s['name']): fnv('|'.join([s['family'], s['style'], js_str(s['size']), compact(s['lh']), compact(s['ls'])])) for s in raw['textStyles']}
    return {'count': len(out), 'prims': len(prims), 'primHash': fnv(';'.join(sorted(v[1] + res(next(iter(v[4].values())), 0) for v in prims))),
            'styleCount': len(styles), 'vars': out, 'styles': styles}


def css_name(col, name):
    return '--eq-' + slug(col) + '-' + slug(name)


def css_value(tok, val):
    if tok['type'] == 'color':
        if val['alpha'] == 1:
            return val['hex']
        h = val['hex']
        return 'rgba(%d, %d, %d, %s)' % (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), val['alpha'])
    if tok['type'] == 'number':
        u = tok['unit']
        if u in ('length', 'text-length'):
            return '%spx' % val
        if u == 'percent':
            return str(num(val / 100))
        if u == 'milliseconds':
            return '%sms' % val
        if u == 'seconds':
            return '%ss' % val
        if u == 'percent-of-font-size':
            return '%sem' % num(val / 100)
    if tok['type'] == 'string':
        return '"%s"' % str(val).replace('"', '\\"')
    return 'true' if val is True else 'false'


def length_unit(obj):
    """Figma's {unit, value} for line height and letter spacing, with lower-case unit names and clean numbers."""
    unit = {'PIXELS': 'pixels', 'PERCENT': 'percent', 'AUTO': 'auto'}[obj['unit']]
    return {'unit': unit, 'value': num(obj['value'])} if 'value' in obj else {'unit': unit}


def build_tokens(raw):
    """Everything generated from the variables export, as {path: content}. Nothing is written."""
    if raw.get('format') != 2:
        raise SystemExit('figma/snapshot/variables.raw.json is not a format 2 export: export again with figma/scripts/export-variables.js')
    V = Variables(raw)
    out, tokens = {}, []
    for v in raw['vars']:
        vid, name, ci, typ, values, scopes, code, desc, hidden = v[:9]
        col = V.cols[ci]['name']
        scopes = [s for s in scopes.split(',') if s]
        description = clean(desc)
        tags, summary, ios_note, android_note = split_description(description)
        ios, android = code[0] or None, code[1] or None
        resolved = {ctx_key(c): V.resolve(vid, c) for c in CONTEXTS}
        varies = varies_by(resolved)
        tok = {'key': col + '/' + name, 'id': vid, 'collection': col, 'name': name, 'type': TYPES[typ],
               'unit': unit_of(col, name, TYPES[typ], scopes),
               'values': {V.mode_name[m]: V.literal(v, m) for m in values},
               'variesBy': varies, 'resolved': resolved,
               'platforms': {'ios': {'name': ios, 'note': None if ios else ios_note},
                             'android': {'name': android, 'note': None if android else android_note}},
               'cssName': css_name(col, name), 'figmaScopes': scopes, 'origin': origin_of(tags), 'tags': tags,
               'summary': summary, 'figmaDescription': description, 'hiddenFromPublishing': bool(hidden)}
        if col == 'Motion':
            m = re.search(r'damping ([\d.]+)', description)
            if m:
                tok['parameters'] = {'dampingFraction': num(float(m.group(1)))}
            m = re.search(r'cubic\(([^)]+)\)', description)
            if m:
                tok['parameters'] = {'easing': {'type': 'cubic-bezier', 'values': [num(float(x)) for x in m.group(1).split(',')]}}
        tokens.append(tok)
    bykey = {t['key']: t for t in tokens}

    text_styles = []
    for s in raw['textStyles']:
        description = clean(s['desc'])
        tags, summary, _, _ = split_description(description)
        bound = {k: V.key(x) for k, x in sorted(s['bound'].items()) if x}
        static = {'fontFamily': s['family'], 'fontStyle': s['style'], 'fontSize': num(s['size']), 'lineHeight': length_unit(s['lh'])}
        modes = {}
        for plat, _ in PLATFORMS:
            vals = dict(static)
            for field, key in bound.items():
                per_product = [bykey[key]['resolved']['%s.light.%s' % (p, plat)] for p, _ in PRODUCTS]
                if per_product[0] != per_product[1]:
                    raise SystemExit('Text style %s: %s differs by product; SCHEMA.md assumes it does not' % (s['name'], field))
                vals[field] = {'unit': 'pixels', 'value': per_product[0]} if field == 'lineHeight' else per_product[0]
            style_name = str(vals['fontStyle'])
            base_style = style_name.replace(' Italic', '').replace('Italic', 'Regular').replace(' ', '')
            if base_style not in WEIGHTS:
                raise SystemExit('Text style %s: no weight known for font style "%s"' % (s['name'], style_name))
            vals['fontWeight'] = WEIGHTS[base_style]
            vals['italic'] = 'Italic' in style_name
            modes[plat] = vals
        text_styles.append({'id': s['id'], 'name': s['name'], 'letterSpacing': length_unit(s['ls']), 'textCase': s['case'].lower(), 'textDecoration': s['deco'].lower(),
                            'boundVariables': bound, 'inPlatformMode': modes, 'origin': origin_of(tags), 'tags': tags, 'summary': summary, 'figmaDescription': description})

    effect_styles = []
    for s in raw['effectStyles']:
        description = clean(s['desc'])
        tags, summary, _, _ = split_description(description)
        effect_styles.append({'id': s['id'], 'name': s['name'], 'origin': origin_of(tags), 'tags': tags, 'summary': summary, 'figmaDescription': description,
                              'effects': [{'type': e['type'].lower().replace('_', '-'), 'color': {'hex': '#' + e['color'][1:7].upper(), 'alpha': num(e['alpha'])} if e.get('color') else None,
                                           'offsetX': num(e.get('x', 0) or 0), 'offsetY': num(e.get('y', 0) or 0), 'blur': num(e.get('radius', 0) or 0), 'spread': num(e.get('spread', 0) or 0),
                                           'visible': bool(e.get('visible', True))} for e in s['effects']]})

    figma = {'file': raw['file'], 'exportedAt': raw['exportedAt']}
    out['tokens/tokens.json'] = {
        'schema': SCHEMA, 'figma': figma, 'contexts': [ctx_key(c) for c in CONTEXTS],
        'collections': [{'name': c['name'], 'modes': [m[1] for m in c['modes']], 'defaultMode': next(m[1] for m in c['modes'] if m[0] == c['default']),
                         'count': sum(1 for v in raw['vars'] if V.cols[v[2]] is c)} for c in V.cols],
        'tokens': tokens, 'textStyles': text_styles, 'effectStyles': effect_styles}

    semantic = [t for t in tokens if t['collection'] != 'Primitives']
    # one flat file per platform, product and theme: exactly what that app shows
    for plat, _ in PLATFORMS:
        for prod, _ in PRODUCTS:
            for theme, _ in THEMES:
                flat = {t['key']: {'name': t['platforms'][plat]['name'], 'type': t['type'], 'unit': UNIT_NAMES[t['unit']][plat],
                                   'value': t['resolved']['%s.%s.%s' % (prod, theme, plat)]} for t in semantic}
                out['dist/%s/tokens.%s.%s.json' % (plat, prod, theme)] = {'schema': SCHEMA, 'figma': figma, 'platform': plat, 'product': prod, 'theme': theme, 'tokens': flat}

    # CSS custom properties
    lines = ['/* Generated by scripts/ingest.py from the Figma export of %s. Do not edit by hand. */' % raw['exportedAt'],
             '/* Switch values with data-product="core|messages", data-theme="light|dark", data-platform="ios|android" on any ancestor. */',
             '/* Lengths are px (1 px = 1 pt on iOS = 1 dp or sp on Android). Opacity tokens are 0-1 here (0-100 in Figma). */', '']

    def block(selector, ctx, only=None):
        rows = ['  %s: %s;' % (t['cssName'], css_value(t, t['resolved'][ctx_key(ctx)])) for t in semantic if only is None or set(t['variesBy']) & only]
        return [selector + ' {'] + rows + ['}', '']

    base = {'product': 'core', 'theme': 'light', 'platform': 'ios'}
    lines += block(':root', base)
    lines += block('[data-theme="dark"]', dict(base, theme='dark'), {'theme', 'product'})
    lines += block('[data-product="messages"]', dict(base, product='messages'), {'theme', 'product'})
    lines += block('[data-product="messages"][data-theme="dark"], [data-theme="dark"] [data-product="messages"], [data-product="messages"] [data-theme="dark"]',
                   dict(base, product='messages', theme='dark'), {'theme', 'product'})
    lines += block('[data-product="core"][data-theme="light"], [data-theme="light"] [data-product="core"], [data-product="core"] [data-theme="light"]', base, {'theme', 'product'})
    lines += block('[data-product="core"][data-theme="dark"], [data-theme="dark"] [data-product="core"], [data-product="core"] [data-theme="dark"]', dict(base, theme='dark'), {'theme', 'product'})
    lines += block('[data-platform="android"]', dict(base, platform='android'), {'platform'})
    out['dist/tokens.css'] = '\n'.join(lines)

    out['dist/platform-names.json'] = [{'key': t['key'], 'ios': t['platforms']['ios']['name'], 'android': t['platforms']['android']['name']} for t in semantic]
    out['figma/snapshot/fingerprint.json'] = fingerprint(raw)
    return out


# ---------------------------------------------------------------------------------------------------------------
# structure

def build_structure(raw, vraw):
    if raw.get('format') != 2:
        raise SystemExit('figma/snapshot/structure.raw.json is not a format 2 export: export again with figma/scripts/export-structure.js')
    V = Variables(vraw)
    pages, group = [], 'Start'
    for p in raw['pages']:
        m = re.match(r'^[—\-\s]+(.+?)[—\-\s]+$', p['name'])
        if m and not p['docs'] and not p['components']:
            group = m.group(1).strip().title()
            continue
        page = {'id': p['id'], 'name': p['name'], 'slug': slug(p['name']), 'group': group, 'documentationFrame': None, 'intro': [], 'sections': [], 'components': []}
        if len(p['docs']) > 1:
            raise SystemExit('Page %s has more than one documentation frame' % p['name'])
        for d in p['docs']:
            page['documentationFrame'] = {'id': d['id'], 'width': d['w'], 'height': d['h']}
            if p['name'] == 'Cover':
                page['sections'].append({'id': d['id'], 'title': 'Cover', 'tag': None, 'lead': [], 'frame': {'x': 0, 'y': 0, 'width': d['w'], 'height': d['h']},
                                         'image': {'file': 'assets/figma/%s/%s.png' % (page['slug'], d['id'].replace(':', '-')), 'width': d['w'], 'height': d['h']}, 'usesComponents': []})
                continue
            for s in d['sections']:
                lead = [clean(x) for x in s['lead'] if x.strip()]
                if s['name'] == 'Header':
                    page['intro'] = lead
                    continue
                title = clean(s['title'])
                w, h = min(max(s['cw'], 240), d['w'] - s['x']), min(s['ch'], d['h'] - s['y'])
                tag = clean(s['tag'])
                page['sections'].append({'id': s['id'], 'title': title, 'tag': tag if tag and len(tag) < 24 else None, 'lead': [x for x in lead if x != title],
                                         'frame': {'x': s['x'], 'y': s['y'], 'width': s['w'], 'height': s['h']},
                                         'image': {'file': 'assets/figma/%s/%s.png' % (page['slug'], s['id'].replace(':', '-')), 'width': w, 'height': h},
                                         'usesComponents': sorted(s['uses'])})
        for c in p['components']:
            item = {'id': c['id'], 'name': c['name'], 'type': {'set': 'component-set', 'component': 'component'}[c['type']], 'description': clean(c['desc']),
                    'size': {'width': c['w'], 'height': c['h']},
                    'properties': {k: {'type': d['type'].lower().replace('_', '-'), 'default': d['default'], 'options': d.get('options') or None} for k, d in (c.get('props') or {}).items()},
                    'variants': [{'id': v[0], 'name': v[1], 'width': v[2], 'height': v[3]} for v in c.get('variants', [])],
                    'tokens': sorted(filter(None, (V.key(x) for x in c.get('vars', [])))), 'textStyles': sorted(c.get('textStyles', [])), 'effectStyles': sorted(c.get('effects', [])),
                    'pinnedModes': sorted(V.mode_name.get(m, m) for m in (c.get('modes') or {}).values())}
            page['components'].append(item)
        pages.append(page)
    # an instance can outlive its main component: such a component is on no page, so it cannot be described here
    known = {c['id'] for p in pages for c in p['components']}
    for p in pages:
        for s in p['sections']:
            s['usesRemovedComponents'] = [i for i in s['usesComponents'] if i not in known]
            s['usesComponents'] = [i for i in s['usesComponents'] if i in known]
    return {'components/components.json': {'schema': SCHEMA, 'figma': {'file': raw['file'], 'exportedAt': raw['exportedAt']}, 'pages': pages}}


# ---------------------------------------------------------------------------------------------------------------
# platform coverage and the audit report

def build_reports(tokens_doc, comp_doc):
    toks = [t for t in tokens_doc['tokens'] if t['collection'] != 'Primitives']
    cov = []
    for c in tokens_doc['collections']:
        mine = [t for t in toks if t['collection'] == c['name']]
        if not mine:
            continue
        cov.append({'collection': c['name'], 'tokens': len(mine), 'iosNamed': sum(1 for t in mine if t['platforms']['ios']['name']),
                    'androidNamed': sum(1 for t in mine if t['platforms']['android']['name']),
                    'differsByPlatform': sum(1 for t in mine if 'platform' in t['variesBy']),
                    'noIosName': [t['key'] for t in mine if not t['platforms']['ios']['name']],
                    'noAndroidName': [t['key'] for t in mine if not t['platforms']['android']['name']]})
    coverage = {'schema': SCHEMA, 'figma': tokens_doc['figma'], 'collections': cov}

    def shared(plat):
        by = {}
        for t in toks:
            n = t['platforms'][plat]['name']
            if n:
                by.setdefault(n, []).append(t['key'])
        return {n: ks for n, ks in sorted(by.items()) if len(ks) > 1}

    def role(keys):  # several properties of one text role or scale step share that role's name: by design
        return all(k.startswith(('Platform/type/', 'Typography/')) for k in keys)

    names = {}
    for t in toks:
        names.setdefault(t['name'], []).append(t['collection'])
    untagged = {}
    for t in tokens_doc['tokens']:
        if not t['tags']:
            untagged.setdefault(t['collection'], []).append(t['name'])
    comps = sum(len(p['components']) for p in comp_doc['pages'] if p['slug'] not in ('iconography', 'illustrations'))
    L = ['# Audit', '', 'Generated by `scripts/ingest.py` from the Figma export of %s. Do not edit by hand.' % tokens_doc['figma']['exportedAt'], '',
         'It lists what the export contains, how far each platform is covered, and the places where the Figma file itself leaves a question open. '
         'Nothing here is an error in this repository: these are facts about the Figma file that someone should decide on.', '',
         '## What the export contains', '',
         '| Item | Count |', '|---|---|',
         '| Variables | %d |' % len(tokens_doc['tokens']),
         '| of which primitives (hidden from pickers) | %d |' % (len(tokens_doc['tokens']) - len(toks)),
         '| Text styles | %d |' % len(tokens_doc['textStyles']), '| Effect styles | %d |' % len(tokens_doc['effectStyles']),
         '| Pages | %d |' % len(comp_doc['pages']), '| Documentation sections | %d |' % sum(len(p['sections']) for p in comp_doc['pages']),
         '| Components and component sets (not counting icons and illustrations) | %d |' % comps, '',
         '## iOS and Android coverage', '',
         'A token is "named" on a platform when its Figma variable carries that platform\'s code name. Every token has a value on both platforms whether or not it is named.', '',
         '| Collection | Tokens | Named on iOS | Named on Android | Value differs by platform |', '|---|---|---|---|---|']
    for c in cov:
        L.append('| %s | %d | %d | %d | %d |' % (c['collection'], c['tokens'], c['iosNamed'], c['androidNamed'], c['differsByPlatform']))
    L += ['', 'The full lists of unnamed tokens are in `dist/platform-coverage.json`.', '', '## Open questions in the Figma file', '']
    n = 0
    bykey = {t['key']: t for t in toks}
    same_value = []   # one constant in code serving several Figma variables that never differ: nothing to tell apart
    for plat, label in PLATFORMS:
        for name, keys in shared(plat).items():
            if role(keys):
                continue
            if all(bykey[k]['resolved'] == bykey[keys[0]]['resolved'] for k in keys):
                same_value.append('- %s name `%s` is carried by %s. They have the same value in every product, theme and platform, so one constant in code serves them all.'
                                  % (label, name, ' and '.join('`%s`' % k for k in keys)))
                continue
            n += 1
            L.append('%d. **Variables with different values carry the same %s name `%s`:** %s. Code cannot tell them apart by name.' % (n, label, name, ' and '.join('`%s`' % k for k in keys)))
    for col, items in sorted(untagged.items()):
        n += 1
        L.append('%d. **%d variables in %s have no origin tag** (`[Core]`, `[Messages extension]` …) in their description, so `origin` is `null` for them.' % (n, len(items), col))
    for p in comp_doc['pages']:
        for s in p['sections']:
            if s['usesRemovedComponents']:
                n += 1
                L.append('%d. **The section "%s" on the %s page shows instances whose main component is no longer on any page** (Figma ids %s). They still draw, but there is no component to open or describe.'
                         % (n, s['title'], p['name'], ', '.join('`%s`' % i for i in s['usesRemovedComponents'])))
    dup = {k: v for k, v in sorted(names.items()) if len(v) > 1}
    if dup:
        same_value.append('- Some names exist in two collections: %s. This repository always writes the collection in front (`Spacing/scale/xs`), so its keys are unique; a bare name is not.'
                          % '; '.join('`%s` in %s' % (k, ' and '.join(v)) for k, v in dup.items()))
    if n == 0:
        L.append('None in this export.')
    role_shared = sum(1 for plat, _ in PLATFORMS for keys in shared(plat).values() if role(keys))
    L += ['', '## By design, not a question', '',
          '- %d platform names are shared by the size, line height and weight variables of one text role or scale step. A text role is one name in code.' % role_shared]
    L += same_value + ['']
    return {'dist/platform-coverage.json': coverage, 'AUDIT.md': '\n'.join(L)}


def build_all():
    vraw, sraw = read(P('figma/snapshot/variables.raw.json')), read(P('figma/snapshot/structure.raw.json'))
    if vraw['exportedAt'] != sraw['exportedAt']:
        raise SystemExit('variables and structure were exported at different moments (%s, %s): export them in one run' % (vraw['exportedAt'], sraw['exportedAt']))
    out = build_tokens(vraw)
    out.update(build_structure(sraw, vraw))
    out.update(build_reports(out['tokens/tokens.json'], out['components/components.json']))
    return out


def do_all():
    out = build_all()
    for stale in ('dist',):
        for d, _, files in os.walk(P(stale)):
            for f in files:
                if os.path.relpath(os.path.join(d, f), ROOT) not in out:
                    os.remove(os.path.join(d, f))
    for path, content in out.items():
        write(P(path), content)
    doc = out['tokens/tokens.json']
    print('tokens: %d, text styles: %d, effect styles: %d' % (len(doc['tokens']), len(doc['textStyles']), len(doc['effectStyles'])))
    print('pages: %d, sections: %d' % (len(out['components/components.json']['pages']), sum(len(p['sections']) for p in out['components/components.json']['pages'])))


# ---------------------------------------------------------------------------------------------------------------
# icons and illustrations

def shrink_images(svg, target):
    """Embedded bitmaps are often far larger than the illustration is drawn; scale them to 3x the drawn size."""
    def repl(m):
        kind, data = m.group(1), m.group(2)
        ext = 'jpg' if kind in ('jpeg', 'jpg') else 'png'
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, 'a.' + ext)
            with open(src, 'wb') as f:
                f.write(base64.b64decode(data))
            info = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', src], capture_output=True, text=True).stdout
            dims = [int(x) for x in re.findall(r'pixel(?:Width|Height): (\d+)', info)]
            if len(dims) == 2 and max(dims) > target:
                subprocess.run(['sips', '-Z', str(target), src], capture_output=True)
                with open(src, 'rb') as f:
                    data = base64.b64encode(f.read()).decode()
        return 'data:image/%s;base64,%s' % (kind, data)
    return re.sub(r'data:image/(png|jpeg|jpg);base64,([A-Za-z0-9+/=]+)', repl, svg)


ICON_FAMILIES = {'Icon': 'messages', 'Icon · iOS': 'ios', 'Icon · Android': 'android'}


def icon_entry(cid, name, size):
    parts = name.split('/')
    fam = ICON_FAMILIES[parts[0]]
    return {'id': cid, 'figmaName': name, 'family': fam, 'name': '/'.join(parts[1:]), 'size': size,
            'file': 'assets/icons/%s/%s.svg' % (fam, '-'.join(slug(x) for x in parts[1:]))}


def illustration_entry(cid, name, setname, w, h):
    base = re.sub(r'^Illustration/', '', setname or name)
    variant = name if setname else None
    return {'id': cid, 'name': base, 'variant': variant, 'width': w, 'height': h,
            'file': 'assets/illustrations/%s%s.svg' % (slug(base), '-' + slug(variant.split('=')[-1]) if variant else '')}


def do_vectors(date, files):
    icons, ills = [], []
    for path in files:
        raw = read(path)
        for cid, name, w, h, setname, svg in raw['items']:
            if raw['page'] == 'Iconography':
                e = icon_entry(cid, name, w)
                write(P(e['file']), svg)
                icons.append(e)
            else:
                e = illustration_entry(cid, name, setname, w, h)
                write(P(e['file']), shrink_images(svg, max(256, 3 * max(w, h))) if 'data:image' in svg else svg)
                ills.append(e)
    write_asset_indexes(icons, ills)
    stamp_assets('vectors', date)
    print('vectors: %d icons, %d illustrations' % (len(icons), len(ills)))


def write_asset_indexes(icons, ills):
    if icons:
        icons = sorted(icons, key=lambda x: (x['family'], x['name']))
        write(P('assets/icons/index.json'), icons)
        # the Equal AI icon set is drawn once per platform under one name
        names = sorted({i['name'] for i in icons if i['family'] in ('ios', 'android')})
        by = {(i['family'], i['name']): i['file'] for i in icons}
        write(P('assets/icons/platform-map.json'), [{'name': n, 'ios': by.get(('ios', n)), 'android': by.get(('android', n))} for n in names])
    if ills:
        write(P('assets/illustrations/index.json'), sorted(ills, key=lambda x: (x['name'], x['variant'] or '')))


def stamp_assets(kind, date):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date or ''):
        raise SystemExit('Give the day the %s were taken from Figma as YYYY-MM-DD' % kind)
    path = P('figma/snapshot/assets.json')
    meta = read(path) if os.path.exists(path) else {}
    meta[kind] = {'takenFromFigmaOn': date}
    write(path, meta)


# ---------------------------------------------------------------------------------------------------------------
# documentation images

def png_size(path):
    with open(path, 'rb') as f:
        head = f.read(24)
    return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')


def do_docs(date, folder):
    comp = read(P('components/components.json'))
    n = 0
    for page in comp['pages']:
        doc = page['documentationFrame']
        if not doc:
            continue
        src = os.path.join(folder, doc['id'].replace(':', '-') + '.png')
        if not os.path.exists(src):
            raise SystemExit('No screenshot for %s (%s)' % (page['name'], src))
        if png_size(src) != (doc['width'], doc['height']):
            raise SystemExit('%s is %dx%d but the frame is %dx%d: take the screenshot at the frame\'s natural size' % ((src,) + png_size(src) + (doc['width'], doc['height'])))
        outdir = P('assets/figma', page['slug'])
        if os.path.exists(outdir):
            for old in os.listdir(outdir):
                os.remove(os.path.join(outdir, old))
        os.makedirs(outdir, exist_ok=True)
        for s in page['sections']:
            f, img = s['frame'], s['image']
            subprocess.run(['sips', '-c', str(img['height']), str(img['width']), '--cropOffset', str(f['y']), str(f['x']), src, '--out', P(img['file'])], capture_output=True, check=True)
            if png_size(P(img['file'])) != (img['width'], img['height']):
                raise SystemExit('%s came out the wrong size' % img['file'])
            n += 1
    stamp_assets('documentationImages', date)
    print('docs: %d images' % n)


# ---------------------------------------------------------------------------------------------------------------
# manifest

def manifest():
    files = {}
    for top in GENERATED_DIRS:
        for d, _, names in os.walk(P(top)):
            for x in sorted(names):
                if x == '.DS_Store':
                    continue
                full = os.path.join(d, x)
                with open(full, 'rb') as f:
                    data = f.read()
                files[os.path.relpath(full, ROOT)] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    for extra in ('AUDIT.md',):
        with open(P(extra), 'rb') as f:
            data = f.read()
        files[extra] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    return {'schema': SCHEMA, 'files': dict(sorted(files.items()))}


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd == 'all':
        do_all()
    elif cmd == 'vectors':
        do_vectors(sys.argv[2], sys.argv[3:])
    elif cmd == 'docs':
        do_docs(sys.argv[2], sys.argv[3])
    elif cmd != 'manifest':
        raise SystemExit(__doc__)
    write(P('MANIFEST.json'), manifest())


if __name__ == '__main__':
    main()
