#!/usr/bin/env python3
"""ds_changes.py: the design-system change log. One JSON file per change set in changes/, rendered to CHANGES.md.

Every change to the design system, whichever side it starts on (the Figma DS file, this repository, or an app's
build), gets one entry with what changed (computed, never typed), why, who asked, who approved, and where it landed.
Component code (code/index.json) is part of the diff: an item of kind `code` per component whose code changed.
SCHEMA: changes/SCHEMA.md.

  python3 scripts/ds_changes.py diff <old-ref> [<new-ref>]          what changed between two commits (default: the
                                                                    working tree), as JSON
  python3 scripts/ds_changes.py draft --from <ref> [--to <ref>] --source figma|repo|app --reason "…" \\
          [--author …] [--decision D13] [--title …]                 a proposed entry from that diff
  python3 scripts/ds_changes.py approve <id> --by <name>            proposed → approved
  python3 scripts/ds_changes.py apply <id> --version <v> [--commit <sha>] [--figma-export <iso time>]
                                                                    approved → applied (it is in the repo and Figma)
  python3 scripts/ds_changes.py reject <id> --by <name> --reason "…"
  python3 scripts/ds_changes.py summary <id>                        a short plain-text summary (for Slack)
  python3 scripts/ds_changes.py render                              regenerate CHANGES.md
  python3 scripts/ds_changes.py validate                            exit 1 if an entry breaks the schema

Standard library only.
"""
import argparse, datetime, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'changes')
FILES = {'tokens': 'dist/tokens.json', 'components': 'components/components.json', 'icons': 'assets/icons/index.json',
         'code': 'code/index.json'}
STATUSES = ('proposed', 'approved', 'applied', 'rejected')
SOURCES = ('figma', 'repo', 'app')
REQUIRED = ('id', 'title', 'date', 'status', 'source', 'direction', 'author', 'reason', 'bump', 'summary', 'items')


def load_at(ref, rel):
    if ref is None:
        with open(os.path.join(ROOT, rel)) as f:
            return json.load(f)
    out = subprocess.run(['git', '-C', ROOT, 'show', '%s:%s' % (ref, rel)], capture_output=True, text=True)
    if out.returncode:
        sys.exit('error: cannot read %s at %s' % (rel, ref))
    return json.loads(out.stdout)


def load_code(ref):
    """code/index.json at a commit: {component name: {platform title: status}}. A commit from before the repository
    held component code has no index, which reads as no code."""
    rel = FILES['code']
    if ref is None:
        if not os.path.exists(os.path.join(ROOT, rel)):
            return {}
        with open(os.path.join(ROOT, rel)) as f:
            doc = json.load(f)
    else:
        out = subprocess.run(['git', '-C', ROOT, 'show', '%s:%s' % (ref, rel)], capture_output=True, text=True)
        if out.returncode:
            return {}
        doc = json.loads(out.stdout)
    titles = {p['id']: p['title'] for p in doc.get('platforms', [])}
    return {c['name']: {titles.get(k, k): v['status'] for k, v in c.get('code', {}).items()} for c in doc.get('components', [])}


def fmt(v):
    """A value as one short exact string: #RRGGBB (alpha), 16px, 600, or JSON."""
    if isinstance(v, dict):
        if 'hex' in v:
            a = v.get('alpha', 1)
            return v['hex'].upper() + ('' if a in (1, 1.0) else ' @%g' % round(a, 4))
        if 'value' in v and 'unit' in v:
            return '%g%s' % (v['value'], v['unit'])
        if 'aliasOf' in v:
            return '→ ' + v['aliasOf']
    return json.dumps(v, sort_keys=True, ensure_ascii=False)


def compact(resolved):
    """{context: value} with identical values folded to {'*': value}."""
    vals = {k: fmt(v) for k, v in (resolved or {}).items()}
    if vals and len(set(vals.values())) == 1:
        return {'*': next(iter(vals.values()))}
    return vals


def text_style(s):
    keep = {k: v for k, v in s.items() if k not in ('figma', 'description')}
    return json.dumps(keep, sort_keys=True, ensure_ascii=False)


def component_index(doc):
    out = {}
    for page in doc.get('pages', []):
        for c in page.get('components', []):
            if re.match(r'Icon · (iOS|Android)/', c['name']):      # listed once, as an icon
                continue
            out[c['name']] = {'page': page.get('name'), 'variants': len(c.get('variants') or []),
                              'props': sorted((c.get('properties') or {}).keys()), 'description': c.get('description', '')}
    return out


