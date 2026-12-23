# Seluruh Kota Pusaka: bina, lukis, dan keluarkan data jalan serta objek pelindung.
# Guna:  BPY=<folder bpy> python3 kota.py lukis <folder keluar> <px seunit> <sampel> [lajur baris [i,j ...]]   (petak gambar png)
#        BPY=<folder bpy> python3 kota.py data <data.json>                                         (petak jalan, pelindung, kedudukan)
# Pusat kota = (0,0). x ke kanan bawah skrin, y ke kiri bawah skrin. Tembok pada +-38, tiga pintu gerbang, balai besar di hujung barat.
import sys, math, time, os, json
sys.path[:0] = [os.environ.get('BPY', ''), os.path.dirname(os.path.abspath(__file__))]
import bpy, cv2
from asas import *; from benda import *
LEBAR, TINGGI, S = 120, 72, 20  # saiz pandangan (unit dunia) dan piksel seunit dalam data peta
SIN, COS, R2 = math.sin(ELEV), math.cos(ELEV), math.sqrt(.5); TB = 38  # jarak tembok
N = math.ceil((LEBAR/R2+TINGGI/(SIN*R2))/2)+1

# ---------- Acuan: setiap jenis dibina sekali dan disalin sebagai objek terpaut ----------
ACUAN, LETAK, HALANG = {}, [], []
class Acuan:
    def __init__(s, nama, fn): s.nama = nama; s.fn = fn; s.J = None; s.me = None
    def bina(s):
        if s.J is None: s.J = Jejaring(); s.fn(Tempat(s.J, (0, 0, 0)))
        return s.J
    def mesh(s):
        if s.me is None: o = s.bina().ke_objek(s.nama); s.me = o.data; bpy.data.objects.remove(o)
        return s.me
def acuan(nama, fn): ACUAN[nama] = Acuan(nama, fn)
def letak(nama, x, y, rz=0, tapak=None, tutup=True, k=1, z=0):
    """tapak = (lebar, dalam, alih_x, alih_y) kawasan yang disekat dalam kerangka objek; atau jejari."""
    q = None
    if tapak is not None:
        if np.isscalar(tapak): q = (x-tapak, y-tapak, x+tapak, y+tapak); HALANG.append(('b', x, y, tapak))
        else:
            w, d, ax, ay = (*tapak, 0, 0)[:4]; c, s = round(math.cos(math.radians(rz))), round(math.sin(math.radians(rz))); X, Y = x+c*ax-s*ay, y+s*ax+c*ay; w, d = (w, d) if c else (d, w); q = (X-w/2, Y-d/2, X+w/2, Y+d/2); HALANG.append(('k', *q))
    LETAK.append((nama, x, y, z, rz, k, q if tutup else None))
def sekat(*q): HALANG.append(('k', *q))

# ---------- Jenis tambahan ----------
def tembok(T, L=8, h=3, t=1.5):
    tapak(T, L, t, h); n = 5
    for i in range(n): T.kotak((-L/2+(i+.5)*L/n, 0, h+.32), (L/n*.62, t*.8, .62), 'batu', .05)
    for s in (-1, 1): T.kotak((0, s*(t/2+.02), h*.82), (L, .12, .16), 'batu_cerah', .03); T.kotak((0, s*(t/2+.04), .16), (L, .22, .32), 'batu_gelap', .04)
    T.kotak((-L/2+.5, t/2+.1, h/2), (.9, .5, h), 'batu', .06)
def menara(T):
    tapak(T, 5.4, 5.4, 4.4); T.kotak((0, 0, 4.5), (5.8, 5.8, .24), 'batu_cerah', .05)
    for x in (-2.1, 0, 2.1):
        for y in (-2.1, 0, 2.1):
            if x or y: tiang(T, x, y, 4.6, 7., .22, 'kayu_merah')
    for s in (-1, 1): pagar(T, (-2.5, s*2.5), (2.5, s*2.5), 4.6, .7); pagar(T, (s*2.5, -2.5), (s*2.5, 2.5), 4.6, .7)
    T.kotak((0, 0, 7.), (5, 5, .2), 'kayu_gelap', .03); bumbung_limas(T, 4.6, 4.6, 7.1, 2.7, .9, 'jubin_hijau')
def gerbang_kaki(T):
    tapak(T, 3.6, 3.4, 4.6); T.kotak((0, 0, 4.7), (3.9, 3.7, .24), 'batu_cerah', .05); T.kotak((0, 1.78, 2.7), (1.5, .16, 2.2), 'batu_cerah', .05); T.kotak((0, 1.88, 2.7), (1.1, .1, 1.8), 'kayu_merah', .04); T.kotak((0, 1.95, 2.7), (.5, .08, .9), 'emas', .04)
    tanglung(T, (0, 2.1, 4.5), 1.5, .2); T.balok((0, 1.7, 4.5), (0, 2.2, 4.5), .1, 'kayu_gelap')
