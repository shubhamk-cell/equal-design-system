#!/usr/bin/env python3
"""Index the component code in code/: which design-system component has code on which platform.

    python3 scripts/code_index.py            write code/index.json and print the coverage
    python3 scripts/code_index.py --check    write nothing; exit 1 if code/index.json is stale or the code breaks a rule
    python3 scripts/code_index.py --top N    print the N most drawn components that have no code (default 10)
    python3 scripts/code_index.py --typecheck   also typecheck the SwiftUI code against each style's dist/ios tokens
                                                (needs Xcode; about 10 seconds a style)

The link between code and a component is one comment line above the symbol, never a guess from its name:

    // DS component: Action chip                       this symbol is the code for that component
    // DS component: Action chip; Suggestion chip      for several components
    // DS component: Toggle row @equal-ai              only in that style (default: every style the component has)
    // DS component: Sheet action · Old UI (partial: what is missing)
    // DS component: none (what it is)                 real UI the design system has no component for
    // DS helper: what it does                         support code, not a component

A symbol is a top-level SwiftUI view, style or shape (`struct … : View`), a `@Composable fun` or an exported React
function, private ones left out. Every such symbol must carry one of the lines above.

Status of a component on a platform: "built" when a symbol covers every style the component has and none is marked
partial, "partial" when code exists but a style or a marked part is missing, "none" when there is no code. Built means
the code has the component's variants and states. It does not mean the code was compared with Figma value by value.

Standard library only. Deterministic: the same code and components give the same bytes.
"""
import fnmatch, glob, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ingest_core as core  # noqa: E402

P = core.P
INDEX = 'code/index.json'
STYLES = [{'id': b[0], 'name': b[1], 'short': b[2]} for b in core.BRANDS]
STYLE_IDS = [s['id'] for s in STYLES]
PLATFORMS = [
    {'id': 'swiftui', 'title': 'SwiftUI', 'folder': 'code/swiftui', 'sources': ['*.swift'], 'support': []},
    {'id': 'compose', 'title': 'Jetpack Compose', 'folder': 'code/compose', 'sources': ['*.kt'], 'support': ['res/values/*.xml']},
    {'id': 'react', 'title': 'React', 'folder': 'code/react', 'sources': ['*.jsx'], 'support': ['example.html', 'icons/ios/*.svg', 'icons/android/*.svg']},
]
# Files that go with the code but are not copied to the plugin: the SwiftUI view helpers for the repository's own token file.
SUPPORT = ['code/support/swiftui/EqualTokensViewHelpers.swift']
SKIP_PAGES = ('iconography', 'illustrations')   # icons and illustrations are assets, not coded components
PASS = re.compile(r'\s*(///|//|/\*\*|\*|\*/|@)')   # lines that may sit between a marker and its symbol: comments and attributes
MARK = re.compile(r'\s*// DS (component|helper):\s*(.+?)\s*$')
SWIFT_KINDS = ('View', 'ButtonStyle', 'ToggleStyle', 'Shape', 'ViewModifier')


def text(rel):
    with open(P(rel), encoding='utf-8') as f:
        return f.read()


def dumps(data):
    return json.dumps(data, indent=1, ensure_ascii=False) + '\n'


# --- the components -------------------------------------------------------------------------------------------------

def styles_of(name, description):
    """The styles a component belongs to, from its name, else from the tags in the first sentence of its description
    ("Avatar · Messages+revamp · NEW (Old UI uses Contact avatar)" is Messages+revamp only), else both."""
    def one(m, o):
        return ['messages'] if m and not o else ['equal-ai'] if o and not m else None
    got = one('Messages+revamp' in name, 'Old UI' in name)
    if got:
        return got
    head = re.split(r'\.(?:\s|$)', (description or '').split('\n')[0], maxsplit=1)[0]
    parts = [p.strip() for p in head.split(' · ')]
    got = one(any(p.startswith('Messages+revamp') for p in parts), any(p.startswith('Old UI') for p in parts))
    return got or one('Messages+revamp' in head, 'Old UI' in head) or list(STYLE_IDS)


