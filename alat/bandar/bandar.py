"""Susun atur map besar Kota Pusaka (762 x 762 unit). Guna selepas sprit.py: python3 bandar.py <folder map/>
Unit x ke kanan-bawah skrin, z ke kiri-bawah. Menulis map/bandar.js, map/bandar_bahan.webp (nombor bahan + jarak tepi air) dan map/bandar_bayang.webp"""
import sys, json, base64, math, numpy as np, cv2
from PIL import Image
OUT = sys.argv[1]; D = json.load(open('/tmp/k/sprit.json')); T = D['t']; NM = list(T); ID = {n: i for i, n in enumerate(NM)}
N = 762; K = 2; R2 = .70710678; rs = np.random.RandomState(7); U = rs.uniform
LAUT, SUNGAI, LAVA, PASIR, RUMPUT, KERING, BUNGA, HUTAN, JALAN, KERIKIL, LUMPUR, PADI, ABU, RETAK, ATAS, PETAK, PECAH, SEMPADAN, GELAP, KAYU = range(20)
gx, gz = np.meshgrid((np.arange(N*K)+.5)/K, (np.arange(N*K)+.5)/K)  # tatasusunan [z, x]
def hingar(s, seed, okt=3):
    r = np.random.RandomState(seed); o = np.zeros((N*K,)*2, np.float32)
    for k in range(okt): n = max(4, int(N/s*2**k)); o += cv2.resize(r.rand(n, n).astype(np.float32)-.5, (N*K,)*2, interpolation=cv2.INTER_CUBIC)*.5**k
    return o*1.6
h1, h2, h3 = hingar(60, 1), hingar(22, 2), hingar(8, 3); wx, wz = gx+h3*2.2, gz+hingar(8, 4)*2.2
def garis(P, w, lilit=0):
    """topeng garis lebar w unit; lilit = kekasaran tepi"""
    m = np.full((N*K,)*2, 255, np.uint8); cv2.polylines(m, [np.int32(np.array(P)*K*8)], False, 0, 1, cv2.LINE_8, 3); d = cv2.distanceTransform(m, cv2.DIST_L2, 5)/K; return d < w/2+h3*lilit
