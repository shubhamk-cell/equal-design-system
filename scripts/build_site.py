#!/usr/bin/env python3
"""Build the website into _site/ from the files in this repository. Standard library only.

    python3 scripts/build_site.py            then open _site/index.html

The site is a visual reference. It shows the repository's files and adds nothing of its own.
"""
import datetime, hashlib, html, json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ingest_core as core, check_sync, change_visuals, ds_changes  # noqa: E402

P = core.P
OUT = P('_site')


# --- a small Markdown renderer: headings, paragraphs, lists, tables, code, emphasis, links -------------------------

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', lambda m: '<code>%s</code>' % m.group(1), s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![*\w])\*([^*\n]+)\*(?![*\w])', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)
    return s


def markdown(src):
    out, lines, i = [], src.replace('\r', '').split('\n'), 0
    while i < len(lines):
        ln = lines[i]
        if ln.lstrip().startswith('```'):
            j = i + 1
            while j < len(lines) and not lines[j].lstrip().startswith('```'):
                j += 1
            block = [x[3:] if x.startswith('   ') else x for x in lines[i + 1:j]]
            out.append('<pre><code>%s</code></pre>' % html.escape('\n'.join(block), quote=False))
            i = j + 1
        elif re.match(r'#{1,6} ', ln):
            n = len(ln) - len(ln.lstrip('#'))
            out.append('<h%d>%s</h%d>' % (min(n + 1, 5), inline(ln[n:].strip()), min(n + 1, 5)))
            i += 1
        elif ln.startswith('|') and i + 1 < len(lines) and re.match(r'\|[\s:|-]+\|?\s*$', lines[i + 1]):
            cells = lambda r: [c.strip() for c in re.split(r'(?<!\\)\|', r.strip().strip('|'))]
            rows = ['<thead><tr>%s</tr></thead><tbody>' % ''.join('<th>%s</th>' % inline(c) for c in cells(ln))]
            i += 2
            while i < len(lines) and lines[i].startswith('|'):
                rows.append('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c.replace('\\|', '|')) for c in cells(lines[i])))
                i += 1
            out.append('<div class="scroll"><table>%s</tbody></table></div>' % ''.join(rows))
        elif re.match(r'\s*([-*]|\d+\.) ', ln):
            tag = 'ol' if re.match(r'\s*\d+\. ', ln) else 'ul'
            items = []
            while i < len(lines) and (re.match(r'\s*([-*]|\d+\.) ', lines[i]) or (lines[i].startswith('  ') and lines[i].strip() and not lines[i].lstrip().startswith('```'))):
                if re.match(r'\s*([-*]|\d+\.) ', lines[i]):
                    items.append(re.sub(r'^\s*([-*]|\d+\.) ', '', lines[i]))
                else:
                    items[-1] += ' ' + lines[i].strip()
                i += 1
            out.append('<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % inline(x) for x in items), tag))
        elif ln.startswith('>'):
            out.append('<blockquote>%s</blockquote>' % inline(ln.lstrip('> ')))
            i += 1
        elif not ln.strip() or ln.startswith('<!--'):
            i += 1
        else:
            para = [ln]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r'(#{1,6} |\s*```|\||\s*([-*]|\d+\.) |>)', lines[i]):
                para.append(lines[i])
                i += 1
            out.append('<p>%s</p>' % inline(' '.join(para)))
    return '\n'.join(out)


def js(name, data):
    os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
    with open(os.path.join(OUT, 'data', name + '.js'), 'w', encoding='utf-8') as f:
        f.write('window.DS_%s = ' % name.upper())
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        f.write(';\n')


def text(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def mono_svg(svg):
    """An icon drawn in one colour follows the text colour of the page."""
    cols = set(c.lower() for c in re.findall(r'(?:fill|stroke)="(#[0-9a-fA-F]{3,8}|black|white)"', svg))
    if len(cols) == 1:
        svg = re.sub(r'(fill|stroke)="(#[0-9a-fA-F]{3,8}|black|white)"', r'\1="currentColor"', svg)
    return re.sub(r'\s+', ' ', svg).strip()


def slim(v):
    """A token value in the short form the site draws from."""
    if isinstance(v, dict) and 'colorSpace' in v:
        return {'hex': v['hex'].upper(), 'alpha': v['alpha']}
    return v


def change_log(src):
    """CHANGES.md as the page's opening text (with the table of every change) and the text of each entry by its id."""
    head, *parts = re.split(r'(?m)^## ', src)
    texts = {}
    for part in parts:
        body = part.partition('\n')[2]
        m = re.search(r'(?m)^<a id="([^"]+)"></a>\n?', body)
        if m:
            texts[m.group(1)] = markdown(body[:m.start()] + body[m.end():])
        else:
            head += '## ' + part
    return markdown(head), texts


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    ref = core.read(P('dist/tokens.json'))
    comp = core.read(P('components/components.json'))
    fp = core.read(P('figma/snapshot/fingerprint.json'))
    package = core.read(P('package.json'))

    used = {}
    for p in comp['pages']:
        for c in p['components']:
            for name in c['tokens']:
                used.setdefault(name, []).append([p['slug'], c['id'], c['name']])
    tokens = []
    for r in ref['tokens']:
        u = used.get(r['name'], [])
        tokens.append({'name': r['name'], 'type': r['type'], 'description': r['description'], 'deprecated': r['deprecated'], 'origin': r['origin'],
                       'variesBy': r['variesBy'], 'values': {m: slim(v) for m, v in r['values'].items()}, 'resolved': {c: slim(v) for c, v in r['resolved'].items()},
                       'names': r['names'], 'appCode': r['appCode'], 'appCodeNote': r['appCodeNote'], 'units': r['units'], 'shownAsPercent': r['shownAsPercent'],
                       'figma': {'id': r['figma']['id'], 'name': r['figma']['name'], 'collection': r['figma']['collection']},
                       'spring': r['spring'], 'easing': r['easing'], 'usedBy': u[:14], 'usedCount': len(u)})
    elevation = [{'name': e['name'], 'description': e['description'], 'figma': {'id': e['figma']['id'], 'name': e['figma']['name']},
                  'layers': [dict(l, color=slim(l['color'])) for l in e['layers']]} for e in ref['elevation']]
    js('tokens', {'contexts': ref['contexts'], 'tokens': tokens, 'textStyles': ref['textStyles'], 'elevation': elevation})

    for p in comp['pages']:
        if p['slug'] in ('iconography', 'illustrations'):
            p['assetCount'] = len(p['components'])
            p['components'] = []
    js('components', comp)

    # the layer tree of every documentation section, so the site draws it live instead of showing a picture
    tok_of = {r['figma']['id']: r for r in ref['tokens']}
    all_svgs = core.read(P('figma/snapshot/layers/_svgs.json'))['svgs']
    ill_file = {i['id']: i['file'] for i in core.read(P('assets/illustrations/index.json'))}
    # line-art illustrations are bound to one colour token: draw them inline in that token's colour, so they follow the theme
    ink_svg = {}
    for ill_id, var_ids in core.read(P('figma/snapshot/layers/_illustration-inks.json'))['inks'].items():
        if len(var_ids) == 1 and var_ids[0] in tok_of and ill_id in ill_file:
            tok = tok_of[var_ids[0]]
            light = tok['resolved']['equal-ai.light.ios']['hex']
            svg = re.sub(r'(fill|stroke)="%s"' % re.escape(light), r'\1="currentColor"', text(P(ill_file[ill_id])), flags=re.I)
            svg = re.sub(r'<svg width="[^"]*" height="[^"]*"', '<svg width="100%" height="100%"', svg, count=1)
            ink_svg[ill_id] = (tok['names']['css'], svg)
    img_file = {name.split('.')[0]: 'assets/figma/images/' + name for name in os.listdir(P('assets/figma/images'))}
    os.makedirs(os.path.join(OUT, 'data', 'layers'), exist_ok=True)
    for p in comp['pages']:
        path = P('figma/snapshot/layers', p['slug'] + '.json')
        if not os.path.exists(path):
            continue
        doc, local, index = core.read(path), [], {}

        def paint(x, ctx):
            if 'v' in x:
                tok = tok_of.get(x['v'])
                if tok is None:
                    del x['v']
                else:
                    x['v'] = tok['names']['css']
                    # Figma copies a variable's alpha into the paint's opacity. The token already carries that alpha
                    # (and its dark value may differ), so keep an opacity only where the paint adds its own.
                    alpha = tok['resolved'][ctx]['alpha'] if tok['type'] == 'color' else 1
                    if 'a' in x and alpha < 1:
                        if abs(x['a'] - alpha) < 0.006:
                            del x['a']
                        else:
                            x['a'] = round(min(1, x['a'] / alpha), 4)
            if 'im' in x:
                x['im'] = img_file.get(x['im'], '')
            for stop in x.get('s', []) if 'g' in x else []:
                stop[3] = tok_of[stop[3]]['names']['css'] if stop[3] in tok_of else 0

        def fix(n, ctx):
            if 'm' in n:
                b_, t_, p_ = ctx.split('.')
                ctx = '%s.%s.%s' % (n['m'].get('b', b_), n['m'].get('t', t_), n['m'].get('p', p_))
            for x in n.get('f', []):
                paint(x, ctx)
            for x in n.get('st', {}).get('c', []):
                paint(x, ctx)
            if n['k'] == 'T':
                for seg in n['s']:
                    if 'f' in seg:
                        paint(seg['f'], ctx)
            elif n['k'] == 'S':
                if n['s'] not in index:
                    index[n['s']] = len(local)
                    local.append(all_svgs[n['s']])
                n['s'] = index[n['s']]
            elif n['k'] == 'A':
                ill_id = n.pop('id')
                if ill_id in ink_svg:
                    key = 'ink:' + ill_id
                    if key not in index:
                        index[key] = len(local)
                        local.append(ink_svg[ill_id][1])
                    n['svg'], n['ink'] = index[key], ink_svg[ill_id][0]
                else:
                    n['src'] = ill_file.get(ill_id, '')
            for c in n.get('c', []):
                fix(c, ctx)

        for tree in doc['sections'].values():
            fix(tree, 'equal-ai.light.ios')
        with open(os.path.join(OUT, 'data', 'layers', p['slug'] + '.js'), 'w', encoding='utf-8') as f:
            f.write('window.DS_LAYERS = window.DS_LAYERS || {};\nwindow.DS_LAYERS[%s] = ' % json.dumps(p['slug']))
            json.dump({'sections': doc['sections'], 'svgs': local}, f, ensure_ascii=False, separators=(',', ':'))
            f.write(';\n')
    # token values for the live drawings: every token on .fx, and what changes in each combination on .fx[data-ctx]
    semantic_all = [r for r in ref['tokens'] if not r['name'].startswith('palette.')]
    lines = ['/* Generated by scripts/build_site.py. Token values for the live drawings. */', '.fx {']
    lines += ['  %s: %s;' % (r['names']['css'], core.css_literal(r['type'], r['resolved']['equal-ai.light.ios'], r['name'])) for r in semantic_all] + ['}']
    for c in ref['contexts']:
        lines += ['.fx[data-ctx="%s"] {' % c] + ['  %s: %s;' % (r['names']['css'], core.css_literal(r['type'], r['resolved'][c], r['name'])) for r in semantic_all if r['variesBy']] + ['}']
    with open(os.path.join(OUT, 'render.css'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

    icons = core.read(P('assets/icons/index.json'))
    for ic in icons:
        ic['svg'] = mono_svg(text(P(ic['file'])))
    js('icons', icons)
    js('illustrations', core.read(P('assets/illustrations/index.json')))
    js('code', core.read(P('code/index.json')))   # the component code: which component has code where (scripts/code_index.py)

    guides = []
    for path, slug, title, group in (('TOKENS.md', 'token-format', 'Token format', 'Resources'), ('CONTRIBUTING.md', 'contributing', 'Contributing', 'Resources'),
                                     ('CHANGELOG.md', 'changelog', 'Changelog', 'Resources')):
        guides.append({'slug': slug, 'title': title, 'group': group, 'html': markdown(text(P(path))), 'source': path})
    # The change log: the words come from CHANGES.md as before; what each change looked like before and after is worked
    # out from git history by change_visuals.py, which also copies the earlier pictures into _site/changes/.
    log_intro, log_texts = change_log(text(P('CHANGES.md')))
    guides.append({'slug': 'change-log', 'title': 'Change log', 'group': 'Resources', 'html': log_intro, 'source': 'CHANGES.md'})
    log_entries = ds_changes.entries()
    try:
        visuals, log_lines = change_visuals.build(OUT, log_entries, mono_svg)
    except Exception as err:    # the pictures are an extra: without them the change log reads as it always did
        visuals, log_lines = {}, ['change log: no pictures (%s: %s)' % (type(err).__name__, err)]
    js('changes', {'entries': [{'id': e['id'], 'title': e['title'], 'version': e.get('version'), 'status': e['status'], 'date': e['date'][:10],
                                'html': log_texts.get(e['id'], ''), 'visual': visuals.get(e['id'])} for e in log_entries]})
    gdir = P('apps/messages-ios/guides')
    titles = {'0-foundations': 'Foundations', '1-chats-and-messages': 'Chats and messages', '2-profile-settings-and-sheets': 'Profile, settings and sheets',
              '3-the-two-looks': 'The two looks', '4-sizes': 'Sizes', '5-component-contracts': 'Component contracts', '6-motion': 'Motion'}
    app_guides = []
    for name in sorted(os.listdir(gdir)):
        key = name[:-3]
        app_guides.append({'title': titles.get(key, key), 'html': markdown(text(os.path.join(gdir, name))), 'source': 'apps/messages-ios/guides/' + name})
    app_guides.append({'title': 'Build notes', 'html': markdown(text(P('apps/messages-ios/EQUAL-DS.md'))), 'source': 'apps/messages-ios/EQUAL-DS.md'})
    js('guides', {'pages': guides, 'messagesApp': app_guides, 'status': markdown(text(P('STATUS.md')))})

    previews = []
    pdir = P('apps/messages-ios/previews')
    bt = core.read(P('apps/messages-ios/tokens.json'))
    light, dark = ['--font-sans: %s;' % bt['type']['families']['sans']], []
    for t in bt['color']['tokens']:
        light.append('--%s: %s;' % (t['name'], t['value']['light']))
        dark.append('--%s: %s;' % (t['name'], t['value']['dark']))
    for group in ('spacing', 'radius', 'shadow', 'stroke', 'size', 'opacity', 'ratio'):
        for t in bt.get(group, {}).get('tokens', []):
            v = t['value']
            if isinstance(v, dict):
                light.append('--%s: %s;' % (t['name'], v.get('light')))
                dark.append('--%s: %s;' % (t['name'], v.get('dark')))
            else:
                light.append('--%s: %s;' % (t['name'], v))
    os.makedirs(os.path.join(OUT, 'previews'), exist_ok=True)
    with open(os.path.join(OUT, 'previews', 'tokens.css'), 'w', encoding='utf-8') as f:
        f.write(':root, [data-theme="light"] {\n  %s\n}\n[data-theme="dark"] {\n  %s\n}\n' % ('\n  '.join(light), '\n  '.join(dark)))
    for name in sorted(os.listdir(pdir)):
        src = os.path.join(pdir, name, 'preview.html')
        if not os.path.exists(src):
            continue
        page = text(src)
        m = re.search(r'@dsCard group="([^"]*)" height=(\d+)(?: subtitle="([^"]*)")?', page)
        with open(os.path.join(OUT, 'previews', name + '.html'), 'w', encoding='utf-8') as f:
            f.write(page.replace('<head>', '<head>\n<link rel="stylesheet" href="tokens.css">', 1))
        readme = os.path.join(pdir, name, 'README.md')
        previews.append({'name': name, 'file': 'previews/%s.html' % name, 'height': int(m.group(2)) if m else 900, 'subtitle': (m.group(3) or '') if m else '',
                         'notes': markdown(text(readme)) if os.path.exists(readme) else ''})
    js('previews', previews)

    checks = check_sync.run()
    semantic = [r for r in ref['tokens'] if not r['name'].startswith('palette.')]
    counts = {'tokens': len(ref['tokens']), 'semantic': len(semantic), 'textStyles': len(ref['textStyles']), 'elevation': len(ref['elevation']),
              'components': sum(len(p['components']) for p in comp['pages']), 'sections': sum(len(p['sections']) for p in comp['pages']),
              'icons': len(icons), 'illustrations': len(core.read(P('assets/illustrations/index.json'))),
              'byTheme': sum(1 for r in semantic if 'theme' in r['variesBy']), 'byBrand': sum(1 for r in semantic if 'brand' in r['variesBy']),
              'byPlatform': sum(1 for r in semantic if 'platform' in r['variesBy']), 'messagesOnly': sum(1 for r in semantic if r['origin'] == 'messages'),
              'inIosApps': sum(1 for r in semantic if r['appCode']['ios']), 'inAndroidApp': sum(1 for r in semantic if r['appCode']['android'])}
    layer_digest = hashlib.sha1()
    for name in sorted(os.listdir(os.path.join(OUT, 'data', 'layers'))):
        with open(os.path.join(OUT, 'data', 'layers', name), 'rb') as f:
            layer_digest.update(f.read())
    js('meta', {'version': package['version'], 'stamp': layer_digest.hexdigest()[:10], 'built': datetime.date.today().isoformat(), 'figma': ref['figma'], 'assets': core.read(P('figma/snapshot/assets.json')),
                'counts': counts, 'iconPlatformMap': core.read(P('assets/icons/platform-map.json')),
                'fingerprint': {'variables': fp['count'], 'primitives': fp['prims'], 'primHash': fp['primHash']}, 'checks': checks,
                'repo': package.get('repository')})   # a link to the repository is shown only if package.json names one

    for name in os.listdir(P('site')):
        shutil.copy(P('site', name), os.path.join(OUT, name))
    digest = hashlib.sha1()
    for d, _, files in sorted(os.walk(OUT)):
        for x in sorted(files):
            if x.endswith(('.js', '.css')):
                with open(os.path.join(d, x), 'rb') as f:
                    digest.update(f.read())
    stamp = digest.hexdigest()[:10]
    page = text(os.path.join(OUT, 'index.html'))
    page = re.sub(r'(src|href)="((?:data/)?[a-z]+\.(?:js|css))"', lambda m: '%s="%s?v=%s"' % (m.group(1), m.group(2), stamp), page)
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page)
    shutil.copytree(P('assets/figma'), os.path.join(OUT, 'assets/figma'))
    shutil.copytree(P('assets/illustrations'), os.path.join(OUT, 'assets/illustrations'), ignore=shutil.ignore_patterns('index.json'))
    n = sum(len(f) for _, _, f in os.walk(OUT))
    size = sum(os.path.getsize(os.path.join(d, x)) for d, _, f in os.walk(OUT) for x in f)
    print('site: %d files, %.1f MB -> %s' % (n, size / 1e6, OUT))
    for line in log_lines:
        print('  ' + line)
    for c in checks:
        print('  %s %s: %s' % ('ok  ' if c['ok'] else 'FAIL', c['title'], c['detail'][:110]))
    return 0 if all(c['ok'] for c in checks) else 1


if __name__ == '__main__':
    sys.exit(main())
