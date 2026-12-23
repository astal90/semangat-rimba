"""Sediakan gambar untuk map besar: atlas objek dan tekstur tanah.
Guna: python3 sprit.py <folder gambar asal> <folder map/> ; menulis map/bandar_a*.webp, map/bandar_t*.webp dan sprit.json"""
import sys, json, os, glob, numpy as np, cv2
from PIL import Image
import jubin as J
A, OUT = sys.argv[1:3]; R2 = .70710678; PX = 2048
# nama: (jenis, lebar unit, kumpulan atlas[, akar]). jenis: rata = terlukis pada tanah, tegak = berdiri pada satu titik, kotak = bangunan bertapak segi empat, tanah = gambar dari atas
D = {}
def s(j, k, **q): D.update({n: (j, v, k) for n, v in q.items()})
s('kotak', 'kota', balai_besar=21, rumah_tamu=17.5, gudang=16.5, rumah_1=12, rumah_2=11.5, kedai_ubat=12.8, kedai_senjata=12.8, bengkel_besi=12, wakaf=8.6, gerbang=12.6, menara_sudut=11.2, lurus=14, pagar_batu=9)
s('kotak', 'pasar', gerai_buah=7.6, gerai_kain=7.6, gerai_senjata=7.6, gerai_ubat=7.6, patung_pahlawan=4.2, pancuran=9.5)
s('kotak', 'kampung', rumah_papan_1=10.8, rumah_papan_2=10.8, kincir_air=9.6, jelapang=6.6, kandang=11.5, telaga=3.2, pagar_kayu=5, kereta_sorong=3.9)
s('kotak', 'runtuhan', candi=14, candi_kecil=6.5, patung_pecah=4.6, runtuh_tangga=10)
s('tegak', 'pokok', rendang_1=9.8, rendang_2=7.4, rendang_3=11.5, rendang_4=9.6, tinggi_1=7.8, palma_1=5.2, palma_2=3.6, bunga_1=6.8, buluh=5.4, pisang=4.6)
s('tegak', 'runtuhan', balak_tumbang=4.6, batu_besar_1=4.2, batu_besar_2=4.6)
s('rata', 'air', jambatan_batu=14, jambatan_kayu=9.5, jeti_lurus=11, jeti_hujung=9, tebing_sungai=9.2)
s('tegak', 'air', kapal_layar=17, bot_kecil=5)
G = dict(panji_4=('pasar', [1.75]*4), bangku_4=('pasar', [2.2, 2.3, 1.5, 1.6]), lampu_4=('pasar', [1.15, 1.1, 1.3, 1.5]), peti_4=('pasar', [2.4, 2.2, 2.2, 2.1]), tikar_4=('pasar', [3.6]*4),
 kebun_4=('kampung', [3, 2.8, 2.7, 1.5]), jerami_4=('kampung', [2.9, 2.6, 2.7, 2]), barang_pelabuhan_4=('kampung', [1.7, 2.7, 1.8, 1.6]), teratai_4=('air', [2.6]*4),
 tiang_4=('runtuhan', [2.1, 3, 3, 1.9]), serpihan_4=('runtuhan', [2, 3, 3, 3]), batu_lumut_4=('kecil', [2.2, 2.2, 2.2, 2.4]), cendawan_4=('kecil', [1.2]*4), akar_4=('kecil', [3, 2.4, 3.6, 2.8]), tunggul_4=('kecil', [2.4]*4),
 semak_4=('kecil', [2]*4), bunga_4=('kecil', [1.4]*4), rumput_4=('kecil', [1.6]*4), batu_kecil_4=('kecil', [1.5]*4), daun_gugur_4=('kecil', [3]*4))
RATA = {'tikar_4', 'teratai_4'}; TANAH = {'daun_gugur_4'}; KOTAK4 = {('bangku_4', 0), ('bangku_4', 1), ('kebun_4', 0), ('kebun_4', 1), ('jerami_4', 1), ('barang_pelabuhan_4', 1)}
KUMP = ['kecil', 'pokok', 'kota', 'pasar', 'kampung', 'runtuhan', 'air']
FAIL = {os.path.basename(f)[:-4]: f for f in glob.glob(A+'/*/*.png')}
def baca(n): m = cv2.imread(n, -1); assert m is not None and m.shape[2] == 4, n; return m
def pangkas(m, alih=False):
    a = m[..., 3] > 24; n, L, S, _ = cv2.connectedComponentsWithStats(a.astype(np.uint8)); a &= np.isin(L, [i for i in range(1, n) if S[i, 4] > 60])
    y, x = np.where(a); b = [x.min(), y.min(), x.max()+1, y.max()+1]; return m[b[1]:b[3], b[0]:b[2]]
