// Paste _channel.js above this. Read-only apart from the temporary channel images.
// Exports the layer tree of every documentation section (layout, fills, strokes, text, effects, variable bindings),
// so the website can draw the documentation live from the tokens instead of showing pictures of it.
// Icons and other vector shapes are exported as SVG; illustrations are referenced by their component id.
// For the colour-roles check (scripts/colour_roles.py) each layer also carries its name (n), its Figma type when it
// isn't the usual one for its kind (ty), the component it is an instance or variant of (mc, mi), and, for a layer
// drawn as one SVG, the colour variables bound inside it (bv). See figma/README.md.
// Decode every part, then: python3 scripts/ingest.py layers part0.json part1.json ...
const NAME = 'zz · export channel (temporary, safe to delete)';
const STAMP = new Date().toISOString();
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const AXIS = { 'Product': ['b', { 'Equal AI with Old UI': 'equal-ai', 'Equal AI with Messages+revamp': 'messages' }], 'Color': ['t', { 'Light': 'light', 'Dark': 'dark' }], 'Platform': ['p', { 'iOS': 'ios', 'Android': 'android' }] };
const MODE = {};
for (const c of cols) if (AXIS[c.name]) for (const m of c.modes) MODE[c.id + '|' + m.modeId] = [AXIS[c.name][0], AXIS[c.name][1][m.name]];
const hx = n => Math.round(n * 255).toString(16).padStart(2, '0');
const R2 = n => Math.round(n * 100) / 100, R4 = n => Math.round(n * 10000) / 10000;
const svgs = [], svgIndex = new Map(), images = new Set();
const WEIGHT = { Thin: 100, ExtraLight: 200, Light: 300, Regular: 400, Medium: 500, SemiBold: 600, Bold: 700, ExtraBold: 800, Black: 900 };
function paint(p) {
  if (p.visible === false) return null;
  const a = p.opacity === undefined ? 1 : p.opacity;
  if (p.type === 'SOLID') { const o = { h: hx(p.color.r) + hx(p.color.g) + hx(p.color.b) }; if (a < 1) o.a = R4(a); const b = p.boundVariables && p.boundVariables.color; if (b) o.v = b.id.replace('VariableID:', ''); return o; }
  if (p.type === 'GRADIENT_LINEAR' || p.type === 'GRADIENT_RADIAL') return { g: p.type === 'GRADIENT_LINEAR' ? 'L' : 'R', a: R4(a), t: p.gradientTransform.map(r => r.map(R4)),
    s: p.gradientStops.map(s => [R4(s.position), hx(s.color.r) + hx(s.color.g) + hx(s.color.b), R4(s.color.a), s.boundVariables && s.boundVariables.color ? s.boundVariables.color.id.replace('VariableID:', '') : 0]) };
  if (p.type === 'IMAGE') { images.add(p.imageHash); return { im: p.imageHash, sm: p.scaleMode }; }
  return null;
}
const paints = ps => Array.isArray(ps) ? ps.map(paint).filter(Boolean) : [];
function box(n, o) {
  const f = paints(n.fills); if (f.length) o.f = f;
  const st = paints(n.strokes);
  if (st.length) {
    let w = n.strokeWeight;
    if (typeof w !== 'number') w = [n.strokeTopWeight, n.strokeRightWeight, n.strokeBottomWeight, n.strokeLeftWeight].map(R2); else w = R2(w);
    if (Array.isArray(w) ? w.some(x => x > 0) : w > 0) { o.st = { c: st, w, a: (n.strokeAlign || 'INSIDE')[0] }; if (n.dashPattern && n.dashPattern.length) o.st.d = 1; }
  }
  if ('cornerRadius' in n) { const r = n.cornerRadius; if (typeof r === 'number') { if (r > 0) o.r = R2(r); } else o.r = [n.topLeftRadius, n.topRightRadius, n.bottomRightRadius, n.bottomLeftRadius].map(R2); }
  if (Array.isArray(n.effects)) { const fx = n.effects.filter(e => e.visible !== false).map(e => e.type === 'DROP_SHADOW' || e.type === 'INNER_SHADOW'
    ? { t: e.type === 'DROP_SHADOW' ? 'D' : 'I', x: R2(e.offset.x), y: R2(e.offset.y), r: R2(e.radius), s: R2(e.spread || 0), h: hx(e.color.r) + hx(e.color.g) + hx(e.color.b), a: R4(e.color.a) }
    : { t: e.type === 'LAYER_BLUR' ? 'L' : 'B', r: R2(e.radius) }); if (fx.length) o.fx = fx; }
}
async function svgOf(n) {
  let s = ''; try { s = await n.exportAsync({ format: 'SVG_STRING' }); } catch (e) { s = ''; }
  if (!svgIndex.has(s)) { svgIndex.set(s, svgs.length); svgs.push(s); }
  return svgIndex.get(s);
}
const VEC = new Set(['VECTOR', 'STAR', 'POLYGON', 'BOOLEAN_OPERATION', 'LINE']);
function glyph(n) {   // a small frame made only of shapes: draw it as one picture
  if (!('children' in n) || !n.children.length || n.width > 96 || n.height > 96 || (n.layoutMode && n.layoutMode !== 'NONE')) return false;
  const all = n.findAll(() => true);
  return all.length > 0 && all.every(x => VEC.has(x.type) || x.type === 'ELLIPSE' || x.type === 'RECTANGLE' || x.type === 'GROUP' || x.type === 'FRAME') && all.some(x => VEC.has(x.type));
}
function pageName(n) { let p = n; while (p && p.type !== 'PAGE') p = p.parent; return p ? p.name : ''; }
// the colour variables bound inside a layer drawn as one SVG: [variable, f(ill) or s(troke), layer type, layer name, thickness]
function bound(n, out = []) {
  if (n.visible === false) return out;
  for (const [key, p] of [['fills', 'f'], ['strokes', 's']]) {
    const ps = n[key];
    if (!Array.isArray(ps) || (p === 's' && n.strokeWeight === 0)) continue;
    for (const x of ps) {
      if (x.visible === false) continue;
      const ids = x.boundVariables && x.boundVariables.color ? [x.boundVariables.color.id] : [];
      if (x.gradientStops) for (const s of x.gradientStops) if (s.boundVariables && s.boundVariables.color) ids.push(s.boundVariables.color.id);
      for (const id of ids) out.push([id.replace('VariableID:', ''), p, n.type, n.name, R2(Math.min(n.width, n.height))]);
    }
  }
  if ('children' in n) for (const c of n.children) bound(c, out);
  return out;
}
const USUAL = { F: 'FRAME', S: 'VECTOR' };   // the Figma type a kind usually is; T, R, E and A always are TEXT, RECTANGLE, ELLIPSE and an illustration
function typed(n, o, bv) { if (USUAL[o.k] !== n.type) o.ty = n.type; if (bv && bv.length) o.bv = bv; return o; }
async function enc(n) {
  if (n.visible === false) return null;
  const o = { x: R2(n.x), y: R2(n.y), w: R2(n.width), h: R2(n.height) };
  if (n.type !== 'TEXT' || n.name !== n.characters) o.n = n.name;   // a text layer still named after its text leaves the name out
  if ('opacity' in n && n.opacity < 1) o.o = R4(n.opacity);
  if (n.layoutPositioning === 'ABSOLUTE') o.ab = 1;
  try { if (n.layoutSizingHorizontal && n.layoutSizingHorizontal !== 'FIXED') o.sh = n.layoutSizingHorizontal[0] === 'H' ? 'H' : 'L'; if (n.layoutSizingVertical && n.layoutSizingVertical !== 'FIXED') o.sv = n.layoutSizingVertical[0] === 'H' ? 'H' : 'L'; } catch (e) {}
  const t = n.type;
  if (t === 'INSTANCE' || t === 'COMPONENT') {
    const m = t === 'INSTANCE' ? await n.getMainComponentAsync() : n;
    const set = m && m.parent && m.parent.type === 'COMPONENT_SET' ? m.parent : m;
    const owner = set ? set.name : '';
    if (/^Illustration/.test(owner) && pageName(m) === 'Illustrations') { o.k = 'A'; o.id = m.id; return o; }   // drawn from assets/illustrations
    if (set) { o.mc = owner; o.mi = set.id; }   // the component this layer is an instance or variant of (a variant: its set)
    if (/^Icon/.test(owner)) { o.k = 'S'; o.s = await svgOf(n); return typed(n, o, bound(n)); }
  }
  const rotated = 'rotation' in n && Math.abs(n.rotation) > 0.01;
  if (VEC.has(t) || rotated || glyph(n) || (t === 'ELLIPSE' && n.arcData && (n.arcData.innerRadius > 0 || Math.abs(n.arcData.endingAngle - n.arcData.startingAngle) < 6.28))) {
    if (rotated) { const b = n.absoluteBoundingBox, pb = n.parent.absoluteBoundingBox; if (b && pb) { o.x = R2(b.x - pb.x); o.y = R2(b.y - pb.y); o.w = R2(b.width); o.h = R2(b.height); } }
    o.k = 'S'; o.s = await svgOf(n); return typed(n, o, bound(n));
  }
  if (t === 'TEXT') {
    o.k = 'T'; o.ar = n.textAutoResize[0] === 'W' ? 'W' : n.textAutoResize[0];
    if (n.textAlignHorizontal !== 'LEFT') o.al = n.textAlignHorizontal[0]; if (n.textAlignVertical !== 'TOP') o.av = n.textAlignVertical[0];
    if (n.maxLines) o.ml = n.maxLines; if (n.textTruncation === 'ENDING') o.tt = 1;
    const segs = n.getStyledTextSegments(['fontName', 'fontSize', 'fills', 'textDecoration', 'letterSpacing', 'lineHeight', 'textCase']);
    o.s = segs.map(s => { const q = { t: s.characters, ff: s.fontName.family, fw: WEIGHT[s.fontName.style.replace(' Italic', '').replace('Italic', 'Regular').replace(' ', '')] || 400, fs: R2(s.fontSize) };
      if (/Italic/.test(s.fontName.style)) q.it = 1;
      if (s.lineHeight.unit === 'PIXELS') q.lh = R2(s.lineHeight.value); else if (s.lineHeight.unit === 'PERCENT') q.lp = R2(s.lineHeight.value);
      if (s.letterSpacing.value) q.ls = s.letterSpacing.unit === 'PERCENT' ? R4(s.fontSize * s.letterSpacing.value / 100) : R2(s.letterSpacing.value);
      if (s.textDecoration !== 'NONE') q.td = s.textDecoration[0]; if (s.textCase !== 'ORIGINAL') q.tc = s.textCase[0];
      const f = paints(s.fills); if (f.length) q.f = f[0]; return q; });
    return o;
  }
  box(n, o);
  if (t === 'RECTANGLE' || t === 'ELLIPSE') { o.k = t[0]; return o; }
  o.k = 'F';
  if (n.layoutMode && n.layoutMode !== 'NONE') {
    o.l = n.layoutMode[0]; if (n.itemSpacing) o.g = R2(n.itemSpacing);
    const p = [n.paddingTop, n.paddingRight, n.paddingBottom, n.paddingLeft].map(R2); if (p.some(x => x)) o.p = p;
    if (n.primaryAxisAlignItems !== 'MIN') o.ja = n.primaryAxisAlignItems === 'SPACE_BETWEEN' ? 'B' : n.primaryAxisAlignItems[0] === 'C' ? 'C' : 'E';
    if (n.counterAxisAlignItems !== 'MIN') o.aa = n.counterAxisAlignItems === 'BASELINE' ? 'BL' : n.counterAxisAlignItems[0] === 'C' ? 'C' : 'E';
    if (n.layoutWrap === 'WRAP') { o.wr = 1; if (n.counterAxisSpacing) o.cg = R2(n.counterAxisSpacing); }
  }
  if (n.clipsContent) o.cl = 1;
  const em = n.explicitVariableModes || {}; const m = {}; for (const cid in em) { const x = MODE[cid + '|' + em[cid]]; if (x) m[x[0]] = x[1]; } if (Object.keys(m).length) o.m = m;
  const kids = []; if ('children' in n) for (const c of n.children) { const e = await enc(c); if (e) { if (t === 'GROUP') { e.x = R2(e.x - n.x); e.y = R2(e.y - n.y); } kids.push(e); } }
  if (kids.length) o.c = kids;
  return typed(n, o);
}
const res = []; let part = 0, buf = [], size = 0;
const flush = async () => { if (!buf.length) return; res.push(await emit(JSON.stringify({ kind: 'layers', exportedAt: STAMP, part, items: buf }), 'layers-' + part)); part++; buf = []; size = 0; };
let sections = 0;
for (const p of figma.root.children) {
  if (p.name === NAME) continue;
  await p.loadAsync();
  for (const d of p.children) {
    if (d.type !== 'FRAME' || !/^(Doc ·|Cover)/.test(d.name)) continue;
    const targets = d.name === 'Cover' ? [d] : d.children.filter(s => 'children' in s);
    for (const s of targets) { const tree = await enc(s); if (!tree) continue; const str = JSON.stringify(tree); if (size + str.length > 1000000) await flush(); buf.push([p.id, s.id, tree]); size += str.length; sections++; }
  }
}
await flush();
let sp = 0, start = 0; buf = []; size = 0;
for (let i = 0; i < svgs.length; i++) { if (size + svgs[i].length > 1000000) { res.push(await emit(JSON.stringify({ kind: 'svgs', exportedAt: STAMP, part: sp, start, list: buf }), 'svgs-' + sp)); sp++; start = i; buf = []; size = 0; } buf.push(svgs[i]); size += svgs[i].length; }
if (buf.length) res.push(await emit(JSON.stringify({ kind: 'svgs', exportedAt: STAMP, part: sp, start, list: buf }), 'svgs-' + sp));
const A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
function b64(u) { let s = ''; for (let i = 0; i < u.length; i += 3) { const a = u[i], b = i + 1 < u.length ? u[i + 1] : 0, c = i + 2 < u.length ? u[i + 2] : 0; s += A[a >> 2] + A[((a & 3) << 4) | (b >> 4)] + (i + 1 < u.length ? A[((b & 15) << 2) | (c >> 6)] : '=') + (i + 2 < u.length ? A[c & 63] : '='); } return s; }
// the photos used as fills (outside illustrations), as base64; if they outgrow one part, split them as the layers are split
const imgs = {}; let imgBytes = 0;
for (const hash of images) { try { const b = await figma.getImageByHash(hash).getBytesAsync(); imgBytes += b.length; if (imgBytes < 700000) imgs[hash] = b64(b); } catch (e) {} }
res.push(await emit(JSON.stringify({ kind: 'images', images: imgs }), 'images'));
// line-art illustrations follow a colour variable (they turn white on dark): say which, so the site can draw them in it
const inks = {};
{ const ip = figma.root.children.find(x => x.name === 'Illustrations'); await ip.loadAsync();
  for (const c of ip.findAllWithCriteria({ types: ['COMPONENT'] })) {
    const ids = new Set();
    for (const n of [c].concat(c.findAll(() => true))) for (const key of ['fills', 'strokes']) { const ps = n[key]; if (Array.isArray(ps)) for (const x of ps) { const b = x.visible !== false && x.boundVariables && x.boundVariables.color; if (b) ids.add(b.id.replace('VariableID:', '')); } }
    if (ids.size) inks[c.id] = [...ids];
  } }
res.push(await emit(JSON.stringify({ kind: 'inks', inks }), 'inks'));
return { STAMP, sections, res, svgCount: svgs.length, imageCount: images.size, imagesSent: Object.keys(imgs).length, imgBytes };
