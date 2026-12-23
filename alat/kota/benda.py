# Bangunan, gerai, perabot jalan dan pokok. Reka bentuk sendiri: rumah kayu Nusantara dengan bumbung melentik.
import math
import numpy as np, bpy
from asas import Jejaring, Tempat, U, rnd, putar
pi = math.pi

# ---------- Bumbung ----------
def cerun(T, tepi, rabung, mat='jubin_atap', lendut=.35, lebar=.3, baris=.36, tebal=.07):
    """Satu cerun bumbung berjubin. tepi(u) dan rabung(u) memberi titik 3D pada cucur atap dan rabung, u 0..1."""
    A = np.array([tepi(u) for u in np.linspace(0, 1, 40)]); L = np.linalg.norm(np.diff(A, axis=0), axis=1).sum(); nc = max(2, round(L/lebar)); H = np.linalg.norm(np.array(rabung(.5))-np.array(tepi(.5))); nr = max(2, round(H/baris))
    prof = [(-.5, 0), (-.3, .62), (0, .95), (.3, .62), (.5, 0)]
    def P(u, v):
        a, b = np.array(tepi(u), float), np.array(rabung(u), float); p = a+(b-a)*v; p[2] -= lendut*4*v*(1-v)*.5+lendut*.35*(1-v)**3*0; return p
    for i in range(nc):
        V, F, R = [], [], []; u0 = (i+.5)/nc
        for j in range(nr):
            v0, v1 = j/nr, (j+1.12)/nr; v1 = min(1, v1); r = U(0, 1); jit = U(-.012, .012); lif = U(0, .03)
            for vv, up in ((v0, tebal*.75+lif), (v1, 0.)):
                c = P(u0, vv); d = P(min(1, u0+.01), vv)-P(max(0, u0-.01), vv); s = P(u0, min(1, vv+.02))-P(u0, max(0, vv-.02)); n = np.cross(d, s); nl = np.linalg.norm(n); n = n/nl if nl > 1e-9 else np.array([0, 0, 1.]); n = n if n[2] > 0 else -n
                for x, z in prof: q = P(np.clip(u0+(x*1.04)/nc, 0, 1), vv); V.append(q+n*(z*tebal*1.35+up)+[0, 0, jit]); R.append(r)
            k = len(V)-10; F += [[k+a, k+a+1, k+a+6, k+a+5] for a in range(4)]; F.append([k+4, k+3, k+2, k+1, k])
        T.J.tambah(T.w(V), F, mat, None, R, False)
    # papan bawah bumbung
    n = 12; V = [P(i/n, j/6)-np.array([0, 0, .06]) for i in range(n+1) for j in range(7)]; T.tambah(V, [[i*7+j, i*7+j+1, i*7+j+8, i*7+j+7] for i in range(n) for j in range(6)], 'kayu_gelap')
def perabung(T, f, n=14, t=.13, mat='jubin_atap', hujung=1):
    P = [f(i/n) for i in range(n+1)]
    for i in range(n): T.balok(np.array(P[i])-(np.array(P[i+1])-P[i])*.06, P[i+1], (t*1.5, t*1.5), mat, bz=.05)
    if hujung:
        for k, a in ((0, 1), (-1, -2)): d = np.array(P[k])-P[a]; d /= np.linalg.norm(d); T.balok(P[k], np.array(P[k])+d*.42+[0, 0, .26], (.07, .13), 'emas')

def bumbung_melentik(T, w, d, z, h, naik=1.1, lebih=.9, mat='jubin_atap', lendut=.5):
    """Bumbung dua cerun; rabung melentik naik di kedua-dua hujung. w sepanjang x."""
    W, D = w/2+lebih, d/2+lebih*.85; rab = lambda u: (-(W+.35)+(2*W+.7)*u, 0, z+h+naik*(2*u-1)**2*(.6+.4*abs(2*u-1)))
    for s in (-1, 1):
        tep = lambda u, s=s: (-W+2*W*u, s*D, z-.25+naik*.35*(2*u-1)**4); cerun(T, tep, lambda u: rab(u), mat, lendut)
    perabung(T, rab, mat=mat)
    for x in (-1, 1):  # papan layang dan tebar layar
        X = x*(w/2+.02); T.tambah([(X, -d/2, z), (X, d/2, z), (X, 0, z+h-.15)], [[0, 1, 2] if x > 0 else [2, 1, 0]], 'kayu')
        for k in range(1, 7): y = d/2*(1-k/7); q = (h-.2)*k/7; [T.balok((X+x*.05, sg*y, z+.02), (X+x*.05, sg*y, z+q), (.06, .09), 'kayu_gelap') for sg in (-1, 1)]
        for s in (-1, 1):
            m = 8; Q = []
            for i in range(m+1):
                v = i/m; a, b = np.array((x*W, s*D, z-.25+naik*.35)), np.array((x*(W+.35), 0, z+h+naik)); p = a+(b-a)*v; p[2] -= lendut*2*v*(1-v)+.02; Q.append(p)
            for i in range(m): T.balok(Q[i], Q[i+1], (.09, .3), 'kayu_merah')
        T.putaran([(0, -.3), (.14, -.12), (.07, .02), (.13, .14), (0, .45)], 'emas', 8, (x*(W+.36), 0, z+h+naik+.2))