def diff(old_ref, new_ref=None):
    items = []
    old, new = load_at(old_ref, FILES['tokens']), load_at(new_ref, FILES['tokens'])
    ot, nt = {t['name']: t for t in old['tokens']}, {t['name']: t for t in new['tokens']}
    for n in sorted(set(nt) - set(ot)):
        items.append({'kind': 'token', 'name': n, 'action': 'add', 'after': compact(nt[n].get('resolved'))})
    for n in sorted(set(ot) - set(nt)):
        items.append({'kind': 'token', 'name': n, 'action': 'remove', 'before': compact(ot[n].get('resolved'))})
    for n in sorted(set(ot) & set(nt)):
        a, b = ot[n], nt[n]
        if b.get('deprecated') and not a.get('deprecated'):
            items.append({'kind': 'token', 'name': n, 'action': 'deprecate'})
        ca, cb = compact(a.get('resolved')), compact(b.get('resolved'))
        if ca != cb:
            keys = sorted(set(ca) | set(cb))
            items.append({'kind': 'token', 'name': n, 'action': 'change',
                          'before': {k: ca.get(k) for k in keys if ca.get(k) != cb.get(k)},
                          'after': {k: cb.get(k) for k in keys if ca.get(k) != cb.get(k)}})
        elif a.get('description') != b.get('description'):
            items.append({'kind': 'token', 'name': n, 'action': 'describe'})
    os_, ns = {s['name']: s for s in old.get('textStyles', [])}, {s['name']: s for s in new.get('textStyles', [])}
    for n in sorted(set(ns) - set(os_)):
        items.append({'kind': 'text-style', 'name': n, 'action': 'add'})
    for n in sorted(set(os_) - set(ns)):
        items.append({'kind': 'text-style', 'name': n, 'action': 'remove'})
    for n in sorted(set(os_) & set(ns)):
        if text_style(os_[n]) != text_style(ns[n]):
            items.append({'kind': 'text-style', 'name': n, 'action': 'change'})
    oc, nc = component_index(load_at(old_ref, FILES['components'])), component_index(load_at(new_ref, FILES['components']))
    for n in sorted(set(nc) - set(oc)):
        items.append({'kind': 'component', 'name': n, 'action': 'add', 'page': nc[n]['page']})
    for n in sorted(set(oc) - set(nc)):
        items.append({'kind': 'component', 'name': n, 'action': 'remove', 'page': oc[n]['page']})
    for n in sorted(set(oc) & set(nc)):
        a, b = oc[n], nc[n]
        if (a['variants'], a['props']) != (b['variants'], b['props']):
            gone, came = [p for p in a['props'] if p not in b['props']], [p for p in b['props'] if p not in a['props']]
            before, after = {}, {}
            if a['variants'] != b['variants']:
                before['variants'], after['variants'] = a['variants'], b['variants']
            if gone:
                before['options removed'] = ', '.join(gone)
            if came:
                after['options added'] = ', '.join(came)
            items.append({'kind': 'component', 'name': n, 'action': 'change', 'page': b['page'], 'before': before, 'after': after})
        elif a['description'] != b['description']:
            items.append({'kind': 'component', 'name': n, 'action': 'describe', 'page': b['page']})
        elif a['page'] != b['page']:      # the same component on another page: its key and its instances stay as they were
            items.append({'kind': 'component', 'name': n, 'action': 'move', 'page': b['page'], 'before': {'page': a['page']}, 'after': {'page': b['page']}})
    oi = {(i['family'], i['name']) for i in load_at(old_ref, FILES['icons'])}
    ni = {(i['family'], i['name']) for i in load_at(new_ref, FILES['icons'])}
    for f, n in sorted(ni - oi):
        items.append({'kind': 'icon', 'name': '%s/%s' % (f, n), 'action': 'add'})
    for f, n in sorted(oi - ni):
        items.append({'kind': 'icon', 'name': '%s/%s' % (f, n), 'action': 'remove'})
    # component code (code/index.json): which component has code on which platform. Only what differs is listed.
    ocode, ncode = load_code(old_ref), load_code(new_ref)
    for n in sorted(set(ocode) | set(ncode)):
        a, b = ocode.get(n, {}), ncode.get(n, {})
        keys = [k for k in sorted(set(a) | set(b)) if a.get(k, 'none') != b.get(k, 'none')]
        if not keys:
            continue
        had, has = any(v != 'none' for v in a.values()), any(v != 'none' for v in b.values())
        item = {'kind': 'code', 'name': n, 'action': 'add' if not had else 'remove' if not has else 'change'}
        if had:
            item['before'] = {k: a.get(k, 'none') for k in keys}
        if has:
            item['after'] = {k: b.get(k, 'none') for k in keys}
        items.append(item)
    return {'from': {'ref': old_ref, 'figmaExport': old.get('figma', {}).get('exportedAt')},
            'to': {'ref': new_ref or 'working tree', 'figmaExport': new.get('figma', {}).get('exportedAt')}, 'items': items}


