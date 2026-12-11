#!/usr/bin/env python3
"""Turn the raw Figma export into the files this repo serves.

    python3 scripts/ingest.py tokens        figma/snapshot/variables.raw.json -> tokens/, dist/, fingerprint
    python3 scripts/ingest.py structure     figma/snapshot/structure.raw.json -> components/components.json
    python3 scripts/ingest.py vectors F...  decoded icon / illustration exports -> assets/icons, assets/illustrations
    python3 scripts/ingest.py docs DIR      page screenshots (<doc-id>.png) -> assets/figma/<page>/<section>.png
    python3 scripts/ingest.py all           tokens + structure

Python 3.9+, standard library only (docs and vectors use macOS `sips` to crop and resize images).
"""
import base64, datetime, html, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)


def read(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def write(path, data, compact=False):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        if isinstance(data, str):
            f.write(data)
        elif compact:
            json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(data, f, ensure_ascii=False, indent=1)
            f.write('\n')


def slug(s):
    s = s.replace('→', 'to').replace('&', 'and')
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s.lower())).strip('-')


def clean(s):
    """Figma returns descriptions with HTML entities, sometimes escaped twice."""
    return html.unescape(html.unescape(s or '')).strip()


# ---------------------------------------------------------------------------------------------------------------
# tokens

TYPES = {'C': 'color', 'F': 'number', 'S': 'string', 'B': 'boolean'}
AXES = [('product', 'Product', [('core', 'Equal AI (core)'), ('messages', 'Messages (extension)')]),
        ('theme', 'Color', [('light', 'Light'), ('dark', 'Dark')]),
        ('platform', 'Platform', [('ios', 'iOS'), ('android', 'Android')])]
PX_COLLECTIONS = {'Spacing', 'Radius', 'Size'}


class Tokens:
    def __init__(self, raw):
        self.raw = raw
        self.cols = raw['collections']
        self.vars = {v[0]: v for v in raw['vars']}
        self.mode_name = {m[0]: m[1] for c in self.cols for m in c['modes']}
        self.axis_modes = {}   # collection index -> {axis value: mode id}
        for key, cname, opts in AXES:
            for i, c in enumerate(self.cols):
                if c['name'] == cname:
                    by_name = {m[1]: m[0] for m in c['modes']}
                    self.axis_modes[i] = (key, {k: by_name[label] for k, label in opts})

    def col(self, v):
        return self.cols[v[2]]

    def ref(self, vid):
        v = self.vars.get(vid)
        return None if v is None else self.col(v)['name'] + '/' + v[1]

    def resolve(self, vid, ctx, depth=0):
        v = self.vars.get(vid)
        if v is None or depth > 10:
            return None
        if v[2] in self.axis_modes:
            key, modes = self.axis_modes[v[2]]
            mode = modes[ctx[key]]
        else:
            mode = self.col(v)['default']
        val = v[4].get(mode)
        if isinstance(val, str) and val.startswith('@'):
            return self.resolve(val[1:], ctx, depth + 1)
        return val

    def contexts(self):
        out = []
        for p in ('core', 'messages'):
            for t in ('light', 'dark'):
                for pl in ('ios', 'android'):
                    out.append({'product': p, 'theme': t, 'platform': pl})
        return out

    def resolved(self, vid):
        """Resolved value per context, keyed only by the axes the token actually varies on."""
        ctxs = self.contexts()
        vals = [self.resolve(vid, c) for c in ctxs]
        axes = []
        for key in ('product', 'theme', 'platform'):
            groups = {}
            for c, val in zip(ctxs, vals):
                rest = tuple(c[k] for k in ('product', 'theme', 'platform') if k != key)
                groups.setdefault(rest, set()).add(json.dumps(val))
            if any(len(g) > 1 for g in groups.values()):
                axes.append(key)
        if not axes:
            return [], {'*': vals[0]}
        out = {}
        for c, val in zip(ctxs, vals):
            out['.'.join(c[k] for k in axes)] = val
        return axes, out


def fmt_color(hex8):
    if not isinstance(hex8, str) or not hex8.startswith('#'):
        return hex8
    h = hex8[1:].upper()
    return '#' + h[:6] if h[6:] == 'FF' else '#' + h