def bumbung_limas(T, w, d, z, h, lebih=.8, mat='jubin_atap', atas=.0, lendut=.4, lentik=.35):
    """Bumbung empat cerun. atas = panjang rabung (0 = piramid); atas negatif tidak dibenarkan."""
    W, D = w/2+lebih, d/2+lebih; a = max(atas/2, .02); c = lambda u: lentik*(2*u-1)**4
    for s in (-1, 1): cerun(T, lambda u, s=s: (-W+2*W*u, s*D, z-.2+c(u)), lambda u, s=s: (-a+2*a*u, s*.02, z+h), mat, lendut); cerun(T, lambda u, s=s: (s*W, -D+2*D*u, z-.2+c(u)), lambda u, s=s: (s*a, -.02+.04*u, z+h), mat, lendut)
    for x in (-1, 1):
        for y in (-1, 1):
            def f(v, x=x, y=y): p = np.array((x*W, y*D, z-.2+lentik))*(1-v)+np.array((x*a, 0, z+h))*v; p[2] += .07-lendut*2*v*(1-v); return tuple(p)
            perabung(T, f, 10, .11, mat, 0); q = np.array(f(0)); T.balok(q, q+[x*.3, y*.3, .32], (.06, .1), 'emas')
    if atas > .3: perabung(T, lambda u: (-a+2*a*u, 0, z+h+.06), 8, .13, mat)
    else: T.putaran([(.2, -.1), (.24, .05), (.1, .12), (.17, .3), (.06, .42), (.09, .52), (0, .95)], 'emas', 12, (0, 0, z+h))

# ---------- Bahagian bangunan ----------
def tiang(T, x, y, z0, z1, t=.24, mat='kayu'):
    T.kotak((x, y, z0+.12), (t*1.7, t*1.7, .24), 'batu', .03); T.kotak((x, y, (z0+z1)/2+.1), (t, t, z1-z0-.2), mat, .03); T.kotak((x, y, z1-.1), (t*1.6, t*1.6, .12), 'kayu_gelap', .02)
def tapak(T, w, d, h, mat='batu', langkah=.5):
    """Tapak batu berblok."""
    T.kotak((0, 0, h/2-.05), (w-.1, d-.1, h-.02), 'batu_gelap', .02); n = max(1, round(h/.42)); bh = h/n
    for j in range(n):
        for ax, L, o in ((0, w, d/2), (1, d, w/2)):
            for s in (-1, 1):
                x = -L/2-(j % 2)*.3
                while x < L/2-.05:
                    l = U(.6, 1.05); a, b = max(-L/2, x), min(L/2, x+l); x += l
                    if b-a < .08: continue
                    c = ((a+b)/2, s*(o-.09), bh*(j+.5)) if ax == 0 else (s*(o-.09), (a+b)/2, bh*(j+.5)); q = (b-a-.02, .2+U(0, .04), bh-.02) if ax == 0 else (.2+U(0, .04), b-a-.02, bh-.02); T.kotak(c, q, mat, .035)
    y = -d/2
    while y < d/2-.05:  # papak atas
        l = min(U(.8, 1.2), d/2-y); x = -w/2
        while x < w/2-.05: k = min(U(.8, 1.5), w/2-x); T.kotak((x+k/2, y+l/2, h-.02), (k-.02, l-.02, .1), mat, .025); x += k
        y += l
def tangga(T, x, y, w, h, arah=1, n=None):
    """Tangga batu menghala +y (arah=1) dari ketinggian h ke tanah."""
    n = n or max(2, round(h/.2))
    for i in range(n): z = h*(1-(i+1)/(n+1)); T.kotak((x, y+arah*(.17+i*.32), z/2), (w, .36, z), 'batu', .03)
    for s in (-1, 1): L = n*.32+.2; T.kotak((x+s*(w/2+.14), y+arah*L/2, h*.32), (.26, L, h*.64), 'batu_gelap', .04)
