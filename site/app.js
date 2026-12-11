/* Equal design system site. Everything shown comes from data/*.js, which scripts/build_site.py writes from the Figma snapshot. */
(function () {
  'use strict';
  var T = window.DS_TOKENS, C = window.DS_COMPONENTS, ICONS = window.DS_ICONS || [], ILLS = window.DS_ILLUSTRATIONS || [],
    GUIDES = window.DS_GUIDES || [], PREVIEWS = window.DS_PREVIEWS || [], META = window.DS_META;
  var root = document.documentElement, main = document.getElementById('main'), nav = document.getElementById('nav');

  // ---- small helpers ------------------------------------------------------------------------------------------
  function h(tag, attrs) {
    var el = document.createElement(tag), i, k;
    attrs = attrs || {};
    for (k in attrs) {
      if (attrs[k] == null || attrs[k] === false) continue;
      if (k === 'class') el.className = attrs[k];
      else if (k === 'html') el.innerHTML = attrs[k];
      else if (k === 'text') el.textContent = attrs[k];
      else if (k.slice(0, 2) === 'on') el.addEventListener(k.slice(2), attrs[k]);
      else el.setAttribute(k, attrs[k] === true ? '' : attrs[k]);
    }
    for (i = 2; i < arguments.length; i++) add(el, arguments[i]);
    return el;
  }
  function add(el, kid) {
    if (kid == null || kid === false) return;
    if (Array.isArray(kid)) kid.forEach(function (x) { add(el, x); });
    else el.appendChild(typeof kid === 'string' || typeof kid === 'number' ? document.createTextNode(String(kid)) : kid);
  }
  var store = {
    get: function (k, d) { try { return localStorage.getItem('eqds.' + k) || d; } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem('eqds.' + k, v); } catch (e) { /* private mode */ } }
  };
  var state = { product: store.get('product', 'core'), platform: store.get('platform', 'ios'), target: null };
  var FIGMA = 'https://www.figma.com/design/' + META.figmaFile + '/';
  function figmaLink(id, label) {
    return h('a', { class: 'ext', href: FIGMA + '?node-id=' + String(id).replace(':', '-'), target: '_blank', rel: 'noopener' }, (label || 'Open in Figma') + ' ↗');
  }
  function copy(text, btn) {
    var done = function (ok) { var old = btn.textContent; btn.textContent = ok ? 'Copied' : 'Copy failed'; setTimeout(function () { btn.textContent = old; }, 1400); };
    try { navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); }); } catch (e) { done(false); }
  }
  function num(v) { return typeof v === 'number' ? String(Math.round(v * 1000) / 1000) : String(v); }

  // ---- tokens -------------------------------------------------------------------------------------------------
  var byRef = {}, byId = {};
  T.tokens.forEach(function (t) { byRef[t.collection + '/' + t.name] = t; byId[t.id] = t; });
  function resolved(t, over) {
    if (!t.axes.length) return t.resolved['*'];
    var ctx = { product: state.product, theme: 'light', platform: state.platform }, k;
    for (k in (over || {})) ctx[k] = over[k];
    return t.resolved[t.axes.map(function (a) { return ctx[a]; }).join('.')];
  }
  function cssColor(hex) {
    if (typeof hex !== 'string' || hex[0] !== '#') return 'transparent';
    if (hex.length === 9) return 'rgba(' + parseInt(hex.slice(1, 3), 16) + ',' + parseInt(hex.slice(3, 5), 16) + ',' + parseInt(hex.slice(5, 7), 16) + ',' + (parseInt(hex.slice(7, 9), 16) / 255).toFixed(3) + ')';
    return hex;
  }
  function hexLabel(hex) {
    if (typeof hex !== 'string') return String(hex);
    if (hex.length === 9) return hex.slice(0, 7) + ' · ' + Math.round(parseInt(hex.slice(7, 9), 16) / 2.55) + '%';
    return hex;
  }
  var TOKEN_ROUTE = { 'Color': 'color', 'Spacing': 'spacing-and-layout', 'Radius': 'radius-stroke-and-size', 'Size': 'radius-stroke-and-size', 'Motion': 'elevation-opacity-and-motion',
    'Typography': 'typography', 'Platform': 'platform-ios-and-android', 'Product': 'product-layer', 'Primitives': 'primitives' };
  function tokenRoute(t) {
    if (t.collection === 'Stroke & Opacity') return t.name.indexOf('stroke/') === 0 ? 'radius-stroke-and-size' : 'elevation-opacity-and-motion';
    return TOKEN_ROUTE[t.collection] || 'color';
  }
  function tagEl(text) { return h('span', { class: 'tag' + (/messages/i.test(text) ? ' msg' : '') }, text); }
  function swatch(label, hex) {
    return h('span', { class: 'sw' }, h('em', {}, label), h('i', {}, h('b', { style: 'background:' + cssColor(hex) })), hexLabel(hex));
  }
  function valueCell(t) {
    if (t.type === 'color') {
      return h('div', { class: 'swatches' }, swatch('Light', resolved(t, { theme: 'light' })), swatch('Dark', resolved(t, { theme: 'dark' })));
    }
    var v = resolved(t), box = h('div', { class: 'num' });
    if (t.type !== 'number') { box.appendChild(document.createTextNode(String(v))); return box; }
    var n = Number(v);
    if (t.collection === 'Spacing') add(box, [h('span', { class: 'bar', style: 'width:' + Math.min(n, 200) + 'px' }), num(n)]);
    else if (t.collection === 'Radius') add(box, [h('span', { class: 'box', style: 'border-radius:' + Math.min(n, 20) + 'px' }), n >= 999 ? num(n) + ' (pill)' : num(n)]);
    else if (t.collection === 'Size') add(box, [h('span', { class: 'dot', style: 'width:' + Math.min(n, 56) + 'px;height:' + Math.min(n, 56) + 'px' }), num(n)]);
    else if (t.collection === 'Stroke & Opacity' && t.name.indexOf('stroke/') === 0) add(box, [h('span', { class: 'line', style: 'height:' + Math.max(n, 0.5) + 'px' }), num(n)]);
    else if (t.collection === 'Stroke & Opacity') add(box, [h('span', { class: 'op', style: 'opacity:' + (n > 1 ? n / 100 : n) }), num(n) + (n > 1 ? '%' : '')]);
    else box.appendChild(document.createTextNode(num(n)));
    return box;
  }
  function refChip(ref) {
    var t = byRef[ref];
    if (!t) return h('span', { class: 'chip' }, ref);
    var dot = t.type === 'color' ? h('i', { style: 'background:' + cssColor(resolved(t)) }) : null;
    return h('button', { class: 'chip', type: 'button', title: t.collection + ' / ' + t.name, onclick: function (e) { e.stopPropagation(); go(tokenRoute(t), 't-' + t.id); } }, dot, t.name);
  }
  function detailRow(t, cols) {
    var dl = h('dl');
    function row(k, v) { if (v == null || v === '' || (Array.isArray(v) && !v.length)) return; add(dl, [h('dt', {}, k), h('dd', {}, v)]); }
    Object.keys(t.values).forEach(function (mode) {
      var v = t.values[mode];
      row('In Figma · ' + mode, v && v.ref ? [document.createTextNode('alias of '), refChip(v.ref)] : (t.type === 'color' ? hexLabel(v) : num(v)));
    });
    if (t.axes.length) {
      Object.keys(t.resolved).forEach(function (k) {
        var v = t.resolved[k];
        row('Resolves to · ' + k.replace(/\./g, ' · '), t.type === 'color' ? hexLabel(v) : num(v));
      });
    }
    row('iOS', t.code.ios && h('code', {}, t.code.ios));
    row('Android', t.code.android ? h('code', {}, t.code.android) : (t.collection !== 'Primitives' ? 'no name yet' : null));
    row('CSS', h('code', {}, 'var(' + t.css + ')'));
    row('Applies to', t.scopes.length ? t.scopes.join(', ').toLowerCase().replace(/_/g, ' ') : (t.collection === 'Primitives' ? 'hidden from pickers (use a semantic token)' : null));
    row('Figma variable', [h('code', {}, t.id), ' in ', t.collection]);
    if (t.usedBy) {
      row('Used by', h('div', { class: 'chips' }, t.usedBy.map(function (u) {
        return h('button', { class: 'chip', type: 'button', onclick: function () { go(u[0], 'c-' + compIdByName(u[0], u[1])); } }, u[1]);
      }), t.usedCount > t.usedBy.length ? h('span', { class: 'count' }, '+' + (t.usedCount - t.usedBy.length) + ' more') : null));
    }
    return h('tr', { class: 'detail' }, h('td', { colspan: cols }, dl));
  }
  function compIdByName(slug, name) {
    var p = pageBySlug[slug], c = p && p.components.filter(function (x) { return x.name === name; })[0];
    return c ? c.id : '';
  }
  function tokenTable(tokens) {
    var body = h('tbody');
    tokens.forEach(function (t) {
      var code = state.platform === 'ios' ? t.code.ios : t.code.android;
      var tr = h('tr', { class: 'row', id: 't-' + t.id, tabindex: '0', 'aria-expanded': 'false' },
        h('td', {}, h('div', { class: 'tname' }, t.name), t.tags.length ? h('div', { class: 'tags' }, t.tags.map(tagEl)) : null),
        h('td', {}, valueCell(t)),
        h('td', {}, h('div', { class: 'tcode' }, code || (t.collection === 'Primitives' ? '' : '—'))),
        h('td', { class: 'tdesc' }, t.description.split(' · iOS:')[0]));
      function toggle() {
        var open = tr.getAttribute('aria-expanded') === 'true';
        if (open) { tr.nextSibling.remove(); tr.setAttribute('aria-expanded', 'false'); }
        else { tr.after(detailRow(t, 4)); tr.setAttribute('aria-expanded', 'true'); }
      }
      tr.addEventListener('click', toggle);
      tr.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); toggle(); } });
      body.appendChild(tr);
    });
    return h('div', { class: 'tokens' }, h('div', { class: 'scroll' }, h('table', {},
      h('thead', {}, h('tr', {}, h('th', {}, 'Token'), h('th', {}, 'Value' + (state.product === 'messages' ? ' · Messages' : ' · Equal AI')), h('th', {}, state.platform === 'ios' ? 'iOS name' : 'Android name'), h('th', {}, 'Used for'))),
      body)));
  }
  function groupName(t) {
    var p = t.name.split('/');
    if (p[0] === 'component' && p.length > 2) return 'component / ' + p[1];
    return p.length > 1 ? p[0] : 'other';
  }
  function tokenBlocks(tokens, title, sub) {
    var groups = [], idx = {};
    tokens.forEach(function (t) { var g = groupName(t); if (!(g in idx)) { idx[g] = groups.length; groups.push([g, []]); } groups[idx[g]][1].push(t); });
    var wrap = h('div', { class: 'block' });
    var input = h('input', { type: 'search', placeholder: 'Filter these tokens', 'aria-label': 'Filter ' + title });
    var count = h('span', { class: 'count' });
    var list = h('div', { class: 'block' });
    function draw() {
      var q = input.value.trim().toLowerCase(), shown = 0;
      list.textContent = '';
      groups.forEach(function (g) {
        var rows = g[1].filter(function (t) { return !q || (t.name + ' ' + t.code.ios + ' ' + t.code.android + ' ' + t.description + ' ' + t.tags.join(' ')).toLowerCase().indexOf(q) >= 0; });
        if (!rows.length) return;
        shown += rows.length;
        add(list, [h('h3', {}, g[0]), tokenTable(rows)]);
      });
      count.textContent = shown + ' of ' + tokens.length;
      if (!shown) list.appendChild(h('p', { class: 'sub' }, 'No token matches. Clear the filter to see all ' + tokens.length + '.'));
    }
    input.addEventListener('input', draw);
    add(wrap, [h('h2', {}, title), sub ? h('p', { class: 'sub' }, sub) : null, h('div', { class: 'toolbar' }, input, count), list]);
    draw();
    return wrap;
  }
  function col(name, filter) { return T.tokens.filter(function (t) { return t.collection === name && (!filter || filter(t)); }); }

  // ---- pages from the Figma file ------------------------------------------------------------------------------
  var pageBySlug = {};
  C.pages.forEach(function (p) { pageBySlug[p.slug] = p; });
  function openImage(src, alt) {
    var box = document.getElementById('lightbox'), img = document.getElementById('lightbox-img');
    img.src = src; img.alt = alt; box.hidden = false; document.getElementById('lightbox-close').focus();
  }
  function closeImage() { document.getElementById('lightbox').hidden = true; }
  function sectionBlock(s) {
    var alt = s.title + (s.lead && s.lead.length ? '. ' + s.lead.join(' ') : '');
    return h('section', { class: 'fsec', id: 's-' + s.id },
      h('header', {}, h('h3', {}, s.title), s.tag ? tagEl(s.tag) : null, figmaLink(s.id)),
      s.image ? h('button', { class: 'shot', type: 'button', 'aria-label': 'Open full size: ' + s.title, onclick: function () { openImage(s.image.file, alt); } },
        h('img', { src: s.image.file, width: s.image.w, height: s.image.h, alt: alt, loading: 'lazy' })) : h('p', { class: 'sub' }, (s.lead || []).join(' ')));
  }
  function propsTable(props) {
    var keys = Object.keys(props || {});
    if (!keys.length) return null;
    return h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Property'), h('th', {}, 'Type'), h('th', {}, 'Default'), h('th', {}, 'Options'))),
      h('tbody', {}, keys.map(function (k) {
        var p = props[k];
        return h('tr', {}, h('td', {}, h('code', {}, k)), h('td', {}, p.type.toLowerCase().replace('_', ' ')), h('td', {}, String(p.default)), h('td', {}, (p.options || []).join(' · ')));
      }))));
  }
  function componentBlock(c) {
    var groups = {};
    (c.tokens || []).forEach(function (ref) { var g = ref.split('/')[0]; (groups[g] = groups[g] || []).push(ref); });
    return h('article', { class: 'comp card', id: 'c-' + c.id },
      h('header', {}, h('h3', {}, c.name), h('span', { class: 'tag' }, c.type === 'set' ? (c.variants.length + ' variants') : 'component'),
        (c.modes || []).map(tagEl), figmaLink(c.id)),
      c.description ? h('p', { class: 'desc' }, c.description) : null,
      Object.keys(c.props || {}).length ? [h('h4', {}, 'Properties'), propsTable(c.props)] : null,
      c.variants && c.variants.length ? h('details', {}, h('summary', {}, 'All ' + c.variants.length + ' variants'),
        h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Variant'), h('th', {}, 'Size'), h('th', {}, 'Figma'))),
          h('tbody', {}, c.variants.map(function (v) { return h('tr', {}, h('td', {}, v.name), h('td', {}, v.w + ' × ' + v.h), h('td', {}, figmaLink(v.id, v.id))); }))))) : null,
      Object.keys(groups).length ? [h('h4', {}, 'Tokens it is bound to'), Object.keys(groups).map(function (g) {
        return h('div', { class: 'chips', style: 'align-items:center' }, h('span', { class: 'count', style: 'min-width:92px' }, g), groups[g].map(refChip));
      })] : null,
      (c.textStyles || []).length ? [h('h4', {}, 'Text styles'), h('div', { class: 'chips' }, c.textStyles.map(function (s) { return h('span', { class: 'chip' }, s); }))] : null,
      (c.effects || []).length ? [h('h4', {}, 'Effects'), h('div', { class: 'chips' }, c.effects.map(function (s) { return h('span', { class: 'chip' }, s); }))] : null);
  }
  function pageHead(group, title, lead, figmaId) {
    return h('header', {}, h('p', { class: 'eyebrow' }, group), h('h1', {}, title), lead ? h('p', { class: 'lead' }, lead) : null,
      figmaId ? h('div', { class: 'head-row' }, figmaLink(figmaId, 'Open this page in Figma')) : null);
  }
  function jump(id) { var el = document.getElementById(id); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  function figmaPage(p, native) {
    var page = h('div', { class: 'page' });
    var lead = p.intro && p.intro.length ? p.intro[p.intro.length - 1] : '';
    page.appendChild(pageHead(p.group, p.name, lead, p.id));
    var toc = h('div', { class: 'toc' });
    p.sections.forEach(function (s) { toc.appendChild(h('button', { class: 'chip', type: 'button', onclick: function () { jump('s-' + s.id); } }, s.title)); });
    p.components.forEach(function (c) { toc.appendChild(h('button', { class: 'chip', type: 'button', onclick: function () { jump('c-' + c.id); } }, c.name)); });
    if (toc.children.length > 2) page.appendChild(toc);
    add(page, native || []);
    if (p.sections.length) {
      page.appendChild(h('div', { class: 'block' }, h('h2', {}, native && native.length ? 'As documented in Figma' : 'Documentation'),
        h('p', { class: 'sub' }, 'Rendered from the Figma file. Select an image to see it at full size.'), p.sections.map(sectionBlock)));
    }
    if (p.components.length) {
      page.appendChild(h('div', { class: 'block' }, h('h2', {}, 'Component reference'),
        h('p', { class: 'sub' }, 'Read from each component in the Figma file: its description, properties, variants and the variables it is bound to.'), p.components.map(componentBlock)));
    }
    return page;
  }

  // ---- foundations with live tables ----------------------------------------------------------------------------
  var WEIGHT = { Thin: 100, Light: 300, Regular: 400, Medium: 500, SemiBold: 600, 'Semi Bold': 600, Bold: 700, Italic: 400 };
  function typeBlocks() {
    var groups = {}, order = [];
    T.textStyles.forEach(function (s) { var g = s.name.split('/')[0]; if (!groups[g]) { groups[g] = []; order.push(g); } groups[g].push(s); });
    order.sort(function (a, b) { return (a === 'Role' ? 0 : 1) - (b === 'Role' ? 0 : 1); });
    return order.map(function (g) {
      return h('div', { class: 'block' }, h('h2', {}, g === 'Role' ? 'Text roles' : g),
        h('p', { class: 'sub' }, g === 'Role' ? 'A screen picks a role. Sizes shown are the iOS values; Android values are in the description and on the Platform page.' : 'The platform scale the roles are built from.'),
        h('div', { class: 'card' }, groups[g].map(function (s) {
          var lh = s.lineHeight && s.lineHeight.unit === 'PIXELS' ? num(s.lineHeight.value) + 'px' : 'normal';
          var ls = s.letterSpacing && s.letterSpacing.unit === 'PERCENT' ? (s.letterSpacing.value / 100).toFixed(4) + 'em' : (s.letterSpacing ? s.letterSpacing.value + 'px' : '0');
          var style = 'font-family:"' + s.family + '",var(--font);font-size:' + s.size + 'px;line-height:' + lh + ';font-weight:' + (WEIGHT[s.style.replace(' Italic', '')] || 400) +
            ';letter-spacing:' + ls + (/Italic/.test(s.style) ? ';font-style:italic' : '') + (s['case'] === 'UPPER' ? ';text-transform:uppercase' : '');
          return h('div', { class: 'spec' }, h('div', {}, h('div', { class: 'tname' }, s.name.split('/').slice(1).join('/')), s.tags.length ? h('div', { class: 'tags' }, s.tags.map(tagEl)) : null),
            h('div', { class: 'sample', style: style }, g === 'Role' ? 'Call screening is on' : 'The quick brown fox'),
            h('small', {}, s.family + ' ' + s.style + ' · ' + num(s.size) + '/' + (s.lineHeight.unit === 'PIXELS' ? num(s.lineHeight.value) : 'auto') +
              (s.letterSpacing && s.letterSpacing.value ? ' · tracking ' + num(s.letterSpacing.value) + (s.letterSpacing.unit === 'PERCENT' ? '%' : 'px') : '')),
            s.description ? h('small', { style: 'white-space:pre-line' }, s.description) : null);
        })));
    });
  }
  function effectBlock() {
    return h('div', { class: 'block' }, h('h2', {}, 'Elevation styles'), h('p', { class: 'sub' }, 'The ' + T.effectStyles.length + ' effect styles in the Figma file, drawn with their own values.'),
      h('div', { class: 'grid' }, T.effectStyles.map(function (s) {
        var css = s.effects.map(function (e) { return (e.type === 'INNER_SHADOW' ? 'inset ' : '') + num(e.x || 0) + 'px ' + num(e.y || 0) + 'px ' + num(e.radius || 0) + 'px ' + num(e.spread || 0) + 'px ' + cssColor(e.color); }).join(', ');
        return h('div', { class: 'card', style: 'padding:12px' }, h('div', { class: 'shadow-wrap' }, h('div', { class: 'shadow-tile', style: 'box-shadow:' + css }, s.name.split('/').pop())),
          h('div', { class: 'tcode', style: 'margin-top:10px' }, s.effects.map(function (e) { return 'x ' + num(e.x || 0) + ' · y ' + num(e.y || 0) + ' · blur ' + num(e.radius || 0) + ' · ' + hexLabel(e.color); }).join(' / ')),
          s.description ? h('p', { class: 'sub', style: 'margin:8px 0 0;font-size:13px' }, s.description) : null);
      })));
  }
  var NATIVE = {
    'color': function () { return [tokenBlocks(col('Color'), 'Colour tokens', 'Light and dark values for the product chosen in the top bar. Select a row for its Figma alias, every resolved value and the components that use it.')]; },
    'typography': function () { return typeBlocks().concat([tokenBlocks(col('Typography'), 'Typography variables', 'Families, sizes, line heights and weights behind the text styles.')]); },
    'spacing-and-layout': function () { return [tokenBlocks(col('Spacing'), 'Spacing tokens')]; },
    'radius-stroke-and-size': function () {
      return [tokenBlocks(col('Radius'), 'Radius tokens'), tokenBlocks(col('Stroke & Opacity', function (t) { return t.name.indexOf('stroke/') === 0; }), 'Stroke widths'), tokenBlocks(col('Size'), 'Size tokens')];
    },
    'elevation-opacity-and-motion': function () {
      return [effectBlock(), tokenBlocks(col('Stroke & Opacity', function (t) { return t.name.indexOf('stroke/') !== 0; }), 'Opacity tokens'), tokenBlocks(col('Motion'), 'Motion tokens')];
    },
    'platform-ios-and-android': function () { return [tokenBlocks(col('Platform'), 'Platform tokens', 'Values that differ between iOS and Android. Switch the platform in the top bar to see the other side.')]; }
  };

  // ---- icons and illustrations ---------------------------------------------------------------------------------
  var FAMILY = { messages: 'Messages (Phosphor)', ios: 'Equal AI · iOS', android: 'Equal AI · Android' };
  function iconsBlock() {
    var fam = store.get('iconFamily', 'messages'), q = state.iconQuery || '';
    var seg = h('div', { class: 'seg', role: 'group', 'aria-label': 'Icon family' });
    var input = h('input', { type: 'search', placeholder: 'Find an icon', 'aria-label': 'Find an icon', value: q });
    var count = h('span', { class: 'count' }), grid = h('div', { class: 'icons' }), detail = h('div', { class: 'card icon-detail' });
    function show(ic) {
      detail.textContent = '';
      add(detail, [h('div', { class: 'big', html: ic.svg }), h('div', { class: 'info' }, h('strong', {}, ic.label), h('span', { class: 'tcode' }, ic.name + ' · ' + ic.size + ' px'), h('span', { class: 'tcode' }, ic.file)),
        h('button', { class: 'btn primary', type: 'button', onclick: function (e) { copy(ic.svg, e.currentTarget); } }, 'Copy SVG'),
        h('button', { class: 'btn', type: 'button', onclick: function (e) { copy(ic.name, e.currentTarget); } }, 'Copy name'), figmaLink(ic.id)]);
    }
    function draw() {
      var s = input.value.trim().toLowerCase();
      var list = ICONS.filter(function (i) { return i.family === fam && (!s || i.label.toLowerCase().indexOf(s) >= 0); });
      grid.textContent = '';
      list.forEach(function (ic) {
        var multi = ic.svg.indexOf('currentColor') < 0;
        grid.appendChild(h('button', { type: 'button', class: multi ? 'multi' : '', title: ic.name, onclick: function () { show(ic); } }, h('span', { html: ic.svg, style: 'display:contents' }), h('span', {}, ic.label)));
      });
      count.textContent = list.length + ' icons';
      Array.prototype.forEach.call(seg.children, function (b) { b.setAttribute('aria-pressed', b.dataset.v === fam ? 'true' : 'false'); });
      if (list.length) show(list[0]); else { detail.textContent = 'No icon matches. Clear the search to see the whole family.'; }
    }
    Object.keys(FAMILY).forEach(function (k) {
      var n = ICONS.filter(function (i) { return i.family === k; }).length;
      seg.appendChild(h('button', { type: 'button', 'data-v': k, onclick: function () { fam = k; store.set('iconFamily', k); draw(); } }, FAMILY[k] + ' ' + n));
    });
    input.addEventListener('input', function () { state.iconQuery = input.value; draw(); });
    var block = h('div', { class: 'block' }, h('h2', {}, 'Icon library'), h('p', { class: 'sub' }, 'Every icon component in the Figma file, exported as SVG. The files are in assets/icons in the repository.'),
      h('div', { class: 'toolbar' }, seg, input, count), detail, grid);
    draw();
    return block;
  }
  function illustrationsBlock() {
    return h('div', { class: 'block' }, h('h2', {}, 'Illustration library'), h('p', { class: 'sub' }, ILLS.length + ' illustrations, exported from Figma. The files are in assets/illustrations in the repository.'),
      h('div', { class: 'ills' }, ILLS.map(function (i) {
        return h('figure', {}, h('button', { class: 'art' + (/dark/i.test(i.variant) ? ' dark' : ''), type: 'button', style: 'border:0;cursor:zoom-in', 'aria-label': 'Open ' + i.name, onclick: function () { openImage(i.file, i.name); } },
          h('img', { src: i.file, alt: i.name, loading: 'lazy' })),
          h('figcaption', {}, i.name, h('small', {}, (i.variant ? i.variant + ' · ' : '') + i.w + ' × ' + i.h)));
      })));
  }
  NATIVE.iconography = function () { return [iconsBlock()]; };
  NATIVE.illustrations = function () { return [illustrationsBlock()]; };

  // ---- pages that are not a Figma page -------------------------------------------------------------------------
  function allChecksOk() { return META.checks.every(function (c) { return c.ok; }); }
  function statusPill() { return h('span', { class: 'pill ' + (allChecksOk() ? 'ok' : 'bad') }, allChecksOk() ? 'In step with Figma snapshot of ' + META.snapshot.tokens : 'A sync check is failing'); }
  function overview() {
    var gs = pageBySlug['getting-started'], cover = pageBySlug.cover;
    var n = META.counts;
    var tiles = [[n.tokens, 'variables', 'color'], [n.textStyles, 'text styles', 'typography'], [n.components, 'components', 'buttons'], [n.icons, 'icons', 'iconography'], [n.illustrations, 'illustrations', 'illustrations']];
    var groups = [['Foundations', 'Colour, type, spacing, radius, size, stroke, opacity, elevation and motion, with light and dark values and the name on each platform.', 'color'],
      ['Components', 'Every component page of the Figma file: documentation, properties, variants and the tokens each one is bound to.', 'buttons'],
      ['Guides', 'How surfaces layer, what Messages changes from the core, where each token is used, and the written rules of the Messages build.', 'surfaces-and-layering'],
      ['Figma sync', 'What this site was generated from, the checks that compare Figma, the repository and the app build, and how to bring them back in step.', 'sync']];
    return h('div', { class: 'page' },
      h('header', {}, h('p', { class: 'eyebrow' }, 'Equal'), h('h1', {}, 'Equal design system'),
        h('p', { class: 'lead' }, gs && gs.intro.length ? gs.intro[gs.intro.length - 1] : 'One design system for every Equal app.'),
        h('div', { class: 'head-row' }, statusPill(), h('a', { class: 'ext', href: FIGMA, target: '_blank', rel: 'noopener' }, 'Open the Figma file ↗'))),
      h('div', { class: 'grid' }, tiles.map(function (t) { return h('a', { class: 'tile', href: '#' + t[2] }, h('b', {}, String(t[0])), h('span', {}, t[1])); })),
      cover && cover.cover ? h('button', { class: 'shot', type: 'button', 'aria-label': 'Open the cover at full size', onclick: function () { openImage(cover.cover, 'Cover of the Figma file'); } },
        h('img', { src: cover.cover, alt: 'Cover of the Equal design system Figma file', width: 1600, height: 900 })) : null,
      h('div', { class: 'block' }, h('h2', {}, 'Where things are'),
        h('div', { class: 'grid', style: 'grid-template-columns:repeat(auto-fill,minmax(250px,1fr))' }, groups.map(function (g) { return h('a', { class: 'tile', href: '#' + g[2] }, h('strong', {}, g[0]), h('span', {}, g[1])); }))),
      h('div', { class: 'block' }, h('h2', {}, 'One system, two products'),
        h('p', { class: 'sub' }, 'Equal AI is the core. Equal Messages reads the same tokens and re-values a few through the Product layer. The switch in the top bar shows either product’s values on every token table; the platform switch shows the iOS or the Android name.')),
      h('div', { class: 'block' }, h('h2', {}, 'Use it in code'),
        h('p', { class: 'sub' }, 'The repository holds the same values in the forms code can read.'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('tbody', {},
          [['tokens/tokens.json', 'Every variable with its modes, aliases, resolved values, platform names and description.'],
            ['dist/tokens.css', 'CSS custom properties. Set data-product, data-theme and data-platform on any element to switch values.'],
            ['dist/tokens.<product>.<theme>.json', 'Flat resolved values for one product and theme.'],
            ['dist/native-names.json', 'The iOS and Android name of each token.'],
            ['assets/icons, assets/illustrations', 'SVG files exported from Figma.'],
            ['components/components.json', 'Each component’s properties, variants and token bindings.']].map(function (r) { return h('tr', {}, h('td', {}, h('code', {}, r[0])), h('td', {}, r[1])); })))))));
  }
  function syncPage() {
    var f = META.fingerprint;
    return h('div', { class: 'page' },
      pageHead('Sync', 'Figma sync', 'This site and the token files are generated from an export of the Figma file. Nothing on it is typed by hand, so it can only differ from Figma when Figma has changed since the last export.'),
      h('div', { class: 'grid' },
        h('div', { class: 'tile' }, h('b', {}, META.snapshot.tokens || '—'), h('span', {}, 'variables and styles exported')),
        h('div', { class: 'tile' }, h('b', {}, META.snapshot.structure || '—'), h('span', {}, 'components and documentation exported')),
        h('div', { class: 'tile' }, h('b', {}, String(f.variables + f.primitives)), h('span', {}, 'variables fingerprinted (' + f.primitives + ' primitives, hash ' + f.primHash + ')')),
        h('div', { class: 'tile' }, h('b', {}, META.checks.filter(function (c) { return c.ok; }).length + ' of ' + META.checks.length), h('span', {}, 'checks passing in this build'))),
      h('div', { class: 'block' }, h('h2', {}, 'Checks'), h('p', { class: 'sub' }, 'Run on every build of this site with scripts/check_sync.py.'),
        h('div', { class: 'card' }, META.checks.map(function (c) {
          return h('div', { class: 'check' }, h('div', { class: 'line1' }, h('span', { class: 'pill ' + (c.ok ? 'ok' : 'bad') }, c.ok ? 'Pass' : 'Fail'), h('strong', {}, c.title)),
            h('span', { class: 'count' }, c.detail), c.items.length ? h('ul', {}, c.items.map(function (i) { return h('li', {}, i); })) : null);
        }))),
      h('div', { class: 'block' }, h('h2', {}, 'What is paired with what'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Source'), h('th', {}, 'Holds'), h('th', {}, 'Kept in step by'))), h('tbody', {},
          [['Figma file', 'Variables, styles, components, icons, illustrations and the documentation pages. Where design decisions are made.', 'The export scripts in figma/scripts.'],
            ['This repository', 'The export (figma/snapshot), the token files, component data and assets generated from it, and this site.', 'scripts/ingest.py and scripts/check_sync.py.'],
            ['Messages iOS build', 'The Swift tokens the app ships. A copy of its colour values is in build/messages-ios.', 'The build check above compares each colour with Figma’s Messages mode.']].map(function (r) { return h('tr', {}, h('td', {}, h('strong', {}, r[0])), h('td', {}, r[1]), h('td', {}, r[2])); })))))),
      h('div', { class: 'block' }, h('h2', {}, 'After a change in Figma'),
        h('ol', { class: 'steps' },
          h('li', {}, 'Run figma/scripts/fingerprint.js in the Figma file and save what it returns. ', h('code', {}, 'python3 scripts/check_sync.py --live fingerprint.json'), ' lists each variable that changed, was added or was deleted.'),
          h('li', {}, 'Export again with the scripts in figma/scripts, decode each export with ', h('code', {}, 'scripts/decode_channel.py'), ' into figma/snapshot.'),
          h('li', {}, 'Run ', h('code', {}, 'python3 scripts/ingest.py all'), ' and ', h('code', {}, 'python3 scripts/build_site.py'), '. Commit the result: the diff is the change log.'),
          h('li', {}, 'Apply the changed tokens to the app build, then refresh build/messages-ios so the build check passes.'))),
      h('div', { class: 'block' }, h('h2', {}, 'After a change in the build'),
        h('ol', { class: 'steps' },
          h('li', {}, 'Make the same change in the Figma file in the same round of work: the variable, and any component drawn from it.'),
          h('li', {}, 'Export and rebuild as above. The build check fails until Figma and the build agree.'))),
      h('div', { class: 'block' }, h('h2', {}, 'Variable collections'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Collection'), h('th', {}, 'Variables'), h('th', {}, 'Modes'))),
          h('tbody', {}, META.collections.map(function (c) { return h('tr', {}, h('td', {}, c.name), h('td', {}, String(c.count)), h('td', {}, c.modes.join(' · '))); })))))));
  }
  function guidePage(g) {
    return h('div', { class: 'page' }, pageHead('Guides', g.title, null, null), h('p', { class: 'count' }, 'From ' + g.source + ' in the repository.'), h('div', { class: 'prose', html: g.html }));
  }
  function previewsPage() {
    var current = PREVIEWS.filter(function (p) { return p.name === state.preview; })[0] || PREVIEWS[0];
    var chips = h('div', { class: 'toc' }), holder = h('div', { class: 'block' });
    function show(p) {
      state.preview = p.name;
      holder.textContent = '';
      add(holder, [h('h2', {}, p.name.replace(/([a-z])([A-Z])/g, '$1 $2')), p.subtitle ? h('p', { class: 'sub' }, p.subtitle) : null,
        h('iframe', { class: 'preview-frame', src: p.file, title: p.name + ' preview', style: 'height:' + Math.min(p.height + 24, 2400) + 'px', loading: 'lazy' }),
        p.notes ? h('div', { class: 'prose', html: p.notes }) : null]);
      Array.prototype.forEach.call(chips.children, function (b) { b.style.borderColor = b.textContent === p.name ? 'var(--accent)' : ''; });
    }
    PREVIEWS.forEach(function (p) { chips.appendChild(h('button', { class: 'chip', type: 'button', onclick: function () { show(p); } }, p.name)); });
    var page = h('div', { class: 'page' }, pageHead('Components', 'Messages build previews', 'Components of the Messages iOS app redrawn in HTML from the Swift code, in light and dark, each with its anatomy and rules. These show the build; the component pages show Figma.'), chips, holder);
    if (current) show(current);
    return page;
  }
  function simpleTokenPage(group, title, lead, tokens, heading) {
    return h('div', { class: 'page' }, pageHead(group, title, lead, null), tokenBlocks(tokens, heading));
  }

  // ---- routes and the section list -----------------------------------------------------------------------------
  var routes = {}, navModel = [];
  function route(group, slug, label, render, badge) {
    routes[slug] = { label: label, render: render, group: group };
    var g = navModel.filter(function (x) { return x[0] === group; })[0];
    if (!g) { g = [group, []]; navModel.push(g); }
    g[1].push([slug, label, badge]);
  }
  route('Start', 'overview', 'Overview', overview);
  C.pages.forEach(function (p) {
    if (p.slug === 'cover') return;
    var badge = p.components.length || p.assetCount || '';
    route(p.group, p.slug, p.name, function () { return figmaPage(p, NATIVE[p.slug] ? NATIVE[p.slug]() : null); }, badge);
    if (p.slug === 'platform-ios-and-android') {
      route('Foundations', 'product-layer', 'Product layer', function () {
        return simpleTokenPage('Foundations', 'Product layer', 'The few values Messages changes from the core. Semantic tokens alias these, so one switch re-values the whole product.', col('Product'), 'Product tokens');
      }, col('Product').length);
      route('Foundations', 'primitives', 'Primitives', function () {
        return simpleTokenPage('Foundations', 'Primitives', 'Raw values. Components never bind to these; they exist so semantic tokens have something to point at.', col('Primitives'), 'Primitive values');
      }, col('Primitives').length);
    }
  });
  if (PREVIEWS.length) route('Components', 'build-previews', 'Messages build previews', previewsPage, PREVIEWS.length);
  GUIDES.forEach(function (g) { route('Guides', g.slug, g.title, function () { return guidePage(g); }); });
  route('Sync', 'sync', 'Figma sync', syncPage);

  function drawNav(current) {
    nav.textContent = '';
    navModel.forEach(function (g) {
      nav.appendChild(h('h2', {}, g[0]));
      g[1].forEach(function (r) {
        nav.appendChild(h('a', { href: '#' + r[0], 'aria-current': r[0] === current ? 'page' : null }, h('span', {}, r[1]), r[2] ? h('small', {}, String(r[2])) : null));
      });
    });
  }
  function currentRoute() { var s = (location.hash || '').replace(/^#/, ''); return routes[s] ? s : 'overview'; }
  function render() {
    var slug = currentRoute();
    main.textContent = '';
    main.appendChild(routes[slug].render());
    drawNav(slug);
    document.body.classList.remove('nav-open');
    var target = state.target;
    state.target = null;
    if (target) {
      var el = document.getElementById(target);
      if (el) {
        el.scrollIntoView({ block: 'center' });
        if (el.classList.contains('row')) { el.classList.add('flash'); if (el.getAttribute('aria-expanded') !== 'true') el.click(); }
        return;
      }
    }
    window.scrollTo(0, 0);
  }
  function go(slug, target) {
    state.target = target || null;
    if (currentRoute() === slug) render(); else location.hash = slug;
  }
  window.addEventListener('hashchange', render);

  // ---- switches -------------------------------------------------------------------------------------------------
  function bindSeg(id, key) {
    var seg = document.getElementById(id);
    function paint() { Array.prototype.forEach.call(seg.children, function (b) { b.setAttribute('aria-pressed', b.dataset.v === state[key] ? 'true' : 'false'); }); }
    seg.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      state[key] = b.dataset.v; store.set(key, b.dataset.v); paint();
      var y = window.scrollY; render(); window.scrollTo(0, y);
    });
    paint();
  }
  bindSeg('seg-product', 'product');
  bindSeg('seg-platform', 'platform');
  var saved = store.get('theme', '');
  if (saved) root.setAttribute('data-theme', saved);
  document.getElementById('theme').addEventListener('click', function () {
    var dark = root.getAttribute('data-theme') ? root.getAttribute('data-theme') === 'dark' : window.matchMedia('(prefers-color-scheme: dark)').matches;
    var next = dark ? 'light' : 'dark';
    root.setAttribute('data-theme', next); store.set('theme', next);
  });
  document.getElementById('menu').addEventListener('click', function () { document.body.classList.toggle('nav-open'); });
  main.addEventListener('click', function () { document.body.classList.remove('nav-open'); });
  document.getElementById('lightbox-close').addEventListener('click', closeImage);
  document.getElementById('lightbox').addEventListener('click', function (e) { if (e.target.id === 'lightbox' || e.target.classList.contains('lightbox-scroll')) closeImage(); });

  // ---- search ---------------------------------------------------------------------------------------------------
  var index = null;
  function buildIndex() {
    index = [];
    T.tokens.forEach(function (t) { index.push({ kind: 'Token', text: t.name, extra: t.code.ios + ' ' + t.code.android + ' ' + t.css, where: t.collection, slug: tokenRoute(t), target: 't-' + t.id }); });
    T.textStyles.forEach(function (s) { index.push({ kind: 'Text style', text: s.name, extra: '', where: 'Typography', slug: 'typography' }); });
    C.pages.forEach(function (p) {
      if (p.slug === 'cover') return;
      index.push({ kind: 'Page', text: p.name, extra: '', where: p.group, slug: p.slug });
      p.components.forEach(function (c) { index.push({ kind: 'Component', text: c.name, extra: '', where: p.name, slug: p.slug, target: 'c-' + c.id }); });
      p.sections.forEach(function (s) { index.push({ kind: 'Section', text: s.title, extra: (s.lead || []).join(' '), where: p.name, slug: p.slug, target: 's-' + s.id }); });
    });
    ICONS.forEach(function (i) { index.push({ kind: 'Icon', text: i.label, extra: i.name, where: FAMILY[i.family], slug: 'iconography', icon: i }); });
    ILLS.forEach(function (i) { index.push({ kind: 'Illustration', text: i.name, extra: '', where: 'Illustrations', slug: 'illustrations' }); });
    GUIDES.forEach(function (g) { index.push({ kind: 'Guide', text: g.title, extra: '', where: 'Guides', slug: g.slug }); });
  }
  var qEl = document.getElementById('q'), resEl = document.getElementById('results');
  function search() {
    var q = qEl.value.trim().toLowerCase();
    if (q.length < 2) { resEl.hidden = true; return; }
    if (!index) buildIndex();
    var words = q.split(/\s+/), hits = [];
    for (var i = 0; i < index.length && hits.length < 400; i++) {
      var it = index[i], name = it.text.toLowerCase(), all = name + ' ' + it.extra.toLowerCase();
      if (words.every(function (w) { return all.indexOf(w) >= 0; })) hits.push([name === q ? 0 : name.indexOf(q) === 0 ? 1 : name.indexOf(q) > 0 ? 2 : 3, it]);
    }
    hits.sort(function (a, b) { return a[0] - b[0] || a[1].text.length - b[1].text.length; });
    resEl.textContent = '';
    if (!hits.length) resEl.appendChild(h('div', { class: 'none' }, 'Nothing matches “' + qEl.value.trim() + '”. Try a token path such as bg/surface, a component name or an icon name.'));
    hits.slice(0, 40).forEach(function (x, n) {
      var it = x[1];
      resEl.appendChild(h('button', { type: 'button', class: n === 0 ? 'on' : '', onclick: function () { pick(it); } }, h('span', { class: 'kind' }, it.kind), h('span', { class: 'what' }, it.text), h('span', { class: 'where' }, it.where)));
    });
    resEl.hidden = false;
  }
  function pick(it) {
    resEl.hidden = true; qEl.value = '';
    if (it.icon) { store.set('iconFamily', it.icon.family); state.iconQuery = it.icon.label; }
    go(it.slug, it.target);
  }
  qEl.addEventListener('input', search);
  qEl.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') { var b = resEl.querySelector('button'); if (b && !resEl.hidden) b.click(); }
    if (e.key === 'Escape') { resEl.hidden = true; qEl.blur(); }
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.search')) resEl.hidden = true; });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeImage();
    if (e.key === '/' && document.activeElement.tagName !== 'INPUT') { e.preventDefault(); qEl.focus(); }
  });

  render();
})();