def drawn_counts():
    """How many times each component is drawn (as an instance) on the documentation pages."""
    n = {}

    def walk(node):
        if node.get('ty') == 'INSTANCE' and 'mi' in node:
            n[node['mi']] = n.get(node['mi'], 0) + 1
        for c in node.get('c', []):
            walk(c)

    for path in sorted(glob.glob(P('figma/snapshot/layers', '*.json'))):
        if os.path.basename(path).startswith('_'):
            continue
        for tree in core.read(path)['sections'].values():
            walk(tree)
    return n


def components():
    comp = core.read(P('components/components.json'))
    drawn, out = drawn_counts(), []
    for p in comp['pages']:
        if p['slug'] in SKIP_PAGES:
            continue
        for c in p['components']:
            if c['name'].startswith('Illustration/'):
                continue
            desc = c.get('description') or ''
            state = 'draft' if '[DRAFT]' in c['name'] else 'retired' if re.match(r'\s*(Retired|Deprecated)\b', desc) else 'current'
            out.append({'id': c['id'], 'name': c['name'], 'page': p['name'], 'pageSlug': p['slug'], 'styles': styles_of(c['name'], desc),
                        'state': state, 'drawn': drawn.get(c['id'], 0)})
    return out


# --- the code -------------------------------------------------------------------------------------------------------

def declared(platform, lines):
    """[(line index, symbol, kind)] for every symbol of a file that is not private."""
    out = []
    for i, ln in enumerate(lines):
        if platform == 'swiftui':
            m = re.match(r'(?:public |internal )?struct (\w+)(?:<[^>]*>)?\s*:\s*([^{]*)\{', ln)
            kind = m and next((k for k in SWIFT_KINDS if re.search(r'\b%s\b' % k, m.group(2))), None)
            if kind:
                out.append((i, m.group(1), kind))
                continue
            m = re.match(r'public typealias (\w+) = (\w+)', ln)
            if m:
                out.append((i, m.group(1), 'alias of ' + m.group(2)))
        elif platform == 'compose':
            m = re.match(r'fun (?:[\w.]+\.)?([A-Z]\w*)\s*\(', ln)
            if m:
                j = i - 1
                while j >= 0 and re.match(r'\s*@', lines[j]):
                    if lines[j].strip().startswith('@Composable'):
                        out.append((i, m.group(1), 'Composable'))
                        break
                    j -= 1
        else:
            m = re.match(r'export function ([A-Z]\w*)\s*\(', ln)
            if m:
                out.append((i, m.group(1), 'function'))
                continue
            m = re.match(r'export const ([A-Z]\w*) = ([A-Z]\w*);', ln)
            if m:
                out.append((i, m.group(1), 'alias of ' + m.group(2)))
    return out


def marker_above(lines, i):
    """The `// DS …` line that belongs to the symbol on line i: the nearest one above it with only comments and
    attributes in between."""
    j = i - 1
    while j >= 0 and PASS.match(lines[j]):
        m = MARK.match(lines[j])
        if m:
            return m.group(1), m.group(2)
        j -= 1
    return None


def parse_component_marker(body):
    """'A; B @messages; C (partial: why)' -> [(name, styles or None, partial or None)]; 'none (why)' -> 'none', why."""
    m = re.match(r'none\s*\((.+)\)$', body)
    if m:
        return 'none', m.group(1)
    items, parts, depth, cur = [], [], 0, ''
    for ch in body:                      # split on ';', but not inside a (partial: …) note
        depth += (ch == '(') - (ch == ')')
        if ch == ';' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    for part in parts + [cur]:
        part, partial, styles = part.strip(), None, None
        m = re.search(r'\s*\(partial:\s*(.+)\)$', part)
        if m:
            partial, part = m.group(1).strip(), part[:m.start()]
        m = re.search(r'\s+@([a-z-]+(?:\s*,\s*[a-z-]+)*)$', part)
        if m:
            styles, part = [s.strip() for s in m.group(1).split(',')], part[:m.start()]
        items.append((part.strip(), styles, partial))
    return 'components', items


