"""Turn the raw Figma export into design tokens in the W3C Design Tokens format, and into platform outputs.

Imported by ingest.py (the command line) and check_sync.py. Nothing here writes a file: every builder returns
{path: content}. TOKENS.md defines everything written here.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
EXT = 'in.equal.ds'          # the key of this design system's own data inside $extensions


def read(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def dumps(data):
    return json.dumps(data, ensure_ascii=False, indent=1) + '\n'


def slug(s):
    s = s.replace('→', 'to').replace('&', 'and')
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s.lower())).strip('-')


def style_part(p):
    """One part of a Figma style name as a token-name part: 'screenTitle' stays, 'Large Title' -> 'large-title'."""
    return p[0].lower() + p[1:] if re.fullmatch(r'[A-Za-z][A-Za-z0-9]*', p) else slug(p)


def style_name(figma_name, prefix=None):
    return '.'.join(([prefix] if prefix else []) + [style_part(p) for p in figma_name.split('/')])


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
# the three things a value can depend on

# id, the Product mode's name in Figma, the short name people read, the folder its code output lives in (never renamed:
# apps import from it). The two styles were called "Equal AI (core)" and
# "Messages (extension)" until DS 3.0.0 (D27); the ids never changed.
BRANDS = [('equal-ai', 'Equal AI with Old UI', 'Old UI', 'EqualAI'), ('messages', 'Equal AI with Messages+revamp', 'Messages+revamp', 'Messages')]
OLD_MODE_NAMES = {'Equal AI (core)': 'equal-ai', 'Messages (extension)': 'messages'}
THEMES = [('light', 'Light', 'Light'), ('dark', 'Dark', 'Dark')]
PLATFORMS = [('ios', 'iOS', 'iOS'), ('android', 'Android', 'Android')]
AXES = [('brand', 'Product', BRANDS), ('theme', 'Color', THEMES), ('platform', 'Platform', PLATFORMS)]
CONTEXTS = [{'brand': b[0], 'theme': t[0], 'platform': p[0]} for b in BRANDS for t in THEMES for p in PLATFORMS]
ctx_key = lambda c: '%s.%s.%s' % (c['brand'], c['theme'], c['platform'])

# Figma collection -> the first part of every token name in it, and the token set (file) it is written to
PREFIX = {'Primitives': 'palette', 'Product': 'brand', 'Color': 'color', 'Spacing': 'spacing', 'Radius': 'radius', 'Size': 'size',
          'Motion': 'motion', 'Typography': 'typography', 'Platform': 'platform', 'Stroke & Opacity': None}
WEIGHTS = {'Thin': 100, 'ExtraLight': 200, 'Light': 300, 'Regular': 400, 'Medium': 500, 'SemiBold': 600, 'Bold': 700, 'ExtraBold': 800, 'Black': 900}


def token_name(collection, figma_name):
    """One name for a token everywhere: the collection's prefix and the Figma path, joined with dots."""
    parts = figma_name.split('/')
    for s in parts:
        if not s or '.' in s or '{' in s or '}' in s or s.startswith('$'):
            raise SystemExit('Figma variable "%s" has a part that cannot be a token name' % figma_name)
    prefix = PREFIX[collection]
    if prefix is None and parts[0] not in ('stroke', 'opacity'):
        raise SystemExit('Stroke & Opacity variable "%s" must start with stroke/ or opacity/' % figma_name)
    return '.'.join(([prefix] if prefix else []) + parts)


def kind_of(collection, name, typ, scopes):
    """What a variable is, in the terms of the token format: (token type, how its number is to be read)."""
    s = set(scopes)
    if typ == 'C':
        return 'color', None
    if typ == 'B':
        return 'boolean', None
    if typ == 'S':
        if 'FONT_FAMILY' in s:
            return 'fontFamily', None
        if 'FONT_STYLE' in s:
            return 'fontWeight', None
        raise SystemExit('No token type for string variable %s/%s (scopes %s)' % (collection, name, scopes))
    if s & {'FONT_SIZE', 'LINE_HEIGHT'}:
        return 'dimension', 'text'
    if s & {'GAP', 'WIDTH_HEIGHT', 'CORNER_RADIUS', 'STROKE_FLOAT'}:
        return 'dimension', 'layout'
    if 'OPACITY' in s:
        return 'number', 'opacity'
    if collection == 'Motion' and name.startswith('spring/') and name.endswith('-response'):
        return 'duration', 's'
    if collection == 'Motion' and (name.startswith('duration/') or name.startswith('messages/')):
        return 'duration', 'ms'
    if collection == 'Typography' and name.startswith('tracking/') and name.endswith('-percent'):
        return 'number', 'tracking'
    raise SystemExit('No token type for number variable %s/%s (scopes %s). Add a rule to kind_of() and TOKENS.md.' % (collection, name, scopes))


