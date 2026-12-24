#!/usr/bin/env python3
"""change_visuals.py: what each change-log entry looked like before and after, for the website's Change log page.

build_site.py calls build(); nothing here is typed by hand. For every entry in changes/ it works out, from git
history and the entry's own items:

  pictures     the before and after picture of each documentation section that shows a changed component (or is a
               named documentation change) and whose picture differs between the entry's base and its commit.
               Figma draws a section again at every export, and two drawings of the same thing can differ by a few
               stray pixels. So two pictures of the same size are also compared pixel by pixel: a pair no pixel of
               which differs by more than FAINT is left out and counted in a note, and for the others the places
               that differ are recorded, so the page can outline them (unless most of the picture differs).
  tokens       from -> to values per app, theme and platform, identical ones folded together
  text styles  the size, line height, weight and tracking before and after
  icons        the drawing of each icon added or removed

    python3 scripts/change_visuals.py        print what the site would show for each entry; writes nothing

An entry whose commit cannot be read (not landed yet, or a clone without history, as on CI) gets no pictures and a
plain line saying so. Nothing here can fail the build. Standard library only, plus macOS `sips` to read pixels and
to shrink the copied pictures when together they pass the size cap. Without `sips` every pair whose files differ is
shown and nothing is outlined. Pixel results are kept in .tmp/change-pictures.json (ignored by git), keyed by the
two pictures' hashes, so only the first build pays for them.
"""
import hashlib, json, os, re, shutil, struct, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ds_changes  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = 'assets/figma'
CAP_MB = float(os.environ.get('EQUAL_SITE_CHANGE_PICTURES_MB', '25'))   # above this, the copied pictures are shrunk
FAINT = 16     # of 255: a pixel that moved by no more than this in every channel reads as the same to the eye
CELL = 24      # pixels: places that differ are found on a grid of this size and joined when they touch
SMALLEST = 0.35   # a copied picture is never shrunk below this share of its width
MOST = 0.25    # when the places that differ cover more than this share of a picture, outlining them points at nothing
BRANDS = (('equal-ai', 'Equal AI'), ('messages', 'Messages'))
THEMES = (('light', 'Light'), ('dark', 'Dark'))
PLATFORMS = (('ios', 'iOS'), ('android', 'Android'))
WEIGHT = {100: 'Thin', 200: 'ExtraLight', 300: 'Light', 400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold', 800: 'ExtraBold', 900: 'Black'}
ICON_FAMILY = {'messages': 'Messages', 'ios': 'Equal AI · iOS', 'android': 'Equal AI · Android'}
PNG = b'\x89PNG\r\n\x1a\n'


# --- git, read only ---------------------------------------------------------------------------------------------------

class History:
    """Reads commits of this repository. Every method answers None when git, the commit or the file is not there."""

    def __init__(self, root=ROOT):
        self.root, self._json, self._tree, self._sha, self._blob = root, {}, {}, {}, {}

    def git(self, *args):
        try:
            run = subprocess.run(('git', '-C', self.root) + args, capture_output=True)
        except OSError:
            return None
        return run.stdout if run.returncode == 0 else None

    def commit(self, ref):
        """The full hash of a commit, or None."""
        if not ref or not re.fullmatch(r'[\w./^~-]+', ref):
            return None
        if ref not in self._sha:
            out = self.git('rev-parse', '--verify', '--quiet', ref + '^{commit}')
            self._sha[ref] = out.decode().strip() if out else None
        return self._sha[ref]

    def is_ancestor(self, old, new):
        return old != new and self.git('merge-base', '--is-ancestor', old, new) is not None

    def between(self, old, new):
        """The commits after `old` up to and including `new`, newest first, along the first parent."""
        out = self.git('rev-list', '--first-parent', '%s..%s' % (old, new))
        return out.decode().split() if out else []

    def read(self, sha, path):
        return self.git('show', '%s:%s' % (sha, path))

    def json(self, sha, path):
        key = (sha, path)
        if key not in self._json:
            raw = self.read(sha, path)
            try:
                self._json[key] = json.loads(raw) if raw else None
            except ValueError:
                self._json[key] = None
        return self._json[key]

    def pictures(self, sha):
        """{path: blob hash} of every documentation picture in a commit."""
        if sha not in self._tree:
            out, tree = self.git('ls-tree', '-r', sha, DOCS), {}
            for line in (out or b'').decode().splitlines():
                meta, path = line.split('\t', 1)
                tree[path] = meta.split()[2]
            self._tree[sha] = tree
        return self._tree[sha]

    def blob(self, blob):
        if blob not in self._blob:
            self._blob[blob] = self.git('cat-file', 'blob', blob)
        return self._blob[blob]


def blob_hash(data):
    """The hash git gives these bytes, so a file on disk can be matched with a file in history."""
    return hashlib.sha1(b'blob %d\x00' % len(data) + data).hexdigest()


def png_size(data):
    if not data or data[:8] != PNG or data[12:16] != b'IHDR':
        return None
    return struct.unpack('>II', data[16:24])


# --- the same picture, or a changed one -------------------------------------------------------------------------------

class Eye:
    """Compares two pictures of the same size pixel by pixel. Answers {'same': True} when no pixel differs by more
    than FAINT, otherwise {'same': False, 'marks': [[x0, y0, x1, y1], ...]}: the boxes that hold what differs.
    Answers None when it cannot look (no sips, or a file it cannot read): the pair then counts as changed."""

    def __init__(self, history, cache=os.path.join(ROOT, '.tmp', 'change-pictures.json')):
        self.history, self.path, self.dirty, self.blind = history, cache, False, {}
        self.rule = 'faint %d, cell %d' % (FAINT, CELL)
        try:
            with open(cache, encoding='utf-8') as f:
                self.known = json.load(f)
        except (OSError, ValueError):
            self.known = {}
        if self.known.get('rule') != self.rule:
            self.known = {'rule': self.rule, 'pairs': {}}

    def save(self):
        if self.dirty:
            try:
                os.makedirs(os.path.dirname(self.path), exist_ok=True)
                with open(self.path, 'w', encoding='utf-8') as f:
                    json.dump(self.known, f, separators=(',', ':'))
            except OSError:
                pass

    def compare(self, a, b):
        key = a + ':' + b
        if key in self.known['pairs']:
            return self.known['pairs'][key]
        if key not in self.blind:
            try:
                seen = self.look(self.history.blob(a), self.history.blob(b))
            except Exception:
                seen = None
            if seen is None:            # not kept in the file: a later build on a machine that can look should look
                self.blind[key] = None
            else:
                self.known['pairs'][key], self.dirty = seen, True
        return self.known['pairs'].get(key)

    @staticmethod
    def pixels(paths):
        """Each PNG as (width, height, rows of 32-bit pixels, top row first), read through a BMP that sips writes."""
        out = []
        for p in paths:
            with open(p[:-4] + '.bmp', 'rb') as f:
                d = f.read()
            start, (w, h), (planes, bits), packing = struct.unpack('<I', d[10:14])[0], struct.unpack('<ii', d[18:26]), struct.unpack('<HH', d[26:30]), struct.unpack('<I', d[30:34])[0]
            if d[:2] != b'BM' or bits != 32 or packing not in (0, 3):
                raise ValueError('not a 32-bit BMP')
            rows = [d[start + y * w * 4:start + (y + 1) * w * 4] for y in range(abs(h))]
            out.append((w, abs(h), rows if h < 0 else rows[::-1]))
        return out

    def look(self, png_a, png_b):
        if not shutil.which('sips') or png_size(png_a) != png_size(png_b) or not png_size(png_a):
            return None
        with tempfile.TemporaryDirectory() as tmp:
            paths = [os.path.join(tmp, n) for n in ('a.png', 'b.png')]
            for p, data in zip(paths, (png_a, png_b)):
                with open(p, 'wb') as f:
                    f.write(data)
            if subprocess.run(['sips', '-s', 'format', 'bmp'] + paths + ['--out', tmp], capture_output=True).returncode:
                return None
            (w, h, rows_a), (_, _, rows_b) = self.pixels(paths)
        cells = set()
        for y in range(h):
            ra, rb = rows_a[y], rows_b[y]
            if ra == rb:
                continue
            pa, pb = memoryview(ra).cast('I'), memoryview(rb).cast('I')
            for x in range(w):
                if pa[x] != pb[x]:
                    i = x * 4
                    if max(abs(ra[i] - rb[i]), abs(ra[i + 1] - rb[i + 1]), abs(ra[i + 2] - rb[i + 2]), abs(ra[i + 3] - rb[i + 3])) > FAINT:
                        cells.add((x // CELL, y // CELL))
        if not cells:
            return {'same': True}
        # join the grid cells that touch (corners count) into boxes
        boxes = []
        while cells:
            todo, x0, y0, x1, y1 = [cells.pop()], 1e9, 1e9, -1, -1
            while todo:
                cx, cy = todo.pop()
                x0, y0, x1, y1 = min(x0, cx), min(y0, cy), max(x1, cx), max(y1, cy)
                for n in ((cx + dx, cy + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)):
                    if n in cells:
                        cells.remove(n)
                        todo.append(n)
            boxes.append([x0 * CELL, y0 * CELL, min(w, (x1 + 1) * CELL), min(h, (y1 + 1) * CELL)])
        return {'same': False, 'marks': join_boxes(boxes)}


def join_boxes(boxes):
    """Boxes that overlap become one, so nothing is outlined twice."""
    boxes, merged = sorted(boxes), True
    while merged:
        merged = False
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, b = boxes[i], boxes[j]
                if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                    boxes[i] = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
                    del boxes[j]
                    merged = True
                    break
            if merged:
                break
    return sorted(boxes, key=lambda r: (r[1], r[0]))


# --- which two commits an entry compares ------------------------------------------------------------------------------

def resolve(entry, history, entry_commits):
    """(before, after, None) as full commit hashes, or (None, None, why not).

    after   the entry's `commit`: the commit that holds the change.
    before  the entry's `base` when it names a commit that came before `commit`. A `base` that is a branch name
            (`main` in the December 23 entries) has moved on since the entry was drafted and now points at or past
            the change, so it says nothing about the state before it; the same holds for a `base` that is missing or
            is not an ancestor of `commit`. In those cases the first parent of `commit` is used: the repository as it
            was just before the change landed.
            Last, when the commit of another entry lies between that base and `commit` (the entry was drafted
            before the other one landed), the newest such commit becomes the base, so each entry shows only its own
            change and not its neighbour's.
    """
    if not entry.get('commit'):
        return None, None, {'applied': 'no commit is recorded for it', 'rejected': 'it was rejected, so nothing changed'}.get(
            entry.get('status'), 'it has not landed in the repository yet')
    after = history.commit(entry['commit'])
    if not after:
        return None, None, 'this copy of the repository does not hold its history'
    base = entry.get('base') or ''
    before = history.commit(base) if re.fullmatch(r'[0-9a-f]{7,40}', base) else None
    if not before or not history.is_ancestor(before, after):
        before = history.commit(after + '^')
    if not before:
        return None, None, 'this copy of the repository does not hold its history'
    for sha in history.between(before, after)[1:]:
        if sha in entry_commits:
            before = sha
            break
    return before, after, None


# --- pictures ---------------------------------------------------------------------------------------------------------

def sections_at(history, sha):
    """{section id: section} of a commit, each with its page and the names of the components it shows."""
    doc = history.json(sha, 'components/components.json') or {}
    pages = doc.get('pages') or []
    name_of = {c.get('id'): c.get('name') for p in pages for c in p.get('components') or []}
    out = {}
    for p in pages:
        titles = {s.get('title') for s in p.get('sections') or []}
        for s in p.get('sections') or []:
            image = s.get('image') or {}
            if not s.get('id') or not image.get('file'):
                continue
            out[s['id']] = {'id': s['id'], 'title': s.get('title') or '', 'page': p.get('name') or '', 'slug': p.get('slug') or '', 'file': image['file'],
                            'shows': [name_of[c] for c in s.get('usesComponents') or [] if name_of.get(c)], 'pageTitles': titles}
    return out


class Pictures:
    """Copies pictures out of history into the site, once per distinct picture."""

    def __init__(self, history, out_dir):
        self.history, self.out, self.url, self.size, self.written = history, out_dir, {}, {}, []
        # a picture that is still current is already on the site, in assets/figma
        for d, _, files in os.walk(os.path.join(ROOT, DOCS)):
            for name in files:
                if name.endswith('.png'):
                    with open(os.path.join(d, name), 'rb') as f:
                        data = f.read()
                    key = blob_hash(data)
                    self.url[key] = os.path.relpath(os.path.join(d, name), ROOT).replace(os.sep, '/')
                    self.size[key] = png_size(data)

    def place(self, blob, entry_id, side, path):
        """The site address and pixel size of a picture, copying it into changes/<entry>/<side>/ if it is not there yet."""
        if blob not in self.url:
            data = self.history.blob(blob)
            if not png_size(data):
                return None
            rel = 'changes/%s/%s/%s' % (entry_id, side, path[len(DOCS) + 1:])
            if self.out:
                full = os.path.join(self.out, rel)
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, 'wb') as f:
                    f.write(data)
            self.url[blob], self.size[blob] = rel, png_size(data)
            self.written.append({'rel': rel, 'bytes': len(data), 'refs': [], 'blob': blob})
        pic = {'src': self.url[blob], 'w': self.size[blob][0], 'h': self.size[blob][1]}
        for w in self.written:
            if w['rel'] == pic['src']:
                w['refs'].append(pic)
        return pic

    def added(self):
        return sum(w['bytes'] for w in self.written)

    def shrink_to_cap(self):
        """Over the cap, make every copied picture smaller (never drop one). Returns a line for the build output."""
        first = total = self.added()
        if not self.out or total <= CAP_MB * 1e6:
            return None
        if not shutil.which('sips'):
            return 'change log pictures: %.1f MB is over the %.0f MB cap; not shrunk (sips is not on this machine)' % (total / 1e6, CAP_MB)
        scale = 1.0
        while total > CAP_MB * 1e6 and scale > SMALLEST:
            # a PNG's bytes fall more slowly than its area, so one pass is rarely enough: go again from what it gave
            scale = max(SMALLEST, scale * min(0.9, (CAP_MB * 1e6 / total) ** 0.5 * 0.95))
            for w in self.written:
                full, data = os.path.join(self.out, w['rel']), self.history.blob(w['blob'])
                with open(full, 'wb') as f:         # always from the picture as exported, never from a shrunk copy
                    f.write(data)
                width = png_size(data)[0]
                if subprocess.run(['sips', '--resampleWidth', str(max(1, int(width * scale))), full], capture_output=True).returncode:
                    continue
                with open(full, 'rb') as f:
                    small = f.read()
                if png_size(small):
                    w['bytes'] = len(small)
                    for pic in w['refs']:   # w and h stay the exported size (the layout and the slider go by them); fw and fh are the file's
                        pic['fw'], pic['fh'] = png_size(small)
            total = self.added()
        return 'change log pictures: %.1f MB was over the %.0f MB cap; copies shrunk to %d%% of their width, now %.1f MB%s' % (
            first / 1e6, CAP_MB, round(scale * 100), total / 1e6, '' if total <= CAP_MB * 1e6 else ' (the smallest allowed, still over the cap)')


def section_pairs(entry, before, after, history, pictures, current, eye):
    """(the sections this entry changed, each with its before and after picture; how many more were only drawn again)."""
    names = {i['name'] for i in entry['items'] if i.get('kind') == 'component'}
    docs = [(i.get('page'), i['name']) for i in entry['items'] if i.get('kind') == 'documentation']
    old, new = sections_at(history, before), sections_at(history, after)
    old_pics, new_pics = history.pictures(before), history.pictures(after)

    def why(s):
        """Why a section belongs to this entry: the changed components it shows, or the documentation change it is."""
        if not s:
            return []
        shown = [n for n in s['shows'] if n in names]
        for page, title in docs:
            if page in (None, s['page']) and title == s['title']:
                shown.append('documentation')
            # a documentation change described in words (not by a section's title) counts for every section of its page
            elif page == s['page'] and not any(title in x['pageTitles'] for x in (old.get(s['id']), new.get(s['id'])) if x):
                shown.append('documentation')
        return shown

    out, redrawn = [], 0
    for sid in list(dict.fromkeys(list(new) + list(old))):
        b, a = old.get(sid), new.get(sid)
        shown = list(dict.fromkeys(why(a) + why(b)))
        b_blob, a_blob = (old_pics.get(b['file']) if b else None), (new_pics.get(a['file']) if a else None)
        if not shown or b_blob == a_blob:     # not part of this change, or the two pictures are the same bytes
            continue
        seen = eye.compare(b_blob, a_blob) if b_blob and a_blob else None
        if seen and seen['same']:             # drawn again at this export, with nothing the eye can tell apart
            redrawn += 1
            continue
        s = a or b
        row = {'id': sid, 'title': s['title'], 'page': s['page'], 'state': 'changed' if b_blob and a_blob else 'removed' if b_blob else 'new',
               'shows': [n for n in shown if n != 'documentation'], 'documentation': 'documentation' in shown,
               'before': pictures.place(b_blob, entry['id'], 'before', b['file']) if b_blob else None,
               'after': pictures.place(a_blob, entry['id'], 'after', a['file']) if a_blob else None}
        if not row['before'] and not row['after']:
            continue
        if seen and seen.get('marks'):
            w, h = row['after']['w'], row['after']['h']
            if sum((x1 - x0) * (y1 - y0) for x0, y0, x1, y1 in seen['marks']) <= MOST * w * h:
                row['marks'] = seen['marks']
        if sid in current:                    # the section is still on the site: the page can link to it
            row['slug'] = current[sid]
        out.append(row)
    order = {s: n for n, s in enumerate(list(new) + [k for k in old if k not in new])}
    return sorted(out, key=lambda r: order[r['id']]), redrawn


# --- tokens -----------------------------------------------------------------------------------------------------------

def fold(cells):
    """{(brand, theme, platform): value} with equal neighbours merged: first the two platforms, then the two apps,
    then the two themes. A merged axis is None in the key."""
    for axis, options in ((2, PLATFORMS), (0, BRANDS), (1, THEMES)):
        groups = {}
        for key, v in cells.items():
            groups.setdefault(key[:axis] + (None,) + key[axis + 1:], {})[key[axis]] = v
        cells = {}
        for rest, by in groups.items():
            if len(by) == len(options) and len({json.dumps(v, sort_keys=True) for v in by.values()}) == 1:
                cells[rest] = next(iter(by.values()))
            else:
                for opt, v in by.items():
                    cells[rest[:axis] + (opt,) + rest[axis + 1:]] = v
    rank = lambda axis, v: 0 if v is None else 1 + [o[0] for o in axis].index(v)
    return sorted(cells.items(), key=lambda kv: (rank(BRANDS, kv[0][0]), rank(THEMES, kv[0][1]), rank(PLATFORMS, kv[0][2])))


def label(key):
    parts = [dict(axis)[v] for axis, v in zip((BRANDS, THEMES, PLATFORMS), key) if v is not None]
    return ' · '.join(parts) or 'Everywhere'


def by_context(values):
    """An entry's {context: text} (where `*` stands for every context) as {(brand, theme, platform): text}."""
    values = values or {}
    out = {}
    for b, _ in BRANDS:
        for t, _ in THEMES:
            for p, _ in PLATFORMS:
                v = values.get('%s.%s.%s' % (b, t, p))
                if v is None:       # an entry writes None where one side has a single value for every context
                    v = values.get('*')
                if v is not None:
                    out[(b, t, p)] = v
    return out


def shown_value(text, tok, platform):
    """A recorded value ('#111111', '#000000 @0.43', '48px', '600') as what the page draws: text, and a colour or number."""
    m = re.fullmatch(r'(#[0-9A-Fa-f]{6})(?: @([\d.]+))?', text)
    if m:
        alpha = float(m.group(2)) if m.group(2) else 1
        return {'hex': m.group(1).upper(), 'alpha': alpha, 'text': m.group(1).upper() + ('' if alpha == 1 else ' at %g%%' % round(alpha * 100, 2))}
    typ = (tok or {}).get('type')
    m = re.fullmatch(r'(-?[\d.]+)(px|ms|s)', text)
    if m:
        n, unit = float(m.group(1)), m.group(2)
        units = (tok or {}).get('units')
        if unit == 'px' and units:
            unit = units.get(platform) if platform else ' · '.join(dict.fromkeys(units.get(p) for p, _ in PLATFORMS))
        return {'n': n, 'text': '%g %s' % (n, unit)}
    if re.fullmatch(r'-?[\d.]+', text):
        n = float(text)
        if (tok or {}).get('shownAsPercent'):
            return {'n': n, 'text': '%g%%' % round(n * 100, 2)}
        if typ == 'fontWeight':
            return {'n': n, 'text': ('%g %s' % (n, WEIGHT.get(int(n), ''))).strip()}
        return {'n': n, 'text': '%g' % n}
    try:
        v = json.loads(text)
        return {'text': v if isinstance(v, str) else ('Yes' if v is True else 'No' if v is False else text)}
    except ValueError:
        return {'text': text}


def drawing(name, tok, rows):
    """How a token's values are drawn beside the numbers, or None for numbers only. Follows the token pages of the site."""
    vals = [v for r in rows for v in (r['from'], r['to']) if v]
    if vals and all('hex' in v for v in vals):
        return 'colour'
    if not vals or not all('n' in v for v in vals):
        return None
    group = name.split('.')[0]
    if (tok or {}).get('shownAsPercent'):
        return 'opacity'
    if (tok or {}).get('type') != 'dimension':
        return None
    if group == 'radius':
        return 'radius'
    if group == 'stroke':
        return 'rule'
    if group in ('spacing', 'size') or 'padding' in name:
        return 'bar'
    return None


def token_rows(entry, before, after, history, current):
    tok_old = {t['name']: t for t in ((history.json(before, 'dist/tokens.json') if before else None) or {}).get('tokens', [])}
    tok_new = {t['name']: t for t in ((history.json(after, 'dist/tokens.json') if after else None) or {}).get('tokens', [])}
    out = []
    for i in entry['items']:
        if i.get('kind') != 'token' or i.get('action') not in ('add', 'change', 'remove', 'deprecate'):
            continue
        tok = tok_new.get(i['name']) or tok_old.get(i['name']) or current.get(i['name'])
        if not tok and any(str(v).endswith('px') for side in ('before', 'after') for v in (i.get(side) or {}).values()):
            tok = {'type': 'dimension'}     # a token no export holds yet, as in a proposal: its value says what it is
        b, a = by_context(i.get('before')), by_context(i.get('after'))
        if i['action'] == 'deprecate':    # the entry records no value for a retired token: read the one it had when it was retired
            if not tok:
                continue
            b, a = by_context(ds_changes.compact(tok.get('resolved'))), {}
        cells = {k: [b.get(k), a.get(k)] for k in list(b) + list(a) if b.get(k) != a.get(k)}
        rows = []
        for key, (old, new) in fold(cells):
            rows.append({'label': label(key), 'theme': key[1], 'from': shown_value(old, tok, key[2]) if old is not None else None,
                         'to': shown_value(new, tok, key[2]) if new is not None else None})
        if rows:
            out.append({'name': i['name'], 'action': i['action'], 'draw': drawing(i['name'], tok, rows), 'rows': rows})
    return out


# --- text styles and icons --------------------------------------------------------------------------------------------

def style_cells(style):
    """{(brand, None, platform): values} of a text style; a few styles differ by app."""
    out = {}
    for b, _ in BRANDS:
        for p, _ in PLATFORMS:
            m = ((style.get('brands') or {}).get(b) or {}).get(p) or (style.get('platforms') or {}).get(p)
            if m:
                out[(b, None, p)] = {k: m.get(k) for k in ('fontFamily', 'fontSize', 'lineHeight', 'fontWeight', 'letterSpacing', 'italic')}
    return out


def shown_style(m, platform):
    if not m:
        return None
    ls = m.get('letterSpacing') or {}
    unit = {'ios': 'pt', 'android': 'sp'}.get(platform, 'pt · sp')
    text = '%g/%g %s · %s%s' % (m['fontSize'], m['lineHeight'], unit, WEIGHT.get(m['fontWeight'], m['fontWeight']), ' Italic' if m.get('italic') else '')
    if ls.get('value'):
        text += ' · tracking %g%s' % (ls['value'], '%' if ls.get('unit') == 'percent' else ' px')
    spacing = '%gem' % (ls['value'] / 100) if ls.get('unit') == 'percent' else '%gpx' % (ls.get('value') or 0)
    css = 'font-family:"%s",var(--font);font-size:%gpx;line-height:%gpx;font-weight:%s;letter-spacing:%s%s' % (
        m['fontFamily'], m['fontSize'], m['lineHeight'], m['fontWeight'], spacing, ';font-style:italic' if m.get('italic') else '')
    return {'text': text, 'css': css}


def text_style_rows(entry, before, after, history):
    if not (before and after):
        return []
    old = {s['name']: s for s in (history.json(before, 'dist/tokens.json') or {}).get('textStyles', [])}
    new = {s['name']: s for s in (history.json(after, 'dist/tokens.json') or {}).get('textStyles', [])}
    out = []
    for i in entry['items']:
        if i.get('kind') != 'text-style' or i.get('action') not in ('add', 'change', 'remove'):
            continue
        b, a = style_cells(old.get(i['name']) or {}), style_cells(new.get(i['name']) or {})
        cells = {k: [b.get(k), a.get(k)] for k in list(b) + list(a) if b.get(k) != a.get(k)}
        try:
            rows = [{'label': label(k), 'from': shown_style(o, k[2]), 'to': shown_style(n, k[2])} for k, (o, n) in fold(cells)]
        except (KeyError, TypeError):
            rows = []
        if rows:
            out.append({'name': i['name'], 'action': i['action'], 'rows': rows})
    return out


def icon_rows(entry, before, after, history, mono):
    out = []
    for i in entry['items']:
        if i.get('kind') != 'icon' or i.get('action') not in ('add', 'remove') or '/' not in i['name']:
            continue
        sha = after if i['action'] == 'add' else before
        family, name = i['name'].split('/', 1)
        found = [x for x in (history.json(sha, 'assets/icons/index.json') if sha else None) or [] if x.get('family') == family and x.get('name') == name]
        svg = history.read(sha, found[0]['file']) if found else None
        if svg and svg.lstrip().startswith(b'<svg'):
            out.append({'name': name, 'family': ICON_FAMILY.get(family, family), 'action': i['action'], 'svg': mono(svg.decode('utf-8'))})
    return out


# --- one entry, every entry -------------------------------------------------------------------------------------------

def count(n, one, many):
    return '%d %s' % (n, one if n == 1 else many)


def visual(entry, history, pictures, entry_commits, current, current_tokens, mono, eye):
    before, after, why_not = resolve(entry, history, entry_commits)
    v, redrawn = {'sections': [], 'tokens': [], 'textStyles': [], 'icons': [], 'notes': [], 'none': None}, 0
    try:
        v['tokens'] = token_rows(entry, before, after, history, current_tokens)
        v['textStyles'] = text_style_rows(entry, before, after, history)
        v['icons'] = icon_rows(entry, before, after, history, mono)
        if after:
            v['sections'], redrawn = section_pairs(entry, before, after, history, pictures, current, eye)
            v['range'] = {'from': before[:7], 'to': after[:7]}
    except Exception as err:    # an old entry in a shape nobody expected: show what there is, never fail the build
        v['error'] = '%s: %s' % (type(err).__name__, err)
    drawn = any(i.get('kind') in ('component', 'documentation') for i in entry['items'])
    words = {k: sum(1 for i in entry['items'] if i.get('kind') == k and i.get('action') == 'describe') for k in ('token', 'component')}
    said = [x for x in (words['token'] and count(words['token'], 'token', 'tokens'), words['component'] and count(words['component'], 'component', 'components')) if x]
    if v['sections'] or v['tokens'] or v['textStyles'] or v['icons']:
        if drawn and not v['sections']:
            v['notes'].append('No picture is available for the components in this change: %s.' % (why_not or 'no documentation picture changed with it'))
        if redrawn:
            v['notes'].append('%s drawn again at this export with no difference the eye can see, so %s not shown.' % (
                count(redrawn, 'more section picture was', 'more section pictures were'), 'it is' if redrawn == 1 else 'they are'))
        if said:
            v['notes'].append('The description of %s changed too. That is wording only, so there is nothing to see.' % ' and '.join(said))
    else:
        only_words = entry['items'] and all(i.get('action') == 'describe' for i in entry['items'])
        v['none'] = 'No picture is available for this change: %s.' % (
            why_not if why_not and drawn else 'it changed wording only, and no documentation picture changed with it' if only_words else
            why_not or 'no documentation picture changed with it')
    return v


def build(out_dir, entries, mono=lambda svg: svg, history=None):
    """{entry id: what the page shows}, and the lines to print. Copies the pictures into out_dir/changes (None: copy nothing)."""
    history = history or History()
    pictures, eye = Pictures(history, out_dir), Eye(history)
    commits = {history.commit(e.get('commit')) for e in entries if e.get('commit')} - {None}
    try:
        with open(os.path.join(ROOT, 'components/components.json'), encoding='utf-8') as f:
            current = {s['id']: p['slug'] for p in json.load(f)['pages'] for s in p['sections']}
    except (OSError, ValueError, KeyError):
        current = {}
    try:
        with open(os.path.join(ROOT, 'dist/tokens.json'), encoding='utf-8') as f:
            current_tokens = {t['name']: t for t in json.load(f)['tokens']}
    except (OSError, ValueError, KeyError):
        current_tokens = {}
    out = {}
    for e in sorted(entries, key=lambda e: (e.get('date', ''), e.get('id', ''))):
        own = history.commit(e.get('commit')) if e.get('commit') else None
        out[e['id']] = visual(e, history, pictures, commits - {own}, current, current_tokens, mono, eye)
    eye.save()
    lines = [pictures.shrink_to_cap()]
    with_pictures = sum(1 for v in out.values() if v['sections'])
    lines.append('change log: %d of %d entries have pictures (%d section views); %d earlier pictures copied, %.1f MB added' % (
        with_pictures, len(out), sum(len(v['sections']) for v in out.values()), len(pictures.written), pictures.added() / 1e6))
    return out, [x for x in lines if x]


def main():
    out, lines = build(None, ds_changes.entries())
    for cid, v in out.items():
        print('%s  %s' % (cid, '%s -> %s' % (v['range']['from'], v['range']['to']) if v.get('range') else 'no commits'))
        for s in v['sections']:
            size = lambda p: '%dx%d' % (p['w'], p['h']) if p else '-'
            print('    %-8s %s / %s  %s -> %s%s' % (s['state'], s['page'], s['title'], size(s['before']), size(s['after']),
                                                 '  %d places outlined' % len(s['marks']) if s.get('marks') else ''))
        for kind in ('tokens', 'textStyles', 'icons'):
            if v[kind]:
                print('    %d %s' % (len(v[kind]), kind))
        for note in v['notes'] + [v['none'], v.get('error')]:
            if note:
                print('    ' + note)
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
