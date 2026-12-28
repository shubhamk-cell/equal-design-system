// Paste _channel.js above this. Run in the unified DS Figma file through the plugin API.
// One run exports, with one time stamp: (1) every variable collection, mode, variable, text style and effect style,
// with the exact alpha of every colour; (2) Figma's own resolved value of every variable in each of the 8
// combinations of product, theme and platform; (3) every page: its documentation frame and sections, and every
// component with its properties, variants and the variables and styles it is bound to.
// It changes nothing in the file except adding three images to the temporary channel page. Decode them into
// figma/snapshot/variables.raw.json, resolved-by-figma.json and structure.raw.json, then delete the temporary page.
const NAME = 'zz · export channel (temporary, safe to delete)';
const STAMP = new Date().toISOString();
const res = [];
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const vars = (await figma.variables.getLocalVariablesAsync()).filter(v => !v.name.startsWith('_figma/')); // _figma/… are Figma-only helpers, not tokens
const hx = n => Math.round(n * 255).toString(16).padStart(2, '0');
const r6 = n => Math.round(n * 1e6) / 1e6;
let maxDev = 0;
const isCol = v => v && typeof v === 'object' && 'r' in v;
const val = v => (v && v.type === 'VARIABLE_ALIAS') ? '@' + v.id.replace('VariableID:', '') : isCol(v) ? '#' + hx(v.r) + hx(v.g) + hx(v.b) + hx(v.a === undefined ? 1 : v.a) : v;
const helper = new Set((await figma.variables.getLocalVariablesAsync('STRING')).filter(v => v.name.startsWith('_figma/')).map(v => v.id.replace('VariableID:', '')));
const ci = Object.fromEntries(cols.map((c, i) => [c.id, i]));
const vid = b => b && b.id ? b.id.replace('VariableID:', '') : undefined;
// ---- variables and styles
{
const ts = (await figma.getLocalTextStylesAsync()).map(s => ({ id: s.id, name: s.name, desc: s.description || '', family: s.fontName.family, style: s.fontName.style, size: s.fontSize, lh: s.lineHeight, ls: s.letterSpacing, case: s.textCase, deco: s.textDecoration, bound: Object.fromEntries(Object.entries(s.boundVariables || {}).map(([k, b]) => [k, vid(b)])) }));
const es = (await figma.getLocalEffectStylesAsync()).map(s => ({ id: s.id, name: s.name, desc: s.description || '', effects: s.effects.map(e => ({ type: e.type, color: e.color ? '#' + hx(e.color.r) + hx(e.color.g) + hx(e.color.b) + hx(e.color.a) : undefined, alpha: e.color ? r6(e.color.a) : undefined, x: e.offset && e.offset.x, y: e.offset && e.offset.y, radius: e.radius, spread: e.spread, visible: e.visible !== false, bound: Object.fromEntries(Object.entries(e.boundVariables || {}).map(([k, b]) => [k, vid(b)])) })) }));
const rows = vars.map(v => {
  const alpha = {};
  for (const [m, x] of Object.entries(v.valuesByMode)) if (isCol(x)) { for (const ch of [x.r, x.g, x.b]) maxDev = Math.max(maxDev, Math.abs(ch * 255 - Math.round(ch * 255))); const a = x.a === undefined ? 1 : x.a; if (a < 1) alpha[m] = r6(a); }
  return [v.id.replace('VariableID:', ''), v.name, ci[v.variableCollectionId], v.resolvedType[0], Object.fromEntries(Object.entries(v.valuesByMode).map(([m, x]) => [m, val(x)])), v.scopes.join(','), [v.codeSyntax.iOS || '', v.codeSyntax.ANDROID || '', v.codeSyntax.WEB || ''], v.description || '', v.hiddenFromPublishing ? 1 : 0, alpha];
});
const data = { format: 2, exportedAt: STAMP, file: figma.fileKey, name: figma.root.name, maxRgbDeviation: maxDev,
  collections: cols.map(c => ({ id: c.id.replace('VariableCollectionId:', ''), name: c.name, default: c.defaultModeId, modes: c.modes.map(m => [m.modeId, m.name]) })),
  vars: rows, textStyles: ts, effectStyles: es };
res.push(await emit(JSON.stringify(data), 'variables'));
}
// ---- Figma's own resolved values
{
const page = figma.root.children.find(p => p.name === NAME); await figma.setCurrentPageAsync(page);
const byName = Object.fromEntries(cols.map(c => [c.name, c]));
const mode = (c, n) => c.modes.find(m => m.name === n).modeId;
const frame = figma.createFrame(); frame.name = 'resolver probe'; frame.resize(10, 10); frame.x = -200;
const out = {};
for (const [pk, pn] of [['core', 'Equal AI with Old UI'], ['messages', 'Equal AI with Messages+revamp']]) for (const [tk, tn] of [['light', 'Light'], ['dark', 'Dark']]) for (const [lk, ln] of [['ios', 'iOS'], ['android', 'Android']]) {
  frame.setExplicitVariableModeForCollection(byName['Product'], mode(byName['Product'], pn));
  frame.setExplicitVariableModeForCollection(byName['Color'], mode(byName['Color'], tn));
  frame.setExplicitVariableModeForCollection(byName['Platform'], mode(byName['Platform'], ln));
  const m = {};
  for (const v of vars) { let x; try { x = v.resolveForConsumer(frame).value; } catch (e) { x = 'ERR'; } m[v.id.replace('VariableID:', '')] = val(x); }
  out[pk + '.' + tk + '.' + lk] = m;
}
frame.remove();
res.push(await emit(JSON.stringify({ format: 2, exportedAt: STAMP, file: figma.fileKey, contexts: out }), 'resolved'));
}
// ---- structure
const tsName = Object.fromEntries((await figma.getLocalTextStylesAsync()).map(s => [s.id, s.name]));
const esName = Object.fromEntries((await figma.getLocalEffectStylesAsync()).map(s => [s.id, s.name]));
const short = id => id.replace('VariableID:', '');
function usage(root) {
  const vs = new Set(), ts = new Set(), es = new Set();
  const nodes = [root].concat('findAll' in root ? root.findAll(() => true) : []);
  for (const n of nodes) {
    const bv = n.boundVariables || {};
    for (const k in bv) { const b = bv[k]; if (Array.isArray(b)) b.forEach(x => x && x.id && vs.add(short(x.id))); else if (b && b.id) vs.add(short(b.id)); else if (b && typeof b === 'object') Object.values(b).forEach(x => x && x.id && vs.add(short(x.id))); }
    for (const key of ['fills', 'strokes']) { const ps = n[key]; if (Array.isArray(ps)) for (const p of ps) { const c = p.boundVariables && p.boundVariables.color; if (c) vs.add(short(c.id)); if (p.gradientStops) for (const s of p.gradientStops) { const g = s.boundVariables && s.boundVariables.color; if (g) vs.add(short(g.id)); } } }
    if (n.type === 'TEXT' && typeof n.textStyleId === 'string' && n.textStyleId) ts.add(tsName[n.textStyleId] || n.textStyleId);
    if ('effectStyleId' in n && typeof n.effectStyleId === 'string' && n.effectStyleId) es.add(esName[n.effectStyleId] || n.effectStyleId);
  }
  return { vars: [...vs].filter(x => !helper.has(x)), textStyles: [...ts], effects: [...es] };
}
const R = n => Math.round(n);
const pages = [];
for (const p of figma.root.children) {
  if (p.name === NAME) continue;
  await p.loadAsync();
  const asset = /Iconography|Illustrations/.test(p.name);
  const out = { id: p.id, name: p.name, docs: [], components: [] };
  for (const f of p.children) {
    if (f.type !== 'FRAME' || !/^(Doc ·|Cover)/.test(f.name)) continue;
    const doc = { id: f.id, name: f.name, w: R(f.width), h: R(f.height), sections: [] };
    for (const s of f.children) {
      if (!('children' in s)) continue;
      const direct = s.children.filter(c => c.type === 'TEXT').map(c => c.characters);
      const head = s.children[0];
      const headTexts = head && 'findAllWithCriteria' in head ? head.findAllWithCriteria({ types: ['TEXT'] }).map(t => t.characters) : (head && head.type === 'TEXT' ? [head.characters] : []);
      let x1 = 0, y1 = 0; for (const c of s.children) { x1 = Math.max(x1, c.x + c.width); y1 = Math.max(y1, c.y + c.height); }
      const sets = new Set();
      for (const i of s.findAllWithCriteria({ types: ['INSTANCE'] })) { const m = await i.getMainComponentAsync(); if (!m) continue; const owner = m.parent && m.parent.type === 'COMPONENT_SET' ? m.parent : m; if (/^Icon|^Illustration/.test(owner.name)) continue; sets.add(owner.id); }
      doc.sections.push({ id: s.id, name: s.name, x: R(s.x), y: R(s.y), w: R(s.width), h: R(s.height), cw: R(Math.min(s.width, x1)), ch: R(Math.min(s.height, y1)), title: headTexts[0] || s.name, tag: headTexts[1] || '', lead: direct, uses: [...sets] });
    }
    out.docs.push(doc);
  }
  const tops = p.findAllWithCriteria({ types: ['COMPONENT_SET', 'COMPONENT'] }).filter(n => n.parent.type !== 'COMPONENT_SET');
  for (const c of tops) {
    const item = { id: c.id, name: c.name, type: c.type === 'COMPONENT_SET' ? 'set' : 'component', desc: c.description || '', w: R(c.width), h: R(c.height) };
    if (c.type === 'COMPONENT_SET') item.variants = c.children.map(v => [v.id, v.name, R(v.width), R(v.height)]);
    if (!asset) {
      try { const defs = c.componentPropertyDefinitions; item.props = Object.fromEntries(Object.entries(defs).map(([k, d]) => [k.replace(/#\d+:\d+$/, ''), { type: d.type, default: d.defaultValue, options: d.variantOptions }])); } catch (e) { item.props = {}; }
      Object.assign(item, usage(c));
      const modes = c.explicitVariableModes || {}; if (Object.keys(modes).length) item.modes = modes;
    }
    out.components.push(item);
  }
  pages.push(out);
}
res.push(await emit(JSON.stringify({ format: 2, exportedAt: STAMP, file: figma.fileKey, pages }), 'structure'));
return { STAMP, maxDev, res };