def dinding(T, a, b, z, h, tingkap=1, pintu=0, papan='kayu', bingkai='kayu_gelap'):
    """Dinding papan antara dua titik; tingkap berkisi dan pintu ukir."""
    a, b = np.array(b, float), np.array(a, float); d = b-a; L = np.hypot(*d); W = T.anak((*(a+b)/2, z), math.atan2(d[1], d[0])); n = max(3, round(L/.24))
    for i in range(n): x = -L/2+(i+.5)*L/n; W.kotak((x, U(-.012, .012), h/2), (L/n-.012, .09, h), papan, .012)
    for q in (.06, h*.36, h-.07): W.kotak((0, .05, q), (L, .1, .13), bingkai, .015)
    b_ = tingkap+pintu
    for i in range(b_):
        x = -L/2+(i+.5)*L/b_; p = pintu and i == b_//2; ww = min(1.15 if p else .95, L/b_*.75); z0, z1 = (.05, min(h-.35, 2.15)) if p else (h*.4, h*.4+min(1.05, h*.45)); W.kotak((x, .045, (z0+z1)/2), (ww, .06, z1-z0), 'gelap' if not p else 'kayu_gelap', .01)
        for s in (-1, 1): W.kotak((x+s*ww/2, .08, (z0+z1)/2), (.11, .14, z1-z0+.18), 'kayu_merah', .02); 
        for q in (z0, z1): W.kotak((x, .08, q), (ww+.3, .16, .1), 'kayu_merah', .02)
        W.kotak((x, .07, z1+.2), (ww+.05, .07, .22), 'emas', .03)
        if p:
            for s in (-1, 1):
                W.kotak((x+s*ww/4, .09, (z0+z1)/2), (ww/2-.05, .06, z1-z0-.06), 'kayu', .02)
                for k in range(3): W.kotak((x+s*ww/4, .13, z0+.3+k*(z1-z0-.35)/2.6), (ww/2-.2, .04, .42), 'kayu_merah', .04)
                W.putaran([(0, 0), (.045, .03), (.03, .06), (0, .08)], 'emas', 8, (x+s*.09, .16, 1.05))
        else:
            for k in range(1, 6): W.kotak((x-ww/2+k*ww/6, .09, (z0+z1)/2), (.035, .04, z1-z0), 'kayu', .008)
            W.kotak((x, .09, (z0+z1)/2), (ww, .045, .04), 'kayu', .008)
            for s in (-1, 1):  # daun tingkap terbuka
                Q = W.anak((x+s*(ww/2+.05), .1, (z0+z1)/2), s*U(.35, .7)); 
                for k in range(3): Q.kotak((s*(.08+k*.145), .04, 0), (.135, .045, z1-z0), 'kayu_merah', .012)
                for q in (-.32, .32): Q.kotak((s*.22, .075, q*(z1-z0)), (.42, .03, .07), 'kayu_gelap', .01)
def pagar(T, a, b, z, h=.75, mat='kayu'):
    a, b = np.array(a, float), np.array(b, float); d = b-a; L = np.hypot(*d); W = T.anak((*(a+b)/2, z), math.atan2(d[1], d[0]))
    for q in (.12, h): W.kotak((0, 0, q), (L, .09, .08), 'kayu_gelap', .015)
    n = max(2, round(L/.22)); [W.putaran([(.022, .14), (.05, .3*h), (.024, .5*h), (.05, .72*h), (.022, h-.03)], mat, 6, (-L/2+(i+.5)*L/n, 0, 0)) for i in range(n)]
    m = max(1, round(L/1.8)); [W.kotak((-L/2+i*L/m, 0, h/2+.06), (.14, .14, h+.14), 'kayu_merah', .03) for i in range(m+1)]
def tanglung(T, p, s=1, tali=.5):
    x, y, z = p; T.balok((x, y, z), (x, y, z-tali), .025, 'besi', bz=.003); q = z-tali; T.putaran([(.0, .0), (.09*s, -.02*s), (.1*s, -.07*s)], 'emas', 8, (x, y, q)); T.putaran([(.09*s, -.07*s), (.17*s, -.16*s), (.17*s, -.3*s), (.09*s, -.4*s)], 'lampu', 10, (x, y, q)); T.putaran([(.1*s, -.4*s), (.07*s, -.45*s), (.0, -.5*s)], 'emas', 8, (x, y, q))
def panji(T, p, h=4.2, kainm='panji'):
    x, y, z = p; T.putaran([(.26, 0), (.26, .14), (.16, .2), (.1, .32)], 'batu', 10, p); T.balok((x, y, z+.1), (x, y, z+h), .09, 'kayu_gelap'); T.putaran([(0, 0), (.1, .06), (.05, .16), (0, .42)], 'emas', 8, (x, y, z+h)); T.balok((x-.1, y, z+h-.25), (x+.95, y, z+h-.25), .055, 'kayu'); f = U(0, 6)
    fn = lambda u, v: (x+.12+u*.75, y+.06*math.sin(u*5+v*3+f)*(v+.15), z+h-.3-v*(2.1-.35*abs(2*u-1)*1)); T.grid(fn, 8, 14, kainm)
    T.grid(lambda u, v: np.array(fn(.18+u*.64, .06+v*.07))+[0, .012, 0], 8, 1, 'emas'); T.grid(lambda u, v: np.array(fn(.3+.4*u, .35+.2*v))+[0, .014, 0], 6, 4, 'emas'); 