def gerbang_atas(T):
    T.kotak((0, 0, 5.05), (14.4, 3.5, .5), 'kayu_gelap', .05); [T.balok((-7+i*1.4, -1.9, 5.), (-7+i*1.4, 1.9, 5.), .2, 'kayu_merah') for i in range(11)]
    T.kotak((0, 1.6, 4.6), (6.6, .3, .5), 'kayu_merah', .04); T.kotak((0, 1.8, 4.62), (3, .14, .8), 'emas', .05); T.kotak((0, 1.88, 4.62), (2.7, .1, .55), 'kayu_gelap', .03)
    for a, b, n in (((5.4, 1.2), (-5.4, 1.2), 6), ((5.4, -1.2), (5.4, 1.2), 1), ((-5.4, 1.2), (-5.4, -1.2), 1), ((-5.4, -1.2), (5.4, -1.2), 5)): dinding(T, a, b, 5.3, 2., n, 0)
    pagar(T, (-6.9, 1.65), (6.9, 1.65), 5.3, .6); pagar(T, (6.9, -1.6), (6.9, 1.6), 5.3, .6); bumbung_melentik(T, 11.4, 3., 7.35, 2.5, 1.3, .95, 'jubin_hijau')
def balai_besar(T):
    tapak(T, 25, 18, .8); Q = T.anak((0, -.8, .8)); tapak(Q, 21, 14, .8); tangga(T, 0, 9, 7, .8); tangga(T, 0, 6.2, 6, 1.6, 1, 8)
    for s in (-1, 1): pagar(T, (s*3.6, 8.7), (s*12.2, 8.7), .8, .7, 'batu_cerah'); pagar(T, (s*12.2, -8.6), (s*12.2, 8.7), .8, .7, 'batu_cerah')
    R = T.anak((0, -1.6, 1.6)); w, d, h = 17, 8.4, 3.9
    for x in np.linspace(-w/2-.9, w/2+.9, 8): tiang(R, x, d/2+1.7, 0, h, .34, 'kayu_merah')
    for y in np.linspace(-d/2, d/2, 4): [tiang(R, s*(w/2+.9), y, 0, h, .3, 'kayu_merah') for s in (-1, 1)]
    dinding(R, (w/2, d/2), (-w/2, d/2), 0, h, 6, 1, 'kayu_merah'); dinding(R, (w/2, -d/2), (w/2, d/2), 0, h, 4, 0, 'plaster'); dinding(R, (-w/2, d/2), (-w/2, -d/2), 0, h, 4, 0, 'plaster')
    R.kotak((0, d/2+1.7, h-.2), (w+2.4, .24, .5), 'kayu_gelap'); R.kotak((0, .6, h+.1), (w+2.4, d+3, .24), 'kayu_gelap'); R.kotak((0, d/2+1.86, h-.2), (3.4, .16, .8), 'emas', .05)
    A = R.anak((0, .6, 0)); bumbung_limas(A, w+1.8, d+2.8, h+.2, 3.4, 1.2, 'jubin_hijau', 10.4, .6, .6); B = R.anak((0, .6, h+2.5)); w2, d2 = 10.6, 4.4
    for a, b, n in (((w2/2, d2/2), (-w2/2, d2/2), 6), ((w2/2, -d2/2), (w2/2, d2/2), 2), ((-w2/2, d2/2), (-w2/2, -d2/2), 2)): dinding(B, a, b, 0, 2.3, n, 0, 'kayu_merah')
    B.kotak((0, 0, 2.35), (w2+.6, d2+.6, .2), 'kayu_gelap'); bumbung_melentik(B, w2, d2, 2.45, 3.3, 1.8, 1.2, 'jubin_hijau', .6)
    for x in (-7, -2.6, 2.6, 7): tanglung(R, (x, d/2+2., h-.4), 1.6, .25)
def tugu(T):
    for i, (w, h) in enumerate(((2, .3), (1.5, .3))): T.kotak((0, 0, .15+i*.3), (w, w, h), 'batu', .05)
    T.kotak((0, 0, 1.35), (.95, .95, 1.5), 'batu_cerah', .06); T.kotak((0, .5, 1.4), (.55, .06, .9), 'emas', .04); T.kotak((.5, 0, 1.4), (.06, .55, .9), 'emas', .04); T.kotak((0, 0, 2.18), (1.25, 1.25, .2), 'batu', .05)
    T.putaran([(.5, 0), (.36, .1), (.3, .3), (.52, .7), (.62, .95), (.5, 1.05), (.3, 1.0), (0, .96)], 'batu_cerah', 20, (0, 0, 2.28)); T.putaran([(.3, .95), (.42, 1.2), (.26, 1.55), (.1, 1.9), (0, 2.1)], 'emas', 14, (0, 0, 2.28))
def bangku(T): T.kotak((0, 0, .48), (1.9, .55, .12), 'kayu', .03); [T.kotak((s*.7, 0, .21), (.22, .5, .42), 'batu', .04) for s in (-1, 1)]
def pasu(T, m='daun_tua', b=None): T.putaran([(.36, 0), (.5, .2), (.56, .55), (.5, .62), (.42, .56), (0, .5)], 'terakota', 16); semak(T, (0, 0, .55), .5, m, b)
def relau(T):
    """Bengkel besi terbuka: relau batu, andas, bekas air dan rak senjata."""
    for x in (-3, 3):
        for y in (-2, 2): tiang(T, x, y, 0, 3.1, .22)
    for y in (-2, 2): T.kotak((0, y, 3.1), (6.6, .2, .22), 'kayu_gelap')
    bumbung_melentik(T, 6.4, 4.4, 3.2, 1.7, .6, .7); tapak(T.anak((-1.6, -1.1, 0)), 1.9, 1.5, 1.05); T.kotak((-1.6, -.7, 1.12), (1.1, .7, .16), 'lampu', .05); T.kotak((-1.6, -1.5, 2.2), (1.3, .8, 2.3), 'batu_gelap', .06)
    T.putaran([(.34, 0), (.3, .5), (.36, .55)], 'kayu', 12, (.5, .8, 0)); T.kotak((.5, .8, .68), (.8, .3, .2), 'besi', .05); T.kotak((.5, .8, .56), (.36, .24, .14), 'besi', .03); T.balok((.2, .75, .82), (.95, .85, .84), (.07, .03), 'lampu', bz=.005)
    tong(T, (1.9, 1.2, 0), .4, .8); T.kotak((1.9, -1.6, 1.5), (1.9, .1, .1), 'kayu'); T.kotak((1.9, -1.6, .6), (1.9, .1, .1), 'kayu')
    for i in range(6): x = 1.1+i*.32; T.balok((x, -1.5, .35), (x, -1.5, 1.9), (.09, .03), 'besi', bz=.008); T.balok((x-.12, -1.48, .7), (x+.12, -1.48, .7), (.05, .05), 'emas', bz=.01); T.balok((x, -1.5, .35), (x, -1.5, .68), .05, 'kayu_gelap', bz=.01)
    for i in range(3): peti(T, (-2.6+i*.1, 1.2-i*.02, i*.42), .55, i*.3)