def split_description(desc):
    """'[Old UI · Proposed] Text · iOS: X · Android: Y' -> tags, summary, the text after 'iOS:' and after 'Android:'."""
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
    # the tag was "Core" and "Messages extension" until DS 3.0.0 (D27)
    return {'Old UI': 'equal-ai', 'Messages+revamp': 'messages', 'Core': 'equal-ai', 'Messages extension': 'messages', 'Platform': 'platform'}.get(tags[0]) if tags else None


class Variables:
    def __init__(self, raw):
        if raw.get('format') != 2:
            raise SystemExit('figma/snapshot/variables.raw.json is not a format 2 export: export again with figma/scripts/export.js')
        self.raw = raw
        self.cols = raw['collections']
        self.rows = {v[0]: v for v in raw['vars']}
        self.mode_name = {m[0]: m[1] for c in self.cols for m in c['modes']}
        self.axis = {}
        for key, cname, opts in AXES:
            for i, c in enumerate(self.cols):
                if c['name'] == cname:
                    by = {m[1]: m[0] for m in c['modes']}
                    self.axis[i] = (key, {o[0]: by[o[1]] for o in opts})

    def col(self, v):
        return self.cols[v[2]]['name']

    def name(self, vid):
        v = self.rows[vid]
        return token_name(self.col(v), v[1])

    def kind(self, v):
        return kind_of(self.col(v), v[1], v[3], [s for s in v[5].split(',') if s])

    def mode_for(self, v, ctx):
        if v[2] in self.axis:
            key, modes = self.axis[v[2]]
            return modes[ctx[key]]
        return self.cols[v[2]]['default']

    def terminal(self, vid, ctx, depth=0):
        """Follow aliases in a context; return the variable row and the mode that finally hold a literal."""
        v = self.rows.get(vid)
        if v is None or depth > 12:
            raise SystemExit('Alias chain from %s does not end in a value' % vid)
        mode = self.mode_for(v, ctx)
        val = v[4].get(mode)
        if isinstance(val, str) and val.startswith('@'):
            return self.terminal(val[1:], ctx, depth + 1)
        return v, mode

    def resolve_raw(self, vid, ctx):
        """The exported form (8-digit hex for colours), for comparing with Figma's own resolver."""
        v, mode = self.terminal(vid, ctx)
        return v[4][mode]

    def value(self, v, mode):
        """A variable's own value in one of its modes, in the token format: an alias '{name}' or a $value."""
        val = v[4][mode]
        if isinstance(val, str) and val.startswith('@'):
            return '{%s}' % self.name(val[1:])
        typ, how = self.kind(v)
        if typ == 'color':
            alpha = (v[9] if len(v) > 9 else {}).get(mode, 1)
            return color_value(val[1:7], alpha)
        if typ == 'dimension':
            return {'value': num(val), 'unit': 'px'}
        if typ == 'duration':
            return {'value': num(val), 'unit': how}
        if typ == 'number':
            return num(val / 100) if how == 'opacity' else num(val)
        if typ == 'fontWeight':
            if val not in WEIGHTS:
                raise SystemExit('No weight known for font style "%s" (%s)' % (val, v[1]))
            return WEIGHTS[val]
        return val

    def resolve(self, vid, ctx):
        v, mode = self.terminal(vid, ctx)
        return self.value(v, mode)


def color_value(hex6, alpha):
    h = hex6.lower()
    return {'colorSpace': 'srgb', 'components': [num(round(int(h[i:i + 2], 16) / 255, 5)) for i in (0, 2, 4)], 'alpha': num(alpha), 'hex': '#' + h}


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


# ---------------------------------------------------------------------------------------------------------------
# token files (W3C Design Tokens format 2025.10)

def put(tree, name, token):
    node = tree
    parts = name.split('.')
    for p in parts[:-1]:
        node = node.setdefault(p, {})
        if '$value' in node:
            raise SystemExit('"%s" would be both a token and a group' % name)
    if parts[-1] in node:
        raise SystemExit('Two tokens are named "%s", or it is both a token and a group' % name)
    node[parts[-1]] = token


def set_file(collection, figma_name, context=None):
    if collection == 'Product':
        return 'tokens/brand/%s.tokens.json' % context
    if collection == 'Color':
        return 'tokens/theme/%s.tokens.json' % context
    if collection == 'Platform':
        return 'tokens/platform/%s.tokens.json' % context
    if collection == 'Stroke & Opacity':
        return 'tokens/core/%s.tokens.json' % figma_name.split('/')[0]
    return 'tokens/core/%s.tokens.json' % PREFIX[collection]


