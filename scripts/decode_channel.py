#!/usr/bin/env python3
"""Decode a screenshot of a Figma export-channel rectangle back into its payload.
usage: decode_channel.py screenshot.png out.json"""
import sys, zlib, struct

def load(path):
    d = open(path, 'rb').read(); i = 8; idat = b''
    while i < len(d):
        n, t = struct.unpack('>I4s', d[i:i + 8]); c = d[i + 8:i + 8 + n]; i += 12 + n
        if t == b'IHDR': w, h, bd, ct = struct.unpack('>IIBB', c[:10])
        elif t == b'IDAT': idat += c
    if bd != 8 or ct not in (2, 6): raise SystemExit('unexpected PNG format %s/%s' % (bd, ct))
    bpp = 3 if ct == 2 else 4; raw = zlib.decompress(idat); st = w * bpp; prev = bytearray(st); k = 0; rows = []
    for _ in range(h):
        f = raw[k]; line = bytearray(raw[k + 1:k + 1 + st]); k += 1 + st
        if f == 1:
            for x in range(bpp, st): line[x] = (line[x] + line[x - bpp]) & 255
        elif f == 2:
            for x in range(st): line[x] = (line[x] + prev[x]) & 255
        elif f == 3:
            for x in range(st): line[x] = (line[x] + (((line[x - bpp] if x >= bpp else 0) + prev[x]) >> 1)) & 255
        elif f == 4:
            for x in range(st):
                a = line[x - bpp] if x >= bpp else 0; b = prev[x]; c = prev[x - bpp] if x >= bpp else 0
                p = a + b - c; pa = abs(p - a); pb = abs(p - b); pc = abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append(line); prev = line
    return w, h, bpp, rows

def main():
    w, h, bpp, rows = load(sys.argv[1])
    bits = bytearray()
    for line in rows:
        for x in range(w):
            o = x * bpp
            bits.append(1 if line[o] > 127 else 0); bits.append(1 if line[o + 1] > 127 else 0); bits.append(1 if line[o + 2] > 127 else 0)
    def byte(i):
        v = 0
        for b in bits[i * 8:i * 8 + 8]: v = (v << 1) | b
        return v
    n = (byte(0) << 24) | (byte(1) << 16) | (byte(2) << 8) | byte(3)
    if n + 8 > len(bits) // 8: raise SystemExit('length %d does not fit image %dx%d' % (n, w, h))
    data = bytes(byte(4 + i) for i in range(n))
    want = (byte(4 + n) << 24) | (byte(5 + n) << 16) | (byte(6 + n) << 8) | byte(7 + n)
    if sum(data) & 0xFFFFFFFF != want: raise SystemExit('checksum mismatch: the screenshot was scaled or altered')
    open(sys.argv[2], 'wb').write(data)
    print('ok', n, 'bytes ->', sys.argv[2])

main()