def rumah(T, w=7, d=5.5, tk=.9, h1=2.7, h2=2.3, atap='jubin_atap', kedai=True, gaya='lentik'):
    """Rumah kedai dua tingkat: hadapan menghala +y."""
    tapak(T, w+1.6, d+2.6, tk); tangga(T, 0, (d+2.6)/2, 2.2, tk); y0 = -.6; D = d; f = y0+D/2
    for x in np.linspace(-w/2, w/2, max(3, round(w/2.3)+1)):
        for y in (y0-D/2, f): tiang(T, x, y, tk, tk+h1)
        tiang(T, x, f+1.35, tk, tk+h1-.3, .2, 'kayu_merah')
    for a, b, n, p in (((w/2, f), (-w/2, f), 2, 1), ((w/2, y0-D/2), (w/2, f), 2, 0), ((-w/2, f), (-w/2, y0-D/2), 2, 0), ((-w/2, y0-D/2), (w/2, y0-D/2), 2, 0)): dinding(T, a, b, tk, h1, n, p)
    z = tk+h1; n = 9  # anjung berbumbung di hadapan
    cerun(T, lambda u: (-w/2-.7+(w+1.4)*u, f+2.05, z-.55+.18*(2*u-1)**4), lambda u: (-w/2-.35+(w+.7)*u, f+.05, z+.42), atap, .12); T.kotak((0, f+1.35, z-.36), (w+.5, .16, .2), 'kayu_gelap')
    T.kotak((0, y0, z+.06), (w+.5, D+.5, .2), 'kayu_gelap', .03); z += .16; w2, d2 = w-.5, D-.5
    for s in (-1, 1): cerun(T, lambda u, s=s: (s*(w/2+1.), y0-D/2-.4+(D+.8)*u, z-.45), lambda u, s=s: (s*(w2/2+.02), y0-D/2-.1+(D+.2)*u, z+.4), atap, .06)
    for a, b, q in (((w2/2, y0+d2/2), (-w2/2, y0+d2/2), 3), ((w2/2, y0-d2/2), (w2/2, y0+d2/2), 2), ((-w2/2, y0+d2/2), (-w2/2, y0-d2/2), 2), ((-w2/2, y0-d2/2), (w2/2, y0-d2/2), 3)): dinding(T, a, b, z, h2, q, 0, 'plaster' if kedai else 'kayu')
    for x in (-w2/2, w2/2):
        for y in (y0-d2/2, y0+d2/2): T.kotak((x, y, z+h2/2), (.24, .24, h2), 'kayu_merah', .03)
    z += h2; T.kotak((0, y0, z), (w2+.5, d2+.5, .18), 'kayu_gelap', .03); R = T.anak((0, y0, 0))
    for x in np.linspace(-w2/2, w2/2, 6):
        for s in (-1, 1): R.balok((x, s*d2/2, z-.55), (x, s*(d2/2+.62), z+.02), (.09, .12), 'kayu_merah')
    if gaya == 'lentik': bumbung_melentik(R, w2, d2, z+.12, d2*.46+.5, 1.15, .95, atap)
    else: bumbung_limas(R, w2, d2, z+.12, d2*.42+.4, .95, atap, max(0, w2-d2+.6))
    for x in (-w/2+.4, -.95, .95, w/2-.4): tanglung(T, (x, f+1.55, tk+h1-.3), 1.1, .25)

def balai(T, r=2.6, mat='jubin_hijau'):
    """Wakaf segi lapan."""
    a = lambda k: (k+.5)*pi/4
    for z, R in ((.16, r+.9), (.38, r+.5)): T.putaran([(0, z), (R, z), (R+.03, z-.05), (R+.03, z-.24)], 'batu', 8, sudut=pi/8, licin=False)
    for k in range(8): x, y = r*math.cos(a(k)), r*math.sin(a(k)); tiang(T, x, y, .38, 3., .2, 'kayu_merah')
    for k in range(8):
        p, q = [(r*math.cos(a(j)), r*math.sin(a(j))) for j in (k, k+1)]; T.balok((*p, 2.92), (*q, 2.92), (.13, .24), 'kayu_gelap')
        if k % 4 != 1: pagar(T, p, q, .38, .62)
    for R0, R1, z0, z1 in ((r+.95, 1.05, 2.95, 4.25), (1.6, .03, 4.55, 6.)):
        for k in range(8):
            P = lambda R, j, z: np.array((R*math.cos(a(j)), R*math.sin(a(j)), z)); cerun(T, lambda u, k=k: P(R0, k, z0)*(1-u)+P(R0, k+1, z0)*u+[0, 0, .22*(2*u-1)**2], lambda u, k=k: P(R1, k, z1)*(1-u)+P(R1, k+1, z1)*u, mat, .3); perabung(T, lambda v, k=k: tuple(P(R0, k, z0+.27)*(1-v)+P(R1, k, z1+.05)*v-[0, 0, .6*v*(1-v)]), 8, .09, mat, 0)
        if z0 < 4: T.putaran([(1.0, 4.1), (1.0, 4.7)], 'kayu_merah', 8, sudut=pi/8, licin=False)
    T.putaran([(.16, -.05), (.2, .08), (.08, .16), (.15, .34), (.05, .5), (0, 1.)], 'emas', 10, (0, 0, 6.))