def describe(V, v):
    """Everything about a variable that is not its value."""
    description = clean(v[7])
    tags, summary, ios_note, android_note = split_description(description)
    ios, android = v[6][0] or None, v[6][1] or None
    typ, how = V.kind(v)
    ext = {'figmaId': v[0], 'figmaName': v[1], 'collection': V.col(v), 'origin': origin_of(tags), 'tags': tags,
           'appCode': {'ios': ios, 'android': android}}
    if not ios and ios_note:
        ext['appCodeNote'] = dict(ext.get('appCodeNote', {}), ios=ios_note)
    if not android and android_note:
        ext['appCodeNote'] = dict(ext.get('appCodeNote', {}), android=android_note)
    if how == 'text':
        ext['units'] = {'ios': 'pt', 'android': 'sp'}
    elif how == 'layout':
        ext['units'] = {'ios': 'pt', 'android': 'dp'}
    elif how == 'opacity':
        ext['figmaUnit'] = 'percent'
    elif how == 'tracking':
        ext['unit'] = 'percent of the font size'
    if V.col(v) == 'Motion':
        m = re.search(r'damping ([\d.]+)', description)
        if m:
            ext['spring'] = {'dampingFraction': num(float(m.group(1)))}
        m = re.search(r'cubic\(([^)]+)\)', description)
        if m:
            ext['easing'] = [num(float(x)) for x in m.group(1).split(',')]
    if v[8]:
        ext['hiddenFromPublishing'] = True
    return typ, summary, description, ext


def text_style_values(s, bound, byname, brand, plat):
    """A text style's values for one brand and platform, the bound variables resolved."""
    family, style, size, lh = s['family'], s['style'], num(s['size']), num(s['lh']['value'])
    for field, key in bound.items():
        a = byname[key]['resolved']['%s.light.%s' % (brand, plat)]
        if field == 'fontFamily':
            family = a
        elif field == 'fontStyle':
            style = a
        elif field == 'fontSize':
            size = a['value']
        elif field == 'lineHeight':
            lh = a['value']
    weight = style if isinstance(style, int) else WEIGHTS.get(str(style).replace(' Italic', '').replace('Italic', 'Regular').replace(' ', ''))
    if weight is None:
        raise SystemExit('Text style %s: no weight known for font style "%s"' % (s['name'], style))
    # letter spacing is a percentage of the font size in Figma for all but a few styles, which give it in pixels
    spacing = {'unit': 'percent' if s['ls']['unit'] == 'PERCENT' else 'px', 'value': num(s['ls']['value'])}
    spacing_px = num(size * spacing['value'] / 100) if spacing['unit'] == 'percent' else spacing['value']
    return {'fontFamily': family, 'fontWeight': weight, 'fontSize': size, 'lineHeight': lh, 'letterSpacing': spacing, 'letterSpacingPx': spacing_px,
            'italic': 'Italic' in str(s['style'])}


