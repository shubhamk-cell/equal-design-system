#!/usr/bin/env python3
"""Generate this repository from the Figma export. TOKENS.md describes what is written.

    python3 scripts/ingest.py all                       regenerate tokens/, dist/, components/ and STATUS.md from figma/snapshot
    python3 scripts/ingest.py vectors DATE FILE...      decoded icon / illustration exports -> assets/icons, assets/illustrations
    python3 scripts/ingest.py docs DATE DIR [PAGE…]     page screenshots (<doc-id>.png) -> assets/figma/<page>/<section>.png
    python3 scripts/ingest.py layers FILE...            decoded layer exports -> figma/snapshot/layers, assets/figma/images
    python3 scripts/ingest.py manifest                  rewrite MANIFEST.json (every command above does this too)

DATE is the day the icons or screenshots were taken from Figma (YYYY-MM-DD). Python 3.9+, standard library only;
`vectors` and `docs` also use macOS `sips`.
"""
import base64, hashlib, json, os, re, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ingest_core import *  # noqa: E402,F401,F403
from ingest_core import P, ROOT, build_all, dumps, read, slug  # noqa: E402

GENERATED_DIRS = ('tokens', 'dist', 'components', 'assets', 'figma/snapshot')


def write(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(data if isinstance(data, str) else dumps(data))


def do_all():
    out = build_all()
    for top in ('tokens', 'dist'):   # these two folders hold nothing but generated files: drop whatever is no longer generated
        for d, _, files in os.walk(P(top)):
            for f in files:
                if os.path.relpath(os.path.join(d, f), ROOT) not in out:
                    os.remove(os.path.join(d, f))
        for d, dirs, files in os.walk(P(top), topdown=False):
            if not os.listdir(d):
                os.rmdir(d)
    for path, content in out.items():
        write(P(path), content)
    ref = out['dist/tokens.json']
    print('tokens: %d, text styles: %d, elevation styles: %d, files written: %d' % (len(ref['tokens']), len(ref['textStyles']), len(ref['elevation']), len(out)))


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


ICON_FAMILIES = {'Icon': 'messages', 'Icon · iOS': 'ios', 'Icon · Android': 'android'}


def icon_entry(cid, name, size):
    parts = name.split('/')
    fam = ICON_FAMILIES[parts[0]]
    return {'id': cid, 'figmaName': name, 'family': fam, 'name': '/'.join(parts[1:]), 'size': size,
            'file': 'assets/icons/%s/%s.svg' % (fam, '-'.join(slug(x) for x in parts[1:]))}


def illustration_entry(cid, name, setname, w, h):
    base = re.sub(r'^Illustration/', '', setname or name)
    variant = name if setname else None
    return {'id': cid, 'name': base, 'variant': variant, 'width': w, 'height': h,
            'file': 'assets/illustrations/%s%s.svg' % (slug(base), '-' + slug(variant.split('=')[-1]) if variant else '')}


def do_vectors(date, files):
    icons, ills = [], []
    for path in files:
        raw = read(path)
        for cid, name, w, h, setname, svg in raw['items']:
            if raw['page'] == 'Iconography':
                e = icon_entry(cid, name, w)
                write(P(e['file']), svg)
                icons.append(e)
            else:
                e = illustration_entry(cid, name, setname, w, h)
                write(P(e['file']), shrink_images(svg, max(256, 3 * max(w, h))) if 'data:image' in svg else svg)
                ills.append(e)
    write_asset_indexes(icons, ills)
    stamp_assets('vectors', date)
    print('vectors: %d icons, %d illustrations' % (len(icons), len(ills)))


def write_asset_indexes(icons, ills):
    if icons:
        icons = sorted(icons, key=lambda x: (x['family'], x['name']))
        write(P('assets/icons/index.json'), icons)
        # the Equal AI icon set is drawn once per platform under one name
        names = sorted({i['name'] for i in icons if i['family'] in ('ios', 'android')})
        by = {(i['family'], i['name']): i['file'] for i in icons}
        write(P('assets/icons/platform-map.json'), [{'name': n, 'ios': by.get(('ios', n)), 'android': by.get(('android', n))} for n in names])
    if ills:
        write(P('assets/illustrations/index.json'), sorted(ills, key=lambda x: (x['name'], x['variant'] or '')))


def stamp_assets(kind, date):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date or ''):
        raise SystemExit('Give the day the %s were taken from Figma as YYYY-MM-DD' % kind)
    path = P('figma/snapshot/assets.json')
    meta = read(path) if os.path.exists(path) else {}
    meta[kind] = {'takenFromFigmaOn': date}
    write(path, meta)


# ---------------------------------------------------------------------------------------------------------------
# documentation images

def png_size(path):
    with open(path, 'rb') as f:
        head = f.read(24)
    return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')