def bump_of(items):
    acts = {(i['kind'], i['action']) for i in items}
    if any(a == 'remove' for k, a in acts if k != 'code'):   # code that goes away breaks no token or component name
        return 'major'
    if any(a == 'add' for _, a in acts):
        return 'minor'
    return 'patch'


def summary_counts(items):
    out = {}
    for i in items:
        key = '%s %s' % (i['kind'], i['action'])
        out[key] = out.get(key, 0) + 1
    return dict(sorted(out.items()))


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')[:48] or 'change'


def path_of(cid):
    p = os.path.join(DIR, cid + '.json')
    if not os.path.exists(p):
        sys.exit('error: no change %s' % cid)
    return p


def entries():
    if not os.path.isdir(DIR):
        return []
    out = []
    for f in sorted(os.listdir(DIR)):
        if f.endswith('.json'):
            with open(os.path.join(DIR, f)) as fh:
                out.append(json.load(fh))
    return sorted(out, key=lambda e: (e.get('date', ''), e.get('id', '')), reverse=True)


def save(e):
    os.makedirs(DIR, exist_ok=True)
    with open(os.path.join(DIR, e['id'] + '.json'), 'w') as f:
        json.dump(e, f, indent=2, ensure_ascii=False)
        f.write('\n')


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def problems(e):
    p = ['missing %s' % k for k in REQUIRED if k not in e or e[k] in (None, '')]
    if e.get('status') not in STATUSES:
        p.append('status must be one of %s' % ', '.join(STATUSES))
    if e.get('source') not in SOURCES:
        p.append('source must be one of %s' % ', '.join(SOURCES))
    if e.get('bump') not in ('major', 'minor', 'patch', 'none'):
        p.append('bump must be major, minor, patch or none')
    if e.get('status') in ('approved', 'applied') and not e.get('approvedBy'):
        p.append('%s without approvedBy' % e.get('status'))
    if e.get('status') == 'applied' and not e.get('version'):
        p.append('applied without version')
    if e.get('status') == 'rejected' and not e.get('rejection'):
        p.append('rejected without rejection')
    for i in e.get('items', []):
        if not {'kind', 'name', 'action'} <= set(i):
            p.append('item without kind, name or action: %s' % json.dumps(i)[:80])
            break
    return p


def text_summary(e):
    lines = ['%s · %s · %s' % (e['title'], e['status'], e.get('version') or 'unreleased'),
             'Why: %s' % e['reason'],
             'From: %s (%s) · asked by %s' % (e['source'], e['direction'], e['author'])]
    if e.get('decision'):
        lines.append('Decision: %s' % e['decision'])
    lines.append('What: ' + ', '.join('%d %s' % (n, k) for k, n in e['summary'].items()) if e['summary'] else 'What: no token, style, component or icon change')
    for i in e['items'][:8]:
        ch = ''
        if i['action'] == 'change' and 'before' in i:
            ch = ' ' + '; '.join('%s %s → %s' % (k, i['before'].get(k), i['after'].get(k)) for k in list(i['before'])[:2])
        lines.append('  %s %s %s%s' % (i['action'], i['kind'], i['name'], ch))
    if len(e['items']) > 8:
        lines.append('  …and %d more' % (len(e['items']) - 8))
    return '\n'.join(lines)


