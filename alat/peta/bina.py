# Bina map/map.js + petak gambar daripada lukisan. Guna: python3 bina.py <folder gambar besar> <folder keluaran map/> [--semak <folder>]
# <folder gambar besar> mengandungi big_<id>.png (4x ganda gambar asal, sudah dipotong jika 'potong' diberi).
import sys, json, math, os
import numpy as np, cv2
from geo import MAPS
try: from depan import DEPAN
except ImportError: DEPAN = {}
SIN = math.sin(math.radians(36)); R2 = math.sqrt(.5); PETAK = 900; UNIT_PX = 84
def ukuran(id):
    m = MAPS[id]; x0, y0, x1, y1 = m.get('potong', (0, 0, 1448, 1086)); w, h = x1-x0, y1-y0; s = m['s']
    n = math.ceil((w/s/R2 + h/s/(SIN*R2))/2) + 1
    return x0, y0, w, h, s, n
def ke_petak(id, px, py):
    x0, y0, w, h, s, n = ukuran(id); a = (px-x0-w/2)/s/R2; b = (py-y0-h/2)/s/(SIN*R2)
    return n/2+(a+b)/2, n/2+(b-a)/2
def ke_px(id, x, y):
    x0, y0, w, h, s, n = ukuran(id); return x0+w/2+(x-y)*R2*s, y0+h/2+(x+y-n)*SIN*R2*s
def topeng(id):
    m = MAPS[id]; k = np.zeros((1086, 1448), np.uint8)
    for p in m.get('P', []): cv2.fillPoly(k, [np.array(p, np.int32)], 255)
    for x, y, a, b in m.get('E', []): cv2.ellipse(k, (int(x), int(y)), (int(a), int(b)), 0, 0, 360, 255, -1)
    for q, l in m['L']: cv2.polylines(k, [np.array(q, np.int32)], False, 255, int(l*.85))
    for x, y, a, b in m.get('X', []): cv2.ellipse(k, (int(x), int(y)), (int(a), int(b)), 0, 0, 360, 0, -1)
    return k
def grid(id):
    k = topeng(id); n = ukuran(id)[5]; g = np.zeros((n, n), bool); u = (np.arange(6)+.5)/6
    for y in range(n):
        for x in range(n):
            c = 0
            for i in u:
                for j in u:
                    a, b = ke_px(id, x+i, y+j); a, b = int(a), int(b)
                    if 0 <= a < 1448 and 0 <= b < 1086 and k[b, a]: c += 1
            g[y, x] = c >= 15
    a, b = ke_petak(id, *MAPS[id]['mula']); q = [(int(a), int(b))]; r = np.zeros_like(g)
    assert g[q[0][1], q[0][0]], id+': titik mula disekat'
    r[q[0][1], q[0][0]] = 1
    while q:
        x, y = q.pop()
        for i, j in ((1,0),(-1,0),(0,1),(0,-1)):
            if 0 <= x+i < n and 0 <= y+j < n and g[y+j, x+i] and not r[y+j, x+i]: r[y+j, x+i] = 1; q.append((x+i, y+j))
    return g, r
def semak(id, im, out):
    g, r = grid(id); n = len(g); o = im.copy()
    for y in range(n):
        for x in range(n):
            if g[y, x]:
                p = np.array([ke_px(id, x+i, y+j) for i, j in ((0,0),(1,0),(1,1),(0,1))], np.int32)
                cv2.fillPoly(o, [p], (80, 255, 80) if r[y, x] else (60, 60, 255))
    o = cv2.addWeighted(im, .62, o, .38, 0)
    for p in DEPAN.get(id, []): cv2.polylines(o, [np.array(p[1], np.int32)], True, (255, 0, 255), 1)
    cv2.imwrite(out, o, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(id, 'n', n, 'boleh jalan', r.sum(), 'terputus', (g & ~r).sum())
if __name__ == '__main__':
    src, dst = sys.argv[1:3]; t = open(f'{dst}/map.js').read(); out = {k: v for k, v in json.loads(t[t.index('window.PETA=')+12:].rstrip().rstrip(';')).items() if k not in MAPS}  # kota datang dari alat/kota
    for id in MAPS:
        x0, y0, w, h, s, n = ukuran(id); g, r = grid(id); im = cv2.imread(f'{src}/big_{id}.png')
        k = min(1, UNIT_PX/s/4); W, H = round(im.shape[1]*k), round(im.shape[0]*k)
        if k < 1: im = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
        nx, ny = round(W/PETAK), round(H/PETAK)
        for j in range(ny):
            for i in range(nx):
                t = im[H*j//ny:H*(j+1)//ny, W*i//nx:W*(i+1)//nx]
                cv2.imwrite(f'{dst}/{id}_{i}_{j}.webp', t, [cv2.IMWRITE_WEBP_QUALITY, 76])
        cv2.imwrite(f'{dst}/{id}_kecil.webp', cv2.resize(im, (724, round(724*H/W)), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 72])
        bits = ''.join('1' if v else '0' for v in r.flatten()); bits += '0'*(-len(bits) % 4)
        out[id] = dict(x0=x0, y0=y0, w=w, h=h, s=s, n=n, nx=nx, ny=ny, g=''.join('%x' % int(bits[i:i+4], 2) for i in range(0, len(bits), 4)), depan=DEPAN.get(id, []))
    open(f'{dst}/map.js', 'w').write('// Dijana oleh alat/peta/bina.py. Jangan ubah dengan tangan.\nwindow.PETA=' + json.dumps(out, separators=(',', ':')) + ';\n')
