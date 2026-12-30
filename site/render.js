/* Draws a Figma layer tree (figma/snapshot/layers) as real elements: auto layout becomes flexbox, text is text,
   colours bound to a variable use that token's CSS custom property, so a frame pinned to Messages or to dark in
   Figma is drawn with those token values here. */
(function () {
  'use strict';
  function px(n) { return n + 'px'; }
  function rgba(h, a) { return 'rgba(' + parseInt(h.slice(0, 2), 16) + ',' + parseInt(h.slice(2, 4), 16) + ',' + parseInt(h.slice(4, 6), 16) + ',' + a + ')'; }
  function color(p) {
    if (!p || !p.h) return 'transparent';
    var base = p.v ? 'var(' + p.v + ', #' + p.h + ')' : null;
    if (p.a == null) return base || '#' + p.h;
    return base ? 'color-mix(in srgb, ' + base + ' ' + (p.a * 100) + '%, transparent)' : rgba(p.h, p.a);
  }
  function inverse(t) {
    var a = t[0][0], c = t[0][1], e = t[0][2], b = t[1][0], d = t[1][1], f = t[1][2], det = (a * d - b * c) || 1;
    return function (x, y) { x -= e; y -= f; return [(d * x - c * y) / det, (-b * x + a * y) / det]; };
  }
  function layer(p, n) {
    if (p.im) return 'url("' + p.im + '") center / ' + (p.sm === 'FIT' ? 'contain' : 'cover') + ' no-repeat';
    if (p.g) {
      var k = p.a == null ? 1 : p.a;
      var stops = p.s.map(function (s) { return (s[3] ? 'var(' + s[3] + ', ' + rgba(s[1], s[2] * k) + ')' : rgba(s[1], s[2] * k)) + ' ' + (s[0] * 100) + '%'; }).join(', ');
      var at = inverse(p.t);
      if (p.g === 'L') {
        var s0 = at(0, 0.5), s1 = at(1, 0.5);
        var angle = Math.atan2((s1[1] - s0[1]) * n.h, (s1[0] - s0[0]) * n.w) * 180 / Math.PI + 90;
        return 'linear-gradient(' + angle.toFixed(2) + 'deg, ' + stops + ')';
      }
      var c = at(0.5, 0.5), ex = at(1, 0.5), ey = at(0.5, 1);
      var rx = Math.hypot((ex[0] - c[0]) * n.w, (ex[1] - c[1]) * n.h), ry = Math.hypot((ey[0] - c[0]) * n.w, (ey[1] - c[1]) * n.h);
      return 'radial-gradient(ellipse ' + rx.toFixed(1) + 'px ' + ry.toFixed(1) + 'px at ' + (c[0] * 100).toFixed(1) + '% ' + (c[1] * 100).toFixed(1) + '%, ' + stops + ')';
    }
    var col = color(p);
    return 'linear-gradient(' + col + ', ' + col + ')';
  }
  /* An edge that is a gradient (CSS has no gradient outline): a layer over the box, masked down to the edge. */
  function edge(n) {
    var p = n.st && n.st.c[n.st.c.length - 1];
    if (!p || !p.g || Array.isArray(n.st.w)) return null;
    var e = document.createElement('div'), out = n.st.a === 'O' ? n.st.w : n.st.a === 'C' ? n.st.w / 2 : 0, m = 'linear-gradient(#000 0 0)';
    e.style.cssText = 'position:absolute;pointer-events:none;box-sizing:border-box;inset:' + px(-out) + ';padding:' + px(n.st.w) + ';border-radius:' + (n.k === 'E' ? '50%' : 'inherit') +
      ';-webkit-mask:' + m + ' content-box,' + m + ';-webkit-mask-composite:xor;mask-composite:exclude';
    e.style.background = layer(p, n);
    return e;
  }
  function box(n, s) {
    if (n.f) {
      if (n.f.length === 1 && n.f[0].h) s.backgroundColor = color(n.f[0]);
      else s.background = n.f.slice().reverse().map(function (p) { return layer(p, n); }).join(', ');
    }
    var shadows = [];
    if (n.st && !edge(n)) {
      var c = color(n.st.c[n.st.c.length - 1]), w = n.st.w;
      if (Array.isArray(w)) {
        if (w[0]) shadows.push('inset 0 ' + w[0] + 'px 0 0 ' + c);
        if (w[1]) shadows.push('inset -' + w[1] + 'px 0 0 0 ' + c);
        if (w[2]) shadows.push('inset 0 -' + w[2] + 'px 0 0 ' + c);
        if (w[3]) shadows.push('inset ' + w[3] + 'px 0 0 0 ' + c);
      } else {
        s.outline = w + 'px ' + (n.st.d ? 'dashed ' : 'solid ') + c;
        s.outlineOffset = n.st.a === 'O' ? '0' : n.st.a === 'C' ? '-' + w / 2 + 'px' : '-' + w + 'px';
      }
    }
    (n.fx || []).forEach(function (e) {
      if (e.t === 'D') shadows.push(e.x + 'px ' + e.y + 'px ' + e.r + 'px ' + e.s + 'px ' + rgba(e.h, e.a));
      else if (e.t === 'I') shadows.push('inset ' + e.x + 'px ' + e.y + 'px ' + e.r + 'px ' + e.s + 'px ' + rgba(e.h, e.a));
      else if (e.t === 'L') s.filter = 'blur(' + e.r / 2 + 'px)';
      else { s.backdropFilter = 'blur(' + e.r / 2 + 'px)'; s.webkitBackdropFilter = 'blur(' + e.r / 2 + 'px)'; }
    });
    if (shadows.length) s.boxShadow = shadows.join(', ');
    if (n.r != null) s.borderRadius = Array.isArray(n.r) ? n.r.map(px).join(' ') : px(n.r);
  }
  var ALIGN = { C: 'center', R: 'right', J: 'justify' }, CASE = { U: 'uppercase', L: 'lowercase', T: 'capitalize' }, DECO = { U: 'underline', S: 'line-through' };
  function text(n, el, s) {
    var first = n.s[0] || {}, inner = el;
    s.whiteSpace = n.ar === 'W' ? 'pre' : 'pre-wrap';
    s.overflowWrap = 'break-word';
    if (n.al) s.textAlign = ALIGN[n.al];
    s.fontSize = px(first.fs || 14);
    s.lineHeight = first.lh != null ? px(first.lh) : first.lp != null ? first.lp + '%' : 'normal';
    if (n.av && n.ar !== 'W' && n.ar !== 'H') { s.display = 'flex'; s.flexDirection = 'column'; s.justifyContent = n.av === 'C' ? 'center' : 'flex-end'; inner = document.createElement('div'); el.appendChild(inner); }
    if (n.tt) {
      s.overflow = 'hidden';
      if (n.ml && n.ml > 1) { inner.style.display = '-webkit-box'; inner.style.webkitBoxOrient = 'vertical'; inner.style.webkitLineClamp = String(n.ml); inner.style.overflow = 'hidden'; }
      else { inner.style.whiteSpace = 'nowrap'; inner.style.overflow = 'hidden'; inner.style.textOverflow = 'ellipsis'; }
    }
    n.s.forEach(function (g) {
      var sp = document.createElement('span'), t = sp.style;
      sp.textContent = g.t;
      t.fontFamily = '"' + g.ff + '", system-ui, -apple-system, sans-serif';
      t.fontWeight = g.fw; t.fontSize = px(g.fs);
      if (g.it) t.fontStyle = 'italic';
      t.lineHeight = g.lh != null ? px(g.lh) : g.lp != null ? g.lp + '%' : 'normal';
      t.letterSpacing = g.ls ? px(g.ls) : '0';
      if (g.td) t.textDecoration = DECO[g.td];
      if (g.tc) t.textTransform = CASE[g.tc] || 'none';
      t.color = color(g.f);
      inner.appendChild(sp);
    });
  }
  function build(n, parent, ctx, data) {
    var el = document.createElement('div'), s = el.style, flow = parent && parent.l && !n.ab;
    var W = n.sh, H = n.sv;                       // undefined: fixed, 'H': hug its content, 'L': fill its container
    if (n.k === 'T') { if (n.ar === 'W') { W = 'H'; H = 'H'; } else if (n.ar === 'H') H = H || 'H'; }
    s.boxSizing = 'border-box';
    if (parent && !flow) { s.position = 'absolute'; s.left = px(n.x); s.top = px(n.y); } else s.position = 'relative';
    if (flow) {
      var row = parent.l === 'H', main = row ? W : H, cross = row ? H : W;
      if (main === 'L') { s.flex = '1 1 0'; s[row ? 'minWidth' : 'minHeight'] = '0'; }
      else { s.flex = 'none'; if (!main) s[row ? 'width' : 'height'] = px(row ? n.w : n.h); }
      if (cross === 'L') s.alignSelf = 'stretch'; else if (!cross) s[row ? 'height' : 'width'] = px(row ? n.h : n.w);
    } else {
      if (!W) s.width = px(n.w); else if (W === 'L') s.width = '100%';
      if (!H) s.height = px(n.h);
    }
    if (n.o != null) s.opacity = n.o;
    if (n.k === 'T') { text(n, el, s); return el; }
    if (n.k === 'S') { s.width = px(n.w); s.height = px(n.h); s.overflow = 'visible'; el.innerHTML = data.svgs[n.s] || ''; var svg = el.firstChild; if (svg && svg.style) { svg.style.display = 'block'; svg.style.overflow = 'visible'; } return el; }
    if (n.k === 'A') {
      s.width = px(n.w); s.height = px(n.h);
      if (n.svg != null) { s.color = 'var(' + n.ink + ')'; el.innerHTML = data.svgs[n.svg] || ''; if (el.firstChild && el.firstChild.style) el.firstChild.style.display = 'block'; return el; }
      if (n.src) { var img = document.createElement('img'); img.src = n.src; img.alt = ''; img.loading = 'lazy'; img.style.cssText = 'display:block;width:100%;height:100%;object-fit:contain;max-width:none'; el.appendChild(img); }
      return el;
    }
    box(n, s);
    var line = edge(n);
    if (n.k === 'E') s.borderRadius = '50%';
    if (n.k === 'E' || n.k === 'R') { if (line) el.appendChild(line); return el; }
    if (n.l) {
      s.display = 'flex'; s.flexDirection = n.l === 'H' ? 'row' : 'column';
      if (n.g) s.gap = px(n.g);
      if (n.p) s.padding = n.p.map(px).join(' ');
      if (n.ja) s.justifyContent = n.ja === 'C' ? 'center' : n.ja === 'E' ? 'flex-end' : 'space-between';
      s.alignItems = n.aa === 'C' ? 'center' : n.aa === 'E' ? 'flex-end' : n.aa === 'BL' ? 'baseline' : 'flex-start';
      if (n.wr) { s.flexWrap = 'wrap'; if (n.cg != null) s.rowGap = px(n.cg); s.alignContent = 'flex-start'; if (W === 'L') s.maxWidth = px(n.w); }   // it fills a holder as wide as its content: wrap where Figma wraps
    }
    if (n.cl) s.overflow = 'hidden';
    if (n.m) {
      ctx = { b: n.m.b || ctx.b, t: n.m.t || ctx.t, p: n.m.p || ctx.p };
      el.className = 'fx'; el.setAttribute('data-ctx', ctx.b + '.' + ctx.t + '.' + ctx.p);
    }
    (n.c || []).forEach(function (c) { el.appendChild(build(c, n, ctx, data)); });
    if (line) el.appendChild(line);
    return el;
  }
  /* One layer tree as a self-contained block. Everything not pinned to a mode in Figma follows `brand`. */
  function block(tree, data, brand) {
    var ctx = { b: brand || 'equal-ai', t: 'light', p: 'ios' };
    var wrap = document.createElement('div');
    wrap.className = 'fx'; wrap.setAttribute('data-ctx', ctx.b + '.' + ctx.t + '.' + ctx.p);
    wrap.setAttribute('data-w', tree.w);
    wrap.style.width = 'max-content';
    wrap.appendChild(build(tree, null, ctx, data));
    return wrap;
  }
  /* Scale blocks down so each fits its container's width, never below `min`. */
  function fit(container, min) {
    var avail = container.clientWidth - 2 * (parseFloat(getComputedStyle(container).paddingLeft) || 0);
    Array.prototype.forEach.call(container.children, function (b) {
      if (!b.classList.contains('fx')) return;
      b.style.zoom = '';
      var w = b.offsetWidth;
      if (w > avail && avail > 0) b.style.zoom = Math.max(min || 0.4, avail / w).toFixed(4);
    });
  }
  window.EqualRender = { block: block, fit: fit };
})();
