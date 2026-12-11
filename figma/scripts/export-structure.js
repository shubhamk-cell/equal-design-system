// Paste _channel.js above this. Read-only apart from the temporary channel rectangle.
// Exports every page: its documentation frame and sections, and every component / component set with its
// variants, properties, description and the variables and styles it is bound to.
const CH = 'zz · export channel (temporary, safe to delete)';
const tsName = Object.fromEntries((await figma.getLocalTextStylesAsync()).map(s => [s.id, s.name]));
const esName = Object.fromEntries((await figma.getLocalEffectStylesAsync()).map(s => [s.id, s.name]));
const short = id => id.replace('VariableID:', '');
function usage(root) {
  const vars = new Set(), ts = new Set(), es = new Set();
  const nodes = [root].concat('findAll' in root ? root.findAll(() => true) : []);
  for (const n of nodes) {
    const bv = n.boundVariables || {};
    for (const k in bv) { const b = bv[k]; if (Array.isArray(b)) b.forEach(x => x && x.id && vars.add(short(x.id))); else if (b && b.id) vars.add(short(b.id)); else if (b && typeof b === 'object') Object.values(b).forEach(x => x && x.id && vars.add(short(x.id))); }
    for (const key of ['fills', 'strokes']) { const ps = n[key]; if (Array.isArray(ps)) for (const p of ps) { const c = p.boundVariables && p.boundVariables.color; if (c) vars.add(short(c.id)); if (p.gradientStops) for (const s of p.gradientStops) { const g = s.boundVariables && s.boundVariables.color; if (g) vars.add(short(g.id)); } } }
    if (n.type === 'TEXT' && typeof n.textStyleId === 'string' && n.textStyleId) ts.add(tsName[n.textStyleId] || n.textStyleId);
    if ('effectStyleId' in n && typeof n.effectStyleId === 'string' && n.effectStyleId) es.add(esName[n.effectStyleId] || n.effectStyleId);
  }
  return { vars: [...vars], textStyles: [...ts], effects: [...es] };
}
const R = n => Math.round(n);
const pages = [];
for (const p of figma.root.children) {
  if (p.name === CH) continue;
  await p.loadAsync();
  const light = /Iconography|Illustrations/.test(p.name);
  const out = { id: p.id, name: p.name, docs: [], components: [] };
  for (const f of p.children) {
    if (f.type !== 'FRAME' || !/^(Doc ·|Cover)/.test(f.name)) continue;
    const doc = { id: f.id, name: f.name, w: R(f.width), h: R(f.height), sections: [] };
    for (const s of f.children) {
      if (!('children' in s)) continue;
      const texts = s.findAllWithCriteria({ types: ['TEXT'] });
      const direct = s.children.filter(c => c.type === 'TEXT').map(c => c.characters);
      const head = s.children[0];
      const headTexts = head && 'findAllWithCriteria' in head ? head.findAllWithCriteria({ types: ['TEXT'] }).map(t => t.characters) : (head && head.type === 'TEXT' ? [head.characters] : []);
      let x1 = 0, y1 = 0; for (const c of s.children) { x1 = Math.max(x1, c.x + c.width); y1 = Math.max(y1, c.y + c.height); }
      const sets = new Set();
      for (const i of s.findAllWithCriteria({ types: ['INSTANCE'] })) { const m = await i.getMainComponentAsync(); if (!m) continue; const owner = m.parent && m.parent.type === 'COMPONENT_SET' ? m.parent : m; if (/^Icon|^Illustration/.test(owner.name)) continue; sets.add(owner.id); }
      doc.sections.push({ id: s.id, name: s.name, x: R(s.x), y: R(s.y), w: R(s.width), h: R(s.height), cw: R(Math.min(s.width, x1)), ch: R(Math.min(s.height, y1)), title: headTexts[0] || s.name, tag: headTexts[1] || '', lead: direct, nText: texts.length, uses: [...sets] });
    }
    out.docs.push(doc);
  }
  const tops = p.findAllWithCriteria({ types: ['COMPONENT_SET', 'COMPONENT'] }).filter(n => n.parent.type !== 'COMPONENT_SET');
  for (const c of tops) {
    const item = { id: c.id, name: c.name, type: c.type === 'COMPONENT_SET' ? 'set' : 'component', desc: c.description || '', w: R(c.width), h: R(c.height) };
    if (!light) {
      try { const defs = c.componentPropertyDefinitions; item.props = Object.fromEntries(Object.entries(defs).map(([k, d]) => [k.replace(/#\d+:\d+$/, ''), { type: d.type, default: d.defaultValue, options: d.variantOptions }])); } catch (e) { item.props = {}; }
      if (c.type === 'COMPONENT_SET') item.variants = c.children.map(v => [v.id, v.name, R(v.width), R(v.height)]);
      Object.assign(item, usage(c));
      const modes = c.explicitVariableModes || {}; if (Object.keys(modes).length) item.modes = modes;
    }
    out.components.push(item);
  }
  pages.push(out);
}
return await emit(JSON.stringify({ file: figma.fileKey, pages }), 'structure');
