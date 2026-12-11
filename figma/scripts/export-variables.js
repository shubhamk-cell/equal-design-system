// Paste _channel.js above this. Read-only apart from the temporary channel rectangle.
// Exports every variable collection, mode, variable, text style and effect style.
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const vars = await figma.variables.getLocalVariablesAsync();
const hx = n => Math.round(n * 255).toString(16).padStart(2, '0');
const val = v => (v && v.type === 'VARIABLE_ALIAS') ? '@' + v.id.replace('VariableID:', '') : (v && typeof v === 'object' && 'r' in v) ? '#' + hx(v.r) + hx(v.g) + hx(v.b) + hx(v.a === undefined ? 1 : v.a) : v;
const ci = Object.fromEntries(cols.map((c, i) => [c.id, i]));
const vid = b => b && b.id ? b.id.replace('VariableID:', '') : undefined;
const ts = (await figma.getLocalTextStylesAsync()).map(s => ({ id: s.id, name: s.name, desc: s.description || '', family: s.fontName.family, style: s.fontName.style, size: s.fontSize, lh: s.lineHeight, ls: s.letterSpacing, case: s.textCase, deco: s.textDecoration, bound: Object.fromEntries(Object.entries(s.boundVariables || {}).map(([k, b]) => [k, vid(b)])) }));
const es = (await figma.getLocalEffectStylesAsync()).map(s => ({ id: s.id, name: s.name, desc: s.description || '', effects: s.effects.map(e => ({ type: e.type, color: e.color ? '#' + hx(e.color.r) + hx(e.color.g) + hx(e.color.b) + hx(e.color.a) : undefined, x: e.offset && e.offset.x, y: e.offset && e.offset.y, radius: e.radius, spread: e.spread, bound: Object.fromEntries(Object.entries(e.boundVariables || {}).map(([k, b]) => [k, vid(b)])) })) }));
const data = { file: figma.fileKey, name: figma.root.name,
  collections: cols.map(c => ({ id: c.id.replace('VariableCollectionId:', ''), name: c.name, default: c.defaultModeId, modes: c.modes.map(m => [m.modeId, m.name]) })),
  vars: vars.map(v => [v.id.replace('VariableID:', ''), v.name, ci[v.variableCollectionId], v.resolvedType[0], Object.fromEntries(Object.entries(v.valuesByMode).map(([m, x]) => [m, val(x)])), v.scopes.join(','), [v.codeSyntax.iOS || '', v.codeSyntax.ANDROID || '', v.codeSyntax.WEB || ''], v.description || '', v.hiddenFromPublishing ? 1 : 0]),
  textStyles: ts, effectStyles: es };
return await emit(JSON.stringify(data), 'variables');