def tags_of(desc):
    m = re.match(r'\s*\[([^\]]+)\]\s*', desc)
    if not m:
        return [], desc
    return [t.strip() for t in m.group(1).split('·')], desc[m.end():].strip()


def js_str(v):
    """String(value) as JavaScript prints it, for the fingerprint."""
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
    digits = '0123456789abcdefghijklmnopqrstuvwxyz'
    if x == 0:
        return '0'
    out = ''
    while x:
        out = digits[x % 36] + out
        x //= 36
    return out


def fingerprint(raw):
    """Same algorithm as figma/scripts/fingerprint.js, computed from the snapshot."""
    byid = {v[0]: v for v in raw['vars']}
    prim = next(i for i, c in enumerate(raw['collections']) if c['name'] == 'Primitives')

    def res(val, depth):
        if isinstance(val, str) and val.startswith('@') and depth < 8:
            t = byid.get(val[1:])
            if t is None:
                return 'missing'
            return res(next(iter(t[4].values())), depth + 1)
        if isinstance(val, str) and re.fullmatch(r'#[0-9a-f]{8}', val):
            return ','.join(str(int(val[i:i + 2], 16)) for i in (1, 3, 5, 7))
        return js_str(val)

    out = {}
    for v in raw['vars']:
        if v[2] == prim:
            continue
        parts = [res(v[4][m], 0) for m in sorted(v[4])]
        out[v[0]] = fnv(v[1] + '|' + '|'.join(parts) + '|' + (v[6][0] or ''))
    prims = [v for v in raw['vars'] if v[2] == prim]
    prim_hash = fnv(';'.join(sorted(v[1] + res(next(iter(v[4].values())), 0) for v in prims)))
    dump = lambda o: json.dumps(o, separators=(',', ':'), ensure_ascii=False)
    styles = {}
    for s in raw['textStyles']:
        styles[fnv(s['name'])] = fnv('|'.join([s['family'], s['style'], js_str(s['size']), dump(s['lh']), dump(s['ls'])]))
    return {'count': len(out), 'prims': len(prims), 'primHash': prim_hash, 'styleCount': len(styles), 'vars': out, 'styles': styles}


def css_name(col, name):
    return '--eq-' + slug(col) + '-' + slug(name)


def css_value(tok, val):
    if tok['type'] == 'color' and isinstance(val, str):
        h = val.lstrip('#')
        if len(h) == 8 and h[6:].upper() != 'FF':
            return 'rgba(%d, %d, %d, %s)' % (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), ('%.3f' % (int(h[6:8], 16) / 255)).rstrip('0').rstrip('.'))
        return '#' + h[:6].upper()
    if tok['type'] == 'number':
        n = int(val) if isinstance(val, float) and val == int(val) else val
        px = tok['collection'] in PX_COLLECTIONS or (tok['collection'] == 'Stroke & Opacity' and tok['name'].startswith('stroke/')) \
            or any(s in tok['scopes'] for s in ('FONT_SIZE', 'LINE_HEIGHT'))
        return '%spx' % n if px else str(n)
    if tok['type'] == 'string':
        return '"%s"' % str(val).replace('"', '\\"')
    return 'true' if val is True else 'false' if val is False else str(val)


