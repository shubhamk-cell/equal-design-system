#!/usr/bin/env python3
"""release.py: ship one approved change, from this checkout to every installed plugin, in one command.

The Figma work and the export come first (figma/README.md) and need Claude. Everything after that is here, so an
approval can ship without anyone at the keyboard:

  record → version → checks → commit → push → site and plugin data → live check → the plugin's own copy

  python3 scripts/release.py <change id> --only "Avatar, minus"      # names the approval covers
  python3 scripts/release.py <change id> --only "…" --plan           # says what would ship, changes nothing
  python3 scripts/release.py --check                                 # is what's here what is live and in the plugin?

Safe to run again: every step looks first and skips what is done, so after a failure fix the cause and run the same
line. It stops, with nothing pushed, when: the change holds anything the approval doesn't name (exit 3); something is
removed (exit 3; --removals says the owner approved that too); a check fails (exit 4); main is behind GitHub or another
release is running (exit 5); the release notes for the version are missing (exit 6). After a push it stops with exit 7
when the site or the data isn't live, and says so.
Standard library only.
"""
import argparse, json, os, re, subprocess, sys, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.environ.get('EQUAL_DS_PLUGIN') or os.path.join(os.path.dirname(ROOT), 'equal-ds-plugin')
LIVE = os.environ.get('EQUAL_DS_LIVE') or 'https://equal-design-system.vercel.app/ds-data/latest.json'
DEPLOY = os.environ.get('EQUAL_DS_DEPLOY') or 'sh scripts/deploy_vercel.sh'
ACCOUNT = 'shubhamk-cell'      # the personal account that owns the repository
TRAILER = os.environ.get('EQUAL_DS_TRAILER', '')
LOCK = os.path.join(ROOT, '.git', 'equal-ds-release.lock')


def stop(code, why):
    print('STOPPED: ' + why)
    sys.exit(code)


def run(cmd, code=4, what=None, quiet=True, cwd=ROOT, env=None):
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=quiet, text=True, env=dict(os.environ, **(env or {})))
    if r.returncode:
        stop(code, '%s failed.\n%s' % (what or cmd, ((r.stdout or '') + (r.stderr or ''))[-1800:]))
    return (r.stdout or '').strip()


def git(*args, code=4, auth=False):
    env, pre = {}, []
    if auth and 'github.com' in run(['git', 'remote', 'get-url', 'origin']):
        t = subprocess.run(['gh', 'auth', 'token', '--user', ACCOUNT], capture_output=True, text=True)
        if t.returncode:
            stop(5, 'no GitHub sign-in for %s on this machine (gh auth login).' % ACCOUNT)
        env = {'GH_TOKEN': t.stdout.strip()}
        pre = ['-c', 'credential.helper=', '-c', 'credential.helper=!gh auth git-credential']
    return run(['git'] + pre + list(args), code, 'git ' + args[0], env=env)