def kecil(m, q):
    a = m.astype(np.float32); a[..., :3] *= a[..., 3:]/255; a = cv2.resize(a, None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_LINEAR); a[..., :3] /= np.maximum(a[..., 3:], 1)/255; return np.clip(a, 0, 255).astype(np.uint8)
def isi(m):  # warna di luar bentuk mengikut tepi terdekat, supaya mip tidak bertepi gelap
    k = (m[..., 3] < 90).astype(np.uint8); _, L = cv2.distanceTransformWithLabels(k, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); y, x = np.where(k == 0); T = np.zeros(L.max()+1, int); T[L[y, x]] = np.arange(len(y)); i = T[L]; o = m.copy(); o[..., :3] = m[y[i], x[i], :3]; return o
def tapak(m):
    """bucu hadapan tapak (px) serta panjang dua sisinya, daripada garis sokongan bercerun 1:2"""
    y, x = np.where(m[..., 3] > 120); cr = np.percentile(y+.5*x, 99.97); cl = np.percentile(y-.5*x, 99.97); fx, fy = cr-cl, (cr+cl)/2; e = max(6, m.shape[1]*.035)
    r = x[(y+.5*x > cr-e)].max(); l = x[(y-.5*x > cl-e)].min(); return fx, fy, fx-l, r-fx
S = []
def tambah(nama, m, jenis, lebar, kump, akar=None):
    m = pangkas(m); w = m.shape[1]; sasar = 104 if lebar < 3.2 else 76; q = min(1, sasar*lebar/w); m = kecil(m, q); h, w = m.shape[:2]; ppu = w/lebar; a = b = 0
    if jenis in ('kotak',): ax, ay, a, b = tapak(m); a, b = a/ppu/R2, b/ppu/R2
    elif jenis == 'tegak': g = np.where((m[int(h*.93):, :, 3] > 60).any(0))[0]; ax, ay = (g.min()+g.max())/2, h*(.955 if h > w*.8 and lebar > 3 else .86)
    else: ax, ay = w/2, h/2
    S.append(dict(n=nama, j=jenis, k=kump, m=m, ax=ax, ay=ay, ppu=ppu, a=a, b=b))
for n, (j, l, k) in D.items():
    if n == 'runtuh_tangga': f = A+'/runtuhan/tangga.png'
    elif n == 'lurus': f = A+'/tembok/lurus.png'
    else: f = FAIL[n]
    tambah(n, baca(f), j, l, k)