def lengkung(P, n=12):
    P = np.array(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        a, b, c, d = Q[i-1:i+3]
        for t in np.linspace(0, 1, n, endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def kotak(x0, z0, x1, z1): return (gx > x0) & (gx < x1) & (gz > z0) & (gz < z1)
def bulat(x, z, r, kasar=.25): return np.hypot(gx-x, gz-z) < r*(1+h2*kasar)
bahan = np.full((N*K,)*2, RUMPUT, np.uint8)
def cat(m, b): bahan[m] = b
grid = np.ones((N, N), bool); isi = np.zeros((N, N), bool)  # isi = petak yang sudah dipakai objek atau perlu lapang
turun = lambda m: cv2.resize(m.astype(np.uint8), (N, N), interpolation=cv2.INTER_AREA) > 0
S = []; bayang = np.zeros((N*4, N*4), np.uint8); lembut = np.zeros((N*4, N*4), np.uint8); lampu = []
def tapak(n, x, z, f, s):
    a, b = (T[n]['b'], T[n]['a']) if f else (T[n]['a'], T[n]['b']); return x-a*s, z-b*s, x, z
def poli(m, P, v): cv2.fillPoly(m, [np.int32(np.array(P)*4*16)], v, cv2.LINE_AA, 4)
def letak(n, x, z, f=0, s=1., blok=None, bay=1): S.append((ID[n], x, z, -s if f else s))
def bina(n, x, z, f=0, s=1., paksa=0, jarak=1., tinggi=None, kecut=.7):
    """bangunan dengan bucu hadapan di (x, z)"""
    x0, z0, x1, z1 = tapak(n, x, z, f, s); c = np.s_[max(0, int(z0-jarak)):int(z1+jarak)+1, max(0, int(x0-jarak)):int(x1+jarak)+1]
    if not paksa and isi[c].any(): return 0
    isi[c] = 1; grid[int(z0+kecut):max(int(z0+kecut)+1, int(round(z1-kecut))), int(x0+kecut):max(int(x0+kecut)+1, int(round(x1-kecut)))] = 0; letak(n, x, z, f, s)
    t = T[n]; H = tinggi if tinggi is not None else max(1, (t['h']/t['ppu']*s-(x1-x0+z1-z0)*.3)*.85); q = .62*H; e = .9; a, b, c, d = x0+e, z0+e, x1-e, z1-e
    poli(bayang, [(a, b), (a+q, b-q*1.1), (c+q, b-q*1.1), (c+q, d-q*1.1), (c, d), (a, d)], 255); poli(lembut, [(x0-.4, z0-.4), (x1+.6, z0-.4), (x1+.6, z1+.6), (x0-.4, z1+.6)], 255); return 1
def tegak(n, x, z, s=1., f=None, blok=0, r=0, jar=0):
    if f is None: f = rs.rand() < .5
    i, j = int(x), int(z)
    if not (1 < i < N-2 and 1 < j < N-2): return 0
    if jar and isi[max(0, j-jar):j+jar+1, max(0, i-jar):i+jar+1].any(): return 0
    letak(n, x, z, f, s); t = T[n]; w = t['w']/t['ppu']*s; h = t['h']/t['ppu']*s
    if blok: grid[max(0, int(z-blok)):int(z+blok)+1, max(0, int(x-blok)):int(x+blok)+1] = 0
    isi[max(0, j-r):j+r+1, max(0, i-r):i+r+1] = 1
    if w > 3: q = h*.42; cv2.ellipse(bayang, (int((x+q)*4), int((z-q*1.1)*4)), (int(w*1.55), int(w*1.25)), -45, 0, 360, 170, -1, cv2.LINE_AA); cv2.line(bayang, (int(x*4), int(z*4)), (int((x+q)*4), int((z-q*1.1)*4)), 150, max(2, int(w*.45)), cv2.LINE_AA); cv2.circle(lembut, (int(x*4), int(z*4)), int(w*1), 200, -1)
    elif w > 1.3: cv2.ellipse(lembut, (int((x+.3)*4), int((z-.3)*4)), (int(w*1.7), int(w*1.2)), -45, 0, 360, 210, -1, cv2.LINE_AA)
    return 1
# ---------- Kawasan ----------
MD = 415*.015/R2  # panjang satu keping tebing dalam unit
def laluan(x0, z0, L):  # L = panjang bergilir +x, -z dalam bilangan keping
    P = [(x0, z0)]
    for i, k in enumerate(L): x, z = P[-1]; P.append((x+k*MD, z) if i % 2 == 0 else (x, z-k*MD))
    return P
T1 = laluan(-20, 318, [12, 9, 8, 6, 15, 5, 14, 3, 9, 20]); T2 = laluan(-20, 158, [12, 6, 11, 4, 10, 12])
def dataran(P): m = np.zeros((N*K,)*2, np.uint8); cv2.fillPoly(m, [np.int32(np.array(P+[(P[-1][0], -40), (-60, -40), (-60, P[0][1])])*K)], 1); return m > 0
A1, A2 = dataran(T1), dataran(T2)
gelap = (np.hypot((gx-745)*1.0, (gz-60)*.95)+h1*60 < 215) & ~A1
kering = ((gx-560)*.9+(gz-430)*.75+h1*70 > 95) & (gx > 575) & (gz > 395)
hutan = ((gx < 218+h1*40) & (gz > 300) & (gz < 600+h1*30)) | (gx+gz < 210+h1*60)
paya = np.hypot(gx-640, gz-640)+h1*50 < 78
cat(h2 > .33, BUNGA); cat(hutan, HUTAN); cat(hutan & (h2 > .28), RUMPUT); cat(kering, KERING); cat(kering & (h2 < -.36), JALAN); cat(gelap, ABU); cat(gelap & (h2 > .1), GELAP); cat(gelap & (h2 < -.28), RETAK); cat(paya, LUMPUR); cat(A2 & (h2 > .3), HUTAN)
pantai = 652+h1*16-24*np.exp(-((gx-160)/60)**2)+22*np.exp(-((gx-390)/50)**2)+np.maximum(0, gx-560)*.62
laut = gz > pantai; cat(gz > pantai-13+h2*8, PASIR); lautI = turun(gz > pantai-15)
# sungai
f_air = T1[7][0]-3*MD, T1[7][1]  # sauh air terjun pada muka +z teres pertama
def m_z(a, dx, dy): t = dy/.5; return a[0]-dx*R2-t*R2, a[1]+dx*R2-t*R2  # titik pada keping bercermin (muka +z)
bawah = m_z(f_air, 5.4, 1.6); atas = m_z(f_air, 3.5, 7.0)
SG = lengkung([bawah, (bawah[0]+4, bawah[1]+24), (430, 214), (496, 236), (531, 284), (546, 350), (532, 430), (556, 512), (540, 590), (545, 640), (548, 700)])
sungai = garis(SG, 10, 2.2)
f2 = T2[5][0]-4*MD, T2[5][1]; b2, a2 = m_z(f2, 5.4, 1.6), m_z(f2, 3.5, 7.0)
SG2 = lengkung([b2, (b2[0]+8, b2[1]+16), (292, 108), (atas[0]-30, atas[1]-6), (atas[0]-10, atas[1]-22), (atas[0]-2, atas[1]-8), atas]); SG3 = lengkung([(a2[0]-10, -5), (a2[0]-14, a2[1]-22), (a2[0]-2, a2[1]-8), a2])
sungai |= garis(SG2, 7, 1.6) | garis(SG3, 6, 1.5)
kolam = [(92, 520, 15), (172, 372, 11), (620, 618, 17), (668, 662, 20), (610, 676, 11), (232, 122, 9), (560, 176, 14), (438, 414, 7)]
KM = np.zeros_like(sungai)
for x, z, r in kolam: KM |= bulat(x, z, r)
tepi = cv2.distanceTransform((~(sungai | KM)).astype(np.uint8), cv2.DIST_L2, 5)/K; cat((tepi < 2.6+h2*2.5) & ~laut, KERIKIL); cat((tepi < 1.3+h3) & ~laut, LUMPUR)
lv = garis(lengkung([(762, 96), (716, 104), (694, 72), (660, 60), (640, 84)]), 8, 3) | bulat(700, 30, 15) | bulat(655, 128, 9) | garis(lengkung([(694, 72), (704, 30)]), 6, 2)
lt = cv2.distanceTransform((~lv).astype(np.uint8), cv2.DIST_L2, 5)/K; cat((lt < 5+h2*5) & gelap, RETAK); cat(lt < 1.6+h3, GELAP)
# ---------- Jalan ----------
CX0, CZ0, CX1, CZ1 = 250, 258, 470, 442; PX, PZ = 360, 350
jalan = np.zeros_like(laut); batu = np.zeros_like(laut)
def J(P, w=6, b=JALAN, sisi=None, k=1.6):
    global jalan
    m = garis(lengkung(P), w, k); jalan |= m
    if sisi is not None: cat(garis(lengkung(P), w+2.4, k), sisi)
    cat(m, b); return m
tg1 = (T1[3][0], T1[3][1]-2*MD); tg2 = (T1[5][0]-11*MD, T1[5][1]); tg3 = (T2[3][0], T2[3][1]-MD)
def m_x(a, dx, dy): t = dy/.5; return a[0]+dx*R2-t*R2, a[1]-dx*R2-t*R2
def tangga(a, f): F = m_z if f else m_x; return F(a, 7.9, .4), F(a, 4.75, 8.9)
B1, B2, B3 = tangga(tg1, 0), tangga(tg2, 1), tangga(tg3, 0)
J([(PX, CZ1+3), (358, 480), (372, 540), (362, 600), (372, 642)], 9, PETAK, SEMPADAN, .4)
J([(CX1+3, PZ), (505, 348), (546, 350), (590, 346), (640, 352), (690, 330), (738, 345)], 7)
J([(CX0-3, PZ), (222, 344), (190, 352), (150, 372), (118, 420), (108, 470), (120, 540), (150, 596), (175, 622)], 6)
J([(300, CZ0-3), (298, 232), B2[0]], 7, PETAK, SEMPADAN, .4); J([B2[1], (B2[1][0]-4, B2[1][1]-14), (208, 142), (204, 112), B3[0]], 5); J([B3[1], (B3[1][0]-18, B3[1][1]-3), (70, 92)], 5)
J([(222, 344), (206, 300), (192, 250), B1[0]], 5); J([(112, 366), (100, 325), (89, 281)], 5); J([B1[1], (B1[1][0]-16, B1[1][1]-6), (70, 170+20)], 5); J([B1[1], (158, 160), (208, 142)], 4.5)
J([(150, 372), (80, 360), (36, 372)], 5); J([(108, 470), (62, 500), (45, 560)], 4.5)
J([(362, 600), (440, 596), (540, 590), (600, 570), (652, 540), (690, 470), (740, 452)], 6); J([(640, 352), (650, 420), (690, 470)], 5); J([(652, 540), (700, 580), (690, 640), (646, 690)], 4.5)
J([(690, 330), (676, 270), (668, 200), (664, 165)], 6, RETAK, None); J([(664, 165), (700, 150), (735, 140)], 5, RETAK); J([(668, 200), (600, 150), (590, 90), (610, 40)], 5, RETAK); J([(505, 348), (498, 280), (560, 215), (668, 200)], 5)
J([(175, 622), (260, 616), (362, 600)], 5.5); J([(590, 346), (600, 300), (585, 255)], 4.5); J([(498, 280), (535, 205), (545, 150), (560, 96)], 4.5); J([(358, 480), (300, 508), (240, 500), (190, 520), (124, 540)], 4.5); J([(372, 540), (440, 520), (500, 500)], 4.5)
cat(bulat(108, 455, 24, .45), PECAH); cat(bulat(300, 226, 16, .1), PETAK)
# padi
PD = []
for x0, z0, nx, nz in ((566, 372, 4, 4), (612, 284, 3, 2), (565, 440, 3, 3)):
    for i in range(nx):
        for j in range(nz):
            a, b = x0+i*17, z0+j*15; m = kotak(a+1.2, b+1.2, a+15.8, b+13.8)
            if (jalan & kotak(a-2, b-2, a+19, b+17)).any() or (tepi[kotak(a, b, a+17, b+15)] < 4).any(): continue
            cat(kotak(a, b, a+17, b+15), LUMPUR); cat(m, PADI); PD.append((a, b))
# bandar: lantai batu, jalan raya bertepi, taman
kota = kotak(CX0, CZ0, CX1, CZ1); cat(kotak(CX0-5, CZ0-5, CX1+6, CZ1+6), KERIKIL); cat(kota, RUMPUT); cat(kota & (h2 > .1), BUNGA); jalan[kota] = 0
JK = [(CX0, PZ-7, CX1, PZ+7), (PX-7, PZ, PX+7, CZ1), (CX0+4, 280, 322, 287), (398, 280, CX1-4, 287), (CX0+4, 312, CX1-4, 319), (CX0+4, 386, CX1-4, 392), (CX0+4, 414, CX1-4, 420), (CX0+4, CZ1-9, CX1-4, CZ1-3), (CX0+5, CZ0+5, CX0+12, CZ1-3), (CX1-14, CZ0+5, CX1-6, CZ1-3), (296, CZ0, 304, CZ1-4), (418, 280, 425, CZ1-4), (322, 262, 326, 316), (394, 262, 398, 316)]
for x0, z0, x1, z1 in JK: cat(kotak(x0-1.3, z0-1.3, x1+1.3, z1+1.3) & kota, SEMPADAN)
cat(kotak(PX-34, PZ-28, PX+34, PZ+28), SEMPADAN)
for x0, z0, x1, z1 in JK: m = kotak(x0, z0, x1, z1); cat(m, PETAK); jalan |= m
m = kotak(PX-32, PZ-26, PX+32, PZ+26); cat(m, PECAH); jalan |= m; cat(np.abs(np.hypot(gx-PX, gz-PZ)-17) < .9, SEMPADAN); cat(np.hypot(gx-PX, gz-PZ) < 16.2, PETAK)
cat(kotak(327, 264, 393, 312), PETAK); cat(kotak(350, 296, 370, 324), PECAH)
pasar = kotak(371, 355+24, 417, 385); PS = kotak(426, 322, 455, 343)
for p in (kotak(368, 379, 417, 413),): cat(p, KERIKIL)
kolamK = bulat(438, 404, 0)
# air, lava akhir
KM &= ~jalan; sungai2 = sungai | KM; cat(sungai2, SUNGAI); cat(laut, LAUT); cat(lv, LAVA)
air = sungai2 | laut | lv
grid &= ~turun(air); isi |= turun(jalan) | turun(cv2.dilate(air.astype(np.uint8), np.ones((5, 5))) > 0)
for x, z in PD: isi[z-1:z+16, x-1:x+18] = 1
# tebing
def tebing(P, khas):
    for i in range(len(P)-1):
        (x0, z0), (x1, z1) = P[i:i+2]; f = i % 2 == 0; n = round((abs(x1-x0)+abs(z1-z0))/MD); a = (x1, z1) if f else (x0, z0)
        c = (min(x0, x1)-(11.5 if not f else 0), min(z0, z1)-(11.5 if f else 0), max(x0, x1)+(.6 if not f else 0), max(z0, z1)+(.6 if f else 0)); q = np.s_[max(0, int(c[1])):max(0, int(c[3])+1), max(0, int(c[0])):max(0, int(c[2])+1)]; grid[q] = 0; isi[q] = 1
        for k in range(n):
            p = (a[0]-k*MD, a[1]) if f else (a[0], a[1]-k*MD); j = next((j for A, F, j in khas if F == f and math.dist(A, p) < 1), None)
            if p[0] < -8 or p[1] < -8 or min(p) > N: continue
            nm = 't_'+(j or ('lurus_1' if (k*7+i) % 3 else 'lurus_2')); e = .06 if j else .03*(k % 2)
            letak(nm, p[0]+(0 if f else e), p[1]+(e if f else 0), f)
        s = -1
        L = [(x0, z0), (x1, z1)]; w = 5
        poli(lembut, [(x0-.5, z0+.5), (x1+.5, z1-.5), (x1+w*(not f), z1+w*f-.5), (x0+w*(not f), z0+w*f)], 210)
        if not f: poli(bayang, [(x0, z0), (x1, z1), (x1+6, z1-3), (x0+6, z0-3)], 190)
    for i in range(1, len(P)-1, 2):
        if P[i][0] < N and P[i][1] > 0: letak('t_sudut', P[i][0]+.1, P[i][1]+.1, 0)
def lorong(P, w=3.4):  # buka laluan melalui tangga
    m = np.zeros((N, N), np.uint8); cv2.polylines(m, [np.int32(np.array(P)*16)], False, 1, int(w), cv2.LINE_8, 4); grid[m > 0] = 1; isi[m > 0] = 1
gua = (T1[1][0], T1[1][1]-4*MD); gua2 = (T1[9][0]-3*MD, T1[9][1])
tebing(T1, [(tg1, False, 'tangga'), (tg2, True, 'tangga'), (f_air, True, 'air_terjun'), (gua, False, 'gua'), (gua2, True, 'gua')]); tebing(T2, [(tg3, False, 'tangga'), (f2, True, 'air_terjun')])
for a, b in (B1, B2, B3): u = np.subtract(b, a)/math.dist(a, b); lorong([np.subtract(a, u*3), np.add(b, u*4)])
# jambatan
LANTAI = []
def jambatan(n, x, z, f, s, L, lebar, puncak):
    letak(n, x+1.2, z+1.2, f, s); a, b = (L/2, lebar/2) if f else (lebar/2, L/2); q = np.s_[int(z-b):int(math.ceil(z+b)), int(x-a):int(math.ceil(x+a))]; grid[q] = 1; isi[max(0, int(z-b)-1):int(z+b)+2, max(0, int(x-a)-1):int(x+a)+2] = 1
    if puncak: LANTAI.append([round(x, 1), round(z, 1), round(a, 1), round(b, 1), puncak, int(f)])
def silang(P, x=None, z=None):
    P = np.array(P); i = np.argmin(np.abs(P[:, 0]-x) if x is not None else np.abs(P[:, 1]-z)); return P[i]
x = silang(SG, z=350)[0]; jambatan('jambatan_batu', x, 350, 1, 1.25, 20, 4, 1.75); x = silang(SG, z=591)[0]; jambatan('jambatan_batu', x, 591, 1, 1.2, 19, 4, 1.7)
def jeti(x, z, n, hujung=1, f=0):
    for k in range(n): letak('jeti_lurus', x, z+k*10.4, f)
    e = z+(n-1)*10.4+5.6
    if hujung: letak('jeti_hujung', x, e+4, 0); grid[int(e+1):int(e+7), int(x-3):int(x+3)] = 1
    grid[int(z-7):int(e+3), int(x-1.6):int(x+2)] = 1; isi[int(z-9):int(e+9), int(x-5):int(x+6)] = 1
def pantaiz(x): return float(pantai[0 if False else 0, int(x*K)]) if False else float(np.argmax(laut[:, int(x*K)]))/K
for x, n in ((340, 3), (374, 4), (408, 3), (160, 2), (196, 2)): jeti(x, pantaiz(x)+3, n)
for x, dz, s in ((355, 28, 1), (392, 24, 1.05), (426, 20, .9)): tegak('kapal_layar', x+3, pantaiz(x)+dz, s, 0)
for x, dz in ((330, 12), (352, 9), (420, 9), (150, 9), (170, 14), (186, 8), (206, 13), (130, 10), (230, 9)): tegak('bot_kecil', x, pantaiz(x)+dz)
# ---------- Tembok kota ----------
W = 11.6; GB = {'z0': 300, 'z1': PX, 'x0': PZ, 'x1': PZ}
def dinding(tetap, a, b, f, pintu):  # f=1 tembok sepanjang x
    kos = [(a, pintu-6.6), (pintu+6.6, b)]
    for p, q in kos:
        n = max(1, round((q-p)/W)); st = (q-p)/n
        for i in range(n): e = q-i*st; bina('lurus', *((e, tetap) if f else (tetap, e)), f, 1.0*st/W, paksa=1, jarak=1, kecut=.3, tinggi=5)
    e = pintu+6.8; bina('gerbang', *((e, tetap+1.2) if f else (tetap+1.2, e)), f, 1.12, paksa=1, jarak=2, tinggi=9)
    q = (np.s_[int(tetap-9):int(tetap+5), int(pintu-2):int(pintu+3)] if f else np.s_[int(pintu-2):int(pintu+3), int(tetap-9):int(tetap+5)]); grid[q] = 1
dinding(CZ0, CX0, CX1, 1, 300); dinding(CX0, CZ0, CZ1, 0, PZ); dinding(CX1, CZ0, CZ1, 0, PZ); dinding(CZ1, CX0, CX1, 1, PX)
for x, z in ((CX0+3.5, CZ0+3.5), (CX1+3.5, CZ0+3.5), (CX0+3.5, CZ1+3.5), (CX1+3.5, CZ1+3.5)): bina('menara_sudut', x, z, 0, 1.05, paksa=1, tinggi=13)
isi[CZ0-9:CZ0+6, 292:309] = 1
# ---------- Dataran, istana, pasar ----------
letak('lencana', PX, PZ, 0, 1.5); bina('pancuran', PX+3.6, PZ+3.6, 0, 1.15, paksa=1, tinggi=2, kecut=.6)
for x, z in ((PX-22, PZ-14), (PX+25, PZ-14)): bina('patung_pahlawan', x, z, 0, 1.1, paksa=1, tinggi=5)
bina('balai_besar', PX+9, 296, 0, 1.3, paksa=1, tinggi=11); bina('wakaf', 340, 306, 0, 1, paksa=1); bina('wakaf', 390, 306, 0, 1, paksa=1)
for x in (333, 340): bina('pagar_batu', x+8, 311.6, 1, .8, paksa=1, tinggi=1, kecut=.2, jarak=0)
for x in (373, 381): bina('pagar_batu', x+8, 311.6, 1, .8, paksa=1, tinggi=1, kecut=.2, jarak=0)
KD = [('kedai_ubat', 342, 322, 0), ('kedai_senjata', 379, 322, 0), ('bengkel_besi', 394, 321.5, 0), ('rumah_tamu', 326, 371, 1)]
isi[int(PZ-26):int(PZ+26), 326:394] = 1
for n, x, z in (('kedai_senjata', 291, 341), ('kedai_ubat', 414, 341), ('bengkel_besi', 440, 341), ('rumah_tamu', 288, 311), ('gudang', 446, 385)): bina(n, x, z, 0, 1.08, paksa=1)
isi[343:347, 264:460] = 1
for r, z in enumerate((388.5-4, 398, 408)):
    for i in range(5): bina(['gerai_buah', 'gerai_kain', 'gerai_ubat', 'gerai_senjata'][(i*3+r) % 4], 379+i*8.6, z+3.5, 0, 1, paksa=1, jarak=0, kecut=1.2, tinggi=3.5) if r else None
for i in range(4): bina(['gerai_kain', 'gerai_buah', 'gerai_senjata', 'gerai_ubat'][i], 399.5, 0, 0) if False else None
def hias(n, x, z, s=1., f=None, blok=.4): return tegak(n, x, z, s, f, blok, 1)
for x in np.arange(PX-31, PX+32, 12.4):
    for z in (PZ-24.5, PZ+24.5): (hias('lampu_0', x, z, 1.25, 0), lampu.append((x, z)))
for a in np.arange(0, 6.28, 6.283/8): hias(f'panji_{int(a*3)%4}', PX+20*math.cos(a+.39), PZ+20*math.sin(a+.39), 1.25)
for x, z, k in ((PX-13, PZ+22, 0), (PX+13, PZ+22, 0), (PX-13, PZ-22, 1), (PX+14, PZ-22, 1)): hias(f'bangku_{k}', x, z, 1.1)
for x0, z0, x1, z1 in JK[:-2]:
    pj = x1-x0 > z1-z0
    for t in np.arange((x0 if pj else z0)+6, (x1 if pj else z1)-3, 15):
        for s in ((z0 if pj else x0)-.7, (z1 if pj else x1)+.7):
            x, z = (t, s) if pj else (s, t)
            if CX0+6 < x < CX1-5 and CZ0+6 < z < CZ1-6 and grid[int(z), int(x)] and not jalan[int(z*K), int(x*K)]: hias(f'lampu_{rs.choice([0, 0, 1])}', x, z, 1.15, 0); lampu.append((x, z))
# rumah kediaman: hadapan rumah menghadap jalan di selatan (z bertambah) atau timur (x bertambah, bercermin)
RM = ['rumah_1', 'rumah_2', 'rumah_1', 'rumah_2', 'wakaf', 'gudang', 'rumah_tamu']
def deret(x0, x1, z, L=RM, s=(.95, 1.08), jar=1.5):
    x = x0
    while x < x1:
        n = L[rs.randint(len(L))]; k = U(*s); a = T[n]['a']*k
        if x+a > x1: n = L[0]; a = T[n]['a']*k
        x += a if bina(n, x+a, z+U(-.6, .2), 0, k, jarak=.6) else 1
        x += U(jar, jar+3)
def deretz(z0, z1, x, L=RM, s=(.95, 1.08), jar=1.5):
    z = z0
    while z < z1:
        n = L[rs.randint(len(L))]; k = U(*s); a = T[n]['a']*k; z += a if bina(n, x+U(-.6, .2), z+a, 1, k, jarak=.6) else 1; z += U(jar, jar+3)
for z in (278.5, 310.5, 341.5, 384.5, 412.5, 431.5): deret(CX0+13, CX1-15, z)
for x in (294.5, 416.5, 454.5, 351.5): deretz(CZ0+14, CZ1-10, x)
for _ in range(2600):
    n = ['rumah_1', 'rumah_2', 'wakaf', 'gudang', 'rumah_papan_2', 'kedai_ubat', 'gerai_buah', 'gerai_kain', 'gerai_ubat', 'gerai_senjata', 'jelapang', 'telaga'][rs.randint(12)]; bina(n, U(CX0+16, CX1-8), U(CZ0+16, CZ1-8), int(rs.rand() < .45), U(.88, 1.02), jarak=.8)
# ---------- Kampung ----------
def ladang(x0, z0, x1, z1):
    q = np.s_[int(z0)-1:int(z1)+2, int(x0)-1:int(x1)+2]
    if isi[q].any(): return
    m = kotak(x0+.8, z0+.8, x1-.8, z1-.8); cat(m, JALAN); L = 5.6
    for t in np.arange(x0+L, x1+.1, L): letak('pagar_kayu', t, z0, 1); letak('pagar_kayu', t, z1, 1) if abs(t-(x0+x1)/2-L/2) > L/2 else None
    for t in np.arange(z0+L, z1+.1, L): letak('pagar_kayu', x0, t, 0); letak('pagar_kayu', x1, t, 0)
    grid[int(z0), int(x0):int(x1)+1] = grid[int(z1), int(x0):int((x0+x1)/2-3)] = grid[int(z1), int((x0+x1)/2+3):int(x1)+1] = 0; grid[int(z0):int(z1)+1, int(x0)] = grid[int(z0):int(z1)+1, int(x1)] = 0
    k = rs.randint(3)
    for i, z in enumerate(np.arange(z0+3.4, z1-1, 3.6)):
        for x in np.arange(x0+3.4, x1-1, 3.6):
            if rs.rand() < .88: letak(f'kebun_{(k+i//2)%3}', x, z, 0, .95)
    isi[q] = 1
KP = ['rumah_papan_1', 'rumah_papan_2', 'rumah_papan_1', 'jelapang', 'rumah_papan_2']
def kampung(x, z, r, n, L=KP):
    for _ in range(n*14):
        if n <= 0: break
        a, q = U(0, 6.28), r*math.sqrt(U(.05, 1)); n -= bina(L[rs.randint(len(L))], x+q*math.cos(a), z+q*math.sin(a), int(rs.rand() < .5), U(.95, 1.08), jarak=2)
    for _ in range(int(r*2.2)):
        a, q = U(0, 6.28), r*math.sqrt(U(.05, 1.1)); k = rs.choice(['kebun_0', 'kebun_1', 'kebun_2', 'kebun_3', 'jerami_0', 'jerami_1', 'jerami_2', 'barang_pelabuhan_0', 'peti_1', 'kereta_sorong']); u, v = x+q*math.cos(a), z+q*math.sin(a)
        if T[k]['j'] == 'kotak': bina(k, u, v, int(rs.rand() < .5), 1, jarak=.5, kecut=.3, tinggi=.8)
        else: tegak(k, u, v, 1.1, None, .4, 1, 1)
for x, z, r, n in ((600, 330, 26, 9), (640, 372, 22, 6), (596, 268, 22, 6), (170, 604, 30, 10), (130, 616, 20, 5), (240, 604, 20, 5), (212, 326, 14, 3), (420, 585, 22, 6), (660, 555, 20, 5), (300, 520, 28, 9), (452, 528, 30, 10), (545, 180, 30, 9), (240, 486, 18, 4), (520, 300, 16, 3), (400, 226, 18, 0), (420, 480, 18, 5)): kampung(x, z, r, n)
for x, z in ((290, 470), (320, 490), (404, 505), (470, 480), (490, 540), (270, 545), (520, 210), (570, 210), (512, 150), (640, 320), (690, 400), (190, 580), (585, 300), (330, 560), (230, 560), (440, 560), (500, 450), (585, 400), (620, 410), (340, 470)):
    ladang(x, z, x+5.6*rs.randint(3, 5), z+5.6*rs.randint(2, 4))
x = silang(SG, z=386)[0]; bina('kincir_air', x-6, 392, 0, 1.05, paksa=1); x = silang(SG, z=300)[0]; bina('kincir_air', x-6.5, 306, 0, 1.05, paksa=1)
for x, z in ((612, 338), (176, 610), (150, 372+8), (648, 378), (590, 276)): bina('telaga', x, z, 0, 1.1, jarak=0, tinggi=2)
for x, z in ((632, 336), (676, 372), (228, 330)): bina('kandang', x, z, 0, 1.05, jarak=.5)
for x, z in PD:
    if rs.rand() < .5: tegak('jerami_0', x+1, z+14.6, .9, None, 0, 0)
    for p, q in ((x+8, z+15), (x, z+7)):
        if rs.rand() < .4: tegak('palma_1' if rs.rand() < .5 else 'pisang', p, q, U(.85, 1.1), None, .3, 0)
# pelabuhan
deret(300, 352, 632, ['gudang', 'gudang', 'rumah_papan_2', 'kedai_ubat']); deret(382, 452, 632, ['gudang', 'rumah_papan_1', 'gudang']); deret(318, 356, 606, ['gudang', 'rumah_tamu', 'rumah_papan_2']); deret(378, 430, 606, ['gudang', 'rumah_1'])
for _ in range(110):
    x, z = U(300, 450), U(628, 668)
    if gz[0, 0] is not None and not laut[int(z*K), int(x*K)]: tegak(rs.choice(['barang_pelabuhan_0', 'barang_pelabuhan_2', 'barang_pelabuhan_3', 'peti_0', 'peti_1', 'peti_2', 'peti_3']), x, z, U(.95, 1.2), None, .5, 1, 1)
# runtuhan
def runtuhan(x, z, r, besar=1):
    if besar: bina('candi', x+7, z-4, 0, 1.25, paksa=1, tinggi=7)
    for i in range(int(r*1.1)):
        a, q = U(0, 6.28), r*math.sqrt(U(.12, 1)); k = rs.choice(['tiang_0', 'tiang_1', 'tiang_2', 'tiang_3', 'serpihan_0', 'serpihan_1', 'serpihan_2', 'serpihan_3', 'patung_pecah', 'candi_kecil', 'tiang_0', 'tiang_3', 'serpihan_1', 'batu_besar_1']); u, v = x+q*math.cos(a), z+q*math.sin(a)
        if T[k]['j'] == 'kotak': bina(k, u, v, int(rs.rand() < .5), U(.9, 1.1), jarak=1)
        else: tegak(k, u, v, U(.95, 1.35), None, .7, 1, 1)
runtuhan(106, 452, 30); runtuhan(68, 78, 26); runtuhan(700, 500, 30); runtuhan(636, 60, 26); runtuhan(60, 200, 18, 0); runtuhan(560, 84, 28); runtuhan(330, 60, 22); runtuhan(700, 162, 20, 0); runtuhan(420, 196, 18, 0); runtuhan(330, 150-20, 14, 0); bina('candi_kecil', 246, 96, 0, 1.2); bina('candi_kecil', 296, 218, 1, 1.1)
# pagar sepanjang jalan kampung
def pagar(P, b=5.2):
    L = lengkung(P, 40)
# ---------- Tumbuhan ----------
dk = turun(kota); dg = turun(gelap); dh = turun(hutan); dkr = turun(kering); dp = turun(paya); dps = cv2.resize(bahan, (N, N), interpolation=cv2.INTER_NEAREST) == PASIR; dA = turun(A1); h1k, h2k = (cv2.resize(h, (N, N)) for h in (h1, h2))
pinggir = np.minimum(np.minimum(np.arange(N)[None], np.arange(N)[:, None]), np.minimum(N-1-np.arange(N)[None], N-1-np.arange(N)[:, None])); luar = pinggir < 25
airI = turun(air); jl = turun(jalan)
def tabur(jarak, f):
    n = int(N/jarak)
    for j in range(n):
        for i in range(n):
            x, z = (i+U(.05, .95))*jarak, (j+U(.05, .95))*jarak; a, b = int(x), int(z)
            if a < N-2 and b < N-2 and not airI[b, a]: f(x, z, a, b)
def pilih(L): return L[rs.randint(len(L))]
def pokok(x, z, a, b):
    h = h1k[b, a]; p = .16+max(0, h2k[b, a])*.9
    if luar[b, a]: p = .97
    elif dk[b, a]: p = .4
    elif dh[b, a]: p = .62+h2k[b, a]*.5
    elif dg[b, a]: p = .02
    elif dps[b, a]: p = .3
    elif dkr[b, a]: p = .12+max(0, h2k[b, a])*.5
    elif dA[b, a]: p = .34+h2k[b, a]*.8
    if rs.rand() > p: return
    if not luar[b, a] and any(jl[b-q, a-q] for q in (3, 6, 9)) and rs.rand() < .88: return
    if dg[b, a]: n, s = pilih(['batu_besar_1', 'batu_besar_2']), U(1, 1.9)
    elif dps[b, a]: n, s = pilih(['palma_1', 'palma_2', 'palma_1']), U(.9, 1.2)
    elif dk[b, a]: n, s = pilih(['bunga_1', 'rendang_2', 'palma_1', 'bunga_1', 'rendang_1', 'palma_2']), U(.7, .95)
    elif dp[b, a]: n, s = pilih(['rendang_3', 'rendang_4', 'buluh', 'palma_2']), U(.8, 1.05)
    elif dh[b, a]: n, s = pilih(['rendang_1', 'rendang_3', 'rendang_4', 'tinggi_1', 'rendang_4', 'buluh', 'rendang_2']), U(.9, 1.25)
    elif dkr[b, a]: n, s = pilih(['rendang_2', 'palma_1', 'batu_besar_1', 'batu_besar_2', 'rendang_2']), U(.75, 1.05)
    else: n, s = pilih(['rendang_1', 'rendang_2', 'bunga_1', 'tinggi_1', 'rendang_4', 'buluh', 'pisang', 'rendang_1']), U(.8, 1.15)
    tegak(n, x, z, s, None, .5, 1, 1 if luar[b, a] else 2)
tabur(5.6, pokok)
def batu(x, z, a, b):
    if dk[b, a] or rs.rand() > (.3 if dg[b, a] else .13 if dh[b, a] or dA[b, a] else .08): return
    L = ['batu_besar_1', 'batu_besar_2'] if dg[b, a] else ['batu_besar_1', 'batu_lumut_0', 'batu_lumut_1', 'batu_lumut_2', 'batu_lumut_3', 'balak_tumbang', 'tunggul_0', 'tunggul_1', 'tunggul_2', 'tunggul_3'] if dh[b, a] or dA[b, a] or dp[b, a] else ['batu_besar_1', 'batu_lumut_0', 'batu_lumut_2']
    tegak(pilih(L), x, z, U(.8, 1.3), None, .6, 1, 1)
tabur(8, batu)
def kecil(x, z, a, b):
    if isi[b, a]: return
    r = rs.rand(); m = bahan[int(z*K), int(x*K)]
    if m in (PETAK, PECAH, SEMPADAN, KERIKIL, JALAN, PADI, KAYU): return
    if dg[b, a]: n, p = pilih(['batu_kecil_0', 'batu_kecil_1', 'batu_kecil_2', 'batu_kecil_3']), .25
    elif dps[b, a]: n, p = pilih(['batu_kecil_0', 'batu_kecil_1', 'rumput_1']), .05
    elif dk[b, a]: n, p = pilih(['bunga_0', 'bunga_1x', 'bunga_2', 'bunga_3', 'semak_0', 'semak_1', 'semak_2', 'semak_3']), .6
    elif dh[b, a]: n, p = pilih(['semak_0', 'semak_1', 'semak_2', 'cendawan_0', 'cendawan_1', 'cendawan_2', 'cendawan_3', 'akar_0', 'akar_1', 'akar_3', 'rumput_0', 'rumput_2', 'rumput_3', 'daun_gugur_0', 'daun_gugur_1', 'daun_gugur_2', 'daun_gugur_3']), .5
    elif dkr[b, a]: n, p = pilih(['rumput_0', 'rumput_1', 'batu_kecil_0', 'batu_kecil_2', 'rumput_3']), .3
    else: n, p = pilih(['rumput_0', 'rumput_1', 'rumput_2', 'rumput_3', 'bunga_0', 'bunga_2', 'bunga_3', 'semak_0', 'semak_3', 'batu_kecil_1']), .22+max(0, h2k[b, a])*.7
    if r > p: return
    n = n.replace('1x', '1b'); tegak(n if n in T else 'bunga_2', x, z, U(.8, 1.25), None, 0, 0)
tabur(2.7, kecil)
# tepi air: batu dan rumput air; teratai atas kolam
ta = cv2.distanceTransform((~airI).astype(np.uint8), cv2.DIST_L2, 5); lautD = turun(laut)
for z, x in zip(*np.where((ta > .9) & (ta < 2.6) & ~turun(jalan))):
    if rs.rand() < .17 and not isi[z, x] or (rs.rand() < .1 and grid[z, x] and not lautI[z, x] and bahan[z*K, x*K] in (LUMPUR, KERIKIL)): tegak(pilih(['batu_kecil_0', 'batu_kecil_1', 'batu_kecil_2', 'batu_lumut_1', 'rumput_0', 'rumput_2', 'rumput_3', 'semak_1'] if not dg[z, x] else ['batu_kecil_0', 'batu_besar_1']), x+U(0, 1), z+U(0, 1), U(.8, 1.3), None, 0, 0)
KMd = cv2.distanceTransform(turun(KM).astype(np.uint8), cv2.DIST_L2, 5)
for z, x in zip(*np.where(KMd > 1.8)):
    if rs.rand() < .05: letak(f'teratai_{rs.randint(4)}', x+.5, z+.5, 0, U(.8, 1.2))
# ---------- Pinggir tertutup dan kesambungan ----------
grid[pinggir < 27] = 0
POR = {'dunia': (PX-1, PZ-20), 'rimba': None, 'gurun': (728, 452), 'paya': (650, 684)}
c = m_x(gua, 3.6, 1.2); POR['rimba'] = (c[0]+2.5, c[1])
for k, (x, z) in POR.items():
    x, z = int(x), int(z)
    if x > N-34 or z > N-34 or x < 34: x, z = min(max(x, 32), N-34), min(z, N-34)
    if k == 'rimba': lorong([(x+.5, z+.5), (100, 325), (112, 366)], 4)
    POR[k] = (x, z); grid[z-1:z+3, x-1:x+3] = 1
_, L = cv2.connectedComponents(grid.astype(np.uint8), connectivity=4); utama = L[PZ+12, PX]; print('petak boleh jalan', grid.sum(), 'bersambung', (L == utama).sum())
for n, (x, z) in dict(POR, teres=B2[1], teres_b=B1[1], puncak=B3[1], kampung=(605, 345), pelabuhan=(374, 660), candi=(108, 455), lava=(664, 170), timur=(730, 340), selatan=(PX, CZ1+8), jetibarat=(160, 640)).items():
    q = L[max(0, int(z)-3):int(z)+4, max(0, int(x)-3):int(x)+4]; print(n, (int(x), int(z)), 'OK' if (q == utama).any() else 'TERPUTUS')
grid = L == utama
# ---------- Tulis ----------
bz = cv2.GaussianBlur(bayang, (0, 0), 2.2).astype(np.float32)/255; lb = cv2.GaussianBlur(lembut, (0, 0), 4).astype(np.float32)/255
sh = (1-.44*bz)*(1-.30*lb)*(1+cv2.resize(h1, (N*4,)*2)*.10); d = cv2.resize(np.minimum(cv2.distanceTransform(air.astype(np.uint8), cv2.DIST_L2, 5)/K, 8).astype(np.float32), (N*4,)*2)
sh *= 1-.12*np.clip(d/6, 0, 1); Image.fromarray(np.clip(sh*200, 0, 255).astype(np.uint8)).save(OUT+'/bandar_bayang.webp', quality=62, method=5)
di = np.where(air, cv2.distanceTransform(air.astype(np.uint8), cv2.DIST_L2, 5), -cv2.distanceTransform((~air).astype(np.uint8), cv2.DIST_L2, 5))/K
lurus = cv2.dilate(np.isin(bahan, (PETAK, PECAH, SEMPADAN, PADI)).astype(np.uint8), np.ones((5, 5))); rgb = np.stack([bahan*12, np.clip(128+di*16, 0, 255).astype(np.uint8), lurus*255], 2).astype(np.uint8); Image.fromarray(rgb).save(OUT+'/bandar_bahan.webp', lossless=True, method=6)
np.save('/tmp/k/grid.npy', grid); np.save('/tmp/k/bahan.npy', bahan)
S.sort(key=lambda q: q[1]+q[2]); a = np.array([[i, round(x*16), round(z*16), round(s*100)] for i, x, z, s in S], np.int16)
bit = np.packbits(grid.astype(np.uint8).ravel()); jk = {'tanah': 0, 'rata': 1, 'tegak': 2, 'kotak': 3}
def jenis(n): return 4 if n == 't_tangga' else 3 if n[:2] == 't_' else jk[T[n]['j']]
J_ = dict(d3=1, n=N, g64=base64.b64encode(bit.tobytes()).decode(), s64=base64.b64encode(a.tobytes()).decode(), t=[[T[n]['at'], T[n]['x'], T[n]['y'], T[n]['w'], T[n]['h'], T[n]['ax'], T[n]['ay'], T[n]['ppu'], jenis(n), T[n]['g']] for n in NM], at=[next(T[n]['H'] for n in NM if T[n]['at'] == i) for i in range(max(t['at'] for t in T.values())+1)], u=D['unit'], lantai=LANTAI, port={k: [int(v[0]), int(v[1])] for k, v in POR.items()})
open(OUT+'/bandar.js', 'w').write('// dijana oleh alat/bandar/bandar.py\nPETA.kota='+json.dumps(J_, separators=(',', ':'))+';\n')
import os
print(len(S), 'sprit', [(f, os.path.getsize(f'{OUT}/{f}')//1024) for f in ('bandar.js', 'bandar_bahan.webp', 'bandar_bayang.webp')])
W_ = np.array([(120, 60, 20), (150, 110, 40), (20, 80, 240), (150, 200, 225), (60, 130, 90), (80, 150, 150), (70, 150, 130), (40, 85, 65), (90, 130, 165), (120, 130, 140), (50, 70, 90), (70, 190, 150), (80, 85, 90), (60, 65, 80), (90, 110, 110), (150, 165, 175), (140, 150, 160), (110, 120, 130), (50, 45, 50), (70, 100, 140)], np.uint8)
v = W_[bahan]; v[cv2.resize(grid.astype(np.uint8), (N*K,)*2, interpolation=0) == 0] = v[cv2.resize(grid.astype(np.uint8), (N*K,)*2, interpolation=0) == 0]//2; cv2.imwrite('/tmp/k/pelan.png', v)