def perigi(T):
    for i in range(14): a = i*2*pi/14; T.anak((math.cos(a)*.95, math.sin(a)*.95, 0), a).kotak((0, 0, .42), (.34, .42, .84), 'batu', .05)
    T.putaran([(0, .5), (.8, .5)], 'air', 20); [T.balok((s*1.15, 0, 0), (s*1.15, 0, 2.3), .14, 'kayu') for s in (-1, 1)]; T.balok((-1.3, 0, 1.9), (1.3, 0, 1.9), .12, 'kayu_gelap'); T.balok((0, 0, 1.9), (0, 0, 1.1), .03, 'guni', bz=.003); T.putaran([(.16, 0), (.2, .3), (.17, .3), (0, .1)], 'kayu', 10, (0, 0, .85)); bumbung_melentik(T, 2.4, 1.2, 2.25, .8, .3, .4)
def jambatan(T, L=11, w=6.4):
    n = int(L/.36)
    for i in range(n): T.kotak((0, -L/2+(i+.5)*L/n, -.06), (w, L/n-.03, .14), 'kayu_pudar', .02)
    for s in (-1, 1):
        pagar(T, (s*w/2, -L/2), (s*w/2, L/2), 0, .85, 'kayu_merah')
        for y in (-L/2, L/2): T.kotak((s*(w/2+.1), y, .7), (.6, .6, 1.4), 'batu', .06); T.kotak((s*(w/2+.1), y, 1.48), (.74, .74, .16), 'batu_cerah', .04); T.putaran([(.2, 0), (.28, .15), (.2, .4), (0, .5)], 'emas', 10, (s*(w/2+.1), y, 1.55))
def perahu(T):
    P = lambda u, v: ((u-.5)*4.6, (v-.5)*2*(.62*(1-abs(2*u-1)**2.6)+.03), .12+.5*abs(2*v-1)**2+.55*abs(2*u-1)**3); T.grid(P, 16, 8, 'kayu', None, True); T.grid(lambda u, v: np.array(P(1-u, v))+[0, 0, -.05], 16, 8, 'kayu_gelap', None, True); [T.kotak((x, 0, .4), (.3, 1., .06), 'kayu_pudar', .01) for x in (-1, 0, 1)]; tong(T, (.5, 0, .2), .25, .5); guni(T, (-.5, .1, .2), .3)
def batuan(T, r=1.):
    for i in range(4): a = i*1.9+U(0, 1); s = r*U(.4, .95); rs = np.random.RandomState(rnd.randrange(1 << 30)); n = 9; f = rs.normal(size=(5, 3)); fn = lambda u, v, s=s, a=a, f=f: (lambda d: tuple(np.array([math.cos(a)*r*.6*(i > 0), math.sin(a)*r*.6*(i > 0), s*.25])+d*s*(1+.22*sum(math.sin(3*np.dot(q, d)) for q in f)/2)*[1, 1, .8]))(np.array([math.sin(pi*v)*math.cos(2*pi*u), math.sin(pi*v)*math.sin(2*pi*u), math.cos(pi*v)])); T.grid(fn, 12, 8, 'batu_gelap', None, False)
def teratai(T):
    for i in range(9):
        a, q, r = i*2.4, .45*math.sqrt(i)*.9, U(.22, .42); x, y = q*math.cos(a), q*math.sin(a); T.putaran([(0, .02), (r, .035), (r*1.04, .06)], 'daun', 14, (x, y, 0), U(.3, .9))
        if i % 3 == 0: [T.grid(lambda u, v, b=k*2*pi/7+L*.4, L=L: (x+math.cos(b+(u-.5)*.7*math.sin(pi*v))*(.05+.2*v*(1-L*.35)), y+math.sin(b+(u-.5)*.7*math.sin(pi*v))*(.05+.2*v*(1-L*.35)), .06+.22*v*(.7+L*.5)), 3, 4, 'bunga_merah', .8) for L in range(2) for k in range(7)]