def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def put(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


def live():
    try:
        req = urllib.request.Request(LIVE, headers={'User-Agent': 'equal-ds-release', 'Cache-Control': 'no-cache'})
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except Exception as ex:
        return {'error': str(ex)}


def bundled():
    try:
        return json.load(open(os.path.join(PLUGIN, 'skills', 'equal-ds', 'assets', 'source.json')))['repo']
    except (OSError, ValueError, KeyError):
        return {}


def version():
    return json.loads(read('package.json'))['version']


def bumped(v, bump):
    a, b, c = (int(x) for x in v.split('.'))
    return {'major': '%d.0.0' % (a + 1), 'minor': '%d.%d.0' % (a, b + 1), 'patch': '%d.%d.%d' % (a, b, c + 1), 'none': '%d.%d.%d' % (a, b, c + 1)}[bump]


def same(sha, other):
    return bool(sha and other) and (sha.startswith(other) or other.startswith(sha))


def norm(n):
    return re.sub(r'[^a-z0-9]+', ' ', re.sub(r'^(ios|android)/', '', n).lower()).strip()


def outside(e, only):
    """Items the approval doesn't name. A name covers itself and what sits under it: "Avatar" covers "Avatar / Photo"."""
    ok = [norm(x) for x in only if norm(x)]
    return [i for i in e['items'] if not any(norm(i['name']) == o or norm(i['name']).startswith(o + ' ') for o in ok)]


def lock():
    if os.path.exists(LOCK) and time.time() - os.path.getmtime(LOCK) < 3600:
        try:
            os.kill(int(open(LOCK).read().strip()), 0)
            stop(5, 'another release is running. Let it finish.')
        except (ValueError, ProcessLookupError):
            pass
        except PermissionError:
            stop(5, 'another release is running. Let it finish.')
    with open(LOCK, 'w') as f:
        f.write(str(os.getpid()))


def deliver():
    """Push, site, data, plugin: each only when it is behind."""
    head = git('rev-parse', 'HEAD')
    if git('rev-list', '--count', 'origin/main..HEAD') != '0':
        git('push', 'origin', 'HEAD:main', auth=True)
        print('pushed     %s' % head[:7])
    else:
        print('pushed     already')
    l = live()
    if l.get('dsVersion') == version() and same(head, l.get('commit') or ''):
        print('site       already live')
    else:
        run(DEPLOY, 7, 'the site deploy (the repository is pushed; the site and the plugins\' data are not updated)')
        for _ in range(24):
            l = live()
            if l.get('dsVersion') == version() and same(head, l.get('commit') or ''):
                break
            time.sleep(5)
        else:
            stop(7, 'pushed and deployed, but the live data still says %s at %s.' % (l.get('dsVersion'), l.get('commit') or l.get('error')))
        print('site       live, with DS %s for every installed plugin from %s' % (l['dsVersion'], l.get('minPlugin')))
    if not os.path.isdir(PLUGIN):
        print('plugin     not on this machine; installed plugins still take the live data')
        return
    if same(head, bundled().get('commit') or ''):
        print('plugin     its own copy is already DS %s' % version())
        return
    s = os.path.join(PLUGIN, 'skills', 'equal-ds', 'scripts')
    for step in (['sync.py', '--repo', ROOT], ['build.py'], ['validate.py'], ['contrast.py']):
        run([sys.executable, os.path.join(s, step[0])] + step[1:], 7, 'live, but the plugin\'s ' + step[0], cwd=PLUGIN)
    print('plugin     its own copy is DS %s, checks pass' % bundled().get('version'))


def carries(head, c):
    """Does commit c hold the same design system as head? Commits that touch only scripts and docs change nothing people get."""
    if same(head, c or ''):
        return True
    return bool(c) and subprocess.run(['git', '-C', ROOT, 'diff', '--quiet', c, head, '--', 'tokens', 'dist', 'components', 'code', 'assets', 'figma', 'apps', 'changes', 'package.json'],
                                      capture_output=True).returncode == 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('id', nargs='?'); ap.add_argument('--only', default=''); ap.add_argument('--by', default='Shubham')
    ap.add_argument('--plan', action='store_true'); ap.add_argument('--check', action='store_true'); ap.add_argument('--removals', action='store_true')
    a = ap.parse_args()
    if a.check:
        head, l, b = git('rev-parse', 'HEAD'), live(), bundled()
        dirty = git('status', '--porcelain')
        rows = [('repository', version(), head[:7], not dirty), ('GitHub', '', git('rev-parse', 'origin/main')[:7], git('rev-parse', 'origin/main') == head),
                ('live data', l.get('dsVersion') or l.get('error'), (l.get('commit') or '')[:7], carries(head, l.get('commit'))),
                ('plugin copy', b.get('version'), (b.get('commit') or '')[:7], carries(head, b.get('commit')))]
        for n, v, c, good in rows:
            print('%-12s %-8s %-8s %s' % (n, v or '', c, 'ok' if good else 'uncommitted changes' if n == 'repository' else 'behind'))
        sys.exit(0 if all(r[3] for r in rows) else 1)
    if not a.id:
        ap.error('which change? python3 scripts/release.py <change id> --only "…"')
    path = 'changes/%s.json' % a.id
    if not os.path.exists(os.path.join(ROOT, path)):
        stop(5, 'no change %s in changes/.' % a.id)
    e = json.loads(read(path))
    if e['status'] == 'rejected':
        stop(3, 'that change was rejected.')
    names = [x for x in re.split(r'\s*[,;]\s*', a.only) if x]
    if e['status'] != 'applied':
        extra = outside(e, names)
        if extra:
            stop(3, 'more would change than the approval names (--only): ' + ', '.join('%s %s %s' % (i['action'], i['kind'], i['name']) for i in extra[:12]) + '. Ask the owner about these, or take them out.')
        gone = [i for i in e['items'] if i['action'] == 'remove']
        if gone and not a.removals:
            stop(3, 'this removes %s. The owner has to approve a removal in so many words (--removals).' % ', '.join(i['name'] for i in gone[:12]))
        if re.search(r'reason needed', e['reason'], re.I) or not e['reason'].strip():
            stop(6, 'the change has no reason written down.')
        target = bumped(version(), e['bump'])
        if git('branch', '--show-current') != 'main':
            stop(5, 'this checkout is not on main.')
        git('fetch', 'origin', 'main', code=5, auth=True)
        if git('rev-list', '--count', 'HEAD..origin/main') != '0':
            stop(5, 'GitHub has commits this checkout does not. Pull and export again first.')
        notes = re.search(r'^## %s\b.*\n+(.+)' % re.escape(target), read('CHANGELOG.md'), re.M)
        print('ships      DS %s → %s: %s' % (version(), target, ', '.join('%d %s' % (n, k) for k, n in e['summary'].items()) or 'no token, style, component or icon change'))
        if a.plan:
            print('notes      %s' % ('written' if notes else 'missing: add "## %s (date)" to CHANGELOG.md' % target))
            return
        if not notes:
            stop(6, 'CHANGELOG.md has no notes for %s. Add "## %s (%s)" with what changed, in plain words.' % (target, target, time.strftime('%Y-%m-%d')))
        lock()
        try:
            py = [sys.executable, 'scripts/ds_changes.py']
            before = {p: read(p) for p in (path, 'package.json', 'CHANGES.md')}
            try:
                if e['status'] == 'proposed':
                    run(py + ['approve', a.id, '--by', a.by])
                put('package.json', before['package.json'].replace('"version": "%s"' % version(), '"version": "%s"' % target, 1))
                run(py + ['apply', a.id, '--version', target]); run(py + ['render'])
                run([sys.executable, 'scripts/check_sync.py'], 4, 'the checks')
            except BaseException:      # nothing half recorded: the change goes back to how it was
                for p, s in before.items():
                    put(p, s)
                raise
            print('checks     all pass')
            msg = lambda t: ['commit', '-q', '-m', t] + (['-m', TRAILER] if TRAILER else [])
            git('add', '-A'); git(*msg('DS %s: %s' % (target, e['title'])))
            run(py + ['apply', a.id, '--version', target, '--commit', git('rev-parse', '--short', 'HEAD')]); run(py + ['render'])
            git('add', '-A'); git(*msg('Change log: %s applied' % target))
            print('committed  DS %s' % target)
            deliver()
        finally:
            os.path.exists(LOCK) and os.remove(LOCK)
    else:
        if a.plan:
            return print('already recorded as DS %s; a run would push and deploy whatever is behind.' % e.get('version'))
        lock()
        try:
            deliver()
        finally:
            os.path.exists(LOCK) and os.remove(LOCK)
    print('SHIPPED    DS %s' % version())


if __name__ == '__main__':
    main()