def build_tokens(raw):
    """Everything generated from the variables export, as {path: content}. Nothing is written."""
    out = {}
    T = Tokens(raw)
    tokens = []
    for v in raw['vars']:
        vid, name, ci, typ, values, scopes, code, desc, hidden = v
        col = T.cols[ci]
        tags, text = tags_of(clean(desc))
        vals = {}
        for mode, val in values.items():
            if isinstance(val, str) and val.startswith('@'):
                vals[T.mode_name[mode]] = {'ref': T.ref(val[1:]), 'id': val[1:]}
            else:
                vals[T.mode_name[mode]] = fmt_color(val) if typ == 'C' else val
        axes, res = T.resolved(vid)
        if typ == 'C':
            res = {k: fmt_color(x) for k, x in res.items()}
        tok = {'id': vid, 'name': name, 'collection': col['name'], 'type': TYPES[typ], 'values': vals, 'axes': axes, 'resolved': res,
               'scopes': [s for s in scopes.split(',') if s], 'code': {'ios': code[0], 'android': code[1], 'web': code[2]},
               'tags': tags, 'description': text}
        if hidden:
            tok['hidden'] = True
        tok['css'] = css_name(col['name'], name)
        tokens.append(tok)

    text_styles = []
    for s in raw['textStyles']:
        tags, text = tags_of(clean(s['desc']))
        text_styles.append({'id': s['id'], 'name': s['name'], 'family': s['family'], 'style': s['style'], 'size': s['size'],
                            'lineHeight': s['lh'], 'letterSpacing': s['ls'], 'case': s['case'], 'decoration': s['deco'],
                            'bound': {k: T.ref(x) for k, x in s['bound'].items() if x}, 'tags': tags, 'description': text})
    effect_styles = []
    for s in raw['effectStyles']:
        tags, text = tags_of(clean(s['desc']))
        effect_styles.append({'id': s['id'], 'name': s['name'], 'tags': tags, 'description': text,
                              'effects': [{'type': e['type'], 'color': fmt_color(e.get('color')), 'x': e.get('x'), 'y': e.get('y'),
                                           'radius': e.get('radius'), 'spread': e.get('spread')} for e in s['effects']]})

    meta = {'figmaFile': raw.get('file'), 'figmaName': raw.get('name'),
            'collections': [{'name': c['name'], 'modes': [m[1] for m in c['modes']],
                             'default': next(m[1] for m in c['modes'] if m[0] == c['default']),
                             'count': sum(1 for v in raw['vars'] if T.cols[v[2]] is c)} for c in T.cols],
            'counts': {'tokens': len(tokens), 'textStyles': len(text_styles), 'effectStyles': len(effect_styles)}}
    out['tokens/tokens.json'] = {'meta': meta, 'tokens': tokens, 'textStyles': text_styles, 'effectStyles': effect_styles}

    # flat, resolved values for tools: one file per product and theme (iOS platform values, Android where they differ)
    for prod in ('core', 'messages'):
        for theme in ('light', 'dark'):
            flat = {}
            for tok in tokens:
                if tok['collection'] == 'Primitives':
                    continue
                ctx = {'product': prod, 'theme': theme, 'platform': 'ios'}
                key = '.'.join(ctx[a] for a in tok['axes']) if tok['axes'] else '*'
                entry = {'value': tok['resolved'][key], 'type': tok['type']}
                if 'platform' in tok['axes']:
                    ctx['platform'] = 'android'
                    entry['android'] = tok['resolved']['.'.join(ctx[a] for a in tok['axes'])]
                flat[tok['collection'] + '/' + tok['name']] = entry
            out['dist/tokens.%s.%s.json' % (prod, theme)] = flat

    # CSS custom properties
    lines = ['/* Generated by scripts/ingest.py from the Figma snapshot. Do not edit by hand. */',
             '/* Switch values with data-product="core|messages", data-theme="light|dark", data-platform="ios|android" on any ancestor. */', '']
    semantic = [t for t in tokens if t['collection'] != 'Primitives']

    def block(selector, ctx, only_axes=None):
        rows = []
        for tok in semantic:
            if only_axes is not None and not (set(tok['axes']) & only_axes):
                continue
            key = '.'.join(ctx[a] for a in tok['axes']) if tok['axes'] else '*'
            val = tok['resolved'][key]
            if val is None:
                continue
            rows.append('  %s: %s;' % (tok['css'], css_value(tok, val)))
        return [selector + ' {'] + rows + ['}', '']

    base = {'product': 'core', 'theme': 'light', 'platform': 'ios'}
    lines += block(':root, [data-product="core"][data-theme="light"]', base)
    lines += block('[data-theme="dark"], [data-product="core"][data-theme="dark"]', dict(base, theme='dark'), {'theme', 'product'})
    lines += block('[data-product="messages"], [data-product="messages"][data-theme="light"]', dict(base, product='messages'), {'theme', 'product'})
    lines += block('[data-product="messages"][data-theme="dark"], [data-theme="dark"] [data-product="messages"], [data-product="messages"] [data-theme="dark"]',
                   dict(base, product='messages', theme='dark'), {'theme', 'product'})
    lines += block('[data-platform="android"]', dict(base, platform='android'), {'platform'})
    out['dist/tokens.css'] = '\n'.join(lines)

    # name tables for the two native platforms
    native = [{'token': t['collection'] + '/' + t['name'], 'ios': t['code']['ios'], 'android': t['code']['android']}
              for t in semantic if t['code']['ios'] or t['code']['android']]
    out['dist/native-names.json'] = native
    out['figma/snapshot/fingerprint.json'] = fingerprint(raw)
    return out


