#!/usr/bin/env python3
"""Runs the whole chain on copies: a value changed in the Figma snapshot, ingest, release.py, a stand-in site, and an
installed plugin on another machine taking the new data. Touches nothing real and uses no network.
  python3 scripts/test_release.py        needs the equal-ds plugin next to this repository"""
import json, os, re, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.environ.get('EQUAL_DS_PLUGIN') or os.path.join(os.path.dirname(ROOT), 'equal-ds-plugin')
T = tempfile.mkdtemp(prefix='ds-release-'); fails = 0
R, P, SITE, MATE = (os.path.join(T, x) for x in ('equal-design-system', 'equal-ds-plugin', 'site', 'teammate'))


def sh(cmd, cwd=R, **env):
    r = subprocess.run(cmd, shell=isinstance(cmd, str), cwd=cwd, capture_output=True, text=True, env=dict(os.environ, **env))
    return r.returncode, r.stdout + r.stderr


def ok(what, cond, got=''):
    global fails
    fails += not cond
    print('ok  ' if cond else 'FAIL', what, '' if cond else str(got)[-900:])


def write(p, s):
    with open(os.path.join(R, p), 'w', encoding='utf-8') as f:
        f.write(s)


def read(p):
    return open(os.path.join(R, p), encoding='utf-8').read()


