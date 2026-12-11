/* Equal design system site. Everything shown comes from data/*.js, which scripts/build_site.py writes from the repository's files. */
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
  var state = { product: store.get('product', 'core'), target: null };
  var FIGMA = 'https://www.figma.com/design/' + META.figma.file + '/';
  var EXPORTED = META.figma.exportedAt.slice(0, 16).replace('T', ' ') + ' UTC';
  function figmaLink(id, label) {
    return h('a', { class: 'ext', href: FIGMA + '?node-id=' + String(id).replace(':', '-'), target: '_blank', rel: 'noopener' }, (label || 'Open in Figma') + ' ↗');
  }
  function copy(text, btn) {
    var done = function (ok) { var old = btn.textContent; btn.textContent = ok ? 'Copied' : 'Copy failed'; setTimeout(function () { btn.textContent = old; }, 1400); };
    try { navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); }); } catch (e) { done(false); }
  }
  function jump(id) { var el = document.getElementById(id); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }

  // ---- tokens -------------------------------------------------------------------------------------------------
  var byKey = {};
  T.tokens.forEach(function (t) { byKey[t.key] = t; });
  var UNIT = { 'length': ['pt', 'dp'], 'text-length': ['pt', 'sp'], 'percent': ['%', '%'], 'milliseconds': ['ms', 'ms'], 'seconds': ['s', 's'], 'percent-of-font-size': ['% of size', '% of size'] };
  function resolved(t, theme, platform) { return t.resolved[state.product + '.' + (theme || 'light') + '.' + (platform || 'ios')]; }
  function cssColor(c) {
    if (!c || !c.hex) return 'transparent';
    if (c.alpha === 1) return c.hex;
    return 'rgba(' + parseInt(c.hex.slice(1, 3), 16) + ',' + parseInt(c.hex.slice(3, 5), 16) + ',' + parseInt(c.hex.slice(5, 7), 16) + ',' + c.alpha + ')';
  }
  function colorLabel(c) { return c.alpha === 1 ? c.hex : c.hex + ' at ' + Math.round(c.alpha * 10000) / 100 + '%'; }
  function show(t, v) { return t.type === 'color' ? colorLabel(v) : String(v); }
  function unitLabel(t) {
    if (!t.unit) return '';
    var u = UNIT[t.unit];
    return u[0] === u[1] ? u[0] : u[0] + ' on iOS, ' + u[1] + ' on Android';
  }
  var TOKEN_ROUTE = { 'Color': 'color', 'Spacing': 'spacing-and-layout', 'Radius': 'radius-stroke-and-size', 'Size': 'radius-stroke-and-size', 'Motion': 'elevation-opacity-and-motion',
    'Typography': 'typography', 'Platform': 'platform-ios-and-android', 'Product': 'product-layer', 'Primitives': 'primitives' };
  function tokenRoute(t) {
    if (t.collection === 'Stroke & Opacity') return t.name.indexOf('stroke/') === 0 ? 'radius-stroke-and-size' : 'elevation-opacity-and-motion';
    return TOKEN_ROUTE[t.collection];
  }
  function tagEl(text) { return h('span', { class: 'tag' + (/messages/i.test(text) ? ' msg' : '') }, text); }
  function swatch(label, c) {
    return h('span', { class: 'sw' }, h('em', {}, label), h('i', {}, h('b', { style: 'background:' + cssColor(c) })), colorLabel(c));
  }
  function visual(t, n) {
    if (t.collection === 'Spacing') return h('span', { class: 'bar', style: 'width:' + Math.min(n, 200) + 'px' });
    if (t.collection === 'Radius') return h('span', { class: 'box', style: 'border-radius:' + Math.min(n, 20) + 'px' });
    if (t.collection === 'Size') return h('span', { class: 'dot', style: 'width:' + Math.min(n, 56) + 'px;height:' + Math.min(n, 56) + 'px' });
    if (t.unit === 'length' && t.figmaScopes.indexOf('STROKE_FLOAT') >= 0) return h('span', { class: 'line', style: 'height:' + Math.max(n, 0.5) + 'px' });
    if (t.unit === 'percent') return h('span', { class: 'op', style: 'opacity:' + n / 100 });
    return null;
  }
  function valueCell(t) {
    if (t.type === 'color') return h('div', { class: 'swatches' }, swatch('Light', resolved(t, 'light')), swatch('Dark', resolved(t, 'dark')));
    var ios = resolved(t, 'light', 'ios'), android = resolved(t, 'light', 'android');
    if (t.variesBy.indexOf('platform') >= 0) {
      var u = t.unit ? UNIT[t.unit] : ['', ''];
      return h('div', { class: 'plat' }, h('em', {}, 'iOS'), h('span', { class: 'num' }, String(ios), h('span', { class: 'unit' }, u[0])),
        h('em', {}, 'Android'), h('span', { class: 'num' }, String(android), h('span', { class: 'unit' }, u[1])));
    }
    var box = h('div', { class: 'num' });
    if (t.type === 'number') add(box, [visual(t, Number(ios)), String(ios), h('span', { class: 'unit' }, unitLabel(t))]);
    else add(box, String(ios));
    return box;
  }
  function nameCell(t) {
    function one(label, p) {
      return [h('em', {}, label), p.name ? h('code', {}, p.name) : h('span', { class: 'none' }, p.note || (t.collection === 'Primitives' ? 'not used in code' : 'no name in Figma'))];
    }
    return h('div', { class: 'plat' }, one('iOS', t.platforms.ios), one('Android', t.platforms.android));
  }
  function refChip(key) {
    var t = byKey[key];
    if (!t) return h('span', { class: 'chip' }, key);
    var dot = t.type === 'color' ? h('i', { style: 'background:' + cssColor(resolved(t)) }) : null;
    return h('button', { class: 'chip', type: 'button', title: t.key, onclick: function (e) { e.stopPropagation(); go(tokenRoute(t), 't-' + t.id); } }, dot, t.name);
  }
  function detailRow(t, cols) {
    var dl = h('dl');
    function row(k, v) { if (v == null || v === '' || (Array.isArray(v) && !v.length)) return; add(dl, [h('dt', {}, k), h('dd', {}, v)]); }
    row('Key in this repository', h('code', {}, t.key));
    Object.keys(t.values).forEach(function (mode) {
      var v = t.values[mode];
      row('In Figma · ' + mode, v && v.alias ? [document.createTextNode('alias of '), refChip(v.alias)] : show(t, v));
    });
    row('Unit', t.unit ? t.unit + ' (' + unitLabel(t) + ')' : null);
    if (t.variesBy.length) {
      row('Changes with', t.variesBy.join(', '));
      row('Resolved', h('div', { class: 'ctx' }, T.contexts.map(function (c) { return h('div', {}, h('em', {}, c.replace(/\./g, ' · ')), show(t, t.resolved[c])); })));
    } else {
      row('Resolved', show(t, t.resolved[T.contexts[0]]) + ' in every product, theme and platform');
    }
    if (t.parameters) row('Parameters', JSON.stringify(t.parameters));
    row('iOS', t.platforms.ios.name ? h('code', {}, t.platforms.ios.name) : (t.platforms.ios.note || 'no name in Figma'));
    row('Android', t.platforms.android.name ? h('code', {}, t.platforms.android.name) : (t.platforms.android.note || 'no name in Figma'));
    row('CSS (this repository)', h('code', {}, 'var(' + t.cssName + ')'));
    row('Origin', t.origin || 'not tagged in Figma');
    row('Figma scopes', t.figmaScopes.length ? t.figmaScopes.join(', ') : 'none');
    row('Figma variable', [h('code', {}, t.id), t.hiddenFromPublishing ? ' (hidden from publishing)' : '']);
    row('Description in Figma', t.figmaDescription);
    if (t.usedBy) {
      row('Used by', h('div', { class: 'chips' }, t.usedBy.map(function (u) {
        return h('button', { class: 'chip', type: 'button', onclick: function () { go(u[0], 'c-' + u[1]); } }, u[2]);
      }), t.usedCount > t.usedBy.length ? h('span', { class: 'count' }, '+' + (t.usedCount - t.usedBy.length) + ' more') : null));
    }
    return h('tr', { class: 'detail' }, h('td', { colspan: cols }, dl));
  }
  function tokenTable(tokens) {
    var body = h('tbody');
    tokens.forEach(function (t) {
      var tr = h('tr', { class: 'row', id: 't-' + t.id, tabindex: '0', 'aria-expanded': 'false' },
        h('td', {}, h('div', { class: 'tname' }, t.name), t.tags.length ? h('div', { class: 'tags' }, t.tags.map(tagEl)) : null),
        h('td', {}, valueCell(t)), h('td', {}, nameCell(t)), h('td', { class: 'tdesc' }, t.summary));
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
      h('thead', {}, h('tr', {}, h('th', {}, 'Token'), h('th', {}, 'Value in ' + (state.product === 'messages' ? 'Messages' : 'Equal AI')), h('th', {}, 'Name in code'), h('th', {}, 'Used for'))), body)));
  }
  function groupName(t) {
    var p = t.name.split('/');
    if (p[0] === 'component' && p.length > 2) return 'component / ' + p[1];
    return p.length > 1 ? p[0] : 'other';
  }
  function tokenBlocks(tokens, title, sub) {
    var groups = [], idx = {};
    tokens.forEach(function (t) { var g = groupName(t); if (!(g in idx)) { idx[g] = groups.length; groups.push([g, []]); } groups[idx[g]][1].push(t); });
    var input = h('input', { type: 'search', placeholder: 'Filter these tokens', 'aria-label': 'Filter ' + title });
    var count = h('span', { class: 'count' }), list = h('div', { class: 'block' });
    function draw() {
      var q = input.value.trim().toLowerCase(), shown = 0;
      list.textContent = '';
      groups.forEach(function (g) {
        var rows = g[1].filter(function (t) { return !q || (t.key + ' ' + (t.platforms.ios.name || '') + ' ' + (t.platforms.android.name || '') + ' ' + t.figmaDescription).toLowerCase().indexOf(q) >= 0; });
        if (!rows.length) return;
        shown += rows.length;
        add(list, [h('h3', {}, g[0]), tokenTable(rows)]);
      });
      count.textContent = shown + ' of ' + tokens.length;
      if (!shown) list.appendChild(h('p', { class: 'sub' }, 'No token matches. Clear the filter to see all ' + tokens.length + '.'));
    }
    input.addEventListener('input', draw);
    draw();
    return h('div', { class: 'block' }, h('h2', {}, title), sub ? h('p', { class: 'sub' }, sub) : null, h('div', { class: 'toolbar' }, input, count), list);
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
    var alt = s.title + (s.lead.length ? '. ' + s.lead.join(' ') : '');
    return h('section', { class: 'fsec', id: 's-' + s.id },
      h('header', {}, h('h3', {}, s.title), s.tag ? tagEl(s.tag) : null, figmaLink(s.id)),
      h('button', { class: 'shot', type: 'button', 'aria-label': 'Open full size: ' + s.title, onclick: function () { openImage(s.image.file, alt); } },
        h('img', { src: s.image.file, width: s.image.width, height: s.image.height, alt: alt, loading: 'lazy' })),
      s.usesRemovedComponents.length ? h('p', { class: 'count' }, 'This section shows instances whose main component is no longer on any page in Figma (' + s.usesRemovedComponents.join(', ') + ').') : null);
  }
  function propsTable(props) {
    return h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Property'), h('th', {}, 'Type'), h('th', {}, 'Default'), h('th', {}, 'Options'))),
      h('tbody', {}, Object.keys(props).map(function (k) {
        var p = props[k];
        return h('tr', {}, h('td', {}, h('code', {}, k)), h('td', {}, p.type), h('td', {}, String(p['default'])), h('td', {}, (p.options || []).join(' · ')));
      }))));
  }
  function componentBlock(c) {
    var groups = {};
    c.tokens.forEach(function (key) { var g = key.split('/')[0]; (groups[g] = groups[g] || []).push(key); });
    return h('article', { class: 'comp card', id: 'c-' + c.id },
      h('header', {}, h('h3', {}, c.name), h('span', { class: 'tag' }, c.type === 'component-set' ? (c.variants.length + ' variants') : 'component'),
        c.pinnedModes.map(tagEl), figmaLink(c.id)),
      c.description ? h('p', { class: 'desc' }, c.description) : null,
      Object.keys(c.properties).length ? [h('h4', {}, 'Properties'), propsTable(c.properties)] : null,
      c.variants.length ? h('details', {}, h('summary', {}, 'All ' + c.variants.length + ' variants'),
        h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Variant'), h('th', {}, 'Size'), h('th', {}, 'Figma'))),
          h('tbody', {}, c.variants.map(function (v) { return h('tr', {}, h('td', {}, v.name), h('td', {}, v.width + ' × ' + v.height), h('td', {}, figmaLink(v.id, v.id))); }))))) : null,
      Object.keys(groups).length ? [h('h4', {}, 'Tokens it is bound to'), Object.keys(groups).map(function (g) {
        return h('div', { class: 'chips', style: 'align-items:center' }, h('span', { class: 'count', style: 'min-width:92px' }, g), groups[g].map(refChip));
      })] : null,
      c.textStyles.length ? [h('h4', {}, 'Text styles'), h('div', { class: 'chips' }, c.textStyles.map(function (s) { return h('button', { class: 'chip', type: 'button', onclick: function () { go('typography', 'ts-' + styleId(s)); } }, s); }))] : null,
      c.effectStyles.length ? [h('h4', {}, 'Effect styles'), h('div', { class: 'chips' }, c.effectStyles.map(function (s) { return h('span', { class: 'chip' }, s); }))] : null);
  }
  function styleId(name) { return name.toLowerCase().replace(/[^a-z0-9]+/g, '-'); }
  function pageHead(group, title, lead, figmaId) {
    return h('header', {}, h('p', { class: 'eyebrow' }, group), h('h1', {}, title), lead ? h('p', { class: 'lead' }, lead) : null,
      figmaId ? h('div', { class: 'head-row' }, figmaLink(figmaId, 'Open this page in Figma')) : null);
  }
  function figmaPage(p, native) {
    var page = h('div', { class: 'page' });
    page.appendChild(pageHead(p.group, p.name, p.intro.length ? p.intro[p.intro.length - 1] : '', p.id));
    var toc = h('div', { class: 'toc' });
    p.sections.forEach(function (s) { toc.appendChild(h('button', { class: 'chip', type: 'button', onclick: function () { jump('s-' + s.id); } }, s.title)); });
    p.components.forEach(function (c) { toc.appendChild(h('button', { class: 'chip', type: 'button', onclick: function () { jump('c-' + c.id); } }, c.name)); });
    if (toc.children.length > 2) page.appendChild(toc);
    add(page, native || []);
    if (p.sections.length) {
      page.appendChild(h('div', { class: 'block' }, h('h2', {}, native && native.length ? 'As documented in Figma' : 'Documentation'),
        h('p', { class: 'sub' }, 'Images of the Figma file, taken ' + META.assets.documentationImages.takenFromFigmaOn + '. Select one to see it at full size.'), p.sections.map(sectionBlock)));
    }
    if (p.components.length) {
      page.appendChild(h('div', { class: 'block' }, h('h2', {}, 'Component reference'),
        h('p', { class: 'sub' }, 'Read from each component in the Figma file: its description, properties, variants and the variables and styles it is bound to.'), p.components.map(componentBlock)));
    }
    return page;
  }

  // ---- foundations with live tables ----------------------------------------------------------------------------
  function specimen(s, plat, sample) {
    var m = s.inPlatformMode[plat], lh = m.lineHeight.unit === 'pixels' ? m.lineHeight.value + 'px' : (m.lineHeight.unit === 'percent' ? m.lineHeight.value + '%' : 'normal');
    var ls = s.letterSpacing.unit === 'percent' ? (s.letterSpacing.value / 100) + 'em' : s.letterSpacing.value + 'px';
    var style = 'font-family:"' + m.fontFamily + '",var(--font);font-size:' + m.fontSize + 'px;line-height:' + lh + ';font-weight:' + m.fontWeight + ';letter-spacing:' + ls +
      (m.italic ? ';font-style:italic' : '') + (s.textCase === 'upper' ? ';text-transform:uppercase' : '');
    var unit = plat === 'ios' ? 'pt' : 'sp';
    return h('div', {}, h('em', {}, plat === 'ios' ? 'iOS' : 'Android'), h('div', { class: 'sample', style: style }, sample),
      h('small', { class: 'count' }, m.fontFamily + ' ' + m.fontStyle + ' (' + m.fontWeight + ') · ' + m.fontSize + ' ' + unit + ' / ' + (m.lineHeight.unit === 'pixels' ? m.lineHeight.value + ' ' + unit : m.lineHeight.unit) +
        ' · tracking ' + s.letterSpacing.value + (s.letterSpacing.unit === 'percent' ? '%' : ' px')));
  }
  function typeBlocks() {
    var groups = {}, order = [];
    T.textStyles.forEach(function (s) { var g = s.name.split('/')[0]; if (!groups[g]) { groups[g] = []; order.push(g); } groups[g].push(s); });
    order.sort(function (a, b) { return (a === 'Role' ? 0 : 1) - (b === 'Role' ? 0 : 1); });
    return order.map(function (g) {
      return h('div', { class: 'block' }, h('h2', {}, g === 'Role' ? 'Text roles' : g),
        h('p', { class: 'sub' }, g === 'Role' ? 'A screen picks a role. Each role is shown as Figma renders it in the iOS platform mode and in the Android platform mode.'
          : 'A platform scale, shown as Figma renders it in each platform mode.'),
        h('div', { class: 'card' }, groups[g].map(function (s) {
          var sample = g === 'Role' ? 'Call screening is on' : 'The quick brown fox';
          return h('div', { class: 'spec', id: 'ts-' + styleId(s.name) }, h('div', {}, h('div', { class: 'tname' }, s.name.split('/').slice(1).join('/')), s.tags.length ? h('div', { class: 'tags' }, s.tags.map(tagEl)) : null),
            h('div', { class: 'pair' }, specimen(s, 'ios', sample), specimen(s, 'android', sample)),
            s.summary ? h('small', { style: 'white-space:pre-line' }, s.summary) : null);
        })));
    });
  }
  function effectBlock() {
    return h('div', { class: 'block' }, h('h2', {}, 'Elevation styles'), h('p', { class: 'sub' }, 'The ' + T.effectStyles.length + ' effect styles in the Figma file, drawn with their own values (points on iOS; Android uses the elevation named in each description).'),
      h('div', { class: 'grid' }, T.effectStyles.map(function (s) {
        var css = s.effects.filter(function (e) { return e.visible; }).map(function (e) { return (e.type === 'inner-shadow' ? 'inset ' : '') + e.offsetX + 'px ' + e.offsetY + 'px ' + e.blur + 'px ' + e.spread + 'px ' + cssColor(e.color); }).join(', ');
        return h('div', { class: 'card', style: 'padding:12px' }, h('div', { class: 'shadow-wrap' }, h('div', { class: 'shadow-tile', style: 'box-shadow:' + css }, s.name.split('/').pop())),
          h('div', { class: 'tcode', style: 'margin-top:10px' }, s.effects.map(function (e) { return e.type + ' · x ' + e.offsetX + ' · y ' + e.offsetY + ' · blur ' + e.blur + ' · spread ' + e.spread + ' · ' + (e.color ? colorLabel(e.color) : ''); }).join(' / ')),
          s.summary ? h('p', { class: 'sub', style: 'margin:8px 0 0;font-size:13px' }, s.summary) : null);
      })));
  }
  function coverageBlock() {
    function pct(a, b) { return b ? Math.round(a / b * 100) : 0; }
    function list(title, keys) {
      if (!keys.length) return null;
      return h('details', {}, h('summary', {}, title + ' (' + keys.length + ')'), h('div', { class: 'chips', style: 'margin-top:8px' }, keys.map(refChip)));
    }
    return h('div', { class: 'block' }, h('h2', {}, 'Coverage on each platform'),
      h('p', { class: 'sub' }, 'A token is named on a platform when its Figma variable carries that platform’s code name. Every token has a value on both platforms whether or not it is named; an unnamed token is one that platform’s app has not built yet.'),
      h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {},
        h('thead', {}, h('tr', {}, h('th', {}, 'Collection'), h('th', {}, 'Tokens'), h('th', {}, 'Named on iOS'), h('th', {}, 'Named on Android'), h('th', {}, 'Value differs by platform'))),
        h('tbody', {}, META.coverage.map(function (c) {
          function cell(n) { return h('td', {}, h('div', { class: 'num' }, String(n), h('span', { class: 'unit' }, pct(n, c.tokens) + '%')), h('div', { class: 'meter' }, h('i', { style: 'width:' + pct(n, c.tokens) + '%' }))); }
          return h('tr', {}, h('td', {}, h('strong', {}, c.collection)), h('td', {}, String(c.tokens)), cell(c.iosNamed), cell(c.androidNamed), h('td', {}, String(c.differsByPlatform)));
        }))))),
      META.coverage.map(function (c) {
        if (!c.noAndroidName.length && !c.noIosName.length) return null;
        return h('div', { class: 'card' }, h('h3', {}, c.collection), list('No Android name', c.noAndroidName), list('No iOS name', c.noIosName));
      }));
  }
  function unitsBlock() {
    var rows = [['length', 'points (pt)', 'density-independent pixels (dp)', 'Spacing, radius, size, stroke width'], ['text-length', 'points (pt)', 'scale-independent pixels (sp)', 'Font size and line height'],
      ['percent', '0–100', '0–100', 'Opacity. Code on both platforms uses 0–1: divide by 100.'], ['milliseconds', 'ms', 'ms', 'Durations'], ['seconds', 's', 's', 'Spring response'],
      ['percent-of-font-size', '% of the font size', '% of the font size', 'Letter spacing (tracking)']];
    return h('div', { class: 'block' }, h('h2', {}, 'Units on each platform'), h('p', { class: 'sub' }, 'Every number token states its unit. One value means the same physical size on both platforms.'),
      h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Unit'), h('th', {}, 'On iOS'), h('th', {}, 'On Android'), h('th', {}, 'Used for'))),
        h('tbody', {}, rows.map(function (r) { return h('tr', {}, h('td', {}, h('code', {}, r[0])), h('td', {}, r[1]), h('td', {}, r[2]), h('td', {}, r[3])); }))))));
  }
  var NATIVE = {
    'color': function () { return [tokenBlocks(col('Color'), 'Colour tokens', 'Light and dark values for the product chosen in the top bar, with the name on each platform. Select a row for its Figma alias, every resolved value and the components that use it.')]; },
    'typography': function () { return typeBlocks().concat([tokenBlocks(col('Typography'), 'Typography variables', 'Families, sizes, line heights and weights behind the text styles.')]); },
    'spacing-and-layout': function () { return [tokenBlocks(col('Spacing'), 'Spacing tokens')]; },
    'radius-stroke-and-size': function () {
      return [tokenBlocks(col('Radius'), 'Radius tokens'), tokenBlocks(col('Stroke & Opacity', function (t) { return t.name.indexOf('stroke/') === 0; }), 'Stroke widths'), tokenBlocks(col('Size'), 'Size tokens')];
    },
    'elevation-opacity-and-motion': function () {
      return [effectBlock(), tokenBlocks(col('Stroke & Opacity', function (t) { return t.name.indexOf('stroke/') !== 0; }), 'Opacity tokens'), tokenBlocks(col('Motion'), 'Motion tokens')];
    },
    'platform-ios-and-android': function () {
      return [unitsBlock(), coverageBlock(),
        tokenBlocks(col('Platform'), 'Platform tokens', 'The variables whose value is set per platform. Each row shows the iOS and the Android value side by side.')];
    }
  };

  // ---- icons and illustrations ---------------------------------------------------------------------------------
  var FAMILY = { messages: 'Messages', ios: 'Equal AI · iOS', android: 'Equal AI · Android' };
  var pairByName = {};
  META.iconPlatformMap.forEach(function (e) { pairByName[e.name] = e; });
  function iconsBlock() {
    var fam = store.get('iconFamily', 'messages');
    var seg = h('div', { class: 'seg', role: 'group', 'aria-label': 'Icon family' });
    var input = h('input', { type: 'search', placeholder: 'Find an icon', 'aria-label': 'Find an icon', value: state.iconQuery || '' });
    var count = h('span', { class: 'count' }), grid = h('div', { class: 'icons' }), detail = h('div', { class: 'card icon-detail' });
    function showIcon(ic) {
      var pair = ic.family !== 'messages' ? pairByName[ic.name] : null, other = ic.family === 'ios' ? 'android' : 'ios';
      detail.textContent = '';
      add(detail, [h('div', { class: 'big', html: ic.svg }), h('div', { class: 'info' }, h('strong', {}, ic.name), h('span', { class: 'tcode' }, ic.figmaName + ' · ' + ic.size + ' px'), h('span', { class: 'tcode' }, ic.file),
        pair ? h('span', { class: 'count' }, pair[other] ? 'Also drawn for ' + (other === 'ios' ? 'iOS' : 'Android') + ': ' + pair[other] : 'Not drawn for ' + (other === 'ios' ? 'iOS' : 'Android') + ' in Figma') : null),
        h('button', { class: 'btn primary', type: 'button', onclick: function (e) { copy(ic.svg, e.currentTarget); } }, 'Copy SVG'),
        h('button', { class: 'btn', type: 'button', onclick: function (e) { copy(ic.figmaName, e.currentTarget); } }, 'Copy name'), figmaLink(ic.id)]);
    }
    function draw() {
      var s = input.value.trim().toLowerCase();
      var list = ICONS.filter(function (i) { return i.family === fam && (!s || i.name.toLowerCase().indexOf(s) >= 0); });
      grid.textContent = '';
      list.forEach(function (ic) {
        grid.appendChild(h('button', { type: 'button', class: ic.svg.indexOf('currentColor') < 0 ? 'multi' : '', title: ic.figmaName, onclick: function () { showIcon(ic); } }, h('span', { html: ic.svg, style: 'display:contents' }), h('span', {}, ic.name)));
      });
      count.textContent = list.length + ' icons';
      Array.prototype.forEach.call(seg.children, function (b) { b.setAttribute('aria-pressed', b.dataset.v === fam ? 'true' : 'false'); });
      if (list.length) showIcon(list[0]); else detail.textContent = 'No icon matches. Clear the search to see the whole family.';
    }
    Object.keys(FAMILY).forEach(function (k) {
      seg.appendChild(h('button', { type: 'button', 'data-v': k, onclick: function () { fam = k; store.set('iconFamily', k); draw(); } }, FAMILY[k] + ' ' + ICONS.filter(function (i) { return i.family === k; }).length));
    });
    input.addEventListener('input', function () { state.iconQuery = input.value; draw(); });
    draw();
    var both = META.iconPlatformMap.filter(function (e) { return e.ios && e.android; }).length;
    return h('div', { class: 'block' }, h('h2', {}, 'Icon library'),
      h('p', { class: 'sub' }, 'Every icon component in the Figma file, exported as SVG on ' + META.assets.vectors.takenFromFigmaOn + '. The Equal AI set is drawn once per platform under one name: ' + both + ' names exist for both iOS and Android, ' +
        (META.iconPlatformMap.length - both) + ' for one only (assets/icons/platform-map.json).'),
      h('div', { class: 'toolbar' }, seg, input, count), detail, grid);
  }
  function illustrationsBlock() {
    return h('div', { class: 'block' }, h('h2', {}, 'Illustration library'), h('p', { class: 'sub' }, ILLS.length + ' illustrations, exported from Figma on ' + META.assets.vectors.takenFromFigmaOn + '. The files are in assets/illustrations in the repository.'),
      h('div', { class: 'ills' }, ILLS.map(function (i) {
        return h('figure', {}, h('button', { class: 'art' + (/dark/i.test(i.variant || '') ? ' dark' : ''), type: 'button', style: 'border:0;cursor:zoom-in', 'aria-label': 'Open ' + i.name, onclick: function () { openImage(i.file, i.name); } },
          h('img', { src: i.file, alt: i.name, loading: 'lazy' })),
          h('figcaption', {}, i.name, h('small', {}, (i.variant ? i.variant + ' · ' : '') + i.width + ' × ' + i.height)));
      })));
  }
  NATIVE.iconography = function () { return [iconsBlock()]; };
  NATIVE.illustrations = function () { return [illustrationsBlock()]; };

  // ---- pages that are not a Figma page -------------------------------------------------------------------------
  function allChecksOk() { return META.checks.every(function (c) { return c.ok; }); }
  function overview() {
    var gs = pageBySlug['getting-started'], cover = pageBySlug.cover.sections[0], n = META.counts;
    var tiles = [[n.tokens, 'variables', 'color'], [n.textStyles, 'text styles', 'typography'], [n.components, 'components', 'buttons'], [n.icons, 'icons', 'iconography'], [n.illustrations, 'illustrations', 'illustrations']];
    var groups = [['Foundations', 'Colour, type, spacing, radius, size, stroke, opacity, elevation and motion, with light and dark values, units, and the name and value on iOS and on Android.', 'color'],
      ['iOS and Android', 'Units on each platform, how many tokens each platform has named, and the values that differ between them.', 'platform-ios-and-android'],
      ['Components', 'Every component page of the Figma file: documentation, properties, variants and the tokens each one is bound to.', 'buttons'],
      ['File formats', 'The exact meaning of every field in the repository’s files.', 'guide-schema'],
      ['Audit', 'What the export contains and the questions the Figma file itself leaves open.', 'guide-audit'],
      ['Figma sync', 'What this site was generated from and the checks that compare Figma, the repository and the app build.', 'sync']];
    return h('div', { class: 'page' },
      h('header', {}, h('p', { class: 'eyebrow' }, 'Equal'), h('h1', {}, 'Equal design system'),
        h('p', { class: 'lead' }, gs.intro[gs.intro.length - 1]),
        h('div', { class: 'head-row' }, h('span', { class: 'pill ' + (allChecksOk() ? 'ok' : 'bad') }, allChecksOk() ? 'Matches the Figma export of ' + EXPORTED : 'A sync check is failing'),
          h('a', { class: 'ext', href: FIGMA, target: '_blank', rel: 'noopener' }, 'Open the Figma file ↗'))),
      h('p', { class: 'sub', style: 'margin:0;max-width:72ch;color:var(--ink-2)' }, 'This site is a visual reference. The source of truth is the repository it is built from: the site shows those files and adds nothing of its own.'),
      h('div', { class: 'grid' }, tiles.map(function (t) { return h('a', { class: 'tile', href: '#' + t[2] }, h('b', {}, String(t[0])), h('span', {}, t[1])); })),
      h('button', { class: 'shot', type: 'button', 'aria-label': 'Open the cover at full size', onclick: function () { openImage(cover.image.file, 'Cover of the Figma file'); } },
        h('img', { src: cover.image.file, alt: 'Cover of the Equal design system Figma file', width: cover.image.width, height: cover.image.height })),
      h('div', { class: 'block' }, h('h2', {}, 'Where things are'),
        h('div', { class: 'grid', style: 'grid-template-columns:repeat(auto-fill,minmax(250px,1fr))' }, groups.map(function (g) { return h('a', { class: 'tile', href: '#' + g[2] }, h('strong', {}, g[0]), h('span', {}, g[1])); }))),
      h('div', { class: 'block' }, h('h2', {}, 'Two products, two platforms'),
        h('p', { class: 'sub' }, 'Equal AI is the core; Equal Messages reads the same tokens and re-values a few through the Product layer. The switch in the top bar shows either product’s values. iOS and Android are always shown together: of ' +
          n.semantic + ' tokens, ' + n.iosNamed + ' carry an iOS name, ' + n.androidNamed + ' an Android name, and ' + n.differsByPlatform + ' have a different value on each platform.')),
      h('div', { class: 'block' }, h('h2', {}, 'In the repository'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('tbody', {},
          [['tokens/tokens.json', 'Every variable: its values in Figma, its unit, its resolved value in all 8 combinations of product, theme and platform, and its name on each platform.'],
            ['dist/ios, dist/android', 'One flat file per product and theme for each platform, with that platform’s names and units.'],
            ['dist/tokens.css', 'CSS custom properties, switched with data-product, data-theme and data-platform.'],
            ['dist/platform-names.json, dist/platform-coverage.json', 'The iOS and Android name of each token, and what each platform has not named yet.'],
            ['components/components.json', 'Each page’s documentation sections and each component’s properties, variants and bindings.'],
            ['assets/', 'Icons, illustrations and documentation images, each listed in an index.'],
            ['SCHEMA.md, AUDIT.md, MANIFEST.json', 'The file formats, the open questions in the Figma file, and a hash of every generated file.']].map(function (r) { return h('tr', {}, h('td', {}, h('code', {}, r[0])), h('td', {}, r[1])); })))))));
  }
  function syncPage() {
    var f = META.fingerprint, pass = META.checks.filter(function (c) { return c.ok; }).length;
    return h('div', { class: 'page' },
      pageHead('Sync', 'Figma sync', 'The repository is generated from one export of the Figma file, and this site is built from the repository. Nothing in either is typed by hand, so they can only differ from Figma when Figma has changed since the export.'),
      h('div', { class: 'grid' },
        h('div', { class: 'tile' }, h('strong', {}, EXPORTED), h('span', {}, 'variables, styles, components and Figma’s resolved values exported together')),
        h('div', { class: 'tile' }, h('strong', {}, META.assets.vectors.takenFromFigmaOn), h('span', {}, 'icons, illustrations and documentation images taken')),
        h('div', { class: 'tile' }, h('b', {}, String(f.variables + f.primitives)), h('span', {}, 'variables fingerprinted (primitives hash ' + f.primHash + ')')),
        h('div', { class: 'tile' }, h('b', {}, pass + ' of ' + META.checks.length), h('span', {}, 'checks passing in this build'))),
      h('div', { class: 'block' }, h('h2', {}, 'Checks'), h('p', { class: 'sub' }, 'Run by scripts/check_sync.py on every build of this site and on every push to the repository.'),
        h('div', { class: 'card' }, META.checks.map(function (c) {
          return h('div', { class: 'check' }, h('div', { class: 'line1' }, h('span', { class: 'pill ' + (c.ok ? 'ok' : 'bad') }, c.ok ? 'Pass' : 'Fail'), h('strong', {}, c.title)),
            h('span', { class: 'count' }, c.detail), c.items.length ? h('ul', {}, c.items.map(function (i) { return h('li', {}, i); })) : null);
        }))),
      h('div', { class: 'block' }, h('h2', {}, 'What is paired with what'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Place'), h('th', {}, 'Holds'), h('th', {}, 'Kept in step by'))), h('tbody', {},
          [['Figma file', 'Where design decisions are made: variables, styles, components, icons, illustrations, documentation.', 'figma/scripts/export.js exports it in one run.'],
            ['Repository', 'The export and everything generated from it. The source of truth that code reads.', 'scripts/ingest.py generates; scripts/check_sync.py verifies.'],
            ['This site', 'A view of the repository.', 'scripts/build_site.py.'],
            ['Messages iOS build', 'The Swift tokens the app ships; a dated copy of its colours is in build/messages-ios.', 'The build check compares each colour with Figma’s Messages mode.']].map(function (r) { return h('tr', {}, h('td', {}, h('strong', {}, r[0])), h('td', {}, r[1]), h('td', {}, r[2])); })))))),
      h('div', { class: 'block' }, h('h2', {}, 'After a change in Figma'),
        h('ol', { class: 'steps' },
          h('li', {}, 'Run figma/scripts/fingerprint.js in the Figma file. ', h('code', {}, 'python3 scripts/check_sync.py --live fingerprint.json'), ' lists each variable that changed, was added or was deleted.'),
          h('li', {}, 'Run figma/scripts/export.js, decode its three images with ', h('code', {}, 'scripts/decode_channel.py'), ' into figma/snapshot, and retake the screenshots of any documentation page that changed.'),
          h('li', {}, h('code', {}, 'python3 scripts/ingest.py all'), ', then ', h('code', {}, 'python3 scripts/check_sync.py'), '. Commit: the diff is the change log.'),
          h('li', {}, 'Apply the changed tokens to the apps, and refresh build/messages-ios so the build check passes.'))),
      h('div', { class: 'block' }, h('h2', {}, 'Variable collections'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Collection'), h('th', {}, 'Variables'), h('th', {}, 'Modes'), h('th', {}, 'Default mode'))),
          h('tbody', {}, META.collections.map(function (c) { return h('tr', {}, h('td', {}, c.name), h('td', {}, String(c.count)), h('td', {}, c.modes.join(' · ')), h('td', {}, c.defaultMode)); })))))));
  }
  function guidePage(g) {
    return h('div', { class: 'page' }, pageHead('Guides', g.title, null, null), h('p', { class: 'count' }, 'This is ' + g.source + ' in the repository.'), h('div', { class: 'prose', html: g.html }));
  }
  function previewsPage() {
    var chips = h('div', { class: 'toc' }), holder = h('div', { class: 'block' });
    function showPreview(p) {
      state.preview = p.name;
      holder.textContent = '';
      add(holder, [h('h2', {}, p.name.replace(/([a-z])([A-Z])/g, '$1 $2')), p.subtitle ? h('p', { class: 'sub' }, p.subtitle) : null,
        h('iframe', { class: 'preview-frame', src: p.file, title: p.name + ' preview', style: 'height:' + Math.min(p.height + 24, 2400) + 'px', loading: 'lazy' }),
        p.notes ? h('div', { class: 'prose', html: p.notes }) : null]);
      Array.prototype.forEach.call(chips.children, function (b) { b.style.borderColor = b.textContent === p.name ? 'var(--accent)' : ''; });
    }
    PREVIEWS.forEach(function (p) { chips.appendChild(h('button', { class: 'chip', type: 'button', onclick: function () { showPreview(p); } }, p.name)); });
    var page = h('div', { class: 'page' }, pageHead('Components', 'Messages iOS build previews', 'Components of the Messages iOS app redrawn in HTML from its Swift code, in light and dark. These show the iOS build, not Figma; there is no Android build of Messages yet.'), chips, holder);
    showPreview(PREVIEWS.filter(function (p) { return p.name === state.preview; })[0] || PREVIEWS[0]);
    return page;
  }
  function simpleTokenPage(title, lead, tokens, heading) {
    return h('div', { class: 'page' }, pageHead('Foundations', title, lead, null), tokenBlocks(tokens, heading));
  }

  // ---- routes and the section list -----------------------------------------------------------------------------
  var routes = {}, navModel = [];
  function route(group, slug, label, render, badge) {
    routes[slug] = { render: render };
    var g = navModel.filter(function (x) { return x[0] === group; })[0];
    if (!g) { g = [group, []]; navModel.push(g); }
    g[1].push([slug, label, badge]);
  }
  route('Start', 'overview', 'Overview', overview);
  C.pages.forEach(function (p) {
    if (p.slug === 'cover') return;
    route(p.group, p.slug, p.name, function () { return figmaPage(p, NATIVE[p.slug] ? NATIVE[p.slug]() : null); }, p.components.length || p.assetCount || '');
    if (p.slug === 'platform-ios-and-android') {
      route('Foundations', 'product-layer', 'Product layer', function () {
        return simpleTokenPage('Product layer', 'The few values Messages changes from the core. Semantic tokens alias these, so one switch re-values the whole product.', col('Product'), 'Product tokens');
      }, col('Product').length);
      route('Foundations', 'primitives', 'Primitives', function () {
        return simpleTokenPage('Primitives', 'Raw values. Components never bind to these; they exist so semantic tokens have something to point at.', col('Primitives'), 'Primitive values');
      }, col('Primitives').length);
    }
  });
  if (PREVIEWS.length) route('Components', 'build-previews', 'Messages iOS build previews', previewsPage, PREVIEWS.length);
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
  (function () {
    var seg = document.getElementById('seg-product');
    function paint() { Array.prototype.forEach.call(seg.children, function (b) { b.setAttribute('aria-pressed', b.dataset.v === state.product ? 'true' : 'false'); }); }
    seg.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      state.product = b.dataset.v; store.set('product', b.dataset.v); paint();
      var y = window.scrollY; render(); window.scrollTo(0, y);
    });
    paint();
  })();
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
    T.tokens.forEach(function (t) { index.push({ kind: 'Token', text: t.name, extra: t.key + ' ' + (t.platforms.ios.name || '') + ' ' + (t.platforms.android.name || '') + ' ' + t.cssName, where: t.collection, slug: tokenRoute(t), target: 't-' + t.id }); });
    T.textStyles.forEach(function (s) { index.push({ kind: 'Text style', text: s.name, extra: '', where: 'Typography', slug: 'typography', target: 'ts-' + styleId(s.name) }); });
    C.pages.forEach(function (p) {
      if (p.slug === 'cover') return;
      index.push({ kind: 'Page', text: p.name, extra: '', where: p.group, slug: p.slug });
      p.components.forEach(function (c) { index.push({ kind: 'Component', text: c.name, extra: '', where: p.name, slug: p.slug, target: 'c-' + c.id }); });
      p.sections.forEach(function (s) { index.push({ kind: 'Section', text: s.title, extra: s.lead.join(' '), where: p.name, slug: p.slug, target: 's-' + s.id }); });
    });
    ICONS.forEach(function (i) { index.push({ kind: 'Icon', text: i.name, extra: i.figmaName, where: FAMILY[i.family], slug: 'iconography', icon: i }); });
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
    if (!hits.length) resEl.appendChild(h('div', { class: 'none' }, 'Nothing matches “' + qEl.value.trim() + '”. Try a token path such as bg/surface, a code name, a component or an icon.'));
    hits.slice(0, 40).forEach(function (x, n) {
      var it = x[1];
      resEl.appendChild(h('button', { type: 'button', class: n === 0 ? 'on' : '', onclick: function () { pick(it); } }, h('span', { class: 'kind' }, it.kind), h('span', { class: 'what' }, it.text), h('span', { class: 'where' }, it.where)));
    });
    resEl.hidden = false;
  }
  function pick(it) {
    resEl.hidden = true; qEl.value = '';
    if (it.icon) { store.set('iconFamily', it.icon.family); state.iconQuery = it.icon.name; }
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