def do_tokens():
    out = build_tokens(read(P('figma/snapshot/variables.raw.json')))
    for path, content in out.items():
        write(P(path), content)
    doc, fp = out['tokens/tokens.json'], out['figma/snapshot/fingerprint.json']
    print('tokens: %d (%d semantic), %d text styles, %d effect styles' % (len(doc['tokens']), sum(1 for t in doc['tokens'] if t['collection'] != 'Primitives'), len(doc['textStyles']), len(doc['effectStyles'])))
    print('fingerprint: %d variables, primitives %s' % (fp['count'], fp['primHash']))


# ---------------------------------------------------------------------------------------------------------------
# structure

def do_structure():
    raw = read(P('figma/snapshot/structure.raw.json'))
    vraw = read(P('figma/snapshot/variables.raw.json'))
    T = Tokens(vraw)
    pages, group = [], 'Start'
    for p in raw['pages']:
        m = re.match(r'^[—\-\s]+(.+?)[—\-\s]+$', p['name'])
        if m and not p['docs'] and not p['components']:
            group = m.group(1).strip().title()
            continue
        page = {'id': p['id'], 'name': p['name'], 'slug': slug(p['name']), 'group': group, 'intro': [], 'sections': [], 'components': []}
        for d in p['docs']:
            page.setdefault('doc', {'id': d['id'], 'w': d['w'], 'h': d['h']})
            for s in d['sections']:
                lead = [clean(x) for x in s['lead'] if x.strip()]
                if s['name'] == 'Header' or (not s['uses'] and s['y'] < 100 and s['h'] < 400 and not page['sections'] and s['name'].lower().startswith('header')):
                    page['intro'] = lead
                    page['header'] = {'id': s['id'], 'x': s['x'], 'y': s['y'], 'w': s['cw'], 'h': s['ch']}
                    continue
                title = clean(s['title'])
                page['sections'].append({'id': s['id'], 'title': title, 'tag': clean(s['tag']) if len(s['tag']) < 24 else '',
                                         'lead': [x for x in lead if x != title], 'x': s['x'], 'y': s['y'], 'w': max(s['cw'], 240), 'h': s['ch'],
                                         'uses': s['uses'], 'doc': d['id']})
        for c in p['components']:
            tags, text = tags_of(clean(c['desc']))
            item = {'id': c['id'], 'name': c['name'], 'type': c['type'], 'description': clean(c['desc']), 'w': c['w'], 'h': c['h']}
            if 'props' in c:
                item['props'] = c['props']
                item['variants'] = [{'id': v[0], 'name': v[1], 'w': v[2], 'h': v[3]} for v in c.get('variants', [])]
                item['tokens'] = sorted(filter(None, (T.ref(x) for x in c.get('vars', []))))
                item['textStyles'] = sorted(c.get('textStyles', []))
                item['effects'] = sorted(c.get('effects', []))
                if c.get('modes'):
                    item['modes'] = [T.mode_name.get(m, m) for m in c['modes'].values()]
            page['components'].append(item)
        pages.append(page)
    n_sets = sum(len(p['components']) for p in pages)
    write(P('components/components.json'), {'figmaFile': raw.get('file'), 'pages': pages})
    print('structure: %d pages, %d sections, %d components' % (len(pages), sum(len(p['sections']) for p in pages), n_sets))


# ---------------------------------------------------------------------------------------------------------------
# vectors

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


