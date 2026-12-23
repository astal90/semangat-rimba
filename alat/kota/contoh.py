# Satu sudut kota sebagai contoh gaya. Guna: python3 contoh.py keluar.png sampel lebar_px tinggi_px lebar_unit
import sys, math, time, os
sys.path[:0] = [os.environ.get('BPY', ''), os.path.dirname(os.path.abspath(__file__))]
import bpy
from asas import *; from benda import *
bpy.ops.wm.read_factory_settings(use_empty=True); t0 = time.time()
J = Jejaring(); W = Tempat(J, (0, 0, 0)); T = lambda x, y, r=0: Tempat(J, (x, y, 0), math.radians(r))
kawasan(J, [(-45, -45), (45, -45), (45, 45), (-45, 45)], 'lantai', -.02)
kawasan(J, [(-45, -2.4), (45, -2.4), (45, 2.4), (-45, 2.4)], 'lantai_halus', .0); [bebendul(W, [(-40, s*2.6), (40, s*2.6)], .38, .1, tutup=False) for s in (-1, 1)]
# barisan rumah kedai
rumah(T(-8.5, -9.6), 7.4, 5.4); rumah(T(2.6, -10), 6.2, 5.2, gaya='limas', atap='jubin_hijau', h2=2.1); rumah(T(12.5, -10), 7, 5.4)
rumah(T(-19.5, 7.5, -90), 7, 5.4, gaya='limas')
taman(W, [(-3.4, -8.8), (-2.2, -8.8), (-2.2, -4.2), (-3.4, -4.2)]); palma(W, (-2.8, -6.6, 0), 7); semak(W, (-2.8, -4.9, 0), .5, bunga='bunga_kuning'); semak(W, (-2.8, -8.1, 0), .5)
# laman pancuran
kolam(T(-7.6, 9.2)); taman(W, [(-15, 4), (-11.6, 4), (-11.6, 7.4), (-15, 7.4)]); pokok(W, (-13.3, 5.7, 0), 6.4, 2.9); [semak(W, (x, y, 0), .42, 'daun_tua', b) for x, y, b in ((-14.3, 6.8, 'bunga_ungu'), (-12.3, 6.7, 'bunga_merah'), (-12.2, 4.7, 'bunga_putih'))]
# pasar
gerai(T(3.6, 5.6), 3.8, 2.3, 'kain_merah', 0); gerai(T(8.6, 5.6), 3.8, 2.3, 'kain_kunyit', 1); gerai(T(13.6, 5.6), 3.8, 2.3, 'kain_biru', 2); gerai(T(3.6, 11.6), 3.8, 2.3, 'kain_hijau', 1); gerai(T(8.6, 11.6), 3.8, 2.3, 'kain_merah', 2); gerai(T(18.6, 5.6), 3.8, 2.3, 'kain_hijau', 0)
for x, y in ((6.1, 6.9), (6.2, 12.6)): tong(W, (x-.05, y-1.2, 0)); peti(W, (x+.1, y-.2, 0), .62, .2, isi='buah_oren'); guni(W, (x-.35, y+.35, 0), .36, 'rempah')
for x, y in ((11.1, 6.2), (0.9, 5.4)): peti(W, (x, y-.5, 0), .7, .1); peti(W, (x+.05, y-.45, .55), .5, .5); tempayan(W, (x-.3, y+.4, 0), .62); tempayan(W, (x+.35, y+.5, 0), .42, 'seladon')
for x, y in ((-5, -3.1), (6.7, -3.3), (17.6, -3.2), (-14, -3.2)): lampu_jalan(W, (x, y, 0))
for x, y in ((-2.6, 3.6), (-11.4, 13.4), (16.5, 3.8), (.9, 9.)): panji(W, (x, y, 0))
for x, y in ((-1.2, -5.2), (6.9, -5.4)): tong(W, (x, y, 0)); guni(W, (x+.75, y+.1, 0), .4); peti(W, (x+.1, y+.85, 0), .6, .3)
taman(W, [(-3.4, 14.4), (2.2, 14.4), (2.2, 17.4), (-3.4, 17.4)]); [semak(W, (x, 15.2+U(0, 1.4), 0), U(.45, .65), 'daun_tua', b) for x, b in ((-2.6, 'bunga_merah'), (-1.4, 'bunga_kuning'), (-.2, 'bunga_ungu'), (1.1, 'bunga_putih'))]
pokok(W, (20, -3.6, 0), 6.5, 3)
# rumput liar di celah batu
rs = np.random.RandomState(3); Q = rs.uniform(-24, 24, (2600, 2)); h = np.sin(Q[:, 0]*.7+1)+np.sin(Q[:, 1]*.9)+np.sin((Q[:, 0]+Q[:, 1])*.35); rumput(J, Q[(h > 1.25) & (abs(Q[:, 1]) > 2.9)], .12)
J.ke_objek('kota'); out, sp, w, h, lb = sys.argv[1], *map(int, sys.argv[2:6]); kamera(0, 0, lb, w, h); suasana(sp); print('bina', round(time.time()-t0), J.n)
bpy.context.scene.render.filepath = out; bpy.ops.render.render(write_still=True); print('siap', round(time.time()-t0))