def do_docs(date, folder, only=()):
    """Cut each section's image out of a screenshot of its documentation frame. With page slugs, only those pages."""
    comp = read(P('components/components.json'))
    unknown = set(only) - {p['slug'] for p in comp['pages']}
    if unknown:
        raise SystemExit('No such page: ' + ', '.join(sorted(unknown)))
    n = 0
    for page in comp['pages']:
        doc = page['documentationFrame']
        if not doc or (only and page['slug'] not in only):
            continue
        src = os.path.join(folder, doc['id'].replace(':', '-') + '.png')
        if not os.path.exists(src):
            raise SystemExit('No screenshot for %s (%s)' % (page['name'], src))
        if png_size(src) != (doc['width'], doc['height']):
            raise SystemExit('%s is %dx%d but the frame is %dx%d: take the screenshot at the frame\'s natural size' % ((src,) + png_size(src) + (doc['width'], doc['height'])))
        outdir = P('assets/figma', page['slug'])
        if os.path.exists(outdir):
            for old in os.listdir(outdir):
                os.remove(os.path.join(outdir, old))
        os.makedirs(outdir, exist_ok=True)
        for s in page['sections']:
            f, img = s['frame'], s['image']
            subprocess.run(['sips', '-c', str(img['height']), str(img['width']), '--cropOffset', str(f['y']), str(f['x']), src, '--out', P(img['file'])], capture_output=True, check=True)
            if png_size(P(img['file'])) != (img['width'], img['height']):
                raise SystemExit('%s came out the wrong size' % img['file'])
            n += 1
    if only:
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', date or ''):
            raise SystemExit('Give the day the images were taken from Figma as YYYY-MM-DD')
        path = P('figma/snapshot/assets.json')
        meta = read(path)
        later = meta['documentationImages'].setdefault('pagesRetakenLater', {})
        for slug in only:
            later[slug] = date
        meta['documentationImages']['pagesRetakenLater'] = dict(sorted(later.items()))
        write(path, meta)
    else:
        stamp_assets('documentationImages', date)
    print('docs: %d images' % n)


def do_layers(files):
    """The layer tree of every documentation section, as figma/scripts/export-layers.js exports it."""
    items, svgs, images, inks, stamp = [], {}, {}, {}, None
    for path in files:
        d = read(path)
        if d['kind'] == 'layers':
            items += d['items']
            stamp = d['exportedAt']
        elif d['kind'] == 'svgs':
            for i, s in enumerate(d['list']):
                svgs[d['start'] + i] = s
        elif d['kind'] == 'images':
            images.update(d['images'])
        elif d['kind'] == 'inks':
            inks.update(d['inks'])
    if not items:
        raise SystemExit('No layer parts given')
    comp = read(P('components/components.json'))
    slug_of = {p['id']: p['slug'] for p in comp['pages']}
    out = P('figma/snapshot/layers')
    if os.path.exists(out):
        for old in os.listdir(out):
            os.remove(os.path.join(out, old))
    pages = {}
    for page_id, section_id, tree in items:
        pages.setdefault(slug_of[page_id], {})[section_id] = tree
    compact = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')) + '\n'
    for s, sections in pages.items():
        write(os.path.join(out, s + '.json'), compact({'exportedAt': stamp, 'sections': sections}))
    write(os.path.join(out, '_svgs.json'), compact({'exportedAt': stamp, 'svgs': [svgs[i] for i in range(len(svgs))]}))
    write(os.path.join(out, '_illustration-inks.json'), compact({'exportedAt': stamp, 'inks': dict(sorted(inks.items()))}))
    img_dir = P('assets/figma/images')
    if os.path.exists(img_dir):
        for old in os.listdir(img_dir):
            os.remove(os.path.join(img_dir, old))
    os.makedirs(img_dir, exist_ok=True)
    for h, b64 in images.items():
        data = base64.b64decode(b64)
        ext = 'png' if data[:8] == b'\x89PNG\r\n\x1a\n' else 'jpg' if data[:2] == b'\xff\xd8' else 'gif' if data[:3] == b'GIF' else 'bin'
        with open(os.path.join(img_dir, '%s.%s' % (h, ext)), 'wb') as f:
            f.write(data)
    print('layers: %d sections on %d pages, %d vector graphics, %d images' % (len(items), len(pages), len(svgs), len(images)))


def manifest():
    files = {}
    for top in GENERATED_DIRS:
        for d, _, names in os.walk(P(top)):
            for x in sorted(names):
                if x == '.DS_Store':
                    continue
                full = os.path.join(d, x)
                with open(full, 'rb') as f:
                    data = f.read()
                files[os.path.relpath(full, ROOT)] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    with open(P('STATUS.md'), 'rb') as f:
        data = f.read()
    files['STATUS.md'] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    return {'files': dict(sorted(files.items()))}


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd == 'all':
        do_all()
    elif cmd == 'vectors':
        do_vectors(sys.argv[2], sys.argv[3:])
    elif cmd == 'docs':
        do_docs(sys.argv[2], sys.argv[3], tuple(sys.argv[4:]))
    elif cmd == 'layers':
        do_layers(sys.argv[2:])
    elif cmd != 'manifest':
        raise SystemExit(__doc__)
    write(P('MANIFEST.json'), manifest())


if __name__ == '__main__':
    main()
