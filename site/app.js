/* Equal Design System site. Everything shown comes from data/*.js, which scripts/build_site.py writes from the repository's files. */
(function () {
  'use strict';
  var T = window.DS_TOKENS, C = window.DS_COMPONENTS, ICONS = window.DS_ICONS || [], ILLS = window.DS_ILLUSTRATIONS || [],
    G = window.DS_GUIDES, PREVIEWS = window.DS_PREVIEWS || [], META = window.DS_META, CHANGES = (window.DS_CHANGES || {}).entries || [],
    CODE = window.DS_CODE || { components: [], platforms: [], styles: [], coverage: {}, noComponent: [], helpers: [] };
  var root = document.documentElement, main = document.getElementById('main'), nav = document.getElementById('nav');

  // ---- helpers ------------------------------------------------------------------------------------------------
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
  var state = { brand: store.get('brand', 'equal-ai'), target: null, tokenQuery: '', tokenGroup: '', tokenOpen: null };
  if (state.brand !== 'equal-ai' && state.brand !== 'messages') state.brand = 'equal-ai';
  var BRAND = { 'equal-ai': 'Old UI', 'messages': 'Messages+revamp' };   // the two styles of Equal AI; the ids never change
  var FIGMA = 'https://www.figma.com/design/' + META.figma.file + '/';
  var EXPORTED = META.figma.exportedAt.slice(0, 10);
  function figmaLink(id, label) {
    return h('a', { class: 'ext', href: FIGMA + '?node-id=' + String(id).replace(':', '-'), target: '_blank', rel: 'noopener' }, (label || 'Open in Figma') + ' ↗');
  }
  function copyBtn(text) {
    return h('button', { class: 'copy', type: 'button', onclick: function (e) {
      e.stopPropagation();
      var b = e.currentTarget, done = function (ok) { b.textContent = ok ? 'Copied' : 'Failed'; setTimeout(function () { b.textContent = 'Copy'; }, 1400); };
      try { navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); }); } catch (err) { done(false); }
    } }, 'Copy');
  }
  function code(text) { return h('span', { class: 'codeline' }, h('code', {}, text), copyBtn(text)); }
  function jump(id) { var el = document.getElementById(id); if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  function title(s) { return s.charAt(0).toUpperCase() + s.slice(1).replace(/-/g, ' '); }

  // ---- tokens -------------------------------------------------------------------------------------------------
  var byName = {};
  T.tokens.forEach(function (t) { byName[t.name] = t; });
  function val(t, theme, platform, brand) { return t.resolved[(brand || state.brand) + '.' + (theme || 'light') + '.' + (platform || 'ios')]; }
  function css(c) {
    if (!c || !c.hex) return 'transparent';
    if (c.alpha === 1) return c.hex;
    return 'rgba(' + parseInt(c.hex.slice(1, 3), 16) + ',' + parseInt(c.hex.slice(3, 5), 16) + ',' + parseInt(c.hex.slice(5, 7), 16) + ',' + c.alpha + ')';
  }
  var WEIGHT = { 100: 'Thin', 200: 'ExtraLight', 300: 'Light', 400: 'Regular', 500: 'Medium', 600: 'SemiBold', 700: 'Bold', 800: 'ExtraBold', 900: 'Black' };
  function pct(n) { return Math.round(n * 10000) / 100 + '%'; }
  function fmt(t, v, platform) {
    switch (t.type) {
      case 'color': return v.alpha === 1 ? v.hex : v.hex + ' at ' + pct(v.alpha);
      case 'dimension': return v.value + (t.units ? ' ' + (platform ? t.units[platform] : (t.units.ios + ' · ' + t.units.android)) : '');
      case 'duration': return v.value + ' ' + v.unit;
      case 'number': return t.shownAsPercent ? pct(v) : (t.name.indexOf('typography.tracking.') === 0 ? v + '% of the font size' : String(v));
      case 'fontWeight': return v + ' ' + (WEIGHT[v] || '');
      case 'boolean': return v ? 'Yes' : 'No';
      default: return String(v);
    }
  }
  function chip(c, dark) { return h('span', { class: 'chipc ' + (dark ? 'd' : 'l'), title: fmt({ type: 'color' }, c) }, h('i', { style: 'background:' + css(c) })); }
  function preview(t) {
    var v = val(t);
    if (t.type === 'color') return t.variesBy.indexOf('theme') >= 0 ? [chip(val(t, 'light')), chip(val(t, 'dark'), true)] : chip(v);
    if (t.type === 'dimension') {
      var n = v.value, g = t.name.split('.')[0];
      if (g === 'spacing' || t.name.indexOf('padding') >= 0) return h('span', { class: 'bar', style: 'width:' + Math.min(n, 100) + 'px' });
      if (g === 'radius') return h('span', { class: 'shape', style: 'border-radius:' + Math.min(n, 18) + 'px' });
      if (g === 'stroke') return h('span', { class: 'rule', style: 'height:' + Math.max(n, 0.5) + 'px' });
      if (g === 'size') return h('span', { class: 'dot', style: 'width:' + Math.min(n, 36) + 'px;height:' + Math.min(n, 36) + 'px' });
    }
    if (t.type === 'number' && t.shownAsPercent) return h('span', { class: 'opq', style: 'opacity:' + v });
    return null;
  }
  function valueText(t) {
    var el = h('div', { class: 'tok-val' });
    if (t.variesBy.indexOf('platform') >= 0) add(el, ['iOS ' + fmt(t, val(t, 'light', 'ios'), 'ios'), h('small', {}, 'Android ' + fmt(t, val(t, 'light', 'android'), 'android'))]);
    else if (t.variesBy.indexOf('theme') >= 0) add(el, [fmt(t, val(t, 'light')), h('small', {}, 'Dark ' + fmt(t, val(t, 'dark')))]);
    else add(el, fmt(t, val(t)));
    return el;
  }
  function androidRef(t) {
    var kind = { color: 'color', dimension: 'dimen', number: 'dimen', fontWeight: 'integer', fontFamily: 'string', boolean: 'bool' }[t.type] || (val(t).unit === 'ms' ? 'integer' : 'dimen');
    return '@' + kind + '/' + t.names.android;
  }
  function tokenChip(name) {
    var t = byName[name];
    if (!t) return h('span', { class: 'chip' }, name);
    return h('button', { class: 'chip', type: 'button', onclick: function (e) { e.stopPropagation(); goToken(name); } },
      t.type === 'color' ? h('i', { style: 'background:' + css(val(t)) }) : null, name);
  }
  var MODE = { 'Equal AI with Old UI': 'Old UI', 'Equal AI with Messages+revamp': 'Messages+revamp', 'Equal AI (core)': 'Old UI', 'Messages (extension)': 'Messages+revamp', 'Value': '' };
  function detail(t) {
    var box = h('div', { class: 'tok-detail' });
    function sec(label) { var s = h('div', {}, h('h4', {}, label)); box.appendChild(s); return s; }
    var palette = t.name.indexOf('palette.') === 0;
    // values in every combination that matters
    var axes = [['brand', ['equal-ai', 'messages'], BRAND], ['theme', ['light', 'dark'], { light: 'Light', dark: 'Dark' }], ['platform', ['ios', 'android'], { ios: 'iOS', android: 'Android' }]]
      .filter(function (a) { return t.variesBy.indexOf(a[0]) >= 0; });
    var dl = h('dl', { class: 'kv' });
    if (!axes.length) add(dl, [h('dt', {}, 'Everywhere'), h('dd', {}, fmt(t, val(t)))]);
    else {
      var combos = [{}];
      axes.forEach(function (a) { var next = []; combos.forEach(function (c) { a[1].forEach(function (o) { var n = {}; for (var k in c) n[k] = c[k]; n[a[0]] = o; next.push(n); }); }); combos = next; });
      combos.forEach(function (c) {
        var label = axes.map(function (a) { return a[2][c[a[0]]]; }).join(' · ');
        add(dl, [h('dt', {}, label), h('dd', {}, fmt(t, val(t, c.theme, c.platform, c.brand), c.platform))]);
      });
    }
    add(sec('Value'), dl);
    var aliases = Object.keys(t.values).filter(function (m) { return typeof t.values[m] === 'string' && t.values[m].charAt(0) === '{'; });
    if (aliases.length) {
      var al = h('dl', { class: 'kv' });
      aliases.forEach(function (m) { add(al, [h('dt', {}, (MODE[m] != null ? MODE[m] : m) || 'Always'), h('dd', {}, tokenChip(t.values[m].slice(1, -1)))]); });
      add(sec('Points to'), al);
    }
    if (t.spring) add(sec('Spring'), h('span', {}, 'Response ' + fmt(t, val(t)) + ', damping ' + t.spring.dampingFraction));
    if (t.easing) add(sec('Easing'), h('code', {}, 'cubic-bezier(' + t.easing.join(', ') + ')'));
    if (palette) add(sec('Use'), h('span', { class: 'sub' }, 'A raw palette colour. Screens and components use the semantic colour that points to it.'));
    else {
      var use = h('dl', { class: 'kv' });
      add(use, [h('dt', {}, 'iOS'), h('dd', {}, code(t.names.swift)), h('dt', {}, 'Android'), h('dd', {}, code(androidRef(t))), h('dt', {}, 'Web'), h('dd', {}, code('var(' + t.names.css + ')'))]);
      add(sec('Use it in code'), use);
      var apps = h('dl', { class: 'kv' });
      [['ios', 'iOS apps'], ['android', 'Android app']].forEach(function (p) {
        add(apps, [h('dt', {}, p[1]), h('dd', {}, t.appCode[p[0]] ? h('code', {}, t.appCode[p[0]]) : 'No constant yet' + (t.appCodeNote[p[0]] ? ' (' + t.appCodeNote[p[0]] + ')' : ''))]);
      });
      add(sec('In today’s app code'), apps);
    }
    if (t.usedCount) {
      add(sec('Used by'), h('div', { class: 'chips' }, t.usedBy.map(function (u) { return h('button', { class: 'chip', type: 'button', onclick: function () { go(u[0], 'c-' + u[1]); } }, u[2]); }),
        t.usedCount > t.usedBy.length ? h('span', { class: 'count' }, '+' + (t.usedCount - t.usedBy.length) + ' more') : null));
    }
    add(sec('In Figma'), h('span', {}, h('code', {}, t.figma.name), ' in the ' + t.figma.collection + ' collection'));
    return box;
  }
  function tokenRow(t, open) {
    var badges = [];
    if (t.deprecated) badges.push(h('span', { class: 'badge' }, 'Retired'));
    if (t.origin === 'messages') badges.push(h('span', { class: 'badge msg' }, 'Messages+revamp only'));
    else if (t.variesBy.indexOf('brand') >= 0) badges.push(h('span', { class: 'badge' }, 'Differs by brand'));
    var row = h('div', { class: 'tok', id: 't-' + t.figma.id });
    var btn = h('button', { class: 'tok-main', type: 'button', 'aria-expanded': 'false' },
      h('div', { class: 'tok-prev' }, preview(t)),
      h('div', {}, h('span', { class: 'tok-name' }, t.name), badges.length ? h('span', { class: 'tok-badges' }, badges) : null, t.description ? h('span', { class: 'tok-desc' }, t.description) : null),
      valueText(t));
    function toggle() {
      var isOpen = btn.getAttribute('aria-expanded') === 'true';
      if (isOpen) { row.lastChild.remove(); btn.setAttribute('aria-expanded', 'false'); }
      else { row.appendChild(detail(t)); btn.setAttribute('aria-expanded', 'true'); }
    }
    btn.addEventListener('click', toggle);
    row.appendChild(btn);
    if (open) toggle();
    return row;
  }
  function tokenList(tokens, openName) { return h('div', { class: 'tokens' }, tokens.map(function (t) { return tokenRow(t, t.name === openName); })); }
  function section(label, tokens, sub) {
    if (!tokens.length) return null;
    return h('div', { class: 'block' }, h('h2', {}, label), sub ? h('p', { class: 'sub' }, sub) : null, tokenList(tokens));
  }
  function fold(label, tokens, open) {
    if (!tokens.length) return null;
    return h('details', { class: 'fold', open: open }, h('summary', {}, label, h('small', {}, String(tokens.length))), tokenList(tokens));
  }
  function group(prefix, depth) {
    var out = [], idx = {};
    T.tokens.forEach(function (t) {
      if (t.name.indexOf(prefix + '.') !== 0) return;
      var key = t.name.split('.')[depth];
      if (!(key in idx)) { idx[key] = out.length; out.push([key, []]); }
      out[idx[key]][1].push(t);
    });
    return out;
  }
  function inGroup(prefix) { return T.tokens.filter(function (t) { return t.name.indexOf(prefix + '.') === 0; }); }

  // ---- pages from the Figma file ------------------------------------------------------------------------------
  var pageBySlug = {};
  C.pages.forEach(function (p) { pageBySlug[p.slug] = p; });
  var imageOpener = null;   // what had the focus when a picture was opened full size, so closing gives it back
  function openImage(src, alt) {
    var box = document.getElementById('lightbox'), img = document.getElementById('lightbox-img');
    if (box.hidden) imageOpener = document.activeElement;
    img.src = src; img.alt = alt; box.hidden = false; document.getElementById('lightbox-close').focus();
  }
  function closeImage() {
    var box = document.getElementById('lightbox');
    if (box.hidden) return;
    box.hidden = true;
    if (imageOpener && document.contains(imageOpener)) imageOpener.focus();
    imageOpener = null;
  }
  // The layer trees of a page's documentation, loaded when the page is first opened.
  var layerWaiters = {};
  function loadLayers(slug, done) {
    var have = window.DS_LAYERS && window.DS_LAYERS[slug];
    if (have) return done(have);
    if (layerWaiters[slug]) return layerWaiters[slug].push(done);
    layerWaiters[slug] = [done];
    var sc = document.createElement('script');
    sc.src = 'data/layers/' + slug + '.js?v=' + (META.stamp || META.built);
    sc.onload = sc.onerror = function () { var d = (window.DS_LAYERS || {})[slug] || null; layerWaiters[slug].forEach(function (f) { f(d); }); delete layerWaiters[slug]; };
    document.head.appendChild(sc);
  }
  function firstText(n) { if (n.k === 'T') return n.s.map(function (g) { return g.t; }).join(''); var c = n.c || []; for (var i = 0; i < c.length; i++) { var t = firstText(c[i]); if (t) return t; } return ''; }
  // Draw a section live. Its title and lead text are set by the site; everything else is drawn from the layers.
  function drawSection(holder, tree, data, sectionTitle) {
    holder.textContent = ''; holder.classList.remove('wait');
    var kids = (tree.c || []).filter(function (c, i) { return c.k !== 'T' && !(i === 0 && c.k === 'F' && firstText(c) === sectionTitle); });
    if (!kids.length) { holder.remove(); return; }
    holder.style.gap = (tree.g || 16) + 'px';
    kids.forEach(function (k) { holder.appendChild(window.EqualRender.block(k, data, state.brand)); });
    window.EqualRender.fit(holder, 0.4);
    requestAnimationFrame(function () { window.EqualRender.fit(holder, 0.4); });
  }
  var observer = 'IntersectionObserver' in window ? new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting && e.target._draw) { var f = e.target._draw; e.target._draw = null; observer.unobserve(e.target); f(); } });
  }, { rootMargin: '900px 0px' }) : null;
  function sectionBlock(s, slug) {
    var alt = s.title + (s.lead.length ? '. ' + s.lead.join(' ') : '');
    var holder = h('div', { class: 'live wait', style: 'min-height:' + Math.min(Math.round(s.image.height * 0.5), 600) + 'px' });
    function fallback() { holder.replaceWith(h('button', { class: 'shot', type: 'button', 'aria-label': 'Open full size: ' + s.title, onclick: function () { openImage(s.image.file, alt); } },
      h('img', { src: s.image.file, width: s.image.width, height: s.image.height, alt: alt, loading: 'lazy' }))); }
    holder._draw = function () {
      loadLayers(slug, function (data) {
        var tree = data && data.sections[s.id];
        if (!tree || !window.EqualRender) return fallback();
        holder.style.minHeight = '';
        try { drawSection(holder, tree, data, s.title); } catch (err) { fallback(); }
      });
    };
    if (observer) observer.observe(holder); else holder._draw();
    return h('section', { class: 'fsec', id: 's-' + s.id },
      h('header', {}, h('h3', {}, s.title), h('button', { class: 'cmp-link', type: 'button', onclick: function () { openImage(s.image.file, alt); } }, 'Figma image'), figmaLink(s.id)),
      s.lead.map(function (t) { return h('p', { class: 'lead-text' }, t); }), holder);
  }
  function figmaDocs(slug, heading) {
    var p = pageBySlug[slug];
    if (!p || !p.sections.length) return null;
    return h('div', { class: 'block' }, h('h2', {}, heading || 'Guidelines'),
      h('p', { class: 'sub' }, 'Drawn live from the Figma layers with the tokens on this site.'), p.sections.map(function (x) { return sectionBlock(x, slug); }));
  }
  function componentBlock(c) {
    var groups = {};
    c.tokens.forEach(function (n) { var g = n.split('.')[0]; (groups[g] = groups[g] || []).push(n); });
    var props = Object.keys(c.properties), long = c.description.length > 360;
    var first = long ? c.description.slice(0, c.description.indexOf('. ', 120) + 1 || 360) : c.description;
    return h('article', { class: 'comp card', id: 'c-' + c.id },
      h('header', {}, h('h3', {}, c.name), c.variants.length ? h('span', { class: 'badge' }, c.variants.length + ' variants') : null,
        c.brands.map(function (b) { return h('span', { class: 'badge' + (b === 'messages' ? ' msg' : '') }, BRAND[b] || b); }), figmaLink(c.id)),
      c.description ? h('p', { class: 'desc' }, first) : null,
      long ? h('details', { class: 'more' }, h('summary', {}, 'Full specification'), h('p', { class: 'desc', style: 'margin-top:8px' }, c.description)) : null,
      props.length ? [h('h4', {}, 'Properties'), h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Property'), h('th', {}, 'Type'), h('th', {}, 'Default'), h('th', {}, 'Options'))),
        h('tbody', {}, props.map(function (k) { var p = c.properties[k]; return h('tr', {}, h('td', {}, h('code', {}, k)), h('td', {}, p.type), h('td', {}, String(p['default'])), h('td', {}, (p.options || []).join(' · '))); }))))] : null,
      Object.keys(groups).length ? [h('h4', {}, 'Tokens'), h('div', { class: 'chips' }, c.tokens.map(tokenChip))] : null,
      c.textStyles.length ? [h('h4', {}, 'Text styles'), h('div', { class: 'chips' }, c.textStyles.map(function (s) { return h('button', { class: 'chip', type: 'button', onclick: function () { go('typography', 'ts-' + s); } }, s); }))] : null,
      c.elevation.length ? [h('h4', {}, 'Elevation'), h('div', { class: 'chips' }, c.elevation.map(function (s) { return h('span', { class: 'chip' }, s); }))] : null,
      codeOf[c.id] ? [h('h4', {}, 'Code'), codeLines(codeOf[c.id])] : null);
  }

  // ---- component code (code/index.json) ---------------------------------------------------------------------
  var codeOf = {};
  CODE.components.forEach(function (c) { codeOf[c.id] = c; });
  var CODE_STATUS = { built: 'Built', partial: 'Partial', none: 'Not built yet' };
  // what one platform has for one component: the file, the symbols, and what is missing when it is partial
  function codeCell(entry) {
    if (!entry || entry.status === 'none') return h('span', { class: 'code-none' }, 'Not built yet');
    var files = [], by = {}, notes = [];
    entry.symbols.forEach(function (x) {
      if (!by[x.file]) { by[x.file] = []; files.push(x.file); }
      by[x.file].push(x.symbol);
      if (x.partial && notes.indexOf(x.partial) < 0) notes.push(x.partial);
    });
    return h('div', { class: 'code-cell' }, files.map(function (f) { return h('div', {}, h('code', {}, f), h('span', { class: 'code-sym' }, by[f].join(', '))); }),
      entry.status === 'partial' ? h('div', { class: 'code-note' }, h('span', { class: 'pill bad' }, 'Partial'), notes.length ? notes.join('. ') : 'Not in every style: ' + entry.styles.map(function (b) { return BRAND[b]; }).join(', ') + ' only') : null);
  }
  function codeLines(c) {
    var dl = h('dl', { class: 'kv' });
    CODE.platforms.forEach(function (p) { add(dl, [h('dt', {}, p.title), h('dd', {}, codeCell(c.code[p.id]))]); });
    return dl;
  }
  function codePage() {
    var total = CODE.components.length, show = state.codeShow || 'all', holder = h('div', { class: 'block' });
    var sel = h('select', { 'aria-label': 'Show', id: 'code-show' }, [['all', 'All components'], ['code', 'With code'], ['none', 'Not built yet']].map(function (o) {
      return h('option', { value: o[0], selected: o[0] === show }, o[1]); }));
    var count = h('span', { class: 'sub' });
    function has(c) { return CODE.platforms.some(function (p) { return c.code[p.id].status !== 'none'; }); }
    function draw() {
      holder.textContent = '';
      var groups = [], byPage = {}, n = 0;
      CODE.components.forEach(function (c) {
        if ((show === 'code' && !has(c)) || (show === 'none' && has(c))) return;
        if (!byPage[c.pageSlug]) { byPage[c.pageSlug] = [c.page, c.pageSlug, []]; groups.push(byPage[c.pageSlug]); }
        byPage[c.pageSlug][2].push(c); n++;
      });
      count.textContent = n + ' of ' + total + ' components';
      groups.forEach(function (g) {
        holder.appendChild(h('div', { class: 'card' }, h('h3', { class: 'code-group' }, g[0]), h('div', { class: 'scroll' }, h('table', { class: 'code-table' },
          h('thead', {}, h('tr', {}, h('th', {}, 'Component'), CODE.platforms.map(function (p) { return h('th', {}, p.title); }))),
          h('tbody', {}, g[2].map(function (c) {
            return h('tr', {}, h('td', {}, routes[c.pageSlug] ? h('button', { class: 'linkish', type: 'button', onclick: function () { go(c.pageSlug, 'c-' + c.id); } }, c.name) : h('strong', {}, c.name),
              h('div', { class: 'code-tags' }, c.styles.map(function (b) { return h('span', { class: 'badge' + (b === 'messages' ? ' msg' : '') }, BRAND[b] || b); }),
                c.state !== 'current' ? h('span', { class: 'badge' }, c.state === 'retired' ? 'Retired' : 'Draft') : null)),
              CODE.platforms.map(function (p) { return h('td', {}, codeCell(c.code[p.id])); }));
          }))))));
      });
    }
    sel.addEventListener('change', function () { show = state.codeShow = sel.value; draw(); });
    draw();
    var page = h('div', { class: 'page' }, head('Resources', 'Component code', 'Starter code for the components, in SwiftUI, Jetpack Compose and React, built on the generated tokens. It lives in the code folder of the design system repository, and the equal-ds plugin takes its copy from there. This page lists what is built and where.'),
      h('div', { class: 'grid' }, CODE.platforms.map(function (p) {
        var r = CODE.coverage[p.id].all;
        return h('div', { class: 'tile' }, h('b', {}, (r.built + r.partial) + ' of ' + r.total), h('span', {}, p.title + ': ' + r.built + ' built, ' + r.partial + ' partial, ' + r.none + ' not built yet'), h('span', {}, h('code', {}, p.folder + '/')));
      })),
      h('div', { class: 'block' }, h('h2', {}, 'By style'),
        h('p', { class: 'sub' }, 'A component that exists in both styles has one piece of code that follows the style in use. Each row counts the components of that style.'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Platform'), h('th', {}, 'Style'), h('th', {}, 'Built'), h('th', {}, 'Partial'), h('th', {}, 'Not built yet'), h('th', {}, 'Components'))),
          h('tbody', {}, CODE.platforms.map(function (p) { return CODE.styles.map(function (st) { var r = CODE.coverage[p.id][st.id];
            return h('tr', {}, h('td', {}, p.title), h('td', {}, st.name), h('td', {}, String(r.built)), h('td', {}, String(r.partial)), h('td', {}, String(r.none)), h('td', {}, String(r.total))); }); })))))),
      h('div', { class: 'block' }, h('h2', {}, 'Every component'),
        h('p', { class: 'sub' }, 'Built means the code has the component’s variants and states. It does not mean every value was compared with Figma. Partial says what is missing. The repository is private, so these are paths in it, not links. Icons and illustrations are assets and are not counted.'),
        h('div', { class: 'toolbar' }, sel, count)),
      holder);
    if (CODE.noComponent.length) page.appendChild(h('div', { class: 'block' }, h('h2', {}, 'Code with no component'),
      h('p', { class: 'sub' }, 'Real interface code that the design system has no component for yet.'),
      h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'File'), h('th', {}, 'Symbol'), h('th', {}, 'What it is'))),
        h('tbody', {}, CODE.noComponent.map(function (x) { return h('tr', {}, h('td', {}, h('code', {}, x.file)), h('td', {}, h('code', {}, x.symbol)), h('td', {}, x.note)); })))))));
    return page;
  }
  function head(eyebrow, name, lead, figmaId) {
    return h('header', {}, h('p', { class: 'eyebrow' }, eyebrow), h('h1', {}, name), lead ? h('p', { class: 'lead' }, lead) : null,
      figmaId ? h('div', { class: 'head-row' }, figmaLink(figmaId, 'Open in Figma')) : null);
  }
  function intro(slug) { var p = pageBySlug[slug]; return p && p.intro.length ? p.intro[p.intro.length - 1] : ''; }
  function componentPage(p) {
    var page = h('div', { class: 'page' }, head('Components', p.name, intro(p.slug), p.id));
    if (p.components.length > 1) page.appendChild(h('div', { class: 'toc' }, p.components.map(function (c) { return h('button', { class: 'chip', type: 'button', onclick: function () { jump('c-' + c.id); } }, c.name); })));
    if (p.sections.length) page.appendChild(h('div', { class: 'block' }, h('h2', {}, 'Design'), h('p', { class: 'sub' }, 'Drawn live from the Figma layers with the tokens on this site. Anything not pinned to a brand in Figma follows the brand switch.'), p.sections.map(function (x) { return sectionBlock(x, p.slug); })));
    if (p.components.length) page.appendChild(h('div', { class: 'block' }, h('h2', {}, 'Specification'), h('p', { class: 'sub' }, 'Each component’s properties and the tokens it is built from.'), p.components.map(componentBlock)));
    return page;
  }
  function docPage(slug, eyebrow, name) {
    var p = pageBySlug[slug];
    return h('div', { class: 'page' }, head(eyebrow, name || p.name, intro(slug), p.id), p.sections.map(function (x) { return sectionBlock(x, slug); }));
  }

  // ---- foundations --------------------------------------------------------------------------------------------
  var COLOR_GROUPS = [['bg', 'Backgrounds'], ['text', 'Text'], ['button', 'Buttons'], ['action', 'Actions'], ['stroke', 'Borders'], ['fill', 'Fills'], ['feedback', 'Feedback'], ['state', 'States'], ['brand', 'Brand']];
  function colorPage() {
    var page = h('div', { class: 'page' }, head('Foundations', 'Colour', intro('color'), pageBySlug.color.id),
      h('p', { class: 'sub' }, 'Showing ' + BRAND[state.brand] + '. Each colour has a light and a dark value; select one for its details. Use the switch in the top bar for the other brand.'));
    COLOR_GROUPS.forEach(function (g) { add(page, section(g[1], inGroup('color.' + g[0]))); });
    var comp = group('color.component', 2);
    page.appendChild(h('div', { class: 'block' }, h('h2', {}, 'Component colours'), h('p', { class: 'sub' }, 'Colours that belong to one component. Use them only inside that component.'),
      comp.map(function (g) { return fold(title(g[0]), g[1]); })));
    page.appendChild(h('div', { class: 'block' }, h('h2', {}, 'Palette'), h('p', { class: 'sub' }, 'The raw colours behind the semantic ones. Not for direct use: a screen picks a semantic colour above.'),
      group('palette', 1).map(function (g) { return fold(title(g[0]), g[1]); })));
    add(page, figmaDocs('color'));
    return page;
  }
  // a text style's values on one platform for the brand on show; a few styles differ by brand
  function styleValues(s, plat) { var b = s.brands && s.brands[state.brand]; return (b && b[plat]) || s.platforms[plat]; }
  function specimen(s, plat) {
    var m = styleValues(s, plat);
    var ls = m.letterSpacing.unit === 'percent' ? (m.letterSpacing.value / 100) + 'em' : m.letterSpacing.value + 'px';
    return 'font-family:"' + m.fontFamily + '",var(--font);font-size:' + m.fontSize + 'px;line-height:' + m.lineHeight + 'px;font-weight:' + m.fontWeight + ';letter-spacing:' + ls + (m.italic ? ';font-style:italic' : '');
  }
  function typeLine(m, unit) { return m.fontSize + '/' + m.lineHeight + ' ' + unit + ' · ' + (WEIGHT[m.fontWeight] || m.fontWeight) + (m.italic ? ' Italic' : ''); }
  function textRow(s, sample) {
    var i = styleValues(s, 'ios'), a = styleValues(s, 'android'), same = JSON.stringify(i) === JSON.stringify(a);
    return h('div', { class: 'spec', id: 'ts-' + s.name },
      h('div', {}, h('span', { class: 'tok-name' }, s.name), s.origin === 'messages' ? h('span', { class: 'tok-badges' }, h('span', { class: 'badge msg' }, 'Messages+revamp only')) : null),
      h('div', { class: 'sample', style: specimen(s, 'ios') }, sample),
      h('div', { class: 'meta' }, same ? h('span', {}, h('b', {}, 'iOS and Android '), typeLine(i, 'pt · sp')) : [h('span', {}, h('b', {}, 'iOS '), typeLine(i, 'pt')), h('span', {}, h('b', {}, 'Android '), typeLine(a, 'sp'))],
        i.letterSpacing.value ? h('span', {}, 'Tracking ' + i.letterSpacing.value + (i.letterSpacing.unit === 'percent' ? '%' : ' px')) : null),
      s.description ? h('span', { class: 'tok-desc' }, s.description.split('\n')[0]) : null,
      h('details', { class: 'more' }, h('summary', {}, 'Code'), h('dl', { class: 'kv', style: 'margin-top:8px' },
        h('dt', {}, 'iOS'), h('dd', {}, code('EqualTokens.Text.' + swiftMember(s.name))),
        h('dt', {}, 'Built from'), h('dd', {}, h('div', { class: 'chips' }, Object.keys(s.boundTo).map(function (k) { return tokenChip(s.boundTo[k]); }))),
        h('dt', {}, 'Figma style'), h('dd', {}, h('code', {}, s.figma.name)))));
  }
  function swiftMember(name) {
    var w = [];
    name.split('.').slice(1).forEach(function (p) { p.replace(/([a-z0-9])([A-Z])/g, '$1 $2').split(/[^A-Za-z0-9]+/).forEach(function (x) { if (x) w.push(x); }); });
    return w.map(function (x, i) { return i ? x.charAt(0).toUpperCase() + x.slice(1) : x.charAt(0).toLowerCase() + x.slice(1); }).join('');
  }
  function typographyPage() {
    function styles(prefix) { return T.textStyles.filter(function (s) { return s.name.indexOf(prefix) === 0; }); }
    function list(prefix, sample) { return h('div', { class: 'tokens' }, styles(prefix).map(function (s) { return textRow(s, sample); })); }
    return h('div', { class: 'page' }, head('Foundations', 'Typography', intro('typography'), pageBySlug.typography.id),
      h('div', { class: 'block' }, h('h2', {}, 'Text roles'),
        h('p', { class: 'sub' }, 'A screen picks a role, never a size. Roles are the same on both platforms; their sizes follow each platform’s own type scale, so the iOS and Android values can differ. Samples are drawn at the iOS size.'),
        list('text.role.', 'Call screening is on')),
      section('Typeface and tracking', T.tokens.filter(function (t) { return t.name.indexOf('typography.family.') === 0 || t.name.indexOf('typography.tracking.') === 0; })),
      h('div', { class: 'block' }, h('h2', {}, 'Platform type scales'), h('p', { class: 'sub' }, 'The scales the roles are built from: Apple’s text styles on iOS, the Material 3 scale on Android.'),
        h('details', { class: 'fold' }, h('summary', {}, 'iOS scale', h('small', {}, String(styles('text.scale-ios.').length))), list('text.scale-ios.', 'The quick brown fox')),
        h('details', { class: 'fold' }, h('summary', {}, 'Android scale', h('small', {}, String(styles('text.scale-android.').length))), list('text.scale-android.', 'The quick brown fox')),
        fold('Scale tokens', T.tokens.filter(function (t) { return t.name.indexOf('typography.ios.') === 0 || t.name.indexOf('typography.android.') === 0; })),
        fold('Role tokens (size, line height, weight)', inGroup('platform.type'))),
      figmaDocs('typography'));
  }
  function simpleFoundation(slug, name, groups) {
    var page = h('div', { class: 'page' }, head('Foundations', name, intro(slug), pageBySlug[slug].id));
    groups.forEach(function (g) { add(page, g); });
    add(page, figmaDocs(slug));
    return page;
  }
  function grouped(prefix, labels, sub) {
    return group(prefix, 1).map(function (g) { return section(labels[g[0]] || title(prefix + ' ' + g[0]), g[1], sub && sub[g[0]]); });
  }
  function elevationBlock() {
    return h('div', { class: 'block' }, h('h2', {}, 'Elevation'), h('p', { class: 'sub' }, 'Shadows for things that float. A card on the page has no shadow: it has an edge.'),
      h('div', { class: 'grid' }, T.elevation.map(function (e) {
        var shadow = e.layers.map(function (l) { return (l.inset ? 'inset ' : '') + l.offsetX.value + 'px ' + l.offsetY.value + 'px ' + l.blur.value + 'px ' + l.spread.value + 'px ' + css(l.color); }).join(', ');
        return h('div', { class: 'card', style: 'padding:12px' }, h('div', { class: 'shadow-wrap' }, h('div', { class: 'shadow-tile', style: 'box-shadow:' + shadow }, e.name.split('.').pop())),
          h('div', { class: 'tok-name', style: 'margin-top:10px' }, e.name),
          h('div', { class: 'tok-desc' }, e.layers.map(function (l) { return 'x ' + l.offsetX.value + ', y ' + l.offsetY.value + ', blur ' + l.blur.value + ', ' + fmt({ type: 'color' }, l.color); }).join(' / ')),
          e.description ? h('div', { class: 'tok-desc' }, e.description) : null);
      })));
  }

  // ---- icons and illustrations ---------------------------------------------------------------------------------
  var FAMILY = { messages: 'Messages+revamp', ios: 'Old UI · iOS', android: 'Old UI · Android' };
  var pairByName = {};
  META.iconPlatformMap.forEach(function (e) { pairByName[e.name] = e; });
  function iconsBlock() {
    var fam = store.get('iconFamily', 'messages');
    var seg = h('div', { class: 'seg', role: 'group', 'aria-label': 'Icon set' });
    var input = h('input', { type: 'search', placeholder: 'Find an icon', 'aria-label': 'Find an icon', value: state.iconQuery || '' });
    var count = h('span', { class: 'count' }), grid = h('div', { class: 'icons' }), det = h('div', { class: 'card icon-detail' });
    function showIcon(ic) {
      var pair = ic.family !== 'messages' ? pairByName[ic.name] : null, other = ic.family === 'ios' ? 'android' : 'ios';
      det.textContent = '';
      add(det, [h('div', { class: 'big', html: ic.svg }), h('div', { class: 'info' }, h('strong', {}, ic.name), h('span', { class: 'tok-desc' }, ic.size + ' px · ' + ic.file),
        pair ? h('span', { class: 'tok-desc' }, pair[other] ? 'Also drawn for ' + (other === 'ios' ? 'iOS' : 'Android') : 'Not drawn for ' + (other === 'ios' ? 'iOS' : 'Android') + ' yet') : null),
        h('button', { class: 'btn primary', type: 'button', onclick: function (e) { var b = e.currentTarget; try { navigator.clipboard.writeText(ic.svg).then(function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy SVG'; }, 1400); }); } catch (err) { b.textContent = 'Copy failed'; } } }, 'Copy SVG'),
        figmaLink(ic.id)]);
    }
    function draw() {
      var s = input.value.trim().toLowerCase();
      var list = ICONS.filter(function (i) { return i.family === fam && (!s || i.name.toLowerCase().indexOf(s) >= 0); });
      grid.textContent = '';
      list.forEach(function (ic) {
        grid.appendChild(h('button', { type: 'button', class: ic.svg.indexOf('currentColor') < 0 ? 'multi' : '', title: ic.name, onclick: function () { showIcon(ic); det.scrollIntoView({ block: 'nearest' }); } }, h('span', { html: ic.svg, style: 'display:contents' }), h('span', {}, ic.name)));
      });
      count.textContent = list.length + ' icons';
      Array.prototype.forEach.call(seg.children, function (b) { b.setAttribute('aria-pressed', b.dataset.v === fam ? 'true' : 'false'); });
      if (list.length) showIcon(list[0]); else det.textContent = 'No icon matches. Clear the search to see the whole set.';
    }
    Object.keys(FAMILY).forEach(function (k) { seg.appendChild(h('button', { type: 'button', 'data-v': k, onclick: function () { fam = k; store.set('iconFamily', k); draw(); } }, FAMILY[k])); });
    input.addEventListener('input', function () { state.iconQuery = input.value; draw(); });
    draw();
    return h('div', { class: 'block' }, h('h2', {}, 'Icon library'),
      h('p', { class: 'sub' }, 'Each platform draws icons its own way, so the Old UI set exists once for iOS and once for Android under the same names. Messages+revamp has its own set.'),
      h('div', { class: 'toolbar' }, seg, input, count), det, grid);
  }
  function illustrationsBlock() {
    return h('div', { class: 'block' }, h('h2', {}, 'Illustration library'), h('p', { class: 'sub' }, ILLS.length + ' illustrations. The same files serve both platforms.'),
      h('div', { class: 'ills' }, ILLS.map(function (i) {
        return h('figure', {}, h('button', { class: 'art' + (/dark/i.test(i.variant || '') ? ' dark' : ''), type: 'button', 'aria-label': 'Open ' + i.name, onclick: function () { openImage(i.file, i.name); } },
          h('img', { src: i.file, alt: i.name, loading: 'lazy' })),
          h('figcaption', {}, i.name, h('small', {}, (i.variant ? i.variant.replace('Theme=', '') + ' · ' : '') + i.width + ' × ' + i.height)));
      })));
  }

  // ---- get started --------------------------------------------------------------------------------------------
  function allOk() { return META.checks.every(function (c) { return c.ok; }); }
  function overview() {
    var cover = pageBySlug.cover.sections[0], n = META.counts;
    var cards = [['color', 'Colour', 'Semantic colours for light and dark, and the palette behind them.'], ['typography', 'Typography', 'Text roles and each platform’s type scale.'],
      ['spacing-and-layout', 'Spacing', 'The spacing scale and layout roles.'], ['radius-stroke-and-size', 'Shape & size', 'Radius, borders and sizes.'],
      ['elevation-opacity-and-motion', 'Elevation & motion', 'Shadows, opacity, durations and springs.'], ['iconography', 'Icons', n.icons + ' icons, as SVG.'],
      ['illustrations', 'Illustrations', n.illustrations + ' illustrations.'], ['buttons', 'Components', n.components + ' components with their variants and tokens.']];
    return h('div', { class: 'page' },
      h('header', {}, h('p', { class: 'eyebrow' }, 'Equal'), h('h1', {}, 'Equal Design System'),
        h('p', { class: 'lead' }, 'One design system for Equal AI in its two styles, Old UI and Messages+revamp, on iOS and Android. This site is the visual reference; the tokens and specifications live in the repository and in Figma.'),
        h('div', { class: 'head-row' }, h('span', { class: 'pill ' + (allOk() ? 'ok' : 'bad') }, allOk() ? 'In sync with Figma · ' + EXPORTED : 'Out of sync with Figma'), h('span', { class: 'pill' }, 'Version ' + META.version),
          h('a', { class: 'ext', href: FIGMA, target: '_blank', rel: 'noopener' }, 'Figma ↗'), META.repo ? h('a', { class: 'ext', href: META.repo, target: '_blank', rel: 'noopener' }, 'GitHub ↗') : null)),
      h('div', { class: 'grid', style: 'grid-template-columns:repeat(auto-fill,minmax(220px,1fr))' }, cards.map(function (c) { return h('a', { class: 'tile', href: '#' + c[0] }, h('strong', {}, c[1]), h('span', {}, c[2])); })),
      h('div', { class: 'block' }, h('h2', {}, 'How it is organised'),
        h('div', { class: 'grid', style: 'grid-template-columns:repeat(auto-fill,minmax(260px,1fr))' },
          h('a', { class: 'tile', href: '#brands' }, h('strong', {}, 'Two styles, one system'), h('span', {}, 'Equal AI with Old UI is the base. Equal AI with Messages+revamp uses the same tokens and changes ' + n.byBrand + ' of ' + n.semantic + ' values.')),
          h('a', { class: 'tile', href: '#platform-ios-and-android' }, h('strong', {}, 'The same on iOS and Android'), h('span', {}, 'Every token has one name and one value on both platforms. Only ' + n.byPlatform + ' follow a platform’s own conventions, such as the type scale.')),
          h('a', { class: 'tile', href: '#using-tokens' }, h('strong', {}, 'Use the tokens'), h('span', {}, 'Ready-made files for Swift, Android and CSS, generated from Figma.')))),
      coverBlock(cover));
  }
  function coverBlock(cover) {
    var holder = h('div', { class: 'live bare wait', style: 'min-height:240px' });
    loadLayers('cover', function (data) {
      var tree = data && data.sections[cover.id];
      if (!tree) { holder.replaceWith(h('img', { src: cover.image.file, alt: 'Cover of the Equal design system Figma file', width: cover.image.width, height: cover.image.height })); return; }
      holder.style.minHeight = ''; holder.classList.remove('wait');
      holder.appendChild(window.EqualRender.block(tree, data, 'equal-ai'));
      requestAnimationFrame(function () { window.EqualRender.fit(holder, 0.1); });
    });
    return holder;
  }
  function usingTokens() {
    var ex = byName['color.bg.surface'], sp = byName['spacing.scale.medium'], tx = byName['color.text.primary'];
    function pre(text) { return h('pre', { class: 'code' }, h('code', {}, text)); }
    return h('div', { class: 'page' }, head('Get started', 'Use the tokens', 'Tokens are the named values of the design system. Each has one name; every platform writes that name in its own style. The files below are generated from Figma, so they never drift.'),
      h('div', { class: 'block' }, h('h2', {}, 'One name, written each platform’s way'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Token'), h('th', {}, 'iOS (Swift)'), h('th', {}, 'Android'), h('th', {}, 'Web (CSS)'))),
          h('tbody', {}, [ex, tx, sp].map(function (t) { return h('tr', {}, h('td', {}, h('code', {}, t.name)), h('td', {}, h('code', {}, t.names.swift)), h('td', {}, h('code', {}, androidRef(t))), h('td', {}, h('code', {}, 'var(' + t.names.css + ')'))); })))))),
      h('div', { class: 'block' }, h('h2', {}, 'iOS'), h('p', { class: 'sub' }, 'Add dist/ios/EqualAI/EqualTokens.swift or dist/ios/Messages/EqualTokens.swift to your target. Colours follow light and dark on their own. Lengths are points.'),
        pre('Text("Call screening is on")\n    .foregroundColor(' + tx.names.swift + ')\n    .padding(' + sp.names.swift + ')\n    .background(' + ex.names.swift + ')')),
      h('div', { class: 'block' }, h('h2', {}, 'Android'), h('p', { class: 'sub' }, 'Copy dist/android/equal-ai/res (or messages/res) into your module. Dark values are in values-night. Lengths are dp, text sizes sp.'),
        pre('<TextView\n    android:textColor="' + androidRef(tx) + '"\n    android:padding="' + androidRef(sp) + '"\n    android:background="' + androidRef(ex) + '" />')),
      h('div', { class: 'block' }, h('h2', {}, 'Web'), h('p', { class: 'sub' }, 'Load dist/css/tokens.css. Set the brand and theme on any element.'),
        pre('<html data-brand="messages" data-theme="dark">\n\n.card {\n  background: var(' + ex.names.css + ');\n  padding: var(' + sp.names.css + ');\n}')),
      h('div', { class: 'block' }, h('h2', {}, 'Rules'),
        h('ol', { class: 'steps' }, h('li', {}, 'Use a semantic token such as ', h('code', {}, 'color.text.primary'), '. Never a palette colour or a raw number.'),
          h('li', {}, 'A component colour (', h('code', {}, 'color.component.…'), ') belongs to that component only.'),
          h('li', {}, 'If no token fits, add one in Figma. It reaches every platform through the next export.'))),
      h('div', { class: 'block' }, h('h2', {}, 'Other formats'), h('p', { class: 'sub' }, 'dist/json holds every token’s final value for each brand, theme and platform. tokens/ holds the source files in the W3C Design Tokens format, for any tool that reads it.'),
        h('div', { class: 'head-row', style: 'margin-top:0' }, h('a', { class: 'ext', href: '#token-format' }, 'Token format'), META.repo ? h('a', { class: 'ext', href: META.repo, target: '_blank', rel: 'noopener' }, 'Repository ↗') : null)));
  }
  function cmpSide(t, brand, platform) {
    var el = h('div', { class: 'side' });
    if (t.type === 'color') {
      var l = val(t, 'light', platform, brand), d = val(t, 'dark', platform, brand);
      if (t.variesBy.indexOf('theme') >= 0) add(el, [chip(l), chip(d, true), h('span', {}, fmt(t, l), h('small', {}, 'Dark ' + fmt(t, d)))]);
      else add(el, [chip(l), h('span', {}, fmt(t, l))]);
    } else add(el, fmt(t, val(t, 'light', platform, brand), platform));
    return el;
  }
  function cmpList(tokens, a, b, side) {
    return h('div', { class: 'tokens' }, h('div', { class: 'cmp head' }, h('span', {}, 'Token'), h('span', {}, a[1]), h('span', {}, b[1])),
      tokens.map(function (t) {
        return h('div', { class: 'cmp' }, h('div', {}, h('button', { class: 'chip', type: 'button', onclick: function () { goToken(t.name); } }, t.name), t.description ? h('span', { class: 'tok-desc' }, t.description) : null),
          side(t, a[0]), side(t, b[0]));
      }));
  }
  function brandsPage() {
    var differ = T.tokens.filter(function (t) { return t.variesBy.indexOf('brand') >= 0 && t.name.indexOf('brand.') !== 0; });
    var source = inGroup('brand'), n = META.counts;
    function side(t, brand) { return cmpSide(t, brand, 'ios'); }
    return h('div', { class: 'page' }, head('Get started', 'Styles', 'Equal AI with Old UI is the base of the system. Equal AI with Messages+revamp is built from the same tokens and components. It changes a small set of values, mainly the action green, and adds tokens for what only a messenger needs.'),
      h('div', { class: 'grid' }, h('div', { class: 'tile' }, h('b', {}, String(n.semantic - n.byBrand)), h('span', {}, 'tokens with the same value in both brands')),
        h('div', { class: 'tile' }, h('b', {}, String(n.byBrand)), h('span', {}, 'tokens Messages+revamp gives a different value')),
        h('a', { class: 'tile', href: '#tokens', onclick: function () { state.tokenQuery = ''; state.tokenGroup = 'messages-only'; } }, h('b', {}, String(n.messagesOnly)), h('span', {}, 'tokens that exist only for Messages+revamp'))),
      h('div', { class: 'block' }, h('h2', {}, 'What Messages+revamp changes'), h('p', { class: 'sub' }, 'These tokens have the same name and role in both styles, with a different value.'),
        cmpList(differ, ['equal-ai', 'Old UI'], ['messages', 'Messages+revamp'], side)),
      h('div', { class: 'block' }, h('h2', {}, 'Where the difference is set'), h('p', { class: 'sub' }, 'The brand set holds the values each app chooses. The tokens above point to these, so changing one here changes the whole app.'),
        h('details', { class: 'fold' }, h('summary', {}, 'Style settings', h('small', {}, String(source.length))), cmpList(source, ['equal-ai', 'Old UI'], ['messages', 'Messages+revamp'], side))));
  }
  function platformsPage() {
    var differ = T.tokens.filter(function (t) { return t.variesBy.indexOf('platform') >= 0; }), n = META.counts;
    var shared = inGroup('platform').filter(function (t) { return t.variesBy.indexOf('platform') < 0; });
    function side(t, platform) { return cmpSide(t, state.brand, platform); }
    return h('div', { class: 'page' }, head('Get started', 'iOS & Android', intro('platform-ios-and-android'), pageBySlug['platform-ios-and-android'].id),
      h('div', { class: 'grid' }, h('div', { class: 'tile' }, h('b', {}, String(n.semantic - n.byPlatform)), h('span', {}, 'tokens identical on iOS and Android')),
        h('div', { class: 'tile' }, h('b', {}, String(n.byPlatform)), h('span', {}, 'tokens that follow each platform’s conventions'))),
      h('div', { class: 'block' }, h('h2', {}, 'What is shared'),
        h('p', { class: 'sub' }, 'Colour, spacing, radius, size, borders, opacity, elevation and motion are the same on both platforms: one name, one value. A length of 16 is 16 pt on iOS and 16 dp on Android, the same physical size.')),
      h('div', { class: 'block' }, h('h2', {}, 'What differs'),
        h('p', { class: 'sub' }, 'Only what each platform has its own convention for: the type scale behind each text role (Apple’s text styles, Material 3), the minimum tap target and system bar sizes. Icons are also drawn per platform.'),
        cmpList(differ, ['ios', 'iOS'], ['android', 'Android'], side)),
      shared.length ? h('div', { class: 'block' }, h('h2', {}, 'Platform tokens with the same value on both'), h('details', { class: 'fold' }, h('summary', {}, 'Show', h('small', {}, String(shared.length))), tokenList(shared))) : null,
      h('div', { class: 'block' }, h('h2', {}, 'Units'),
        h('div', { class: 'card' }, h('div', { class: 'scroll' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'Kind'), h('th', {}, 'iOS'), h('th', {}, 'Android'), h('th', {}, 'Web'))),
          h('tbody', {}, [['Lengths', 'pt', 'dp', 'px'], ['Text size and line height', 'pt', 'sp', 'px'], ['Durations', 'seconds', 'milliseconds', 'ms'], ['Opacity', '0 to 1', '0 to 1', '0 to 1']].map(function (r) {
            return h('tr', {}, r.map(function (c) { return h('td', {}, c); })); })))))),
      figmaDocs('platform-ios-and-android'));
  }

  // ---- resources ----------------------------------------------------------------------------------------------
  var GROUPS = [['', 'All groups'], ['color', 'Colour'], ['spacing', 'Spacing'], ['radius', 'Radius'], ['size', 'Size'], ['stroke', 'Stroke'], ['opacity', 'Opacity'], ['motion', 'Motion'],
    ['typography', 'Typography'], ['platform', 'Platform'], ['brand', 'Style'], ['palette', 'Palette'], ['messages-only', 'Only in Messages+revamp'], ['by-brand', 'Differs by style'], ['by-platform', 'Differs by platform']];
  function allTokens() {
    var input = h('input', { type: 'search', placeholder: 'Filter by name, value or app constant', 'aria-label': 'Filter tokens', value: state.tokenQuery });
    var sel = h('select', { 'aria-label': 'Group', id: 'token-group' }, GROUPS.map(function (g) { return h('option', { value: g[0], selected: g[0] === state.tokenGroup }, g[1]); }));
    var count = h('span', { class: 'count' }), holder = h('div', { class: 'block' }), limit = 60;
    function draw() {
      var q = input.value.trim().toLowerCase(), g = sel.value;
      state.tokenQuery = input.value; state.tokenGroup = g;
      var list = T.tokens.filter(function (t) {
        if (g === 'messages-only') { if (t.origin !== 'messages' || t.name.indexOf('palette.') === 0) return false; }
        else if (g === 'by-brand') { if (t.variesBy.indexOf('brand') < 0) return false; }
        else if (g === 'by-platform') { if (t.variesBy.indexOf('platform') < 0) return false; }
        else if (g && t.name.indexOf(g + '.') !== 0) return false;
        if (!q) return true;
        var hay = (t.name + ' ' + t.description + ' ' + (t.appCode.ios || '') + ' ' + (t.appCode.android || '') + ' ' + t.names.swift + ' ' + t.names.android + ' ' + t.names.css + ' ' + fmt(t, val(t)) + ' ' + t.figma.name).toLowerCase();
        return q.split(/\s+/).every(function (w) { return hay.indexOf(w) >= 0; });
      });
      holder.textContent = '';
      count.textContent = list.length + ' of ' + T.tokens.length;
      if (!list.length) { holder.appendChild(h('p', { class: 'sub' }, 'No token matches. Clear the filter to see every token.')); return; }
      holder.appendChild(tokenList(list.slice(0, limit), state.tokenOpen));
      if (list.length > limit) holder.appendChild(h('button', { class: 'btn', type: 'button', style: 'align-self:flex-start', onclick: function () { limit += 120; draw(); } }, 'Show more (' + (list.length - limit) + ' left)'));
    }
    input.addEventListener('input', function () { limit = 60; state.tokenOpen = null; draw(); });
    sel.addEventListener('change', function () { limit = 60; draw(); });
    draw();
    state.tokenOpen = null;
    return h('div', { class: 'page' }, head('Resources', 'All tokens', 'Every token of the design system in one list. Select a token for its values, its name in code and where it is used.'),
      h('div', { class: 'toolbar' }, input, sel, count), holder);
  }
  function goToken(name) { state.tokenQuery = name; state.tokenGroup = ''; state.tokenOpen = name; go('tokens'); }
  function statusPage() {
    var n = META.counts, pass = META.checks.filter(function (c) { return c.ok; }).length;
    return h('div', { class: 'page' }, head('Resources', 'Status', 'The repository is generated from an export of the Figma file and this site is built from the repository. Nothing in either is typed by hand, so they can only differ from Figma when Figma has changed since the export.'),
      h('div', { class: 'grid' }, h('div', { class: 'tile' }, h('strong', {}, EXPORTED), h('span', {}, 'last export from Figma')),
        h('div', { class: 'tile' }, h('strong', {}, pass + ' of ' + META.checks.length + ' checks pass'), h('span', {}, 'run on every build and every push')),
        h('div', { class: 'tile' }, h('strong', {}, 'Version ' + META.version), h('span', {}, 'site built ' + META.built))),
      h('div', { class: 'block' }, h('h2', {}, 'Checks'),
        h('div', { class: 'card' }, META.checks.map(function (c) {
          return h('div', { class: 'check' }, h('div', { class: 'line1' }, h('span', { class: 'pill ' + (c.ok ? 'ok' : 'bad') }, c.ok ? 'Pass' : 'Fail'), h('strong', {}, c.title)),
            h('span', { class: 'count' }, c.detail), c.items.length ? h('ul', {}, c.items.map(function (i) { return h('li', {}, i); })) : null);
        }))),
      h('div', { class: 'block' }, h('h2', {}, 'In today’s apps'),
        h('p', { class: 'sub' }, 'The tokens are the same for both platforms. Of ' + n.semantic + ' tokens, the iOS apps have a constant for ' + n.inIosApps + ' and the Android app for ' + n.inAndroidApp +
          ' so far. A token without a constant still has its value; that app has not built it yet. Each token’s page shows its constant.')),
      h('div', { class: 'prose', html: G.status }));
  }
  function guidePage(g) { return h('div', { class: 'page' }, head(g.group, g.title), h('div', { class: 'prose', html: g.html })); }
  function messagesGuides() {
    var tabs = h('div', { class: 'tabs' }), holder = h('div', { class: 'prose' });
    function show(g) { state.guide = g.title; holder.innerHTML = g.html; Array.prototype.forEach.call(tabs.children, function (b) { b.style.borderColor = b.textContent === g.title ? 'var(--accent)' : ''; }); }
    G.messagesApp.forEach(function (g) { tabs.appendChild(h('button', { class: 'chip', type: 'button', onclick: function () { show(g); } }, g.title)); });
    var page = h('div', { class: 'page' }, head('Resources', 'Messages+revamp app guides', 'The written rules of the Messages+revamp iOS build’s design system, as its code implements them today.'), tabs, holder);
    show(G.messagesApp.filter(function (g) { return g.title === state.guide; })[0] || G.messagesApp[0]);
    return page;
  }
  function previewsPage() {
    var tabs = h('div', { class: 'tabs' }), holder = h('div', { class: 'block' });
    function show(p) {
      state.preview = p.name; holder.textContent = '';
      add(holder, [h('h2', {}, p.name.replace(/([a-z])([A-Z])/g, '$1 $2')), p.subtitle ? h('p', { class: 'sub' }, p.subtitle) : null,
        h('iframe', { class: 'preview-frame', src: p.file, title: p.name + ' preview', style: 'height:' + Math.min(p.height + 24, 2400) + 'px', loading: 'lazy' }), p.notes ? h('div', { class: 'prose', html: p.notes }) : null]);
      Array.prototype.forEach.call(tabs.children, function (b) { b.style.borderColor = b.textContent === p.name ? 'var(--accent)' : ''; });
    }
    PREVIEWS.forEach(function (p) { tabs.appendChild(h('button', { class: 'chip', type: 'button', onclick: function () { show(p); } }, p.name)); });
    var page = h('div', { class: 'page' }, head('Resources', 'Messages+revamp app previews', 'Components of the Messages+revamp iOS build redrawn from its Swift code, in light and dark. They show the app as built; the component pages show the design.'), tabs, holder);
    show(PREVIEWS.filter(function (p) { return p.name === state.preview; })[0] || PREVIEWS[0]);
    return page;
  }

  // ---- change log: what each change looked like, from and to --------------------------------------------------
  // Everything drawn here is worked out at build time by scripts/change_visuals.py (data/changes.js).
  var openChanges = {};
  function plural(n, one, many) { return n + ' ' + (n === 1 ? one : many); }
  function sideOf(e, side) { return side + ' ' + (e.version || 'this change'); }
  function linkBtn(label, fn) { return h('button', { class: 'vc-link', type: 'button', onclick: fn }, label); }
  function marksOver(s) {
    var pic = s.after || s.before;
    if (!s.marks) return null;
    return h('span', { class: 'vc-marks', 'aria-hidden': 'true' }, s.marks.map(function (m) {
      return h('i', { style: 'left:' + (m[0] / pic.w * 100) + '%;top:' + (m[1] / pic.h * 100) + '%;width:' + ((m[2] - m[0]) / pic.w * 100) + '%;height:' + ((m[3] - m[1]) / pic.h * 100) + '%' });
    }));
  }
  function changeShot(pic, alt, s) {
    return h('button', { class: 'shot vc-shot', type: 'button', 'aria-label': 'Open full size: ' + alt, onclick: function () { openImage(pic.src, alt); } },
      h('img', { src: pic.src, width: pic.w, height: pic.h, alt: alt, loading: 'lazy' }), marksOver(s));
  }
  function changeSection(s, e) {
    var both = s.before && s.after, sameSize = both && s.before.w === s.after.w && s.before.h === s.after.h;
    var altFrom = s.title + ', ' + sideOf(e, 'before'), altTo = s.title + ', ' + sideOf(e, 'after');
    var body = h('div', {}), mode = 'side', box;
    var seg = sameSize ? h('div', { class: 'seg', role: 'group', 'aria-label': 'How to compare ' + s.title },
      h('button', { type: 'button', 'data-v': 'side', onclick: function () { mode = 'side'; draw(); } }, 'Side by side'),
      h('button', { type: 'button', 'data-v': 'wipe', onclick: function () { mode = 'wipe'; draw(); } }, 'Slider')) : null;
    var outline = s.marks ? h('button', { class: 'chip', type: 'button', onclick: function () {
      var off = box.classList.toggle('plain');
      outline.textContent = off ? 'Show outlines' : 'Hide outlines';
    } }, 'Hide outlines') : null;
    function fig(label, when, pic, alt, gone) {
      return h('figure', { class: 'vc-fig' }, h('figcaption', {}, h('strong', {}, label), h('span', { class: 'count' }, when)),
        pic ? changeShot(pic, alt, s) : h('div', { class: 'vc-empty' }, gone));
    }
    function pair() {
      return h('div', { class: 'vc-pair' },
        fig('From', sideOf(e, 'before'), s.before, altFrom, 'This section is new. There is no picture ' + sideOf(e, 'before') + '.'),
        fig('To', e.version || 'after this change', s.after, altTo, 'This section was removed. There is no picture ' + sideOf(e, 'after') + '.'));
    }
    function wipe() {
      var range = h('input', { type: 'range', min: '0', max: '100', step: '1', value: '50', 'aria-label': 'Wipe between from and to: ' + s.title });
      var view = h('div', { class: 'vc-wipe', style: 'aspect-ratio:' + s.after.w + '/' + s.after.h },
        h('img', { src: s.after.src, width: s.after.w, height: s.after.h, alt: altTo, loading: 'lazy' }),
        h('img', { class: 'vc-before', src: s.before.src, width: s.before.w, height: s.before.h, alt: altFrom, loading: 'lazy' }),
        marksOver(s), h('span', { class: 'vc-tag from', 'aria-hidden': 'true' }, 'From'), h('span', { class: 'vc-tag to', 'aria-hidden': 'true' }, 'To'),
        h('span', { class: 'vc-line', 'aria-hidden': 'true' }), range);
      function set() {
        view.style.setProperty('--pos', range.value + '%');
        range.setAttribute('aria-valuetext', 'From covers ' + range.value + '% of the picture, to covers ' + (100 - range.value) + '%');
      }
      range.addEventListener('input', set); set();
      return [view, h('div', { class: 'vc-under' }, h('span', { class: 'count' }, 'Drag, or use the arrow keys. From is left of the line, to is right of it.'),
        linkBtn('Open from full size', function () { openImage(s.before.src, altFrom); }), linkBtn('Open to full size', function () { openImage(s.after.src, altTo); }))];
    }
    function draw() {
      body.textContent = ''; add(body, mode === 'wipe' ? wipe() : pair());
      if (seg) Array.prototype.forEach.call(seg.children, function (b) { b.setAttribute('aria-pressed', b.dataset.v === mode ? 'true' : 'false'); });
    }
    draw();
    var about = s.page + (s.shows.length ? ' · shows ' + s.shows.join(', ') : s.documentation ? ' · documentation' : '');
    box = h('section', { class: 'vc-sec' },
      h('header', {}, h('h4', {}, s.title), h('span', { class: 'badge' }, { changed: 'Changed', 'new': 'New', removed: 'Removed' }[s.state]), h('span', { class: 'count' }, about),
        h('span', { class: 'vc-tools' }, seg, outline, s.slug && routes[s.slug] ? linkBtn('Open the section', function () { go(s.slug, 's-' + s.id); }) : null)),
      s.before && s.before.fw || s.after && s.after.fw ? h('p', { class: 'sub' }, 'Earlier pictures are kept at a reduced size.') : null, body);
    return box;
  }
  var ACTION = { add: 'New', change: 'Changed', remove: 'Removed', deprecate: 'Retired', move: 'Moved' };
  function fromToList(first, rows) {
    return h('div', { class: 'tokens vc-list', role: 'table' },
      h('div', { class: 'cmp head', role: 'row' }, h('span', { role: 'columnheader' }, first), h('span', { role: 'columnheader' }, 'From'), h('span', { role: 'columnheader' }, 'To')), rows);
  }
  // one row of a from and to list: what it is, then the two sides
  function fromToRow(name, more, from, to, again) {
    return h('div', { class: 'cmp' + (again ? ' cont' : ''), role: 'row' }, h('div', { role: 'cell' }, name, more ? h('span', { class: 'tok-desc' }, more) : null),
      h('div', { class: 'side', role: 'cell' }, from), h('div', { class: 'side', role: 'cell' }, to));
  }
  function word(text) { return h('span', { class: 'badge' }, text); }
  var BAR = 240;   // the longest bar, in pixels; every bar of one list is shortened by the same share, so they compare
  function barScale(tokens) {
    var top = 0;
    tokens.forEach(function (t) { if (t.draw === 'bar') t.rows.forEach(function (r) { [r.from, r.to].forEach(function (v) { if (v && v.n > top) top = v.n; }); }); });
    return top > BAR ? BAR / top : 1;
  }
  function tokenRows(t, scale) {
    var known = byName[t.name], top = 0;
    t.rows.forEach(function (r) { [r.from, r.to].forEach(function (v) { if (v && v.n > top) top = v.n; }); });
    function side(v, r, absent) {
      if (!v) return word(absent);
      var art = null;
      if (t.draw === 'colour') art = h('span', { class: 'chipc ' + (r.theme === 'dark' ? 'd' : 'l') }, h('i', { style: 'background:' + css(v) }));
      else if (t.draw === 'bar') art = h('span', { class: 'bar', style: 'width:' + Math.max(2, Math.round(v.n * scale)) + 'px' });
      else if (t.draw === 'radius' && top <= 18) art = h('span', { class: 'shape', style: 'border-radius:' + v.n + 'px' });
      else if (t.draw === 'rule' && top <= 8) art = h('span', { class: 'rule', style: 'height:' + Math.max(v.n, 0.5) + 'px' });
      else if (t.draw === 'opacity') art = h('span', { class: 'opq', style: 'opacity:' + v.n });
      return [art, h('span', {}, v.text)];
    }
    return t.rows.map(function (r, n) {
      var name = h('span', { class: 'vc-name' }, known ? h('button', { class: 'chip', type: 'button', onclick: function () { goToken(t.name); } }, t.name) : h('code', {}, t.name), ' ', word(ACTION[t.action]));
      return fromToRow(n ? h('span', { class: 'sr' }, t.name) : name, r.label,
        side(r.from, r, 'New'), side(r.to, r, t.action === 'deprecate' ? 'Retired' : 'Removed'), n > 0);
    });
  }
  function styleRows(t) {
    function side(v, absent) { return v ? h('span', { class: 'vc-type' }, h('span', { class: 'sample', style: v.css }, 'Call screening is on'), h('small', {}, v.text)) : word(absent); }
    return t.rows.map(function (r, n) {
      return fromToRow(n ? h('span', { class: 'sr' }, t.name) : h('span', { class: 'vc-name' }, h('button', { class: 'chip', type: 'button', onclick: function () { go('typography', 'ts-' + t.name); } }, t.name), ' ', word(ACTION[t.action])),
        r.label, side(r.from, 'New'), side(r.to, 'Removed'), n > 0);
    });
  }
  function iconRow(i) {
    var art = h('span', { class: 'vc-icon' + (i.svg.indexOf('currentColor') < 0 ? ' multi' : ''), html: i.svg, role: 'img', 'aria-label': i.name + ' icon' });
    return fromToRow(h('span', { class: 'vc-name' }, h('code', {}, i.name), ' ', word(ACTION[i.action])), i.family, i.action === 'add' ? word('New') : art, i.action === 'add' ? art : word('Removed'));
  }
  function changeView(e) {
    var v = e.visual, out = [];
    function group(label, sub, kids) { out.push(h('div', { class: 'vc-group' }, h('h4', { class: 'vc-kind' }, label), sub ? h('p', { class: 'sub' }, sub) : null, kids)); }
    if (v.sections.length) group('Pictures', 'Each documentation section this change touched, as Figma drew it ' + sideOf(e, 'before') + ' and ' + sideOf(e, 'after') + '. Select a picture to open it full size.' +
      (v.sections.some(function (s) { return s.marks; }) ? ' Where two pictures have the same size, the places that differ are outlined.' : ''),
      v.sections.map(function (s) { return changeSection(s, e); }));
    var scale = barScale(v.tokens);
    if (v.tokens.length) group('Tokens', scale < 1 ? 'Bars are drawn at ' + Math.round(scale * 100) + '% of their length, all by the same share, so the longest fits.' : null,
      fromToList('Token', v.tokens.map(function (t) { return tokenRows(t, scale); })));
    if (v.textStyles.length) group('Text styles', null, fromToList('Text style', v.textStyles.map(styleRows)));
    if (v.icons.length) group('Icons', null, fromToList('Icon', v.icons.map(iconRow)));
    v.notes.forEach(function (n) { out.push(h('p', { class: 'sub' }, n)); });
    return out;
  }
  function changeEntry(e) {
    var v = e.visual, panel = h('div', { class: 'vc', id: 'vc-' + e.id, hidden: true }), drawn = false;
    var has = v && (v.sections.length || v.tokens.length || v.textStyles.length || v.icons.length);
    var prose = h('div', { class: 'prose', html: e.html });
    prose.insertBefore(h('h3', {}, e.title), prose.firstChild);
    var btn = h('button', { class: 'btn', type: 'button', 'aria-expanded': 'false', 'aria-controls': panel.id }, 'See what changed');
    function set(open) {
      if (open && !drawn) { add(panel, changeView(e)); drawn = true; }
      panel.hidden = !open; openChanges[e.id] = open;
      btn.setAttribute('aria-expanded', open ? 'true' : 'false'); btn.textContent = open ? 'Hide what changed' : 'See what changed';
    }
    btn.addEventListener('click', function () { set(panel.hidden); });
    var counts = has ? [v.sections.length && plural(v.sections.length, 'picture pair', 'picture pairs'), v.tokens.length && plural(v.tokens.length, 'token', 'tokens'),
      v.textStyles.length && plural(v.textStyles.length, 'text style', 'text styles'), v.icons.length && plural(v.icons.length, 'icon', 'icons')].filter(Boolean).join(', ') : '';
    if (has && openChanges[e.id]) set(true);
    return h('section', { class: 'chg', id: 'chg-' + e.id }, prose,
      has ? [h('div', { class: 'toolbar' }, btn, h('span', { class: 'count' }, counts)), panel] : h('p', { class: 'sub' }, (v && v.none) || 'No picture is available for this change.'));
  }
  function changeLogPage(g) {
    var intro = h('div', { class: 'prose', html: g.html }), byTitle = {};
    CHANGES.forEach(function (e) { byTitle[e.title] = e; });
    // the table of every change: its title takes you to the entry
    Array.prototype.forEach.call(intro.querySelectorAll('td'), function (td) {
      var e = byTitle[td.textContent];
      if (e && td.children.length === 0) { td.textContent = ''; td.appendChild(linkBtn(e.title, function () { var el = document.getElementById('chg-' + e.id); if (el) { el.scrollIntoView({ block: 'start' }); var b = el.querySelector('.btn'); if (b) b.focus({ preventScroll: true }); } })); }
    });
    return h('div', { class: 'page' }, head(g.group, g.title, 'What changed in the design system, why, and who approved it. Where a change can be seen, See what changed shows it from and to.'),
      intro, CHANGES.map(changeEntry));
  }

  // ---- routes -------------------------------------------------------------------------------------------------
  var routes = {}, navModel = [];
  function route(groupName, slug, label, render) {
    routes[slug] = render;
    var g = navModel.filter(function (x) { return x[0] === groupName; })[0];
    if (!g) { g = [groupName, []]; navModel.push(g); }
    g[1].push([slug, label]);
  }
  route('Get started', 'overview', 'Overview', overview);
  route('Get started', 'using-tokens', 'Use the tokens', usingTokens);
  route('Get started', 'brands', 'Styles', brandsPage);
  route('Get started', 'platform-ios-and-android', 'iOS & Android', platformsPage);
  route('Get started', 'getting-started', 'Principles', function () { return docPage('getting-started', 'Get started', 'Principles'); });
  route('Foundations', 'color', 'Colour', colorPage);
  route('Foundations', 'typography', 'Typography', typographyPage);
  route('Foundations', 'spacing-and-layout', 'Spacing', function () {
    return simpleFoundation('spacing-and-layout', 'Spacing', grouped('spacing', { scale: 'Spacing scale', optical: 'Optical adjustments', layout: 'Layout roles' },
      { scale: 'The steps every gap and padding is picked from.', layout: 'Named uses of the scale. Prefer these where one fits.' }));
  });
  route('Foundations', 'radius-stroke-and-size', 'Shape & size', function () {
    return simpleFoundation('radius-stroke-and-size', 'Shape & size', grouped('radius', { scale: 'Radius scale', layout: 'Radius roles' }).concat([section('Borders', inGroup('stroke'))])
      .concat(grouped('size', { icon: 'Icon sizes', control: 'Control heights', avatar: 'Avatar sizes', layout: 'Layout sizes', illustration: 'Illustration sizes' })));
  });
  route('Foundations', 'elevation-opacity-and-motion', 'Elevation & motion', function () {
    return simpleFoundation('elevation-opacity-and-motion', 'Elevation & motion', [elevationBlock(), section('Opacity', inGroup('opacity'))]
      .concat(grouped('motion', { duration: 'Durations', spring: 'Springs', messages: 'Messages+revamp animations' })));
  });
  route('Foundations', 'iconography', 'Icons', function () { return simpleFoundation('iconography', 'Icons', [iconsBlock()]); });
  route('Foundations', 'illustrations', 'Illustrations', function () { return simpleFoundation('illustrations', 'Illustrations', [illustrationsBlock()]); });
  C.pages.forEach(function (p) { if (p.group === 'Components') route('Components', p.slug, p.name, function () { return componentPage(p); }); });
  route('Resources', 'tokens', 'All tokens', allTokens);
  if (CODE.components.length) route('Resources', 'component-code', 'Component code', codePage);
  [['surfaces-and-layering', 'Surfaces & layering'], ['old-ui-to-messages-revamp-changelog', 'What Messages+revamp changes'], ['token-usage-map', 'Token usage map']].forEach(function (x) {
    if (pageBySlug[x[0]]) route('Resources', x[0], x[1], function () { return docPage(x[0], 'Resources', x[1]); });
  });
  route('Resources', 'messages-app-guides', 'Messages+revamp app guides', messagesGuides);
  if (PREVIEWS.length) route('Resources', 'messages-app-previews', 'Messages+revamp app previews', previewsPage);
  G.pages.forEach(function (g) { route('Resources', g.slug, g.title, function () { return g.slug === 'change-log' && CHANGES.length ? changeLogPage(g) : guidePage(g); }); });
  route('Resources', 'status', 'Status', statusPage);

  function drawNav(current) {
    nav.textContent = '';
    navModel.forEach(function (g) {
      nav.appendChild(h('h2', {}, g[0]));
      g[1].forEach(function (r) { nav.appendChild(h('a', { href: '#' + r[0], 'aria-current': r[0] === current ? 'page' : null }, r[1])); });
    });
  }
  function currentRoute() { var s = (location.hash || '').replace(/^#/, ''); return routes[s] ? s : 'overview'; }
  function render() {
    var slug = currentRoute();
    main.textContent = '';
    main.appendChild(routes[slug]());
    drawNav(slug);
    document.body.classList.remove('nav-open');
    var target = state.target;
    state.target = null;
    if (target) {
      var el = document.getElementById(target);
      if (el) {
        var d = el.closest('details'); if (d) d.open = true;
        el.scrollIntoView({ block: 'center' });
        el.classList.add('flash');
        return;
      }
    }
    if (slug === 'tokens' && state.tokenQuery) { var first = main.querySelector('.tok'); if (first) first.classList.add('flash'); }
    window.scrollTo(0, 0);
  }
  function go(slug, target) {
    state.target = target || null;
    if (currentRoute() === slug) render(); else location.hash = slug;
  }
  window.addEventListener('hashchange', render);
  var refit; window.addEventListener('resize', function () { clearTimeout(refit); refit = setTimeout(function () { Array.prototype.forEach.call(document.querySelectorAll('.live'), function (l) { if (!l.classList.contains('wait')) window.EqualRender.fit(l, l.classList.contains('bare') ? 0.1 : 0.4); }); }, 150); });

  // ---- switches -----------------------------------------------------------------------------------------------
  (function () {
    var seg = document.getElementById('seg-brand');
    function paint() { Array.prototype.forEach.call(seg.children, function (b) { b.setAttribute('aria-pressed', b.dataset.v === state.brand ? 'true' : 'false'); }); }
    seg.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      state.brand = b.dataset.v; store.set('brand', b.dataset.v); paint();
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

  // ---- search -------------------------------------------------------------------------------------------------
  var index = null;
  function buildIndex() {
    index = [];
    navModel.forEach(function (g) { g[1].forEach(function (r) { index.push({ kind: 'Page', text: r[1], extra: '', where: g[0], slug: r[0] }); }); });
    C.pages.forEach(function (p) {
      if (!routes[p.slug]) return;   // a page the site does not show, such as the Drafts page
      p.components.forEach(function (c) { index.push({ kind: 'Component', text: c.name, extra: '', where: p.name, slug: p.slug, target: 'c-' + c.id }); });
      p.sections.forEach(function (s) { index.push({ kind: 'Section', text: s.title, extra: s.lead.join(' '), where: p.name, slug: p.slug, target: 's-' + s.id }); });
    });
    T.tokens.forEach(function (t) { index.push({ kind: 'Token', text: t.name, extra: (t.appCode.ios || '') + ' ' + (t.appCode.android || '') + ' ' + t.names.swift + ' ' + t.names.android + ' ' + t.figma.name, where: '', token: t.name }); });
    T.textStyles.forEach(function (s) { index.push({ kind: 'Text style', text: s.name, extra: s.figma.name, where: 'Typography', slug: 'typography', target: 'ts-' + s.name }); });
    ICONS.forEach(function (i) { index.push({ kind: 'Icon', text: i.name, extra: i.figmaName, where: FAMILY[i.family], slug: 'iconography', icon: i }); });
    ILLS.forEach(function (i) { index.push({ kind: 'Illustration', text: i.name, extra: '', where: '', slug: 'illustrations' }); });
  }
  var qEl = document.getElementById('q'), resEl = document.getElementById('results');
  function search() {
    var q = qEl.value.trim().toLowerCase();
    if (q.length < 2) { resEl.hidden = true; return; }
    if (!index) buildIndex();
    var words = q.split(/\s+/), hits = [];
    for (var i = 0; i < index.length && hits.length < 400; i++) {
      var it = index[i], name = it.text.toLowerCase(), all = name + ' ' + it.extra.toLowerCase();
      if (words.every(function (w) { return all.indexOf(w) >= 0; })) hits.push([(it.kind === 'Page' || it.kind === 'Component' ? 0 : 2) + (name === q ? 0 : name.indexOf(q) === 0 ? 1 : name.indexOf(q) > 0 ? 2 : 3), it]);
    }
    hits.sort(function (a, b) { return a[0] - b[0] || a[1].text.length - b[1].text.length; });
    resEl.textContent = '';
    if (!hits.length) resEl.appendChild(h('div', { class: 'none' }, 'Nothing matches “' + qEl.value.trim() + '”. Try a token such as color.bg.surface, a component or an icon.'));
    hits.slice(0, 40).forEach(function (x, n) {
      var it = x[1];
      resEl.appendChild(h('button', { type: 'button', class: n === 0 ? 'on' : '', onclick: function () { pick(it); } }, h('span', { class: 'kind' }, it.kind), h('span', { class: 'what' }, it.text), h('span', { class: 'where' }, it.where)));
    });
    resEl.hidden = false;
  }
  function pick(it) {
    resEl.hidden = true; qEl.value = '';
    if (it.token) return goToken(it.token);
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