# ---------- Barang pasar ----------
def peti(T, p, s=.6, rz=0, buka=0, isi=None):
    Q = T.anak(p, rz); h = s*.75; n = 4
    for sx in (-1, 1): 
        for k in range(3): Q.kotak((sx*s/2, 0, h*(k+.5)/3), (.035, s, h/3-.015), 'kayu_pudar', .008); Q.kotak((0, sx*s/2, h*(k+.5)/3), (s, .035, h/3-.015), 'kayu_pudar', .008)
        for sy in (-1, 1): Q.kotak((sx*s/2, sy*s/2, h/2), (.075, .075, h+.02), 'kayu', .01)
    if isi: buah(Q, (0, 0, h*.72), s*.42, isi)
    else: [Q.kotak((-s/2+(k+.5)*s/n, 0, h), (s/n-.012, s+.04, .035), 'kayu_pudar', .008) for k in range(n)]; Q.kotak((0, 0, h+.03), (s, .07, .03), 'kayu', .008)
def tong(T, p, r=.34, h=.85):
    x, y, z = p; T.putaran([(0, h-.04), (r*.86, h-.04), (r*.9, h), (r*.93, h), (r*1.12, h*.55), (r*1.1, h*.4), (r*.92, 0)], 'kayu', 14, p, licin=False)
    for q in (.12, .36, .64, .88): R = r*(.93+.19*math.sin(pi*q))+.012; T.putaran([(R-.02, q*h-.035), (R+.012, q*h-.03), (R+.012, q*h+.03), (R-.02, q*h+.035)], 'besi', 16, p)
def tempayan(T, p, s=.5, mat='tembikar'): T.putaran([(.3*s, 0), (.52*s, .25*s), (.62*s, .62*s), (.5*s, 1.0*s), (.27*s, 1.18*s), (.27*s, 1.28*s), (.36*s, 1.36*s), (.31*s, 1.38*s), (.2*s, 1.2*s), (0, 1.1*s)], mat, 16, p)
def guni(T, p, s=.42, isi=None): T.putaran([(.75*s, 0), (.98*s, .25*s), (.95*s, .8*s), (.72*s, 1.25*s), (.86*s, 1.42*s), (.8*s, 1.46*s), (.66*s, 1.22*s), (0, 1.3*s)], 'guni', 12, p); isi and T.putaran([(.7*s, 1.25*s), (.4*s, 1.45*s), (0, 1.55*s)], isi, 12, p)
def buah(T, p, r, mat, n=None):
    x, y, z = p; b = r*.21
    for L in range(3):
        k = int((n or 16)*(1-L*.33)); q = r*(1-L*.33)
        for i in range(k): a = i*2.4+L; s = q*math.sqrt((i+.5)/k)*.92; T.putaran([(0, -b), (.7*b, -.7*b), (b, 0), (.7*b, .7*b), (0, b*.92)], mat, 7, (x+s*math.cos(a), y+s*math.sin(a), z+b+L*b*1.25), U(0, 1))
def bakul(T, p, r=.36, isi='buah_oren'): T.putaran([(r*.75, 0), (r, .28), (r*1.05, .3), (r*.98, .32), (r*.8, .2), (0, .2)], 'guni', 14, p); buah(T, (p[0], p[1], p[2]+.17), r*.95, isi)
def gerai(T, w=3.6, d=2.3, warna='kain_merah', jenis=0):
    """Gerai pasar dengan bumbung kain."""
    h0, h1 = 2.55, 3.05
    for x in (-w/2, w/2): T.balok((x, d/2, 0), (x, d/2, h0), .11, 'kayu'); T.balok((x, -d/2, 0), (x, -d/2, h1), .11, 'kayu'); T.balok((x, d/2, h0-.05), (x, -d/2, h1-.05), .08, 'kayu'); T.kotak((x, d/2, .06), (.3, .3, .12), 'batu', .03); T.kotak((x, -d/2, .06), (.3, .3, .12), 'batu', .03)
    for y, z in ((d/2-.5, h0+.1), (-d/2, h1), (0, (h0+h1)/2)): T.balok((-w/2-.2, y, z), (w/2+.2, y, z), .08, 'kayu')
    W = w+.7; F = lambda u, v: (-W/2+W*u, -d/2-.35+(d-.05)*v, h1+.12-(h1-h0+.24)*v-.13*math.sin(pi*min(1, v*1.1))*(.6+.4*math.cos(u*W*2*pi/1.8))-(.1*v*v)); T.grid(F, 36, 14, warna)
    n = 11; [T.grid(lambda u, v, i=i: np.array(F((i+u)/n, 1))+[0, .02+.03*v*math.sin(i*2.), -v*.36*(math.sin(pi*u)**.6 if 0 < u < 1 else 0)], 6, 3, warna, None) for i in range(n)]
    # meja bertingkat
    for k, (y, z, l) in enumerate(((d/2+.2, .7, .95), (d/2-.6, .98, .62))):
        for i in range(4): T.kotak((0, y-l/2+(i+.5)*l/4, z), (w-.35, l/4-.012, .06), 'kayu_pudar', .01)
        for x in (-w/2+.35, 0, w/2-.35): T.kotak((x, y, z/2), (.1, l-.1, z), 'kayu', .015)
    n = 12; [T.kotak((-w/2+.2+(i+.5)*(w-.4)/n, d/2+.66, .36), ((w-.4)/n-.015, .04, .66), 'kayu', .01) for i in range(n)]
    m = max(3, int(w/.72)); 
    for k, (y, z) in enumerate(((d/2+.22, .73), (d/2-.6, 1.01))):
        for i in range(m):
            x = -w/2+.5+i*(w-1.)/(m-1); j = (i+k*2+jenis) % 4
            if jenis % 3 == 0: bakul(T, (x, y, z), .29, ('buah_oren', 'buah_hijau', 'buah_merah', 'rempah')[j])
            elif jenis % 3 == 1: tempayan(T, (x, y, z), U(.3, .42), ('tembikar', 'seladon')[j % 2])
            else: T.kotak((x, y, z+.09), (.5, .42, .18), ('kain_biru', 'kain_merah', 'kain_kunyit', 'kain_hijau')[j], .06); T.kotak((x, y, z+.25), (.46, .38, .13), ('kain_kunyit', 'kain_putih', 'kain_hijau', 'panji')[j], .05)
    for x in (-w/2+.5, w/2-.5): tanglung(T, (x, d/2+.05, h0-.05), .8, .18)
