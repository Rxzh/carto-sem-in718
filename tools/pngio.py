"""Minimal 8-bit non-interlaced PNG reader / RGBA writer (stdlib + numpy), for machines without Pillow."""
import zlib, struct, numpy as np
def read(path):
    b = open(path, 'rb').read(); assert b[:8] == b'\x89PNG\r\n\x1a\n'
    i, idat, plte, trns = 8, b'', None, None
    while i < len(b):
        n, t = struct.unpack('>I4s', b[i:i + 8]); d = b[i + 8:i + 8 + n]; i += 12 + n
        if t == b'IHDR': w, h, bd, ct, _, _, il = struct.unpack('>IIBBBBB', d)
        elif t == b'IDAT': idat += d
        elif t == b'PLTE': plte = np.frombuffer(d, np.uint8).reshape(-1, 3)
        elif t == b'tRNS': trns = np.frombuffer(d, np.uint8)
    assert bd == 8 and il == 0, (bd, il)
    ch = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[ct]; raw = zlib.decompress(idat); st = w * ch
    out = np.zeros((h, st), np.int32); prev = np.zeros(st, np.int32); p = 0
    for y in range(h):
        f = raw[p]; line = np.frombuffer(raw, np.uint8, st, p + 1).astype(np.int32); p += st + 1
        if f == 0: cur = line
        elif f == 2: cur = (line + prev) & 255
        else:
            cur = np.zeros(st, np.int32)
            for x in range(st):
                a = cur[x - ch] if x >= ch else 0; c = prev[x - ch] if x >= ch else 0; up = prev[x]
                if f == 1: pr = a
                elif f == 3: pr = (a + up) >> 1
                else:
                    pa, pb, pc = abs(up - c), abs(a - c), abs(a + up - 2 * c); pr = a if pa <= pb and pa <= pc else (up if pb <= pc else c)
                cur[x] = (line[x] + pr) & 255
        out[y] = cur; prev = cur
    img = out.astype(np.uint8).reshape(h, w, ch)
    if ct == 3:
        pal = np.zeros((256, 4), np.uint8); pal[:, 3] = 255; pal[:len(plte), :3] = plte
        if trns is not None: pal[:len(trns), 3] = trns
        img = pal[img[..., 0]]
    return img, ct
def write_rgba(path, img):
    h, w, _ = img.shape; raw = b''.join(b'\x00' + img[y].tobytes() for y in range(h))
    def chunk(t, d): return struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 6, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b''))