def build_tokens(raw):
    V = Variables(raw)
    files, records = {}, []
    for v in raw['vars']:
        col, name = V.col(v), V.name(v[0])
        typ, summary, description, ext = describe(V, v)
        ctx_modes = [(None, V.cols[v[2]]['default'])]
        if v[2] in V.axis:
            ctx_modes = list(V.axis[v[2]][1].items())
        for context, mode in ctx_modes:
            token = {'$type': typ, '$value': V.value(v, mode)}
            if summary:
                token['$description'] = summary
            if 'Retired' in ext['tags']:
                token['$deprecated'] = True
            token['$extensions'] = {EXT: ext}
            put(files.setdefault(set_file(col, v[1], context), {}), name, token)
        resolved = {ctx_key(c): V.resolve(v[0], c) for c in CONTEXTS}
        varies = [axis for axis, _, opts in AXES if any(resolved[ctx_key(c)] != resolved[ctx_key(dict(c, **{axis: o[0]}))] for c in CONTEXTS for o in opts)]
        records.append({'name': name, 'type': typ, 'set': set_file(col, v[1], '*').split('/')[1], 'description': summary, 'deprecated': 'Retired' in ext['tags'],
                        'origin': ext['origin'], 'variesBy': varies,
                        'values': {V.mode_name[m]: V.value(v, m) for m in v[4]}, 'resolved': resolved,
                        'names': {'css': css_name(name), 'swift': swift_path(name), 'android': android_name(name)},
                        'appCode': ext['appCode'], 'appCodeNote': ext.get('appCodeNote', {}), 'units': ext.get('units'), 'shownAsPercent': ext.get('figmaUnit') == 'percent',
                        'figma': {'id': v[0], 'name': v[1], 'collection': col, 'scopes': [s for s in v[5].split(',') if s], 'description': description, 'tags': ext['tags']},
                        'spring': ext.get('spring'), 'easing': ext.get('easing')})
    byname = {r['name']: r for r in records}

    # text styles: one typography token per style in each platform set, because a role's size differs by platform
    styles = []
    for s in raw['textStyles']:
        description = clean(s['desc'])
        tags, summary, _, _ = split_description(description)
        bound = {k: V.name(x) for k, x in sorted(s['bound'].items()) if x}
        name = style_name(s['name'], 'text')
        per, by_brand = {}, {}
        for plat, _, _ in PLATFORMS:
            # a style's family and weight may differ by brand (Role/button's weight does); its size and line height may not
            vals = {b[0]: text_style_values(s, bound, byname, b[0], plat) for b in BRANDS}
            default = vals[BRANDS[0][0]]
            differs = sorted(k for k in default if any(vals[b[0]][k] != default[k] for b in BRANDS))
            if set(differs) - {'fontFamily', 'fontWeight'}:
                raise SystemExit('Text style %s: %s differs by brand; TOKENS.md says only the family and weight may' % (s['name'], ', '.join(differs)))
            per[plat] = default
            for b in BRANDS[1:]:
                if vals[b[0]] != default:
                    by_brand.setdefault(b[0], {})[plat] = vals[b[0]]
            family, weight, size, lh, spacing_px = default['fontFamily'], default['fontWeight'], default['fontSize'], default['lineHeight'], default['letterSpacingPx']
            spacing = default['letterSpacing']
            # a value that differs by brand refers to the bound token, which the brand set resolves
            if 'fontFamily' in differs:
                family = '{%s}' % bound['fontFamily']
            if 'fontWeight' in differs:
                weight = '{%s}' % bound['fontStyle']
            token = {'$type': 'typography',
                     '$value': {'fontFamily': family, 'fontSize': {'value': size, 'unit': 'px'}, 'fontWeight': weight,
                                'letterSpacing': {'value': spacing_px, 'unit': 'px'}, 'lineHeight': num(lh / size)}}
            if summary:
                token['$description'] = summary
            token['$extensions'] = {EXT: {'figmaStyle': s['name'], 'figmaId': s['id'], 'origin': origin_of(tags), 'tags': tags, 'lineHeightPx': lh,
                                          'letterSpacing': spacing, 'italic': per[plat]['italic'], 'boundTo': bound}}
            put(files.setdefault('tokens/platform/%s.tokens.json' % plat, {}), name, token)
        style = {'name': name, 'figma': {'id': s['id'], 'name': s['name'], 'description': description, 'tags': tags}, 'description': summary,
                 'origin': origin_of(tags), 'boundTo': bound, 'platforms': per}
        if by_brand:
            style['brands'] = by_brand   # the other brands' values, where they differ from the default brand's
        styles.append(style)

    # effect styles: shadow tokens
    effects = []
    for s in raw['effectStyles']:
        description = clean(s['desc'])
        tags, summary, _, _ = split_description(description)
        name = style_name(s['name'])
        layers = []
        for e in s['effects']:
            if e['type'] not in ('DROP_SHADOW', 'INNER_SHADOW'):
                raise SystemExit('Effect style %s has a %s, which has no token type' % (s['name'], e['type']))
            if e.get('visible', True):
                layers.append({'color': color_value(e['color'][1:7], e['alpha']), 'offsetX': {'value': num(e.get('x') or 0), 'unit': 'px'},
                               'offsetY': {'value': num(e.get('y') or 0), 'unit': 'px'}, 'blur': {'value': num(e.get('radius') or 0), 'unit': 'px'},
                               'spread': {'value': num(e.get('spread') or 0), 'unit': 'px'}, 'inset': e['type'] == 'INNER_SHADOW'})
        token = {'$type': 'shadow', '$value': layers[0] if len(layers) == 1 else layers}
        if summary:
            token['$description'] = summary
        token['$extensions'] = {EXT: {'figmaStyle': s['name'], 'figmaId': s['id'], 'origin': origin_of(tags), 'tags': tags}}
        put(files.setdefault('tokens/core/elevation.tokens.json', {}), name, token)
        effects.append({'name': name, 'figma': {'id': s['id'], 'name': s['name'], 'description': description, 'tags': tags}, 'description': summary,
                        'origin': origin_of(tags), 'layers': layers})

    core = sorted(f[len('tokens/'):] for f in files if f.startswith('tokens/core/'))
    ref = lambda f: {'$ref': f}
    files['tokens/equal.resolver.json'] = {
        'name': 'Equal design system', 'version': '2025.10',
        'description': 'How the token sets combine. Pick one brand, one theme and one platform; the core sets are always included.',
        'sets': {'core': {'description': 'Values that are the same for every brand, theme and platform.', 'sources': [ref(f) for f in core]}},
        'modifiers': {
            'brand': {'description': 'Which style. Equal AI with Old UI (equal-ai) is the base; Equal AI with Messages+revamp (messages) re-values a few tokens.',
                      'contexts': {b[0]: [ref('brand/%s.tokens.json' % b[0])] for b in BRANDS}, 'default': BRANDS[0][0]},
            'theme': {'description': 'Light or dark appearance.', 'contexts': {t[0]: [ref('theme/%s.tokens.json' % t[0])] for t in THEMES}, 'default': THEMES[0][0]},
            'platform': {'description': 'The values that follow each platform\'s own conventions: the type scale, tap target and system bars.',
                         'contexts': {p[0]: [ref('platform/%s.tokens.json' % p[0])] for p in PLATFORMS}, 'default': PLATFORMS[0][0]}},
        'resolutionOrder': [{'$ref': '#/sets/core'}, {'$ref': '#/modifiers/brand'}, {'$ref': '#/modifiers/theme'}, {'$ref': '#/modifiers/platform'}]}
    figma = {'file': raw['file'], 'exportedAt': raw['exportedAt']}
    return files, {'figma': figma, 'contexts': [ctx_key(c) for c in CONTEXTS], 'tokens': records, 'textStyles': styles, 'elevation': effects}