def lampu_jalan(T, p): 
    Q = T.anak(p); Q.kotak((0, 0, .15), (.62, .62, .3), 'batu', .05); Q.kotak((0, 0, .38), (.42, .42, .2), 'batu_cerah', .04); Q.kotak((0, 0, 1.25), (.22, .22, 1.6), 'batu', .04); Q.kotak((0, 0, 2.1), (.5, .5, .12), 'batu_cerah', .03); Q.kotak((0, 0, 2.37), (.3, .3, .4), 'lampu', .02); [Q.kotak((x*.18, y*.18, 2.37), (.07, .07, .44), 'batu', .01) for x in (-1, 1) for y in (-1, 1)]; Q.putaran([(.48, 0), (.44, .08), (.2, .22), (.09, .32), (.1, .4), (0, .52)], 'batu_gelap', 4, (0, 0, 2.58), sudut=pi/4, licin=False)
def kolam(T, r=2.6):
    """Pancuran batu bulat bertingkat dengan bunga teratai batu."""
    T.putaran([(r+.75, 0), (r+.75, .16), (r+.45, .18), (r+.45, .3), (r+.1, .32)], 'batu_cerah', 48, licin=False); n = 24
    for i in range(n): a = i*2*pi/n; Q = T.anak((r*math.cos(a), r*math.sin(a), 0), a); Q.kotak((0, 0, .45), (.4, 2*pi*r/n-.02, .6), 'batu', .05); Q.kotak((0, 0, .8), (.54, 2*pi*r/n+.03, .14), 'batu_cerah', .04)
    T.putaran([(0, .62), (r-.1, .62)], 'air', 48); T.putaran([(.75, .3), (.7, .75), (.4, .95), (.3, 1.5), (.42, 1.75), (1.2, 1.95), (1.38, 2.12), (1.3, 2.16), (1.1, 2.04), (0, 2.0)], 'batu_cerah', 32); T.putaran([(0, 2.1), (1.22, 2.1)], 'air', 32); T.putaran([(.26, 2.), (.2, 2.4), (.14, 2.7), (.2, 2.8), (.55, 2.92), (.62, 3.02), (.5, 3.), (0, 2.96)], 'batu_cerah', 24)
    for k, (R, z, h, m) in enumerate(((.3, 2.98, .55, 7), (.16, 3.05, .7, 5))):
        for i in range(m): a = i*2*pi/m+k*.4; c, s = math.cos(a), math.sin(a); f = lambda u, v, c=c, s=s: (lambda q, w: (c*q-s*w, s*q+c*w, z+h*v))(R*(.5+1.1*math.sin(v*pi*.7)*.9), (u-.5)*.36*math.sin(pi*min(.98, v*.85+.12))); T.grid(f, 4, 6, 'batu_cerah')

