// Data channel out of Figma without a REST token: the payload string is written into the pixels of a PNG
// (3 bits per pixel, one bit per colour channel), placed on a temporary page, and fetched as a screenshot.
// scripts/decode_channel.py turns the screenshot back into the string. Paste this above an export script.
// Figma refuses very large images: keep one payload under about 1.2 MB and split bigger exports into parts.
async function emit(str, label) {
  str = str.replace(/[\u0080-￿]/g, c => '\\u' + c.charCodeAt(0).toString(16).padStart(4, '0'));
  const n = str.length, total = n + 8, W = Math.ceil(total * 8 / 3) > 1024 * 4000 ? 2048 : 1024;
  const bytes = new Uint8Array(total); let sum = 0;
  bytes[0] = n >>> 24; bytes[1] = (n >>> 16) & 255; bytes[2] = (n >>> 8) & 255; bytes[3] = n & 255;
  for (let i = 0; i < n; i++) { const c = str.charCodeAt(i) & 255; bytes[4 + i] = c; sum = (sum + c) >>> 0; }
  bytes[4 + n] = sum >>> 24; bytes[5 + n] = (sum >>> 16) & 255; bytes[6 + n] = (sum >>> 8) & 255; bytes[7 + n] = sum & 255;
  const px = Math.ceil(total * 8 / 3), H = Math.max(1, Math.ceil(px / W));
  const stride = 1 + W * 3, raw = new Uint8Array(H * stride);
  for (let b = 0; b < total * 8; b++) { if ((bytes[b >> 3] >> (7 - (b & 7))) & 1) { const p = Math.floor(b / 3), ch = b % 3; raw[Math.floor(p / W) * stride + 1 + (p % W) * 3 + ch] = 255; } }
  const blocks = Math.ceil(raw.length / 65535), z = new Uint8Array(2 + raw.length + 5 * blocks + 4); let o = 0; z[o++] = 0x78; z[o++] = 0x01;
  let a = 1, bb = 0;
  for (let i = 0; i < blocks; i++) { const s = i * 65535, len = Math.min(65535, raw.length - s); z[o++] = i === blocks - 1 ? 1 : 0; z[o++] = len & 255; z[o++] = len >> 8; z[o++] = (~len) & 255; z[o++] = ((~len) >> 8) & 255; z.set(raw.subarray(s, s + len), o); o += len; }
  for (let i = 0; i < raw.length; i++) { a = (a + raw[i]) % 65521; bb = (bb + a) % 65521; }
  z[o++] = bb >> 8; z[o++] = bb & 255; z[o++] = a >> 8; z[o++] = a & 255;
  const T = []; for (let i = 0; i < 256; i++) { let c = i; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; T[i] = c >>> 0; }
  const crc = u => { let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i++) c = T[(c ^ u[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
  const chunk = (t, d) => { const u = new Uint8Array(8 + d.length + 4); const L = d.length; u[0] = L >>> 24; u[1] = (L >>> 16) & 255; u[2] = (L >>> 8) & 255; u[3] = L & 255; for (let i = 0; i < 4; i++) u[4 + i] = t.charCodeAt(i); u.set(d, 8); const c = crc(u.subarray(4, 8 + L)); u[8 + L] = c >>> 24; u[9 + L] = (c >>> 16) & 255; u[10 + L] = (c >>> 8) & 255; u[11 + L] = c & 255; return u; };
  const ihdr = new Uint8Array(13); ihdr[2] = W >> 8; ihdr[3] = W & 255; ihdr[4] = H >>> 24; ihdr[5] = (H >>> 16) & 255; ihdr[6] = (H >>> 8) & 255; ihdr[7] = H & 255; ihdr[8] = 8; ihdr[9] = 2;
  const parts = [new Uint8Array([137, 80, 78, 71, 13, 10, 26, 10]), chunk('IHDR', ihdr), chunk('IDAT', z), chunk('IEND', new Uint8Array(0))];
  const png = new Uint8Array(parts.reduce((s, p) => s + p.length, 0)); let q = 0; for (const p of parts) { png.set(p, q); q += p.length; }
  const img = figma.createImage(png);
  const NAME = 'zz · export channel (temporary, safe to delete)';
  let page = figma.root.children.find(p => p.name === NAME); if (!page) { page = figma.createPage(); page.name = NAME; }
  const r = figma.createRectangle(); page.appendChild(r); r.name = 'channel/' + label; r.resize(W, H); r.x = 0; r.y = page.children.reduce((m, c) => c === r ? m : Math.max(m, c.y + c.height + 40), 0);
  r.fills = [{ type: 'IMAGE', imageHash: img.hash, scaleMode: 'FILL' }];
  return { channel: r.id, label, w: W, h: H, bytes: n };
}