def scan():
    """Every symbol in code/ with its marker. Returns (symbols, problems, files seen)."""
    symbols, problems, seen = [], [], set()
    for pf in PLATFORMS:
        files = sorted(f for pat in pf['sources'] for f in glob.glob(P(pf['folder'], pat)))
        for path in files:
            rel = os.path.relpath(path, core.ROOT)
            seen.add(rel)
            lines = text(rel).split('\n')
            used, done = set(), {}
            for i, name, kind in declared(pf['id'], lines):
                mark = marker_above(lines, i)
                if name in done:              # an overload: the first one carries the line
                    if mark:
                        problems.append('%s: %s has two DS lines; keep the one on the first declaration' % (rel, name))
                    continue
                done[name] = True
                if not mark:
                    problems.append('%s: %s has no DS line. Add `// DS component: <name>`, `// DS component: none (what it is)` or `// DS helper: what it does` above it'
                                    % (rel, name))
                    continue
                used.add(mark)
                symbols.append({'platform': pf['id'], 'file': rel, 'symbol': name, 'kind': kind, 'mark': mark})
            for ln in lines:
                m = MARK.match(ln)
                if m and (m.group(1), m.group(2)) not in used:
                    problems.append('%s: the line "// DS %s: %s" is not above a symbol' % (rel, m.group(1), m.group(2)))
    return symbols, problems, seen


def build():
    """(index, problems). The index is what code/index.json must hold."""
    comps = components()
    by_name = {}
    for c in comps:
        by_name.setdefault(c['name'], []).append(c)
    symbols, problems, _ = scan()
    for name, same in by_name.items():
        if len(same) > 1:
            problems.append('two components are called %s (%s): a DS line cannot tell them apart' % (name, ', '.join(c['id'] for c in same)))
    code = {c['id']: {p['id']: [] for p in PLATFORMS} for c in comps}
    helpers, no_component = [], []
    for s in symbols:
        kind, body = s['mark']
        base = {'platform': s['platform'], 'file': s['file'], 'symbol': s['symbol']}
        if kind == 'helper':
            helpers.append(dict(base, note=body))
            continue
        what, items = parse_component_marker(body)
        if what == 'none':
            no_component.append(dict(base, note=items))
            continue
        for name, styles, partial in items:
            if name not in by_name:
                problems.append('%s: %s names the component "%s", which is not in components/components.json' % (s['file'], s['symbol'], name))
                continue
            c = by_name[name][0]
            bad = [x for x in (styles or []) if x not in c['styles']]
            if bad:
                problems.append('%s: %s names the style %s, which %s does not have' % (s['file'], s['symbol'], ', '.join(bad), name))
                continue
            entry = {'file': s['file'], 'symbol': s['symbol'], 'kind': s['kind'], 'styles': styles or list(c['styles'])}
            if partial:
                entry['partial'] = partial
            code[c['id']][s['platform']].append(entry)
    out_comps = []
    for c in comps:
        per = {}
        for p in PLATFORMS:
            syms = code[c['id']][p['id']]
            by_style = {}
            for st in c['styles']:
                mine = [x for x in syms if st in x['styles']]
                by_style[st] = 'none' if not mine else 'built' if any('partial' not in x for x in mine) else 'partial'
            vals = set(by_style.values())
            status = 'none' if not syms else 'built' if vals == {'built'} else 'partial'
            per[p['id']] = {'status': status, 'styles': [st for st in c['styles'] if by_style[st] != 'none'], 'byStyle': by_style, 'symbols': syms}
        out_comps.append(dict(c, code=per))
    coverage = {}
    for p in PLATFORMS:
        rows = {}
        for key in ['all'] + STYLE_IDS:
            pool = [c for c in out_comps if key == 'all' or key in c['styles']]
            got = [(c['code'][p['id']]['status'] if key == 'all' else c['code'][p['id']]['byStyle'][key]) for c in pool]
            rows[key] = {'built': got.count('built'), 'partial': got.count('partial'), 'none': got.count('none'), 'total': len(pool)}
        coverage[p['id']] = rows
    key = lambda x: (x['platform'], x['file'], x['symbol'])
    index = {
        'generated': 'scripts/code_index.py, from the `// DS component:` lines in code/ and components/components.json. Do not edit.',
        'status': {'built': 'code for every style the component has, with its variants and states',
                   'partial': 'code exists, but a style or the part named in "partial" is missing',
                   'none': 'no code in this repository yet'},
        'styles': STYLES,
        'platforms': [{'id': p['id'], 'title': p['title'], 'folder': p['folder']} for p in PLATFORMS],
        'coverage': coverage,
        'components': out_comps,
        'noComponent': sorted(no_component, key=key),
        'helpers': sorted(helpers, key=key),
    }
    return index, problems


