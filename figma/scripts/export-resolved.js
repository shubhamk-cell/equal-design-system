// Paste _channel.js above this. Asks Figma's own resolver for the value of every variable in each product, theme
// and platform mode (8 combinations), so scripts/check_sync.py can prove this repository resolves aliases the same
// way Figma does. Decode into figma/snapshot/resolved-by-figma.json.
const NAME = 'zz · export channel (temporary, safe to delete)';
let page = figma.root.children.find(p => p.name === NAME); if (!page) { page = figma.createPage(); page.name = NAME; }
await figma.setCurrentPageAsync(page);
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const vars = await figma.variables.getLocalVariablesAsync();
const byName = Object.fromEntries(cols.map(c => [c.name, c]));
const mode = (c, n) => c.modes.find(m => m.name === n).modeId;
const hx = n => Math.round(n * 255).toString(16).padStart(2, '0');
const frame = figma.createFrame(); frame.name = 'resolver probe'; frame.resize(10, 10); frame.x = -200;
const out = {};
for (const [pk, pn] of [['core', 'Equal AI (core)'], ['messages', 'Messages (extension)']]) for (const [tk, tn] of [['light', 'Light'], ['dark', 'Dark']]) for (const [lk, ln] of [['ios', 'iOS'], ['android', 'Android']]) {
  frame.setExplicitVariableModeForCollection(byName['Product'], mode(byName['Product'], pn));
  frame.setExplicitVariableModeForCollection(byName['Color'], mode(byName['Color'], tn));
  frame.setExplicitVariableModeForCollection(byName['Platform'], mode(byName['Platform'], ln));
  const m = {};
  for (const v of vars) { let val; try { val = v.resolveForConsumer(frame).value; } catch (e) { val = 'ERR'; }
    m[v.id.replace('VariableID:', '')] = (val && typeof val === 'object' && 'r' in val) ? '#' + hx(val.r) + hx(val.g) + hx(val.b) + hx(val.a === undefined ? 1 : val.a) : val; }
  out[pk + '.' + tk + '.' + lk] = m;
}
frame.remove();
return await emit(JSON.stringify(out), 'resolved');