# ---------------------------------------------------------------------------------------------------------------
# names on each platform: one token name, written the way each language writes names

SWIFT_KEYWORDS = {'default', 'none', 'static', 'class', 'struct', 'enum', 'func', 'var', 'let', 'case', 'switch', 'in', 'is', 'as', 'self', 'super', 'true', 'false',
                  'nil', 'do', 'if', 'else', 'for', 'while', 'return', 'import', 'init', 'operator', 'protocol', 'extension', 'internal', 'private', 'public',
                  'repeat', 'throw', 'throws', 'try', 'catch', 'where', 'guard', 'defer', 'break', 'continue', 'fallthrough', 'inout', 'subscript', 'typealias', 'Type', 'Self'}


def words(parts):
    out = []
    for p in parts:
        out += [w for w in re.split(r'[^A-Za-z0-9]+', re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', p)) if w]
    return out


def css_name(name):
    return '--eq-' + '-'.join(w.lower() for w in words(name.split('.')))


def android_name(name):
    return 'eq_' + '_'.join(w.lower() for w in words(name.split('.')))


def swift_member(parts):
    w = words(parts)
    out = w[0][0].lower() + w[0][1:] + ''.join(x[0].upper() + x[1:] for x in w[1:])
    if out[0].isdigit():
        out = '_' + out
    return '`%s`' % out if out in SWIFT_KEYWORDS else out


def swift_path(name):
    parts = name.split('.')
    return 'EqualTokens.%s.%s' % (parts[0][0].upper() + parts[0][1:], swift_member(parts[1:]))


def flat(ref, brand, theme, platform):
    key = '%s.%s.%s' % (brand, theme, platform)
    return {r['name']: {'$type': r['type'], '$value': r['resolved'][key]} for r in ref['tokens']}


def css_literal(typ, val, name):
    if typ == 'color':
        if val['alpha'] == 1:
            return val['hex'].upper()
        h = val['hex']
        return 'rgba(%d, %d, %d, %s)' % (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), val['alpha'])
    if typ == 'dimension':
        return '%spx' % val['value']
    if typ == 'duration':
        return '%s%s' % (val['value'], val['unit'])
    if typ == 'fontFamily':
        return '"%s"' % str(val).replace('"', '\\"')
    if typ == 'boolean':
        return 'true' if val else 'false'
    if name.startswith('typography.tracking.'):
        return '%sem' % num(val / 100)
    return str(val)


def build_css(ref):
    toks = [r for r in ref['tokens'] if r['set'] != 'core' or not r['name'].startswith('palette.')]
    lines = ['/* Equal design tokens. Generated from the Figma export of %s by scripts/ingest.py. Do not edit. */' % ref['figma']['exportedAt'],
             '/* Set data-brand="equal-ai|messages", data-theme="light|dark" and data-platform="ios|android" on any ancestor. */',
             '/* The default is Equal AI with Old UI (equal-ai), light, iOS. Lengths are px: 1 px is 1 pt on iOS and 1 dp (or sp for text) on Android. */', '']

    def block(selector, key, only=None):
        rows = ['  %s: %s;' % (r['names']['css'], css_literal(r['type'], r['resolved'][key], r['name'])) for r in toks if only is None or set(r['variesBy']) & only]
        return [selector + ' {'] + rows + ['}', '']

    lines += block(':root', 'equal-ai.light.ios')
    lines += block('[data-theme="dark"]', 'equal-ai.dark.ios', {'theme', 'brand'})
    lines += block('[data-brand="messages"]', 'messages.light.ios', {'theme', 'brand'})
    lines += block('[data-brand="messages"][data-theme="dark"], [data-theme="dark"] [data-brand="messages"], [data-brand="messages"] [data-theme="dark"]', 'messages.dark.ios', {'theme', 'brand'})
    lines += block('[data-brand="equal-ai"][data-theme="light"], [data-theme="light"] [data-brand="equal-ai"], [data-brand="equal-ai"] [data-theme="light"]', 'equal-ai.light.ios', {'theme', 'brand'})
    lines += block('[data-brand="equal-ai"][data-theme="dark"], [data-theme="dark"] [data-brand="equal-ai"], [data-brand="equal-ai"] [data-theme="dark"]', 'equal-ai.dark.ios', {'theme', 'brand'})
    lines += block('[data-platform="android"]', 'equal-ai.light.android', {'platform'})
    return '\n'.join(lines)


SWIFT_WEIGHT = {100: '.ultraLight', 200: '.thin', 300: '.light', 400: '.regular', 500: '.medium', 600: '.semibold', 700: '.bold', 800: '.heavy', 900: '.black'}


def build_swift(ref, brand, label):
    light, dark = '%s.light.ios' % brand, '%s.dark.ios' % brand
    groups = {}
    for r in ref['tokens']:
        if r['name'].startswith('palette.'):
            continue
        head = r['name'].split('.')[0]
        member = swift_member(r['name'].split('.')[1:])
        a, b = r['resolved'][light], r['resolved'][dark]
        t = r['type']
        if t == 'color':
            line = 'public static let %s = EqualTokens.color(0x%s, %s, dark: 0x%s, %s)' % (member, a['hex'][1:].upper(), a['alpha'], b['hex'][1:].upper(), b['alpha'])
        elif t == 'dimension':
            line = 'public static let %s: CGFloat = %s' % (member, a['value'])
        elif t == 'duration':
            line = 'public static let %s: TimeInterval = %s' % (member, num(a['value'] / 1000) if a['unit'] == 'ms' else a['value'])
        elif t == 'number':
            line = 'public static let %s: Double = %s' % (member, num(a / 100) if r['name'].startswith('typography.tracking.') else a)
        elif t == 'fontWeight':
            line = 'public static let %s: SwiftUI.Font.Weight = %s' % (member, SWIFT_WEIGHT[a])
        elif t == 'fontFamily':
            line = 'public static let %s: String = "%s"' % (member, a)
        elif t == 'boolean':
            line = 'public static let %s: Bool = %s' % (member, 'true' if a else 'false')
        else:
            raise SystemExit('No Swift form for token type %s' % t)
        groups.setdefault(head, []).append((member, '        /// %s\n        %s' % (r['name'], line)))
    text = []
    for s in ref['textStyles']:
        p = s.get('brands', {}).get(brand, {}).get('ios', s['platforms']['ios'])
        member = swift_member(s['name'].split('.')[1:])
        text.append((member, '        /// %s\n        public static let %s = TextStyle(fontFamily: "%s", fontSize: %s, lineHeight: %s, weight: %s, italic: %s, tracking: %s)'
                     % (s['name'], member, p['fontFamily'], p['fontSize'], p['lineHeight'], SWIFT_WEIGHT[p['fontWeight']], 'true' if p['italic'] else 'false',
                        p['letterSpacingPx'])))
    groups['text'] = text
    shadows = []
    for e in ref['elevation']:
        member = swift_member(e['name'].split('.')[1:])
        layers = ', '.join('Shadow(color: EqualTokens.color(0x%s, %s, dark: 0x%s, %s), x: %s, y: %s, blur: %s, spread: %s, inset: %s)'
                           % (l['color']['hex'][1:].upper(), l['color']['alpha'], l['color']['hex'][1:].upper(), l['color']['alpha'], l['offsetX']['value'], l['offsetY']['value'],
                              l['blur']['value'], l['spread']['value'], 'true' if l['inset'] else 'false') for l in e['layers'])
        shadows.append((member, '        /// %s\n        public static let %s: [Shadow] = [%s]' % (e['name'], member, layers)))
    groups['elevation'] = shadows
    out = ['// Equal design tokens for %s on iOS.' % label,
           '// Generated from the Figma export of %s by scripts/ingest.py. Do not edit.' % ref['figma']['exportedAt'],
           '// Lengths are points. Durations are seconds. Colours follow the light or dark appearance.',
           '// swiftlint:disable all', '', 'import SwiftUI', 'import UIKit', '', 'public enum EqualTokens {',
           '    public struct TextStyle {',
           '        public let fontFamily: String', '        public let fontSize: CGFloat', '        public let lineHeight: CGFloat',
           '        public let weight: SwiftUI.Font.Weight', '        public let italic: Bool', '        /// Letter spacing in points.', '        public let tracking: CGFloat', '    }', '',
           '    public struct Shadow {',
           '        public let color: SwiftUI.Color', '        public let x: CGFloat', '        public let y: CGFloat', '        public let blur: CGFloat',
           '        public let spread: CGFloat', '        public let inset: Bool', '    }', '',
           '    static func color(_ light: UInt32, _ lightAlpha: Double, dark: UInt32, _ darkAlpha: Double) -> SwiftUI.Color {',
           '        SwiftUI.Color(UIColor { traits in',
           '            let isDark = traits.userInterfaceStyle == .dark',
           '            let hex = isDark ? dark : light',
           '            return UIColor(red: CGFloat((hex >> 16) & 0xFF) / 255, green: CGFloat((hex >> 8) & 0xFF) / 255, blue: CGFloat(hex & 0xFF) / 255,',
           '                           alpha: CGFloat(isDark ? darkAlpha : lightAlpha))',
           '        })', '    }']
    for head in sorted(groups):
        members = groups[head]
        names = [m for m, _ in members]
        if len(names) != len(set(names)):
            raise SystemExit('Two tokens in %s have the same Swift name' % head)
        out += ['', '    public enum %s {' % (head[0].upper() + head[1:])] + [line for _, line in members] + ['    }']
    out += ['}', '']
    return '\n'.join(out)


def xml_escape(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace("'", "\\'").replace('"', '\\"')


def build_android(ref, brand, label):
    light, dark = '%s.light.android' % brand, '%s.dark.android' % brand

    def argb(c):
        return '#%02X%s' % (int(c['alpha'] * 255 + 0.5), c['hex'][1:].upper())

    head = ['<?xml version="1.0" encoding="utf-8"?>',
            '<!-- Equal design tokens for %s on Android. -->' % label,
            '<!-- Generated from the Figma export of %s by scripts/ingest.py. Do not edit. -->' % ref['figma']['exportedAt'],
            '<!-- Lengths are dp, text sizes sp, durations milliseconds, opacity 0 to 1. A colour\'s alpha is rounded to 1/255, as Android resources require. -->']
    day, night, seen = [], [], set()
    for r in ref['tokens']:
        if r['name'].startswith('palette.'):
            continue
        n = r['names']['android']
        if n in seen:
            raise SystemExit('Two tokens have the same Android name %s' % n)
        seen.add(n)
        a, b, t = r['resolved'][light], r['resolved'][dark], r['type']
        if t == 'color':
            day.append('    <color name="%s">%s</color>' % (n, argb(a)))
            if a != b:
                night.append('    <color name="%s">%s</color>' % (n, argb(b)))
        elif t == 'dimension':
            day.append('    <dimen name="%s">%s%s</dimen>' % (n, a['value'], (r['units'] or {}).get('android', 'dp')))
        elif t == 'duration':
            if a['unit'] == 'ms':
                day.append('    <integer name="%s">%s</integer>' % (n, a['value']))
            else:
                day.append('    <item name="%s" format="float" type="dimen">%s</item>' % (n, a['value']))
        elif t == 'number':
            day.append('    <item name="%s" format="float" type="dimen">%s</item>' % (n, a))
        elif t == 'fontWeight':
            day.append('    <integer name="%s">%s</integer>' % (n, a))
        elif t == 'fontFamily':
            day.append('    <string name="%s" translatable="false">%s</string>' % (n, xml_escape(a)))
        elif t == 'boolean':
            day.append('    <bool name="%s">%s</bool>' % (n, 'true' if a else 'false'))
        else:
            raise SystemExit('No Android form for token type %s' % t)
    base = 'dist/android/%s/res' % brand
    return {base + '/values/equal_tokens.xml': '\n'.join(head + ['<resources>'] + day + ['</resources>', '']),
            base + '/values-night/equal_tokens.xml': '\n'.join(head + ['<resources>'] + night + ['</resources>', ''])}


def build_dist(ref):
    out = {'dist/tokens.json': ref, 'dist/css/tokens.css': build_css(ref)}
    for b in BRANDS:
        for t in THEMES:
            for p in PLATFORMS:
                out['dist/json/%s.%s.%s.json' % (b[0], t[0], p[0])] = flat(ref, b[0], t[0], p[0])
        out['dist/ios/%s/EqualTokens.swift' % b[3]] = build_swift(ref, b[0], b[1])
        out.update(build_android(ref, b[0], b[1]))
    semantic = [r for r in ref['tokens'] if not r['name'].startswith('palette.')]
    out['dist/app-code-names.json'] = [{'token': r['name'], 'ios': r['appCode']['ios'], 'android': r['appCode']['android']} for r in semantic]
    return out


# ---------------------------------------------------------------------------------------------------------------
# components and documentation

def build_structure(raw, V):
    if raw.get('format') != 2:
        raise SystemExit('figma/snapshot/structure.raw.json is not a format 2 export: export again with figma/scripts/export.js')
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
            page['components'].append({
                'id': c['id'], 'name': c['name'], 'type': {'set': 'component-set', 'component': 'component'}[c['type']], 'description': clean(c['desc']),
                'size': {'width': c['w'], 'height': c['h']},
                'properties': {k: {'type': d['type'].lower().replace('_', '-'), 'default': d['default'], 'options': d.get('options') or None} for k, d in (c.get('props') or {}).items()},
                'variants': [{'id': v[0], 'name': v[1], 'width': v[2], 'height': v[3]} for v in c.get('variants', [])],
                'tokens': sorted(V.name(x) for x in c.get('vars', []) if x in V.rows),
                'textStyles': sorted(style_name(s, 'text') for s in c.get('textStyles', [])),
                'elevation': sorted(style_name(s) for s in c.get('effects', [])),
                'brands': sorted(dict(OLD_MODE_NAMES, **{b[1]: b[0] for b in BRANDS}).get(V.mode_name.get(m, m), V.mode_name.get(m, m)) for m in (c.get('modes') or {}).values())})
        pages.append(page)
    known = {c['id'] for p in pages for c in p['components']}
    for p in pages:
        for s in p['sections']:
            s['usesRemovedComponents'] = [i for i in s['usesComponents'] if i not in known]
            s['usesComponents'] = [i for i in s['usesComponents'] if i in known]
    return {'components/components.json': {'figma': {'file': raw['file'], 'exportedAt': raw['exportedAt']}, 'pages': pages}}


def build_status(ref, comp):
    """STATUS.md: what the export holds, and anything in the Figma file that someone should decide on."""
    toks = [r for r in ref['tokens'] if not r['name'].startswith('palette.')]
    L = ['# Status', '', 'Generated from the Figma export of %s by `scripts/ingest.py`. Do not edit by hand.' % ref['figma']['exportedAt'], '',
         '## What the export contains', '', '| Item | Count |', '|---|---|',
         '| Tokens (Figma variables) | %d |' % len(ref['tokens']), '| of which palette colours (not for direct use) | %d |' % (len(ref['tokens']) - len(toks)),
         '| Text styles | %d |' % len(ref['textStyles']), '| Elevation styles | %d |' % len(ref['elevation']),
         '| Components and component sets | %d |' % sum(len(p['components']) for p in comp['pages'] if p['slug'] not in ('iconography', 'illustrations')),
         '| Documentation sections | %d |' % sum(len(p['sections']) for p in comp['pages']), '',
         '## What differs, and by what', '',
         'Every token has one name and, unless listed here, one value everywhere.', '',
         '| Differs by | Tokens | What they are |', '|---|---|---|',
         '| Theme (light or dark) | %d | Colours |' % sum(1 for r in toks if 'theme' in r['variesBy']),
         '| Style (Old UI or Messages+revamp) | %d | The action colour and what follows it, and a few button settings |' % sum(1 for r in toks if 'brand' in r['variesBy']),
         '| Platform (iOS or Android) | %d | The type scale, the minimum tap target and system bar sizes |' % sum(1 for r in toks if 'platform' in r['variesBy']), '',
         '## Where today\'s apps stand', '',
         'The tokens are the same for both platforms. This table shows how many of them each app\'s code has a constant for today '
         '(the name in `dist/app-code-names.json`). A token without one still has its value; that app has not built the constant yet.', '',
         '| Tokens | In the iOS apps | In the Android app |', '|---|---|---|',
         '| %d | %d | %d |' % (len(toks), sum(1 for r in toks if r['appCode']['ios']), sum(1 for r in toks if r['appCode']['android'])), '',
         '## Open questions in the Figma file', '']
    n = 0
    byname = {r['name']: r for r in toks}
    for plat, label in (('ios', 'iOS'), ('android', 'Android')):
        shared = {}
        for r in toks:
            if r['appCode'][plat]:
                shared.setdefault(r['appCode'][plat], []).append(r['name'])
        for code, names in sorted(shared.items()):
            if len(names) > 1 and not all(x.startswith(('platform.type.', 'typography.')) for x in names) \
                    and not all(byname[x]['resolved'] == byname[names[0]]['resolved'] for x in names):
                n += 1
                L.append('%d. Tokens with different values share the %s app constant `%s`: %s.' % (n, label, code, ', '.join('`%s`' % x for x in names)))
    untagged = [r['name'] for r in ref['tokens'] if r['origin'] is None]
    if untagged:
        n += 1
        L.append('%d. %d variables have no origin tag in their Figma description: %s.' % (n, len(untagged), ', '.join('`%s`' % x for x in untagged[:12])))
    for p in comp['pages']:
        for s in p['sections']:
            if s['usesRemovedComponents']:
                n += 1
                L.append('%d. The section "%s" on the %s page shows instances whose main component is no longer on any page (%s).'
                         % (n, s['title'], p['name'], ', '.join(s['usesRemovedComponents'])))
    if not n:
        L.append('None in this export.')
    return {'STATUS.md': '\n'.join(L + [''])}


def build_all():
    vraw, sraw = read(P('figma/snapshot/variables.raw.json')), read(P('figma/snapshot/structure.raw.json'))
    if vraw['exportedAt'] != sraw['exportedAt']:
        raise SystemExit('variables and structure were exported at different moments (%s, %s): export them in one run' % (vraw['exportedAt'], sraw['exportedAt']))
    files, ref = build_tokens(vraw)
    out = dict(files)
    out.update(build_dist(ref))
    out.update(build_structure(sraw, Variables(vraw)))
    out.update(build_status(ref, out['components/components.json']))
    out['figma/snapshot/fingerprint.json'] = fingerprint(vraw)
    return out
