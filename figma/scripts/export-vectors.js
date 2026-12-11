// Paste _channel.js above this. Read-only apart from the temporary channel rectangle.
// Exports the icons (or, with PAGE = 'Illustrations', the illustrations) as SVG strings.
const PAGE = 'Iconography';
const p = figma.root.children.find(x => x.name === PAGE); await p.loadAsync();
const comps = p.findAllWithCriteria({ types: ['COMPONENT'] });
const out = [];
for (const c of comps) { let svg = ''; try { svg = await c.exportAsync({ format: 'SVG_STRING' }); } catch (e) { svg = ''; } out.push([c.id, c.name, Math.round(c.width), Math.round(c.height), c.parent.type === 'COMPONENT_SET' ? c.parent.name : '', svg]); }
return await emit(JSON.stringify({ page: PAGE, items: out }), PAGE.toLowerCase());
