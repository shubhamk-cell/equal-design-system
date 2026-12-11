#!/usr/bin/env python3
"""Checks that keep Figma, this repo and the app build telling the same story.

    python3 scripts/check_sync.py                    run every check that needs no network; exit 1 on a failure
    python3 scripts/check_sync.py --live FILE        also compare a fresh Figma fingerprint (the JSON that
                                                     figma/scripts/fingerprint.js returns) with the snapshot

The checks:
  1. generated   tokens/, dist/ and the fingerprint are what ingest.py makes from the snapshot (nobody hand-edited them)
  2. resolver    every value this repo resolves (each variable, in each product, theme and platform) equals what
                 Figma's own resolver returned at export time
  3. references  every token a component binds to exists
  4. build       the colours the Messages iOS build uses equal the Figma values in the Messages product mode
  5. live        (with --live) the Figma file has not moved on since the snapshot
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ingest  # noqa: E402

P = ingest.P


def kebab(s):
    return re.sub(r'([a-z0-9])([A-Z])', r'\1-\2', s).lower()


def check_generated():
    raw = ingest.read(P('figma/snapshot/variables.raw.json'))
    want = ingest.build_tokens(raw)
    problems = []
    for path, content in want.items():
        if not os.path.exists(P(path)):
            problems.append('%s is missing: run scripts/ingest.py tokens' % path)
            continue
        if isinstance(content, str):
            with open(P(path), encoding='utf-8') as f:
                same = f.read() == content
        else:
            same = ingest.read(P(path)) == json.loads(json.dumps(content))
        if not same:
            problems.append('%s differs from what the snapshot generates: run scripts/ingest.py tokens' % path)
    doc = want['tokens/tokens.json']
    return {'id': 'generated', 'title': 'Token files are exactly what the Figma snapshot generates', 'ok': not problems,
            'detail': '%d files compared; %d tokens, %d text styles, primitives hash %s' % (len(want), len(doc['tokens']), len(doc['textStyles']), want['figma/snapshot/fingerprint.json']['primHash']),
            'items': problems[:40]}


def check_references():
    toks = {t['collection'] + '/' + t['name'] for t in ingest.read(P('tokens/tokens.json'))['tokens']}
    comp = ingest.read(P('components/components.json'))
    problems, n, used = [], 0, set()
    for p in comp['pages']:
        for c in p['components']:
            for ref in c.get('tokens', []):
                n += 1
                used.add(ref)
                if ref not in toks:
                    problems.append('%s / %s binds to %s, which is not a token' % (p['name'], c['name'], ref))
    return {'id': 'references', 'title': 'Every token a component uses exists', 'ok': not problems,
            'detail': '%d bindings to %d different tokens' % (n, len(used)), 'items': problems[:40]}


def check_build():
    path = P('build/messages-ios/tokens.json')
    if not os.path.exists(path):
        return {'id': 'build', 'title': 'Messages iOS build matches Figma', 'ok': True, 'detail': 'no build tokens in this repo', 'items': []}
    build = {t['name']: t for t in ingest.read(path)['color']['tokens']}
    toks = ingest.read(P('tokens/tokens.json'))['tokens']
    seen, problems, same, compared = set(), [], 0, 0

    def close(a, b):
        a, b = a.lstrip('#').lower(), b.lstrip('#').lower()
        a, b = (a + 'ff')[:8], (b + 'ff')[:8]
        return a[:6] == b[:6] and abs(int(a[6:], 16) - int(b[6:], 16)) <= 1

    for t in toks:
        code = t['code']['ios']
        if t['type'] != 'color' or not code.startswith('DSColors.'):
            continue
        name = '-'.join(kebab(x) for x in code[len('DSColors.'):].split('.'))
        if name not in build:
            continue
        seen.add(name)
        compared += 1
        for theme in ('light', 'dark'):
            ctx = {'product': 'messages', 'theme': theme, 'platform': 'ios'}
            key = '.'.join(ctx[a] for a in t['axes']) if t['axes'] else '*'
            fig, app = t['resolved'][key], build[name]['value'][theme]
            if close(fig, app):
                same += 1
            else:
                problems.append('%s (%s): Figma %s, build %s' % (t['name'], theme, fig, app.upper()))
    only = sorted(set(build) - seen)
    detail = '%d Figma colour tokens compared in light and dark with %d build colours: %d of %d values equal' % (compared, len(seen), same, compared * 2)
    if only:
        detail += '; in the build only: ' + ', '.join(only)
    return {'id': 'build', 'title': 'Messages iOS build colours equal the Figma values', 'ok': not problems, 'detail': detail, 'items': problems[:60]}


def check_resolver():
    path = P('figma/snapshot/resolved-by-figma.json')
    if not os.path.exists(path):
        return {'id': 'resolver', 'title': 'Resolved values equal Figma\u2019s own resolver', 'ok': True, 'detail': 'not exported (figma/scripts/export-resolved.js)', 'items': []}
    fig = ingest.read(path)
    toks = ingest.read(P('tokens/tokens.json'))['tokens']

    def norm(v):
        if isinstance(v, str) and v.startswith('#'):
            v = v.upper()
            return v[:7] if len(v) == 9 and v.endswith('FF') else v
        return v

    problems, n = [], 0
    for ctx, values in fig.items():
        prod, theme, plat = ctx.split('.')
        c = {'product': prod, 'theme': theme, 'platform': plat}
        for t in toks:
            key = '.'.join(c[a] for a in t['axes']) if t['axes'] else '*'
            mine, theirs = norm(t['resolved'][key]), norm(values.get(t['id']))
            n += 1
            if mine == theirs:
                continue
            if isinstance(mine, (int, float)) and isinstance(theirs, (int, float)) and not isinstance(mine, bool) and abs(mine - theirs) < 1e-6:
                continue
            problems.append('%s / %s in %s: here %s, Figma %s' % (t['collection'], t['name'], ctx, mine, theirs))
    return {'id': 'resolver', 'title': 'Resolved values equal Figma\u2019s own resolver', 'ok': not problems,
            'detail': '%d values compared: %d variables in %d combinations of product, theme and platform' % (n, len(toks), len(fig)), 'items': problems[:60]}


def check_live(path):
    live = ingest.read(path)
    snap = ingest.read(P('figma/snapshot/fingerprint.json'))
    names = {t['id']: t['collection'] + '/' + t['name'] for t in ingest.read(P('tokens/tokens.json'))['tokens']}
    lv = live['vars'] if isinstance(live['vars'], dict) else dict(x.split('=') for x in live['vars'].split())
    items = []
    for k, h in lv.items():
        if k not in snap['vars']:
            items.append('new in Figma: variable %s' % k)
        elif snap['vars'][k] != h:
            items.append('changed in Figma: %s' % names.get(k, k))
    for k in snap['vars']:
        if k not in lv:
            items.append('deleted in Figma: %s' % names.get(k, k))
    if live.get('primHash') != snap['primHash']:
        items.append('a primitive changed (hash %s, snapshot %s)' % (live.get('primHash'), snap['primHash']))
    ls = live.get('styles', {})
    ls = ls if isinstance(ls, dict) else dict(x.split('=') for x in ls.split())
    if ls != snap['styles']:
        items.append('%d text styles differ' % len(set(ls.items()) ^ set(snap['styles'].items())))
    return {'id': 'live', 'title': 'Figma has not changed since the snapshot', 'ok': not items,
            'detail': '%d variables compared' % len(lv), 'items': items[:80]}


def run(live=None):
    out = [check_generated(), check_resolver(), check_references(), check_build()]
    if live:
        out.append(check_live(live))
    return out


if __name__ == '__main__':
    live = sys.argv[sys.argv.index('--live') + 1] if '--live' in sys.argv else None
    results = run(live)
    for r in results:
        print('%s  %s — %s' % ('ok  ' if r['ok'] else 'FAIL', r['title'], r['detail']))
        for i in r['items']:
            print('      ' + i)
    sys.exit(0 if all(r['ok'] for r in results) else 1)