for n, (k, ls) in G.items():
    m = baca(FAIL[n]); h, w = m.shape[0]//2, m.shape[1]//2
    for i, l in enumerate(ls): c = m[i//2*h:(i//2+1)*h, i % 2*w:(i % 2+1)*w]; tambah(f'{n[:-1]}{i}'+('b' if f'{n[:-1]}{i}' in D else ''), c, 'rata' if n in RATA else 'tanah' if n in TANAH else 'kotak' if (n, i) in KOTAK4 else 'tegak', l, k)
def manual(n, m, ax, ay, ppu, jenis='rata', kump='tebing'): S.append(dict(n=n, j=jenis, k=kump, m=m, ax=ax, ay=ay, ppu=ppu, a=0, b=0))
# keping tebing: kala 415 piksel, sauh pada garis kaki tebing
for n, z in (('lurus_1', 775), ('lurus_2', 775), ('gua', 880), ('air_terjun', 840), ('tangga', 1000)):
    m = baca(f'{A}/tebing/{n}.png').copy(); X = np.arange(m.shape[1]); m[..., 3] = (m[..., 3]*np.clip((X-345)/6, 0, 1)*np.clip((z-X)/6, 0, 1)).astype(np.uint8); m = m[40:, 345:z]; y = np.where((m[..., 3] > 8).any(1))[0]; m = m[y[0]:y[-1]+1]; manual('t_'+n, m, 0, 720-y[0], 1/.015)
m = baca(A+'/tebing/sudut_luar.png'); y, x = np.where(m[..., 3] > 24); m = m[y.min():y.max()+1, x.min():x.max()+1]; manual('t_sudut', m, 521-x.min(), 835-y.min(), 1/.015)
m = baca(A+'/tanah/lencana_plaza.png'); manual('lencana', kecil(pangkas(m), .95), 0, 0, 58, 'tanah', 'pasar')
# susun ke dalam atlas
T = {}; no = 0
[os.remove(f) for f in glob.glob(OUT+'/bandar_*.webp')]
for k in KUMP+['tebing']:
    L = sorted([q for q in S if q['k'] == k], key=lambda q: -q['m'].shape[0]); muka = []
    for q in L:
        h, w = q['m'].shape[:2]; w += 8; h += 8
        for M in muka:
            r = None
            for t in M['r']:
                if t[1]+w <= PX and h <= t[2]: r = t; break
            if r is None and M['y']+h <= PX: r = [M['y'], 0, h]; M['r'].append(r); M['y'] += h
            if r: break
        else: M = {'y': h, 'r': [[0, 0, h]], 'im': np.zeros((PX, PX, 4), np.uint8), 'no': no}; no += 1; muka.append(M); r = M['r'][0]
        x, y = r[1]+4, r[0]+4; r[1] += w; m = np.pad(q['m'], ((4, 4), (4, 4), (0, 0))); M['im'][y-4:y-4+m.shape[0], x-4:x-4+m.shape[1]] = isi(m)
        hh, ww = q['m'].shape[:2]; T[q['n']] = dict(at=M['no'], x=x, y=y, w=ww, h=hh, ax=round(float(q['ax']), 1), ay=round(float(q['ay']), 1), ppu=round(float(q['ppu']), 2), j=q['j'], a=round(float(q['a']), 2), b=round(float(q['b']), 2), g=1 if k in ('pokok',) or q['n'][:5] in ('semak', 'bunga', 'rumpu') and k == 'kecil' else 0)
    for M in muka: f = f"{OUT}/bandar_a{M['no']}.webp"; Image.fromarray(cv2.cvtColor(M['im'][:M['y']], cv2.COLOR_BGRA2RGBA)).save(f, quality=84, alpha_quality=90, method=5, exact=True); print(k, M['no'], M['y'], os.path.getsize(f)//1024, 'KB'); np.save(f"/tmp/k/at{M['no']}.npy", M['im'][:M['y']])
    for q in L: T[q['n']]['H'] = next(M['y'] for M in muka if M['no'] == T[q['n']]['at'])
# tekstur tanah, urutan = nombor bahan dalam peta
TX = [('air_laut', 14, 1.1, 1.3), ('air_sungai', 11, .9, .95), ('lava', 12, 1, 1), ('pasir', 9, .75, .95), ('rumput', 9, .82, 1.05), ('rumput_kering', 10, 1, .97), ('rumput_bunga', 10, 1, 1.12), ('tanah_hutan', 9, 1, 1.2), ('tanah_jalan', 9, .8, 1.02), ('batu_kerikil', 7, 1, .95), ('lumpur', 9, 1, 1), ('padi', 7, 1, 1.15), ('tanah_abu', 10, 1, 1.05), ('batu_retak', 9, 1, 1.15), ('batu_atas_tebing', 9, 1, 1), ('batu_petak', 7, .95, .92), ('batu_pecah', 7.5, .65, .93), ('batu_sempadan', 5, .75, .92), ('batu_gelap', 8, 1, 1.15), ('lantai_kayu', 6, 1, 1)]
for i, (n, u, je, te) in enumerate(TX):
    f = f'{A}/tanah/{n}.png'
    if n in ('air_laut', 'air_sungai'): m = cv2.imread(f)[..., :3].astype(np.float32); m = np.clip(m-cv2.GaussianBlur(m, (0, 0), 110)+m.mean((0, 1)), 0, 255); f = '/tmp/k/rata.png'; cv2.imwrite(f, m.astype(np.uint8))
    t = J.jubin(f, jenuh=je, terang=te); Image.fromarray(t[..., ::-1]).save(f'{OUT}/bandar_t{i}.webp', quality=80, method=5); np.save(f'/tmp/k/tx{i}.npy', cv2.resize(t, (int(u*8),)*2, interpolation=cv2.INTER_AREA))
json.dump(dict(t=T, unit=[q[1] for q in TX]), open('/tmp/k/sprit.json', 'w')); print(len(T), 'sprit', no, 'atlas', sum(os.path.getsize(f) for f in glob.glob(OUT+'/bandar_*'))/1e6, 'MB')
for n in ('gerbang', 'lurus', 'menara_sudut', 'rumah_1', 'balai_besar', 'gerai_buah', 'rumah_papan_1', 'candi', 'jambatan_batu'): print(n, {k: T[n][k] for k in ('w', 'h', 'ax', 'ay', 'ppu', 'a', 'b')})