def timbunan(T, v=0):
    if v == 0: tong(T, (-.5, -.3, 0)); tong(T, (.35, -.45, 0)); guni(T, (-.35, .5, 0), .42, 'rempah'); peti(T, (.55, .4, 0), .62, .2, isi='buah_oren')
    elif v == 1: peti(T, (0, -.35, 0), .75, .1); peti(T, (.05, -.3, .58), .55, .5); peti(T, (-.7, .3, 0), .55, .3, isi='buah_hijau'); tempayan(T, (.6, .45, 0), .6)
    else: tempayan(T, (-.45, -.3, 0), .7); tempayan(T, (.4, -.35, 0), .55, 'seladon'); tempayan(T, (0, .4, 0), .45); guni(T, (.75, .3, 0), .38); guni(T, (-.75, .35, 0), .36)
def tompok_rumput(T, w=8, n=26, h=.22): Q = np.random.RandomState(rnd.randrange(1 << 30)).uniform(-w/2, w/2, (int(w*w*n), 2)); k = np.sin(Q[:, 0]*.9+1)+np.sin(Q[:, 1]*1.1)+np.random.RandomState(1).normal(size=len(Q))*.6; rumput(T.J, Q[k > -.6], h)
def padi(T, i=0):
    """Sawah: rumpun padi berbaris di atas air. i = 0 muda, 1 subur, 2 menguning."""
    w = 6.6; jr = (.42, .3, .28)[i]; X, Y = np.meshgrid(np.arange(-w/2+.25, w/2, jr), np.arange(-w/2+.25, w/2, .3)); Q = np.stack([X.ravel(), Y.ravel()], 1); Q = Q+np.random.RandomState(i).normal(size=Q.shape)*.03
    for k in range((1, 3, 3)[i]): rumput(T.J, Q+.03*k, (.3, .5, .55)[i], ('padi_muda', 'padi', 'padi_kuning')[i])

acuan('rk1', lambda T: rumah(T, 7, 5.4)); acuan('rk2', lambda T: rumah(T, 6.2, 5.2, gaya='limas', atap='jubin_hijau', h2=2.1)); acuan('rk3', lambda T: rumah(T, 7, 5.4, gaya='limas')); acuan('rk4', lambda T: rumah(T, 7.6, 5.4, kedai=False, h2=2.)); acuan('rk5', lambda T: rumah(T, 6.4, 5.2, atap='jubin_hijau', h2=2.2)); acuan('rk6', lambda T: rumah(T, 5.6, 5., gaya='limas', kedai=False, h1=2.5, h2=1.9))
RK = {'rk1': 7, 'rk2': 6.2, 'rk3': 7, 'rk4': 7.6, 'rk5': 6.4, 'rk6': 5.6}; RKD = {'rk1': 5.4, 'rk2': 5.2, 'rk3': 5.4, 'rk4': 5.4, 'rk5': 5.2, 'rk6': 5.}
for i, (w, j) in enumerate((('kain_merah', 0), ('kain_kunyit', 1), ('kain_biru', 2), ('kain_hijau', 0), ('kain_merah', 1), ('kain_kunyit', 2), ('kain_biru', 0), ('kain_hijau', 1))): acuan(f'gerai{i}', lambda T, w=w, j=j: gerai(T, 3.9, 2.3, w, j))
for n, f in dict(tembok=tembok, menara=menara, gkaki=gerbang_kaki, gatas=gerbang_atas, balai_besar=balai_besar, tugu=tugu, bangku=bangku, relau=relau, perigi=perigi, jambatan=jambatan, perahu=perahu, teratai=teratai, wakaf=lambda T: balai(T, 2.8), pancur=lambda T: kolam(T, 3.2), lampu=lambda T: lampu_jalan(T, (0, 0, 0)), panji=lambda T: panji(T, (0, 0, 0))).items(): acuan(n, f)
for i in range(3): acuan(f'pokok{i}', lambda T, i=i: pokok(T, (0, 0, 0), (7, 6.2, 8)[i], (3.4, 2.9, 3.9)[i], ('daun', 'daun_tua', 'daun')[i], (46000, 36000, 58000)[i])); acuan(f'timbun{i}', lambda T, i=i: timbunan(T, i)); acuan(f'batuan{i}', lambda T, i=i: batuan(T, (.7, 1.1, 1.6)[i])); acuan(f'rumput{i}', tompok_rumput); acuan(f'padi{i}', lambda T, i=i: padi(T, i))
for i in range(2): acuan(f'palma{i}', lambda T, i=i: palma(T, (0, 0, 0), (6.5, 7.6)[i]))
for i, b in enumerate(('bunga_merah', 'bunga_kuning', 'bunga_ungu', 'bunga_putih', None)): acuan(f'semak{i}', lambda T, b=b: semak(T, (0, 0, 0), .6, 'daun_tua', b)); acuan(f'pasu{i}', lambda T, b=b: pasu(T, 'daun_tua', b))

# ---------- Susun atur ----------
JT = Jejaring(); W = Tempat(JT, (0, 0, 0)); rs = np.random.RandomState(11); NPC, PINTU = {}, {}
def segi(x0, y0, x1, y1, m, z): kawasan(JT, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], m, z)
def rk(n, x, y, rz=0): letak(n, x, y, rz, (RK[n]+1.7, RKD[n]+3.6, 0, .5))
def petak_taman(x0, y0, x1, y1, isi=(), semak_=0):
    taman(W, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); sekat(x0, y0, x1, y1); LETAK.append(('rata', 0, 0, 0, 0, 1, None))
    for n, x, y in isi: letak(n, x, y, rs.uniform(0, 360) if n[:5] in ('pokok', 'palma') else 0, .45)
    for i in range(semak_): letak(f'semak{rs.randint(5)}', rs.uniform(x0+.6, x1-.6), rs.uniform(y0+.6, y1-.6), rs.uniform(0, 360), .1, k=rs.uniform(.6, 1.15))
