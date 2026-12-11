// Paste _channel.js above this. Exports every icon and illustration component as an SVG string, in parts of about
// 1.2 MB (Figma refuses larger channel images). Decode each part, then run
//   python3 scripts/ingest.py vectors <YYYY-MM-DD> part0.json part1.json ...
const res = [], LIMIT = 1200000;
for (const PAGE of ['Iconography', 'Illustrations']) {
  const p = figma.root.children.find(x => x.name === PAGE); await p.loadAsync();
  const comps = p.findAllWithCriteria({ types: ['COMPONENT'] });
  let out = [], size = 0, part = 0, fail = 0, big = [];
  const flush = async () => { if (!out.length) return; res.push(Object.assign(await emit(JSON.stringify({ page: PAGE, part, items: out }), PAGE.toLowerCase() + '-' + part), { count: out.length })); out = []; size = 0; part++; };
  for (const c of comps) { let svg = ''; try { svg = await c.exportAsync({ format: 'SVG_STRING' }); } catch (e) { fail++; }
    if (svg.length > 1000000) { big.push(c.name + ':' + svg.length); svg = ''; }
    if (size + svg.length > LIMIT) await flush();
    out.push([c.id, c.name, Math.round(c.width), Math.round(c.height), c.parent.type === 'COMPONENT_SET' ? c.parent.name : '', svg]); size += svg.length + 80; }
  await flush(); res.push({ page: PAGE, fail, big });
}
return res;
