// Run in the unified DS Figma file (dgdJ6OjhdqxKsrFwo4qgby) through use_figma. Read-only.
// Returns one fingerprint per non-primitive variable (name + every mode's value resolved through aliases + iOS code
// syntax) and per text style. Compare with baseline.json: a changed or new id is something edited in Figma since the
// baseline; a missing id was deleted. Primitives are covered through the variables that alias them, plus primHash.
const vars = (await figma.variables.getLocalVariablesAsync()).filter(v => !v.name.startsWith('_figma/')); // _figma/… are Figma-only helpers, not tokens
const byId = new Map(vars.map(v=>[v.id,v]));
function h(s){ let x=2166136261; for(let i=0;i<s.length;i++){ x^=s.charCodeAt(i); x=Math.imul(x,16777619);} return (x>>>0).toString(36); }
function res(val,depth){ if(val && val.type==='VARIABLE_ALIAS' && depth<8){ const t=byId.get(val.id); if(!t) return 'missing'; const m=Object.keys(t.valuesByMode)[0]; return res(t.valuesByMode[m],depth+1); }
  if(val && typeof val==='object' && 'r' in val) return [val.r,val.g,val.b,val.a===undefined?1:val.a].map(n=>Math.round(n*255)).join(',');
  return String(val); }
const PRIM='VariableCollectionId:4:2';
const out=[]; let n=0;
for(const v of vars){ if(v.variableCollectionId===PRIM) continue; n++;
  const parts=Object.keys(v.valuesByMode).sort().map(m=>res(v.valuesByMode[m],0));
  out.push(v.id.replace('VariableID:','')+'='+h(v.name+'|'+parts.join('|')+'|'+(v.codeSyntax&&v.codeSyntax.iOS||''))); }
const prim = vars.filter(v=>v.variableCollectionId===PRIM);
const primHash = h(prim.map(v=>v.name+res(Object.values(v.valuesByMode)[0],0)).sort().join(';'));
const styles = await figma.getLocalTextStylesAsync();
const st = styles.map(s=>h(s.name)+'='+h([s.fontName.family,s.fontName.style,s.fontSize,JSON.stringify(s.lineHeight),JSON.stringify(s.letterSpacing)].join('|')));
return {count:n, prims:prim.length, primHash, styleCount:styles.length, vars:out.join(' '), styles:st.join(' ')};