# ---------- Tumbuhan ----------
def daunan(J, C, N, S, mat, r=None, lipat=.25):
    """Banyak daun sekali gus: C pusat, N arah normal, S saiz."""
    C, N = np.asarray(C), np.asarray(N, float); n = len(C); N /= np.linalg.norm(N, axis=1)[:, None]+1e-9; rs = np.random.RandomState(rnd.randrange(1 << 30)); t = rs.normal(size=(n, 3)); x = np.cross(N, t); x /= np.linalg.norm(x, axis=1)[:, None]+1e-9; y = np.cross(N, x); S = np.broadcast_to(np.asarray(S, float), (n,))[:, None]
    V = np.stack([C-y*S, C+x*S*.42+N*S*lipat*.4, C+y*S*1.1-N*S*lipat, C-x*S*.42+N*S*lipat*.4], 1).reshape(-1, 3); r = rs.rand(n) if r is None else r; J.tambah(V, [], mat, None, np.repeat(np.clip(r, 0, 1), 4)); k = J.n-4*n; m = J.bahan(mat)
    for i in range(n): J.f.append([k+i*4, k+i*4+1, k+i*4+2, k+i*4+3]); J.m.append(m); J.sm.append(False)
def rumpun_daun(J, c, R, n, s, mat, pipih=.7):
    rs = np.random.RandomState(rnd.randrange(1 << 30)); d = rs.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; q = (1.08-.75*rs.beta(1.3, 3, n)+.1*np.sin(d[:, 0]*7+c[0]*3)*np.sin(d[:, 1]*7+c[1]*5))[:, None]; P = np.array(c)+d*q*R*np.array([1, 1, pipih]); N = d+rs.normal(size=(n, 3))*.45+[0, 0, .5]; r = .28+.42*d[:, 2]*.5+.35*(q[:, 0]-.55)+rs.uniform(-.12, .3, n); daunan(J, P, N, rs.uniform(.7, 1.25, n)*s, mat, r)
def pokok(T, p, h=7, R=3.4, mat='daun', n=46000, s=.1):
    """Pokok rendang berdahan."""
    J = T.J; Q = T.anak(p); tips = []
    def dahan(a, d, L, r, k):
        P = [np.array(a, float)]; d = np.array(d, float); m = 5
        for i in range(m): d = d+[U(-.16, .16), U(-.16, .16), .04 if k else 0]; d /= np.linalg.norm(d); P.append(P[-1]+d*L/m)
        Q.tiub(P, np.linspace(r, r*.55, m+1), 'kulit', 10 if k == 0 else 6)
        if k == 3: tips.append(P[-1]); return
        for i in range(4 if k == 0 else 3): b = i*2*pi/(4 if k == 0 else 3)+U(-.5, .5); o = .75 if k == 0 else .8; e = d*(1-o*.35)+np.array([math.cos(b), math.sin(b), U(-.05, .25)])*o; dahan(P[-1 if i else -2], e/np.linalg.norm(e), L*U(.55, .75), r*.52, k+1)
    dahan((0, 0, -.1), (U(-.08, .08), U(-.08, .08), 1), h*.38, h*.05, 0)
    for i in range(6): a = i*pi/3+U(-.3, .3); Q.tiub([(math.cos(a)*q, math.sin(a)*q, z) for q, z in ((.12, .9), (.3, .35), (.62, .08), (1.0, -.05))], [h*.03, h*.03, h*.02, .03], 'kulit', 6)
    tips = np.array(tips); c = tips.mean(0); k = R/max(1e-3, np.percentile(np.hypot(*(tips-c)[:, :2].T), 85)); 
    for t in tips: u = c+(t-c)*[min(k, 1.25), min(k, 1.25), 1]; rumpun_daun(J, Q.w([u+[U(-.25, .25), U(-.25, .25), U(-.35, .5)]])[0], U(.45, 1.2)*R*.36, int(n/len(tips)), s, mat, U(.5, .85))
def palma(T, p, h=6.5, condong=.6):
    J = T.J; Q = T.anak(p); a = U(0, 6.28); m = 14; P = [(math.cos(a)*condong*(i/m)**2, math.sin(a)*condong*(i/m)**2, h*i/m) for i in range(m+1)]; Q.tiub(P, [.24-.1*i/m+(.09 if i == 0 else 0)+(.012 if i % 2 else 0) for i in range(m+1)], 'kulit', 10); t = np.array(P[-1])
    for i in range(7): b = i*.9; Q.putaran([(0, -.17), (.14, -.08), (.15, .04), (0, .17)], 'buah_hijau', 8, t+[math.cos(b)*.24, math.sin(b)*.24, -.22-(i % 2)*.12])
    for k in range(17):
        b = k*2.4+U(-.2, .2); e = 1-(k/17); L = U(2.3, 3.); up = .25+1.0*(k/17); ds = np.array([math.cos(b), math.sin(b), 0]); C = lambda q: t+ds*L*q*(1-.12*up)+np.array([0, 0, 1])*(up*L*.62*q-L*.62*q*q*(.75+.35*e)); Q.tiub([C(q) for q in np.linspace(0, 1, 7)], np.linspace(.045, .012, 7), 'daun_palma', 5, .5); sd = np.array([-ds[1], ds[0], 0]); V, F, Rr = [], [], []
        for q in np.linspace(.1, .995, 46):
            c0 = C(q); tg = C(min(1, q+.03))-C(q-.03); tg /= np.linalg.norm(tg); l = L*.27*math.sin(pi*(q*.82+.15))+.08
            for s_ in (-1, 1): l_ = l*U(.85, 1.1); tip = c0+sd*s_*l_*U(.85, 1)+tg*l_*U(.45, .75)-[0, 0, l_*U(.4, .75)]; w = tg*.021; j = len(V); mid = (c0+tip)/2+[0, 0, l*.08]; V += [c0-w, c0+w, mid+w, tip, mid-w]; F.append([j, j+1, j+2, j+3, j+4]); Rr += [min(1, max(0, .5+.22*math.sin(k*1.7)+U(-.12, .12)))]*5
        T.J.tambah(Q.w(V), F, 'daun_palma', None, Rr)
