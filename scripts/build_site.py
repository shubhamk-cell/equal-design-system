#!/usr/bin/env python3
"""Build the website into _site/ from the files in this repo. Standard library only.

    python3 scripts/build_site.py            then open _site/index.html
"""
import datetime, html, json, os, re, shutil, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ingest, check_sync  # noqa: E402

P = ingest.P
OUT = P('_site')


# --- a small Markdown renderer: headings, paragraphs, lists, tables, code, emphasis, links -------------------------

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', lambda m: '<code>%s</code>' % m.group(1), s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![*\w])\*([^*\n]+)\*(?![*\w])', r'<em>\1</em>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s)
    return s


def markdown(src):
    out, lines, i = [], src.replace('\r', '').split('\n'), 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            j = i + 1
            while j < len(lines) and not lines[j].startswith('```'):
                j += 1
            out.append('<pre><code>%s</code></pre>' % html.escape('\n'.join(lines[i + 1:j]), quote=False))
            i = j + 1
        elif re.match(r'#{1,6} ', ln):
            n = len(ln) - len(ln.lstrip('#'))
            out.append('<h%d>%s</h%d>' % (min(n + 1, 5), inline(ln[n:].strip()), min(n + 1, 5)))
            i += 1
        elif ln.startswith('|') and i + 1 < len(lines) and re.match(r'\|[\s:|-]+\|?\s*$', lines[i + 1]):
            cells = lambda r: [c.strip() for c in r.strip().strip('|').split('|')]
            rows = ['<thead><tr>%s</tr></thead><tbody>' % ''.join('<th>%s</th>' % inline(c) for c in cells(ln))]
            i += 2
            while i < len(lines) and lines[i].startswith('|'):
                rows.append('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c) for c in cells(lines[i])))
                i += 1
            out.append('<div class="scroll"><table>%s</tbody></table></div>' % ''.join(rows))
        elif re.match(r'\s*([-*]|\d+\.) ', ln):
            tag = 'ol' if re.match(r'\s*\d+\. ', ln) else 'ul'
            items = []
            while i < len(lines) and (re.match(r'\s*([-*]|\d+\.) ', lines[i]) or (lines[i].startswith('  ') and lines[i].strip())):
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
            while i < len(lines) and lines[i].strip() and not re.match(r'(#{1,6} |```|\||\s*([-*]|\d+\.) |>)', lines[i]):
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


def copytree(src, dst):
    if os.path.exists(src):
        shutil.copytree(src, dst, dirs_exist_ok=True)


def mono_svg(svg):
    """An icon drawn in one colour follows the text colour of the page."""
    cols = set(c.lower() for c in re.findall(r'(?:fill|stroke)="(#[0-9a-fA-F]{3,8}|black|white)"', svg))
    if len(cols) == 1:
        svg = re.sub(r'(fill|stroke)="(#[0-9a-fA-F]{3,8}|black|white)"', r'\1="currentColor"', svg)
    return re.sub(r'\s+', ' ', svg).strip()


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    tokens = ingest.read(P('tokens/tokens.json'))
    comp = ingest.read(P('components/components.json'))
    meta_snap = ingest.read(P('figma/snapshot/meta.json'))
    fp = ingest.read(P('figma/snapshot/fingerprint.json'))

    # which components use each token
    used = {}
    for p in comp['pages']:
        for c in p['components']:
            for ref in c.get('tokens', []):
                used.setdefault(ref, []).append([p['slug'], c['name']])
    for t in tokens['tokens']:
        u = used.get(t['collection'] + '/' + t['name'])
        if u:
            t['usedBy'] = u[:14]
            t['usedCount'] = len(u)
    js('tokens', tokens)

    pages = []
    for p in comp['pages']:
        q = {k: p[k] for k in ('id', 'name', 'slug', 'group', 'intro') if k in p}
        if p.get('cover'):
            q['cover'] = p['cover']
        q['sections'] = [{k: s[k] for k in ('id', 'title', 'tag', 'lead', 'image', 'uses') if k in s} for s in p['sections']]
        asset_page = p['slug'] in ('iconography', 'illustrations')
        q['components'] = [] if asset_page else p['components']
        q['assetCount'] = len(p['components']) if asset_page else 0
        pages.append(q)
    js('components', {'figmaFile': comp['figmaFile'], 'pages': pages})

    icons = ingest.read(P('assets/icons/index.json')) if os.path.exists(P('assets/icons/index.json')) else []
    for ic in icons:
        with open(P(ic['file']), encoding='utf-8') as f:
            ic['svg'] = mono_svg(f.read())
    js('icons', icons)
    js('illustrations', ingest.read(P('assets/illustrations/index.json')) if os.path.exists(P('assets/illustrations/index.json')) else [])

    # written guides
    guides = []
    gdir = P('build/messages-ios/guides')
    titles = {'0-foundations': 'Messages: foundations', '1-chats-and-messages': 'Messages: chats and messages',
              '2-profile-settings-and-sheets': 'Messages: profile, settings and sheets', '3-the-two-looks': 'Messages: the two looks',
              '4-sizes': 'Messages: sizes', '5-component-contracts': 'Messages: component contracts', '6-motion': 'Messages: motion'}
    for name in sorted(os.listdir(gdir)) if os.path.exists(gdir) else []:
        key = name[:-3]
        with open(os.path.join(gdir, name), encoding='utf-8') as f:
            guides.append({'slug': 'guide-' + ingest.slug(key), 'title': titles.get(key, key), 'html': markdown(f.read()), 'source': 'build/messages-ios/guides/' + name})
    if os.path.exists(P('build/messages-ios/EQUAL-DS.md')):
        with open(P('build/messages-ios/EQUAL-DS.md'), encoding='utf-8') as f:
            guides.append({'slug': 'guide-build-notes', 'title': 'Messages iOS: build notes', 'html': markdown(f.read()), 'source': 'build/messages-ios/EQUAL-DS.md'})
    for name in sorted(os.listdir(P('guides'))) if os.path.exists(P('guides')) else []:
        if name.endswith('.md'):
            with open(P('guides', name), encoding='utf-8') as f:
                src = f.read()
            m = re.match(r'# (.+)', src)
            guides.insert(0, {'slug': 'guide-' + ingest.slug(name[:-3]), 'title': m.group(1) if m else name[:-3], 'html': markdown(src), 'source': 'guides/' + name})
    js('guides', guides)

    # coded previews of the Messages iOS build
    previews = []
    pdir = P('build/messages-ios/previews')
    btok = P('build/messages-ios/tokens.json')
    if os.path.exists(pdir) and os.path.exists(btok):
        bt = ingest.read(btok)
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
        css = ':root, [data-theme="light"] {\n  %s\n}\n[data-theme="dark"] {\n  %s\n}\n' % ('\n  '.join(light), '\n  '.join(dark))
        os.makedirs(os.path.join(OUT, 'previews'), exist_ok=True)
        with open(os.path.join(OUT, 'previews', 'tokens.css'), 'w', encoding='utf-8') as f:
            f.write(css)
        for name in sorted(os.listdir(pdir)):
            src = os.path.join(pdir, name, 'preview.html')
            if not os.path.exists(src):
                continue
            with open(src, encoding='utf-8') as f:
                page = f.read()
            m = re.search(r'@dsCard group="([^"]*)" height=(\d+)(?: subtitle="([^"]*)")?', page)
            page = page.replace('<head>', '<head>\n<link rel="stylesheet" href="tokens.css">', 1)
            with open(os.path.join(OUT, 'previews', name + '.html'), 'w', encoding='utf-8') as f:
                f.write(page)
            readme = os.path.join(pdir, name, 'README.md')
            notes = ''
            if os.path.exists(readme):
                with open(readme, encoding='utf-8') as f:
                    notes = markdown(f.read())
            previews.append({'name': name, 'file': 'previews/%s.html' % name, 'group': m.group(1) if m else '', 'height': int(m.group(2)) if m else 900,
                             'subtitle': (m.group(3) or '') if m else '', 'notes': notes})
    js('previews', previews)

    checks = check_sync.run()
    counts = dict(tokens['meta']['counts'])
    counts.update({'components': sum(len(p['components']) for p in pages), 'pages': len(pages), 'sections': sum(len(p['sections']) for p in pages),
                   'icons': len(icons), 'illustrations': len(ingest.read(P('assets/illustrations/index.json'))) if os.path.exists(P('assets/illustrations/index.json')) else 0,
                   'semantic': sum(1 for t in tokens['tokens'] if t['collection'] != 'Primitives'), 'previews': len(previews)})
    js('meta', {'built': datetime.date.today().isoformat(), 'figmaFile': comp['figmaFile'], 'figmaName': 'Equal design system (unified)', 'snapshot': meta_snap, 'counts': counts,
                'collections': tokens['meta']['collections'], 'fingerprint': {'variables': fp['count'], 'primitives': fp['prims'], 'primHash': fp['primHash'], 'styles': fp['styleCount']},
                'checks': checks})

    for name in os.listdir(P('site')):
        shutil.copy(P('site', name), os.path.join(OUT, name))
    # a version stamp on the page's own scripts and styles, so a rebuilt site is never mixed with cached files
    import hashlib
    digest = hashlib.sha1()
    for d, _, files in sorted(os.walk(OUT)):
        for x in sorted(files):
            if x.endswith(('.js', '.css')):
                with open(os.path.join(d, x), 'rb') as f:
                    digest.update(f.read())
    stamp = digest.hexdigest()[:10]
    with open(os.path.join(OUT, 'index.html'), encoding='utf-8') as f:
        page = f.read()
    page = re.sub(r'(src|href)="((?:data/)?[a-z]+\.(?:js|css))"', lambda m: '%s="%s?v=%s"' % (m.group(1), m.group(2), stamp), page)
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page)
    copytree(P('assets/figma'), os.path.join(OUT, 'assets/figma'))
    copytree(P('assets/illustrations'), os.path.join(OUT, 'assets/illustrations'))
    for junk in ('assets/illustrations/index.json',):
        if os.path.exists(os.path.join(OUT, junk)):
            os.remove(os.path.join(OUT, junk))
    n = sum(len(f) for _, _, f in os.walk(OUT))
    size = sum(os.path.getsize(os.path.join(d, x)) for d, _, f in os.walk(OUT) for x in f)
    print('site: %d files, %.1f MB -> %s' % (n, size / 1e6, OUT))
    bad = [c for c in checks if not c['ok']]
    for c in checks:
        print('  %s %s — %s' % ('ok  ' if c['ok'] else 'FAIL', c['title'], c['detail']))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
