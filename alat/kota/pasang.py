# Cantum petak lukisan kota dan pasang dalam game. Guna: python3 pasang.py <folder lukisan> <data.json> <map/>
import sys, json, re, glob, os
import numpy as np, cv2
src, data, dst = sys.argv[1:4]; D = json.load(open(data)); PETAK = 864; TINDIH = 24
R = {tuple(map(int, re.findall(r'r_(\d+)_(\d+)\.png', f)[0])): cv2.imread(f) for f in glob.glob(src+'/r_*_*.png')}; lj, br = max(k[0] for k in R)+1, max(k[1] for k in R)+1; e = TINDIH if lj*br > 1 else 0
assert len(R) == lj*br, 'petak belum cukup'
im = np.vstack([np.hstack([R[i, j][(e if j else 0):(-e if j < br-1 else None), (e if i else 0):(-e if i < lj-1 else None)] for i in range(lj)]) for j in range(br)]); H, W = im.shape[:2]; print('lukisan', W, H)
im = cv2.LUT(im, np.round(255*(np.arange(256)/255)**(1/1.14)).astype(np.uint8))  # angkat bayang sedikit supaya sepadan dengan cahaya watak
nx, ny = round(W/PETAK), round(H/PETAK); [os.remove(f) for f in glob.glob(dst+'/kota_*.webp')]
for j in range(ny):
    for i in range(nx): cv2.imwrite(f'{dst}/kota_{i}_{j}.webp', im[H*j//ny:H*(j+1)//ny, W*i//nx:W*(i+1)//nx], [cv2.IMWRITE_WEBP_QUALITY, 78])
cv2.imwrite(f'{dst}/kota_kecil.webp', cv2.resize(im, (1200, round(1200*H/W)), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 74])
t = open(dst+'/map.js').read(); k = t.index('window.PETA='); P = json.loads(t[k+12:].rstrip().rstrip(';')); print('npc', D['npc'], 'pintu', D['pintu']); P['kota'] = dict({q: D[q] for q in ('x0', 'y0', 'w', 'h', 's', 'n', 'g', 'depan', 'jisim')}, nx=nx, ny=ny)
open(dst+'/map.js', 'w').write(t[:k]+'window.PETA='+json.dumps(P, separators=(',', ':'))+';\n')