def susun():
    # tanah
    segi(-100, -100, 100, 45.5, 'tanah', -.08); segi(-100, 54.5, 100, 120, 'tanah', -.08); segi(-100, 44, 100, 56, 'air', -.75)
    for s, y in ((1, 45.5), (-1, 54.5)): JT.tambah([(-100, y, -.08), (100, y, -.08), (100, y+s*1.2, -1.), (-100, y+s*1.2, -1.)], [[0, 1, 2, 3][::s]], 'tanah')
    segi(-TB, -TB, TB, TB, 'lantai', -.02); segi(-18, -3.2, TB, 3.2, 'lantai_halus', .0); segi(-3.2, -TB, 3.2, TB, 'lantai_halus', .002); segi(-11, -11, 11, 11, 'lantai_halus', .004)
    for a in ((-3.2, -TB-1, 3.2, -90), (-3.2, TB+1, 3.2, 45.4), (-3.2, 54.6, 3.2, 90)): segi(a[0], min(a[1], a[3]), a[2], max(a[1], a[3]), 'lantai', -.03)
    segi(TB-1, -3.2, 90, 3.2, 'lantai', -.03)
    for s in (-1, 1):
        for a, b in ((-TB+1, -11.4), (11.4, TB-1)): bebendul(W, [(s*3.4, a), (s*3.4, b)], .38, .13, tutup=False)
        bebendul(W, [(11.4, s*3.4), (TB-1, s*3.4)], .38, .13, tutup=False)
        for t in (-1, 1): bebendul(W, [(t*11.2, s*3.4), (t*11.2, s*11.2), (t*3.4, s*11.2)], .42, .1, tutup=False)
    # dataran dan pancuran
    letak('pancur', 0, 0, 0, 3.75); [letak('tugu', x, y, 0, 1.) for x, y in ((-8.6, -8.6), (8.6, -8.6), (8.6, 8.6), (-8.6, 8.6))]
    for x, y, r in ((-5.4, -10, 0), (5.4, -10, 0), (-10, 6, 90), (10, -6, 90), (10, 6, 90), (-5.4, 10, 0), (5.4, 10, 0)): letak('bangku', x, y, r, (1.9, .6))
    for i, (x, y) in enumerate(((-7, -10), (7, -10), (-10, 7.7), (10, 7.7), (10, -7.7), (-7, 10), (7, 10))): letak(f'pasu{i % 5}', x, y, 0, .5)
    # tembok, menara dan pintu gerbang
    for t in (-34, -26, -18, -10.6, 10.6, 18, 26, 34):
        letak('tembok', t, -TB, 0, (8.2, 1.7)); letak('tembok', t, TB, 0, (8.2, 1.7)); letak('tembok', TB, t, -90, (8.2, 1.7))
    for t in range(-34, 31, 8): letak('tembok', -TB, t, -90, (8.2, 1.7))
    letak('tembok', -TB-.07, 34.3, -90, (8.2, 1.7), z=-.05)
    for x in (-TB, TB):
        for y in (-TB, TB): letak('menara', x, y, 0, (5.8, 5.8))
    for x, y, r in ((0, -TB, 0), (0, TB, 0), (TB, 0, -90)):
        for s in (-1, 1): dx, dy = (0, s*5.) if r else (s*5., 0); letak('gkaki', x+dx, y+dy, r, (3.9, 3.8))
        letak('gatas', x, y, r); LETAK[-1] = LETAK[-1][:6]+(((x-1.9, y-7.2, x+1.9, y+7.2) if r else (x-7.2, y-1.9, x+7.2, y+1.9)),)
        for s in (-1, 1):
            for q in (-3.2, 3.2): px, py = (x+q, y+s*4.4) if r else (x+s*4.4, y+q); letak('panji', px, py, 0, .3)
    # barat: balai besar di hujung jalan utama
    letak('balai_besar', -27, 0, -90, (25.4, 19.6, 0, .8)); 
    for y in (-14.8, 14.8): petak_taman(-19+0, y-1.4, -13.4, y+1.4, [('palma0', -17.6, y), ('palma1', -14.8, y)], 7)
    for y in (-10.4, -7, 7, 10.4): letak('panji', -14.2, y, 0, .3)
    # utara barat: rumah saudagar
    for n, x in (('rk1', -29.5), ('rk5', -20), ('rk3', -10.6)): rk(n, x, -31.6)
    petak_taman(-33.6, -24.4, -28.4, -18.6, [('pokok0', -31, -21.6)], 9); rk('rk6', -21, -19.8); petak_taman(-14.6, -21.6, -7, -16.4, [('pokok1', -11, -19)], 12)
    letak('wakaf', -30.6, -15.8, 0, 3.8, k=.9)
    # timur utara: pasar besar
    for n, x in (('rk2', 9.2), ('rk1', 18.2), ('rk5', 27.4)): rk(n, x, -31.6)
    petak_taman(33.2, -34, 35.6, -26, [('palma0', 34.4, -32), ('palma1', 34.4, -28)], 5)
    g = 0
    for j, y in enumerate((-22.6, -17.2, -11.8, -6.6)):
        for i, x in enumerate((8, 13.4, 18.8, 24.2, 29.6)):
            if (i, j) in ((2, 1), (0, 3)) or (j == 2 and i == 0): continue
            letak(f'gerai{(g*3+j) % 8}', x, y, 0, (4.3, 3.4, 0, .35)); g += 1
            if i < 4 and (i+j) % 2: letak(f'timbun{(i+j) % 3}', x+2.75, y+.2, 0, .85)
    letak('perigi', 18.8, -17, 0, 1.3); letak('timbun1', 21.2, -18.4, 0, .85); letak('timbun2', 16.4, -18, 0, .85); petak_taman(32.6, -20.6, 35.4, -9, [('pokok1', 34, -17.4), ('pokok0', 34, -11.6)], 8)
    for x in (10.6, 21.4, 32): letak('panji', x, -25.4, 0, .3)
    # timur selatan: kawasan tukang dan rumah
    letak('relau', 9.6, 17.2, 0, (6.6, 4.8)); letak('timbun0', 14.4, 16.4, 0, .85); rk('rk4', 21.6, 14.6); rk('rk3', 31, 14.6)
    for n, x in (('rk6', 9.4), ('rk1', 18.4), ('rk2', 27.6)): rk(n, x, 29.4)
    petak_taman(5.6, 5.4, 9, 9) if 0 else None; petak_taman(14, 5.6, 26, 7.8, [('pokok1', 16, 6.7), ('pokok1', 23.6, 6.7)], 12); petak_taman(32.8, 24, 35.6, 34, [('pokok0', 34.2, 26.4), ('palma0', 34.2, 31.6)], 8); letak('perigi', 27, 21.6, 0, 1.3)
    # barat selatan: taman tasik dan rumah Nenek
    T0 = (-19.4, 25.2); a = np.linspace(0, 2*pi, 41)[:-1]; R = lambda t: 7+.7*np.sin(2*t+.6)+.5*np.sin(3*t); P = np.stack([T0[0]+R(a)*np.cos(a), T0[1]+R(a)*.86*np.sin(a)], 1)
    segi(T0[0]-11.6, T0[1]-10.2, T0[0]+11.4, T0[1]+9.6, 'tanah', -.012); kawasan(JT, P, 'air', .03); bebendul(W, P.tolist(), .55, .24); HALANG.append(('p', P.tolist()))
    for i in range(7): t = i*2.3; q = 1.6+.62*i; letak('teratai', T0[0]+q*math.cos(t), T0[1]+q*.8*math.sin(t), i*50, tutup=False, z=.03)
    letak('perahu', T0[0]+1.4, T0[1]-2.4, 25, tutup=False, z=.02)
    rk('rk4', -32, 18.4, -90); letak('wakaf', -8.6, 19.4, 0, 3.8, k=.95); bebendul(W, [(-31, 15), (-8, 15)], .3, .1, tutup=False)
    for n, x, y in (('pokok2', -28.6, 33.4), ('pokok0', -9.2, 32.6), ('palma1', -26.8, 17.4), ('palma0', -12.6, 34), ('pokok1', -15.4, 16.6), ('palma0', -28.6, 28.4), ('pokok1', -33.4, 27.6)): letak(n, x, y, rs.uniform(0, 360), .5)
    for i in range(26):
        t = rs.uniform(0, 6.28); q = rs.uniform(8.8, 10.4); x, y = T0[0]+q*math.cos(t), T0[1]+q*.88*math.sin(t)
        if bebas(x, y, .7): letak(f'semak{rs.randint(5)}', x, y, rs.uniform(0, 360), .3, k=rs.uniform(.6, 1.))
    for x, y in ((-19.4, 16.6), (-10.8, 25)): letak('bangku', x, y, 0 if y < 20 else 90, (1.9, .6))
    # lampu jalan, pasu dan barang di tepi rumah
    for t in (16.5, 24, 31.4):
        for s in (-1, 1): letak('lampu', s*4.3, -t, 0, .4); letak('lampu', s*4.3, t, 0, .4); letak('lampu', t, s*4.3, 0, .4)
    for x, y in ((-15.2, -26.4), (-25, -26.2), (13.6, -26.6), (22.8, -26.6), (26.4, 21), (14, 24.4), (23, 24.4), (-26, 13.2)): letak('lampu', x, y, 0, .4)
    for i, (x, y) in enumerate(((-15.3, -29), (-24.8, -29), (13.7, -29), (22.8, -29), (26.3, 17), (13.6, 32), (23, 32), (-16, -17.2), (-5.6, -28), (5, -28.4))):
        if bebas(x, y, .8): letak(f'timbun{i % 3}', x, y, 0, .85)
    for i, (x, y) in enumerate(((-6, -13.4), (6, -13.4), (-6, 13.2), (6, 13.2), (13.4, 4.9), (28, -4.6), (35, -4.8), (35, 4.8), (-5, -35), (5, -35), (-5, 35), (5, 35))):
        if bebas(x, y, .5): letak(f'pasu{i % 5}', x, y, 0, .5)
    # luar tembok: sungai, jambatan, sawah dan hutan
    letak('jambatan', 0, 50, tutup=False)
    for s in (-1, 1): sekat(min(s*3.05, s*90), 44.6, max(s*3.05, s*90), 55.4)
    letak('perahu', 9, 49.6, 12, tutup=False, z=-.75); letak('perahu', -14, 51, -20, tutup=False, z=-.75)
    for i in range(5):
        for j in range(5):
            for s in (-1, 1):
                x, y = 46+i*7.5+(j % 2)*1.2, s*(9.4+j*7.5)
                if (s > 0 and y > 39) or abs(x-y)*R2 > 66 or (x+y)*R2*SIN > 43: continue
                e = lambda: rs.uniform(-.25, .25); q = [(x-3.35+e(), y-3.35+e()), (x+3.35+e(), y-3.35+e()), (x+3.35+e(), y+3.35+e()), (x-3.35+e(), y+3.35+e())]; kawasan(JT, q, 'air', -.05); letak(f'padi{rs.choice([0, 1, 1, 1, 2, 2])}', x, y, 0, tutup=False, z=-.05)
                for a, b in zip(q, q[1:]+q[:1]): W.tiub([(*(np.array(a)*(1-t)+np.array(b)*t+rs.normal(size=2)*.05), -.05) for t in np.linspace(-.04, 1.04, 7)], [.3, .33, .29, .34, .3, .32, .3], 'tanah', 8)
    sekat(41.5, 5, 90, 90); sekat(41.5, -90, 90, -5)
    n = 0
    for k in range(2600):
        x, y = rs.uniform(-88, 88, 2); u, v = (x-y)*R2, (x+y)*R2*SIN
        if abs(u) > 63 or not -39 < v < 44 or max(abs(x), abs(y)) < TB+3.4 or abs(x) < 6 or (abs(y) < 6 and x > 0) or 43 < y < 57 or (x > 41 and -41 < y < 41): continue
        if not bebas(x, y, 2.1): continue
        j = rs.choice(['pokok0', 'pokok1', 'pokok2', 'pokok2', 'palma0', 'batuan2', 'batuan1']); letak(j, x, y, rs.uniform(0, 360), 1.7 if j[0] == 'p' else 1.2, k=rs.uniform(.85, 1.2)); n += 1
        for _ in range(3): a = rs.uniform(0, 6.28); letak(f'semak{rs.choice([4, 4, 4, 1, 3])}', x+2*math.cos(a), y+2*math.sin(a), 0, tutup=False, k=rs.uniform(.7, 1.6))
    for x in range(-84, 85, 8):
        for y in range(-84, 85, 8):
            u, v = (x-y)*R2, (x+y)*R2*SIN
            if abs(u) < 66 and abs(v) < 42 and max(abs(x), abs(y)) > TB+4 and not 40 < y < 60 and not abs(x) < 7 and not (x > 40 and abs(y) < 44): letak(f'rumput{rs.randint(3)}', x, y, 90*rs.randint(4), tutup=False)
    for x in range(-84, 85, 8):
        for y in (42.6, 58.6):
            if abs(x) > 7: letak(f'rumput{rs.randint(3)}', x, y, 0, tutup=False, k=.62)
    rumput(JT, [q for q in np.random.RandomState(3).uniform(-36, 36, (9000, 2)) if math.sin(q[0]*.7+1)+math.sin(q[1]*.9)+math.sin((q[0]+q[1])*.35) > 1.35 and min(abs(q)) > 3.8 and max(abs(q)) > 11.6], .12)
    Q = np.random.RandomState(6).uniform((39.2, -44), (42.3, 44), (5200, 2)); rumput(JT, Q[(abs(Q[:, 1]) > 3.6) & (np.sin(Q[:, 1]*.6)+np.sin(Q[:, 0]*2) > -.9)], .2)
    for (x, y) in [q for q in np.random.RandomState(4).uniform(-11, 11, (9000, 2)) if math.hypot(q[0]/11, q[1]/9) < 1][:4500]:
        p = (T0[0]+x, T0[1]+y)
        if cv2.pointPolygonTest((P*100).astype(np.float32), (p[0]*100, p[1]*100), False) < 0: RT.append(p)
    rumput(JT, RT, .2)
    NPC.update(ketua=(-12.6, 1.6), suri=(13.4, -4.2), besi=(10.6, 20.8), nenek=(-26.2, 20.6), pengawal=(3.9, -33)); PINTU.update(dunia=(-6.5, -6.5), rimba=(0, -52), gurun=(52, 0), paya=(0, 61), dari_rimba=(0, -44), dari_gurun=(44, 0), dari_paya=(0, 42.5), mula=(0, 6.4))