def render():
    es = entries()
    out = ['# Design-system change log', '',
           '<!-- GENERATED by scripts/ds_changes.py render from changes/*.json. Do not edit. -->', '',
           'Every change to the Equal design system, from Figma, this repository or an app build: what changed '
           '(computed from the exports), why, who asked, who approved and where it landed. The entries are in '
           '`changes/` (schema: `changes/SCHEMA.md`). Release notes per version are in `CHANGELOG.md`.', '',
           '| Date | Change | Version | Status | From | Asked by | Approved by |', '|---|---|---|---|---|---|---|']
    for e in es:
        out.append('| %s | [%s](#%s) | %s | %s | %s | %s | %s |' % (
            e['date'][:10], e['title'], e['id'], e.get('version') or '-', e['status'], e['source'], e['author'],
            e.get('approvedBy') or '-'))
    for e in es:
        out += ['', '## %s' % e['title'], '<a id="%s"></a>' % e['id'], '',
                '- **Id:** `%s` · **Status:** %s · **Version:** %s (%s)' % (e['id'], e['status'], e.get('version') or 'unreleased', e['bump']),
                '- **Why:** %s' % e['reason'],
                '- **From:** %s, %s · **Asked by:** %s · **Date:** %s' % (e['source'], e['direction'], e['author'], e['date'])]
        if e.get('approvedBy'):
            out.append('- **Approved by:** %s, %s' % (e['approvedBy'], e.get('approvedAt', '')))
        if e.get('decision'):
            out.append('- **Decision:** %s' % e['decision'])
        if e.get('rejection'):
            out.append('- **Rejected:** %s' % e['rejection'])
        land = []
        if e.get('commit'):
            land.append('commit `%s`' % e['commit'][:7])
        if (e.get('figma') or {}).get('exportedAt'):
            land.append('Figma export %s' % e['figma']['exportedAt'])
        if land:
            out.append('- **Landed:** ' + ', '.join(land))
        if e.get('notes'):
            out.append('- **Notes:** %s' % e['notes'])
        out.append('- **Summary:** ' + (', '.join('%d %s' % (n, k) for k, n in e['summary'].items()) or 'no token, style, component or icon change'))
        if e['items']:
            out += ['', '| What | Name | Before | After |', '|---|---|---|---|']
            for i in e['items']:
                b = '; '.join('%s: %s' % kv for kv in (i.get('before') or {}).items()) or ''
                a = '; '.join('%s: %s' % kv for kv in (i.get('after') or {}).items()) or ''
                out.append('| %s %s | `%s` | %s | %s |' % (i['action'], i['kind'], i['name'], b.replace('|', '\\|'), a.replace('|', '\\|')))
    with open(os.path.join(ROOT, 'CHANGES.md'), 'w') as f:
        f.write('\n'.join(out) + '\n')
    return len(es)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    d = sub.add_parser('diff'); d.add_argument('old'); d.add_argument('new', nargs='?')
    dr = sub.add_parser('draft')
    for k in ('--from', '--reason'):
        dr.add_argument(k, required=True)
    dr.add_argument('--to'); dr.add_argument('--source', choices=SOURCES, required=True)
    dr.add_argument('--author', default='Shubham'); dr.add_argument('--decision'); dr.add_argument('--title')
    dr.add_argument('--notes'); dr.add_argument('--id')
    a = sub.add_parser('approve'); a.add_argument('id'); a.add_argument('--by', required=True)
    ap_ = sub.add_parser('apply'); ap_.add_argument('id'); ap_.add_argument('--version', required=True)
    ap_.add_argument('--commit'); ap_.add_argument('--figma-export')
    r = sub.add_parser('reject'); r.add_argument('id'); r.add_argument('--by', required=True); r.add_argument('--reason', required=True)
    s = sub.add_parser('summary'); s.add_argument('id')
    sub.add_parser('render'); sub.add_parser('validate')
    args = ap.parse_args()

    if args.cmd == 'diff':
        print(json.dumps(diff(args.old, args.new), indent=2, ensure_ascii=False))
    elif args.cmd == 'draft':
        res = diff(getattr(args, 'from'), args.to)
        items = res['items']
        date = now()
        title = args.title or (args.reason.split('.')[0][:70])
        e = {'id': args.id or '%s-%s' % (date[:10], slug(title)), 'title': title, 'date': date, 'status': 'proposed',
             'source': args.source,
             'direction': 'repo only' if items and all(i['kind'] == 'code' for i in items) else
                          {'figma': 'figma → repo', 'repo': 'repo → figma', 'app': 'app → figma → repo'}[args.source],
             'author': args.author, 'reason': args.reason, 'decision': args.decision, 'bump': bump_of(items) if items else 'none',
             'version': None, 'approvedBy': None, 'approvedAt': None, 'commit': None,
             'figma': {'file': load_at(args.to, FILES['tokens']).get('figma', {}).get('file'),
                       'exportedAt': res['to']['figmaExport'], 'previousExport': res['from']['figmaExport']},
             'base': res['from']['ref'], 'notes': args.notes, 'summary': summary_counts(items), 'items': items}
        save(e)
        print(e['id'])
    elif args.cmd in ('approve', 'apply', 'reject'):
        with open(path_of(args.id)) as f:
            e = json.load(f)
        if args.cmd == 'approve':
            e.update(status='approved', approvedBy=args.by, approvedAt=now())
        elif args.cmd == 'apply':
            if e['status'] not in ('approved', 'applied'):
                sys.exit('error: %s is %s; approve it first' % (args.id, e['status']))
            e.update(status='applied', version=args.version, appliedAt=now())
            if args.commit:
                e['commit'] = args.commit
            if args.figma_export:
                e.setdefault('figma', {})['exportedAt'] = args.figma_export
        else:
            e.update(status='rejected', rejection='%s (%s, %s)' % (args.reason, args.by, now()))
        save(e)
        print('%s %s' % (args.id, e['status']))
    elif args.cmd == 'summary':
        with open(path_of(args.id)) as f:
            print(text_summary(json.load(f)))
    elif args.cmd == 'render':
        print('CHANGES.md: %d entries' % render())
    elif args.cmd == 'validate':
        bad = [(e.get('id', '?'), p) for e in entries() for p in problems(e)]
        for cid, p in bad:
            print('%s: %s' % (cid, p))
        print('%d entries, %d problems' % (len(entries()), len(bad)))
        sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