# --- files and tokens -----------------------------------------------------------------------------------------------

def file_problems():
    """Every file under code/ is a README, the index, a source file or a support file a platform names."""
    known = {'code/README.md', INDEX} | set(SUPPORT)
    for p in PLATFORMS:
        known.add(p['folder'] + '/README.md')
    problems, n = [], 0
    for d, _, names in os.walk(P('code')):
        for x in sorted(names):
            if x == '.DS_Store':
                continue
            n += 1
            rel = os.path.relpath(os.path.join(d, x), core.ROOT)
            if rel in known:
                continue
            pf = next((p for p in PLATFORMS if rel.startswith(p['folder'] + '/')), None)
            inner = rel[len(pf['folder']) + 1:] if pf else ''
            if not pf or not any(fnmatch.fnmatchcase(inner, pat) and ('/' in pat) == ('/' in inner) for pat in pf['sources'] + pf['support']):
                problems.append('%s is not a file code/ is meant to hold: remove it, or name it in PLATFORMS in scripts/code_index.py' % rel)
    for rel in sorted(known):
        if not os.path.exists(P(rel)):
            problems.append('%s is missing' % rel)
    return problems, n


def norm(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def swift_members(path):
    """{'Color.bgSurface', …}: every constant of a generated EqualTokens.swift."""
    out, stack = set(), []
    with open(path, encoding='utf-8') as f:
        for ln in f:
            ind = len(ln) - len(ln.lstrip())
            m = re.match(r'\s*public enum (\w+)', ln)
            if m:
                stack = [e for e in stack if e[0] < ind] + [(ind, m.group(1))]
                continue
            m = re.match(r'\s*public static let (\w+)', ln)
            if m:
                stack = [e for e in stack if e[0] < ind]
                out.add('.'.join(e[1] for e in stack[1:]) + '.' + m.group(1))
    return out


def token_problems():
    """Every token name the code uses exists in dist/. Returns (problems, how many different names were checked)."""
    ref = core.read(P('dist/tokens.json'))
    problems, checked = [], set()

    # SwiftUI: EqualTokens.<Group>.<member> is a constant of both styles' dist/ios/<Style>/EqualTokens.swift
    have = {b[3]: swift_members(P('dist/ios/%s/EqualTokens.swift' % b[3])) for b in core.BRANDS}
    for path in sorted(glob.glob(P('code/swiftui', '*.swift'))):
        rel = os.path.relpath(path, core.ROOT)
        for m in sorted(set(re.findall(r'EqualTokens\.([A-Z]\w*)\.(\w+)', text(rel)))):
            if m[0] in ('TextStyle', 'Shadow'):     # the two value types, not tokens
                continue
            checked.add('swift ' + '.'.join(m))
            for style, members in have.items():
                if '.'.join(m) not in members:
                    problems.append('%s uses EqualTokens.%s.%s, which is not in dist/ios/%s/EqualTokens.swift' % (rel, m[0], m[1], style))

    # Compose: EqualTheme.<group>.<name> is a token, and that token is a resource in both styles' dist/android/<style>/res
    semantic = [t for t in ref['tokens'] if not t['name'].startswith('palette.')]
    by_norm = {}
    for t in semantic:
        by_norm.setdefault(norm(t['name']), t)
    styles_norm = {norm(s['name']) for s in ref['textStyles']}
    res = {}
    for b in core.BRANDS:
        res[b[0]] = set(re.findall(r'name="([^"]+)"', text('dist/android/%s/res/values/equal_tokens.xml' % b[0])))
    prefix = {'colors': ('', 'color'), 'dimens': ('',), 'values': ('',), 'motion': ('motion',), 'text': ('text',)}
    for path in sorted(glob.glob(P('code/compose', '*.kt'))):
        rel = os.path.relpath(path, core.ROOT)
        uses, alias = set(), {}
        for ln in text(rel).split('\n'):
            if re.match(r'(fun |@Composable|private fun |internal fun )', ln):
                alias = {}                      # `val c = EqualTheme.colors` lives until the next top-level function
            code = ln.split('//')[0]
            for a, g in re.findall(r'\bval (\w+) = EqualTheme\.(colors|dimens|values)\s*$', code):
                alias[a] = g
            uses |= set(re.findall(r'EqualTheme\.(colors|dimens|values|text|motion)\.(\w+)', ln))
            for a, g in alias.items():
                uses |= {(g, n) for n in re.findall(r'(?<![\w.])%s\.([a-z]\w*)(?!\w*\s*\()' % re.escape(a), code)}
        for group, name in sorted(uses):
            checked.add('compose %s.%s' % (group, name))
            if group == 'text':
                if 'text' + norm(name) not in styles_norm:
                    problems.append('%s uses EqualTheme.text.%s, which is not a text style in dist/tokens.json' % (rel, name))
                continue
            tok = next((by_norm[p + norm(name)] for p in prefix[group] if p + norm(name) in by_norm), None)
            if not tok:
                problems.append('%s uses EqualTheme.%s.%s, which is not a token in dist/tokens.json' % (rel, group, name))
                continue
            for style, names in res.items():
                if tok['names']['android'] not in names:
                    problems.append('%s uses EqualTheme.%s.%s (%s), which is not in dist/android/%s/res' % (rel, group, name, tok['name'], style))

    # React: var(--eq-…) is a property of dist/css/tokens.css (or a shadow in dist/tokens.json), .eq-text-… a text style
    css = set(re.findall(r'(--eq-[a-z0-9-]+)\s*:', text('dist/css/tokens.css')))
    shadows = {'--eq-' + re.sub(r'[^a-z0-9]+', '-', e['name'].lower()) for e in ref['elevation']}
    classes = {norm(s['name']) for s in ref['textStyles']}
    for name in ('equal-kit.jsx', 'example.html'):
        rel = 'code/react/' + name
        body = text(rel)
        for v in sorted(set(re.findall(r'--eq-[a-z0-9-]+', body))):
            checked.add('css ' + v)
            ok = v in css or v in shadows or (v.endswith('-') and any(x.startswith(v) for x in css | shadows))   # a name built from a prefix
            if not ok:
                problems.append('%s uses %s, which is not in dist/css/tokens.css' % (rel, v))
        for c in sorted(set(re.findall(r'(?<![\w-])eq-text-[A-Za-z0-9-]+', body))):
            checked.add('css .' + c)
            n = norm(c[3:])
            if n not in classes and not (c.endswith('-') and any(x.startswith(n) for x in classes)):
                problems.append('%s uses the class %s, which is not a text style in dist/tokens.json' % (rel, c))
    return problems, len(checked)


# --- the summary ----------------------------------------------------------------------------------------------------

def no_code(index, top=10):
    """Components with no code on any platform, the most drawn first. Retired and draft ones are left out."""
    rows = [c for c in index['components'] if c['state'] == 'current' and all(c['code'][p['id']]['status'] == 'none' for p in index['platforms'])]
    return sorted(rows, key=lambda c: (-c['drawn'], c['name']))[:top]


def summary(index, top=10):
    lines = ['%d components (icons and illustrations are assets and are not counted)' % len(index['components'])]
    for p in index['platforms']:
        cov = index['coverage'][p['id']]
        cell = lambda r: '%d built, %d partial, %d none of %d' % (r['built'], r['partial'], r['none'], r['total'])
        lines.append('  %-16s %s' % (p['title'], cell(cov['all'])))
        for s in index['styles']:
            lines.append('  %-16s   %-16s %s' % ('', s['short'], cell(cov[s['id']])))
    lines.append('  symbols with no DS component: %d · helpers: %d' % (len(index['noComponent']), len(index['helpers'])))
    for x in index['noComponent']:
        lines.append('    %s %s: %s' % (x['file'], x['symbol'], x['note']))
    rows = no_code(index, top)
    if rows:
        lines.append('  most drawn components with no code:')
        lines += ['    %-44s drawn %d times · %s' % (c['name'], c['drawn'], ', '.join(s['short'] for s in index['styles'] if s['id'] in c['styles'])) for c in rows]
    return '\n'.join(lines)


def typecheck():
    """Typecheck code/swiftui against each style's generated tokens in dist/ios, with the helpers in code/support.
    Returns [(style, exit code, errors, warnings, first error lines)]."""
    import shutil, subprocess
    if not shutil.which('xcrun'):
        return None
    out = []
    files = sorted(glob.glob(P('code/swiftui', '*.swift')))
    for b in core.BRANDS:
        cmd = ['xcrun', '--sdk', 'iphonesimulator', 'swiftc', '-typecheck', '-target', 'arm64-apple-ios17.0-simulator',
               P('dist/ios/%s/EqualTokens.swift' % b[3])] + [P(x) for x in SUPPORT if x.endswith('.swift')] + files
        r = subprocess.run(cmd, capture_output=True, text=True)
        log = r.stdout + r.stderr
        out.append((b[3], r.returncode, log.count('error:'), log.count('warning:'), [l for l in log.split('\n') if 'error:' in l][:10]))
    return out


def main():
    top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 10
    index, problems = build()
    fp, _ = file_problems()
    tp, n_tokens = token_problems()
    problems = problems + ([p for p in fp if p != '%s is missing' % INDEX] if '--check' not in sys.argv else fp) + tp
    want = dumps(index)
    if '--check' in sys.argv:
        have = text(INDEX) if os.path.exists(P(INDEX)) else None
        if have != want:
            problems.append('%s is %s: run python3 scripts/code_index.py' % (INDEX, 'missing' if have is None else 'not what the code gives'))
    else:
        with open(P(INDEX), 'w', encoding='utf-8') as f:
            f.write(want)
    print(summary(index, top))
    print('  %d token names used in the code, all in dist/' % n_tokens if not tp else '  token names: %d problems' % len(tp))
    if '--typecheck' in sys.argv:
        runs = typecheck()
        if runs is None:
            print('  SwiftUI not typechecked here (no Xcode)')
        for style, rc, errors, warnings, first in runs or []:
            print('  SwiftUI typecheck with dist/ios/%s/EqualTokens.swift: %s, %d errors, %d warnings' % (style, 'ok' if rc == 0 else 'FAILED', errors, warnings))
            if rc:
                problems += ['SwiftUI does not typecheck with dist/ios/%s: %s' % (style, l.strip()) for l in first] or ['SwiftUI does not typecheck with dist/ios/%s' % style]
    for p in problems:
        print('PROBLEM  ' + p)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