RT = []
def bebas(x, y, r):
    for h in HALANG:
        if h[0] == 'b' and math.hypot(x-h[1], y-h[2]) < r+h[3]: return False
        if h[0] == 'k' and h[1]-r < x < h[3]+r and h[2]-r < y < h[4]+r: return False
        if h[0] == 'p' and cv2.pointPolygonTest(np.array(h[1], np.float32), (x, y), True) > -r: return False
    return True

# ---------- Data untuk game ----------
def ke_px(x, y, z=0): return ((x-y)*R2+LEBAR/2)*S, ((x+y)*R2*SIN-z*COS+TINGGI/2)*S
def petak_jalan():
    k = 6; m = N*k; g = (np.arange(m)+.5)/k-N/2; X, Y = np.meshgrid(g, g); ok = (np.abs(X) < TB) & (np.abs(Y) < TB); ok |= (np.abs(X) < 3.1) & (np.abs(Y) < 66); ok |= (np.abs(Y) < 3.1) & (X > 0) & (X < 58); ok &= Y > -58
    for h in HALANG:
        if h[0] == 'b': ok &= np.hypot(X-h[1], Y-h[2]) > h[3]
        elif h[0] == 'k': ok &= ~((X > h[1]) & (X < h[3]) & (Y > h[2]) & (Y < h[4]))
        else: M = np.zeros((m, m), np.uint8); cv2.fillPoly(M, [np.round((np.array(h[1])+N/2)*k).astype(np.int32)], 1); ok &= M == 0
    g = ok.reshape(N, k, N, k).mean((1, 3)) > .6; lab = cv2.connectedComponents(g.astype(np.uint8), connectivity=4)[1]; x, y = PINTU['mula']; r = lab == lab[int(y+N/2), int(x+N/2)]; print('petak', N, 'boleh jalan', int(r.sum()), 'terputus', int((g & ~r).sum())); return r