try:
    os.makedirs(SITE); os.makedirs(MATE)
    sh(['git', 'clone', '-q', '--bare', ROOT, os.path.join(T, 'remote.git')], T)
    sh(['git', 'clone', '-q', os.path.join(T, 'remote.git'), R], T)
    for f in ('scripts/release.py',):
        shutil.copy(os.path.join(ROOT, f), os.path.join(R, f))
    sh('git config user.email t@example.com; git config user.name T; git add -A; git commit -qm tools; git push -q origin HEAD:main')
    skip = shutil.ignore_patterns('.git', '__pycache__', 'dist', '.DS_Store')
    shutil.copytree(PLUGIN, P, ignore=skip); shutil.copytree(P, os.path.join(T, 'installed'))
    env = {'EQUAL_DS_PLUGIN': P, 'EQUAL_DS_LIVE': 'file://' + SITE + '/latest.json',
           'EQUAL_DS_DEPLOY': '%s "%s/skills/equal-ds/scripts/make_bundle.py" --repo . --out "%s"' % (sys.executable, P, SITE)}
    rel = lambda *a, **more: sh([sys.executable, 'scripts/release.py'] + list(a), **dict(env, **more))
    v0 = json.loads(read('package.json'))['version']; v1 = '.'.join(v0.split('.')[:2] + [str(int(v0.split('.')[2]) + 1)])

    # the Figma side: one value changes (a motion duration, 7 ms longer), and the next export says so
    def figma_change(stamp):
        raw, res, struct = (json.loads(read('figma/snapshot/%s.json' % n)) for n in ('variables.raw', 'resolved-by-figma', 'structure.raw'))
        motion = next(i for i, c in enumerate(raw['collections']) if c['name'] == 'Motion')
        v = next(v for v in raw['vars'] if v[2] == motion and v[3] == 'F' and all(isinstance(x, (int, float)) for x in v[4].values()))
        v[4] = {m: x + 7 for m, x in v[4].items()}
        for ctx in res['contexts'].values():
            if v[0] in ctx:
                ctx[v[0]] += 7
        for n, d in (('variables.raw', raw), ('resolved-by-figma', res), ('structure.raw', struct)):
            d['exportedAt'] = stamp
            write('figma/snapshot/%s.json' % n, json.dumps(d, ensure_ascii=False, separators=(',', ':')))
        c, o = sh([sys.executable, 'scripts/ingest.py', 'all'])
        ok('the new export is taken in (%s)' % v[1], c == 0, o)
    clean = sh('git status --porcelain')[1]
    ok('starts from a clean checkout', not clean, clean)
    figma_change('2027-01-05T10:00:00.000Z')
    c, cid = sh([sys.executable, 'scripts/ds_changes.py', 'draft', '--from', 'HEAD', '--reason', 'Approved on the desk: the motion felt rushed.', '--source', 'app', '--author', 'Core App'])
    cid = cid.strip().split('\n')[-1]; e = json.loads(read('changes/%s.json' % cid)); name = e['items'][0]['name']
    ok('the change log names what changed, computed', c == 0 and len(e['items']) == 1 and e['bump'] == 'patch', e['items'])

    # what must stop it
    c, o = rel(cid, '--only', 'Avatar'); ok('stops when the approval names something else', c == 3 and name in o, o)
    c, o = rel(cid); ok('stops when the approval names nothing', c == 3, o)
    c, o = rel(cid, '--only', name); ok('stops without release notes, and says which', c == 6 and v1 in o, o)
    ok('nothing was recorded by the stops', json.loads(read('package.json'))['version'] == v0 and json.loads(read('changes/%s.json' % cid))['status'] == 'proposed')
    log = read('CHANGELOG.md'); write('CHANGELOG.md', log.replace('\n## ', '\n## %s (2027-01-05)\n\nMotion is 7 ms calmer.\n\n## ' % v1, 1))
    c, o = rel(cid, '--only', name, '--plan'); ok('--plan says what would ship and changes nothing', c == 0 and v1 in o and 'written' in o and json.loads(read('package.json'))['version'] == v0, o)
    css = read('dist/css/tokens.css'); write('dist/css/tokens.css', css + '/* hand edit */')
    c, o = rel(cid, '--only', name); ok('a failing check stops it before any push', c == 4, o)
    ok('and the record goes back to how it was', json.loads(read('package.json'))['version'] == v0 and json.loads(read('changes/%s.json' % cid))['status'] == 'proposed')
    write('dist/css/tokens.css', css)
    write('.git/equal-ds-release.lock', str(os.getpid())); c, o = rel(cid, '--only', name); ok('a second release waits for the first', c == 5 and 'another release' in o, o); os.remove(os.path.join(R, '.git/equal-ds-release.lock'))

    # the site is down: pushed, says so, and the same line finishes it later
    c, o = rel(cid, '--only', name, EQUAL_DS_DEPLOY='exit 1'); ok('a failed deploy says the site is not updated', c == 7 and 'not updated' in o, o)
    c, o = rel(cid, '--only', name); ok('the same line again finishes the rest', c == 0 and 'pushed     already' in o and 'SHIPPED    DS ' + v1 in o, o)
    head = sh('git rev-parse HEAD')[1].strip()
    ok('GitHub has it', sh(['git', 'ls-remote', os.path.join(T, 'remote.git'), 'main'])[1].startswith(head))
    ok('the change is applied, approved and versioned', all(json.loads(read('changes/%s.json' % cid)).get(k) == x for k, x in (('status', 'applied'), ('approvedBy', 'Shubham'), ('version', v1))))
    ok("the plugin's own copy has it", json.load(open(P + '/skills/equal-ds/assets/source.json'))['repo']['version'] == v1)
    ok('everything is in step', rel('--check')[0] == 0, rel('--check')[1])
    c, o = rel(cid, '--only', name); ok('running it once more does nothing', c == 0 and o.count('already') == 3, o)

    # a teammate with the published plugin: the new data arrives by itself, and their scripts use it
    INST = os.path.join(T, 'installed'); mate = dict(HOME=MATE, EQUAL_DS_DATA_URL='file://' + SITE + '/', CLAUDE_PLUGIN_ROOT=INST)
    pj = os.path.join(INST, '.claude-plugin', 'plugin.json'); d = json.load(open(pj)); d['version'] = '3.14.0'; json.dump(d, open(pj, 'w'))
    c, o = sh([sys.executable, INST + '/scripts/ds-update.py', '--now'], T, **mate)
    cur = os.path.join(MATE, '.equal-ds/ds/current'); ok('an installed plugin, older than this one, takes the new data', os.path.exists(cur) and open(cur).read().startswith(v1), o)
    c, o = sh([sys.executable, INST + '/skills/equal-ds/scripts/tokens.py', name], T, **mate)
    want = str(e['items'][0].get('after') or ''); n = re.findall(r'\d+', want)
    ok('and the written motion guide, which quotes the value in a sentence, follows it', '`%s` (%s' % (name, n[-1] if (n := re.findall(r'\d+', str(e['items'][0].get('after') or ''))) else '?') in open(os.path.join(os.path.dirname(cur), open(cur).read().strip(), 'references/foundations/motion.md')).read())
    ok('and answers with the new value', c == 0 and n and n[-1] in o, (want, o))
    print('\n%s' % ('%d failed' % fails if fails else 'All passed'))
finally:
    if '--keep' in sys.argv:
        print(T)
    else:
        shutil.rmtree(T, ignore_errors=True)
sys.exit(1 if fails else 0)