def do_vectors(files):
    icons, ills = [], []
    for path in files:
        raw = read(path)
        for cid, name, w, h, setname, svg in raw['items']:
            if raw['page'] == 'Iconography':
                parts = name.split('/')
                fam = {'Icon': 'messages', 'Icon · iOS': 'ios', 'Icon · Android': 'android'}.get(parts[0], slug(parts[0]))
                base = '-'.join(slug(x) for x in parts[1:])
                rel = 'assets/icons/%s/%s.svg' % (fam, base)
                write(P(rel), svg)
                icons.append({'id': cid, 'name': name, 'family': fam, 'label': '/'.join(parts[1:]), 'size': w, 'file': rel})
            else:
                full = (setname + ' · ' + name) if setname else name
                base = slug(re.sub(r'^Illustration/', '', setname or name)) + ('-' + slug(name.split('=')[-1]) if setname else '')
                rel = 'assets/illustrations/%s.svg' % base
                if 'data:image' in svg:
                    svg = shrink_images(svg, max(256, 3 * max(w, h)))
                write(P(rel), svg)
                ills.append({'id': cid, 'name': re.sub(r'^Illustration/', '', setname or name), 'variant': name if setname else '',
                             'w': w, 'h': h, 'file': rel, 'bytes': len(svg)})
    if icons:
        write(P('assets/icons/index.json'), sorted(icons, key=lambda x: (x['family'], x['label'])))
    if ills:
        prev = []
        if os.path.exists(P('assets/illustrations/index.json')):
            prev = [x for x in read(P('assets/illustrations/index.json')) if x['id'] not in {i['id'] for i in ills}]
        write(P('assets/illustrations/index.json'), sorted(prev + ills, key=lambda x: (x['name'], x['variant'])))
    print('vectors: %d icons, %d illustrations' % (len(icons), len(ills)))


# ---------------------------------------------------------------------------------------------------------------
# documentation images

def png_size(path):
    with open(path, 'rb') as f:
        head = f.read(24)
    return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')


def do_docs(folder):
    comp = read(P('components/components.json'))
    n = 0
    for page in comp['pages']:
        doc = page.get('doc')
        if not doc:
            continue
        src = os.path.join(folder, doc['id'].replace(':', '-') + '.png')
        if not os.path.exists(src):
            continue
        pw, ph = png_size(src)
        k = pw / doc['w']
        outdir = P('assets/figma', page['slug'])
        os.makedirs(outdir, exist_ok=True)
        for old in os.listdir(outdir):
            os.remove(os.path.join(outdir, old))
        if page['name'] == 'Cover':
            subprocess.run(['sips', '-Z', '1600', src, '--out', os.path.join(outdir, 'cover.png')], capture_output=True)
            page['cover'] = 'assets/figma/%s/cover.png' % page['slug']
            n += 1
            continue
        for s in page['sections']:
            x, y = round(s['x'] * k), round(s['y'] * k)
            w, h = min(round(s['w'] * k), pw - x), min(round(s['h'] * k), ph - y)
            if w <= 0 or h <= 0:
                continue
            rel = 'assets/figma/%s/%s.png' % (page['slug'], s['id'].replace(':', '-'))
            subprocess.run(['sips', '-c', str(h), str(w), '--cropOffset', str(y), str(x), src, '--out', P(rel)], capture_output=True)
            s['image'] = {'file': rel, 'w': w, 'h': h}
            n += 1
    write(P('components/components.json'), comp)
    print('docs: %d images' % n)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd in ('tokens', 'all'):
        do_tokens()
    if cmd in ('structure', 'all'):
        do_structure()
    if cmd == 'vectors':
        do_vectors(sys.argv[2:])
    if cmd == 'docs':
        do_docs(sys.argv[2])
    stamp = P('figma/snapshot/meta.json')
    meta = read(stamp) if os.path.exists(stamp) else {}
    meta.setdefault('figmaFile', 'dgdJ6OjhdqxKsrFwo4qgby')
    meta[cmd if cmd != 'all' else 'tokens'] = datetime.date.today().isoformat()
    if cmd == 'all':
        meta['structure'] = meta['tokens']
    write(stamp, meta)


if __name__ == '__main__':
    main()