def pelindung():
    """Garis luar setiap objek pada satah dindingnya: [paksi, nilai, poligon px]. paksi 0: satah y tetap (sisi kiri skrin), 1: satah x tetap."""
    O, cache = [], {}
    for q in LETAK:  # bina ikut susunan yang sama dengan lukisan supaya bentuk rawak pokok serupa
        if q[0] != 'rata': ACUAN[q[0]].bina()
    for nama, x, y, z, rz, k, q in LETAK:
        if q is None or nama == 'rata': continue
        ku = (nama, round(rz), round(k, 2))
        if ku not in cache:
            J = ACUAN[nama].bina(); V = np.concatenate(J.v)*k@putar(math.radians(rz)).T; a = (V[:, 0]-V[:, 1])*R2*S; b = ((V[:, 0]+V[:, 1])*R2*SIN-V[:, 2]*COS)*S; x0, y0 = int(a.min())-3, int(b.min())-3; M = np.zeros((int(b.max())-y0+4, int(a.max())-x0+4), np.uint8); p = np.round(np.stack([a-x0, b-y0], 1)).astype(np.int32)
            for f in J.f: cv2.fillConvexPoly(M, p[f], 255)
            M = cv2.morphologyEx(M, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); cache[ku] = (M, x0, y0)
        M, x0, y0 = cache[ku]; ox, oy = ke_px(x, y, z); hj = int(round(((q[2]-q[3])*R2+LEBAR/2)*S-ox-x0))
        for ax, c, seg in ((0, q[3], slice(0, max(0, hj+2))), (1, q[2], slice(max(0, hj), None))):
            m = M[:, seg]
            if not m.size: continue
            for ct in cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]:
                if cv2.contourArea(ct) < 40: continue
                ct = cv2.approxPolyDP(ct, 1.3, True)[:, 0]
                if len(ct) < 3: continue
                P = [[int(round(u+x0+ox+(seg.start or 0))), int(round(v+y0+oy))] for u, v in ct]
                if all(u < -20 or u > LEBAR*S+20 or v < -20 or v > TINGGI*S+20 for u, v in P): continue
                O.append([ax, round(c+N/2, 2), P])
    return O
