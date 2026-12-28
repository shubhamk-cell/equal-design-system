// Run in the unified DS Figma file through the plugin API, after adding or renaming variables.
// Gives every variable except the palette (Primitives) its token name as the Web code syntax, so Dev Mode shows
// the same name this repository uses: color.bg.surface -> var(--eq-color-bg-surface).
// The iOS and Android code syntax are left alone: they hold the constants in today's app code.
// The rule is the same as css_name() in scripts/ingest_core.py; scripts/check_sync.py fails if the two disagree.
const PREFIX = { 'Product': 'brand', 'Color': 'color', 'Spacing': 'spacing', 'Radius': 'radius', 'Size': 'size', 'Motion': 'motion', 'Typography': 'typography', 'Platform': 'platform', 'Stroke & Opacity': null };
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const colName = Object.fromEntries(cols.map(c => [c.id, c.name]));
const vars = (await figma.variables.getLocalVariablesAsync()).filter(v => !v.name.startsWith('_figma/')); // _figma/… are Figma-only helpers, not tokens
let set = 0, same = 0, skipped = 0; const samples = [];
for (const v of vars) {
  const col = colName[v.variableCollectionId];
  if (!(col in PREFIX)) { skipped++; continue; }
  const parts = (PREFIX[col] ? [PREFIX[col]] : []).concat(v.name.split('/'));
  const words = [];
  for (const p of parts) for (const w of p.replace(/([a-z0-9])([A-Z])/g, '$1 $2').split(/[^A-Za-z0-9]+/)) if (w) words.push(w.toLowerCase());
  const want = 'var(--eq-' + words.join('-') + ')';
  if (v.codeSyntax.WEB === want) { same++; continue; }
  v.setVariableCodeSyntax('WEB', want); set++;
  if (samples.length < 4) samples.push(v.name + ' -> ' + want);
}
return { set, alreadyRight: same, paletteSkipped: skipped, samples };