def semak(T, p, r=.6, mat='daun_tua', bunga=None):
    c = T.w([p])[0]; rumpun_daun(T.J, c+[0, 0, r*.45], r, int(3200*r*r)+250, .06, mat, .75)
    if bunga: rs = np.random.RandomState(rnd.randrange(1 << 30)); n = int(150*r*r)+16; d = rs.normal(size=(n, 3)); d[:, 2] = abs(d[:, 2]); d /= np.linalg.norm(d, axis=1)[:, None]; P = c+[0, 0, r*.45]+d*r*np.array([1, 1, .78])*1.04; [daunan(T.J, P+rs.normal(size=(n, 3))*.02, d+rs.normal(size=(n, 3))*.5, .065, bunga) for _ in range(4)]
def rumput(J, pts, h=.2, mat='rumput'):
    """Rumpun rumput pada titik (x,y)."""
    pts = np.asarray(pts); n = len(pts); rs = np.random.RandomState(rnd.randrange(1 << 30)); k = 6; P = np.repeat(pts, k, 0)+rs.normal(size=(n*k, 2))*.07; m = n*k; a = rs.uniform(0, 6.28, m); L = h*rs.uniform(.5, 1.3, m); d = np.stack([np.cos(a), np.sin(a)], 1); w = np.stack([-d[:, 1], d[:, 0]], 1)*.014; b = np.concatenate([P, np.zeros((m, 1))], 1); W = np.concatenate([w, np.zeros((m, 1))], 1); mid = b+np.concatenate([d*L[:, None]*.2, L[:, None]*.6], 1); tip = b+np.concatenate([d*L[:, None]*.65, L[:, None]], 1)
    V = np.stack([b-W, b+W, mid+W*.8, tip, mid-W*.8], 1).reshape(-1, 3); q = J.n; J.tambah(V, [], mat, None, np.repeat(rs.rand(m), 5)); t = J.bahan(mat)
    for i in range(m): J.f.append([q+i*5+j for j in range(5)]); J.m.append(t); J.sm.append(False)

# ---------- Lantai dan tepi jalan ----------
def kawasan(J, P, mat, z=.0): J.tambah([(x, y, z) for x, y in P], [list(range(len(P)))], mat)
SUDUT = set()
def bebendul(T, P, t=.42, h=.16, mat='batu', tutup=True):
    """Tepi jalan daripada bongkah batu panjang mengikut garis P."""
    P = [np.array(p, float) for p in P]; P = P+[P[0]] if tutup else P
    for a, b in zip(P[:-1], P[1:]):
        L = np.linalg.norm(b-a); d = (b-a)/L; q = 0; rz = math.atan2(d[1], d[0])
        while q < L-.05:
            l = min(U(.8, 1.35), L-q); l = L-q if L-q-l < .3 else l; c = a+d*(q+l/2); T.kotak((*c, h/2-.02), (l-.025, t+U(-.02, .02), h+U(-.015, .015)), mat, .035, putar(rz)); q += l
    for p in P:  # batu sudut; satu sahaja di setiap titik, sebab dua muka bertindih jadi hitam
        k = (id(T.J), *np.round(T.w([(*p, 0)])[0], 1))
        if k not in SUDUT: SUDUT.add(k); T.kotak((*p, h/2+.02), (t*1.35, t*1.35, h+.1), 'batu_cerah', .05)
def taman(T, P, rumput_=14, z=.05):
    """Petak tanah berumput dengan tepi batu. P = poligon cembung."""
    P = np.array(P, float); kawasan(T.J, P, 'tanah', z); bebendul(T, P); a, b = P.min(0), P.max(0); n = int((b-a).prod()*rumput_); Q = np.random.RandomState(rnd.randrange(1 << 30)).uniform(a+.25, b-.25, (n, 2)); k = len(P); ok = np.ones(n, bool); s = np.sign(sum(P[i][0]*P[(i+1) % k][1]-P[(i+1) % k][0]*P[i][1] for i in range(k)))
    for i in range(k): u, v = P[i], P[(i+1) % k]; ok &= s*((v[0]-u[0])*(Q[:, 1]-u[1])-(v[1]-u[1])*(Q[:, 0]-u[0])) > .25*np.linalg.norm(v-u)
    rumput(T.J, Q[ok], .2)