def ke_blender():
    JT.ke_objek('tapak_kota'); kol = bpy.context.scene.collection
    for i, (nama, x, y, z, rz, k, q) in enumerate(LETAK):
        if nama == 'rata': continue
        o = bpy.data.objects.new(f'{nama}.{i}', ACUAN[nama].mesh()); o.location = (x, -y, z); o.rotation_euler = (0, 0, -math.radians(rz)); o.scale = (k, k, k); kol.objects.link(o)
if __name__ == '__main__':
    t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); susun(); print('objek', len(LETAK))
    if sys.argv[1] == 'data':
        r = petak_jalan(); bits = ''.join('1' if v else '0' for v in r.flatten()); bits += '0'*(-len(bits) % 4); O = pelindung(); px = lambda q: [round(v) for v in ke_px(*q)]
        json.dump(dict(x0=0, y0=0, w=LEBAR*S, h=TINGGI*S, s=S, n=N, g=''.join('%x' % int(bits[i:i+4], 2) for i in range(0, len(bits), 4)), depan=[], jisim=O, npc={k: px(v) for k, v in NPC.items()}, pintu={k: px(v) for k, v in PINTU.items()}), open(sys.argv[2], 'w'), separators=(',', ':'))
        for k, v in {**NPC, **PINTU}.items(): assert r[int(v[1]+N/2), int(v[0]+N/2)] or k in NPC, k+' disekat'; print(k, v, px(v), bool(r[int(v[1]+N/2), int(v[0]+N/2)]))
        print('pelindung', len(O), sum(len(o[2]) for o in O), 'saat', round(time.time()-t0)); sys.exit()
    out, pu, sp = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); lj, br = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (1, 1); os.makedirs(out, exist_ok=True); ke_blender(); w, h = LEBAR*pu, TINGGI*pu; kamera(0, 0, LEBAR, w, h); suasana(sp); s = bpy.context.scene; s.render.use_persistent_data = True; print('bina', round(time.time()-t0), flush=True)
    for j in range(br):
        for i in range(lj):  # petak bertindih 24 px supaya sempadan penyah-hingar tidak kelihatan; dipotong semasa dicantum
            f = f'{out}/r_{i}_{j}.png'
            if os.path.exists(f) or len(sys.argv) > 7 and f'{i},{j}' not in sys.argv[7:]: continue
            e = 24 if lj*br > 1 else 0; x0, x1, y0, y1 = max(0, w*i//lj-e), min(w, w*(i+1)//lj+e), max(0, h*j//br-e), min(h, h*(j+1)//br+e); R = s.render; R.use_border = R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = x0/w, x1/w, 1-y1/h, 1-y0/h; R.filepath = f+'.tmp.png'; bpy.ops.render.render(write_still=True); os.rename(f+'.tmp.png', f); print('petak', i, j, round(time.time()-t0), flush=True)
