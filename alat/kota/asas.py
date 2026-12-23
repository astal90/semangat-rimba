# Alat asas untuk membina kota dalam Blender (bpy): jejaring, bahan dan kamera.
# Paksi: x dan y ikut petak dunia game (y ke bawah skrin), z ke atas. Semasa ditulis ke Blender, y dinegatifkan.
import math, random
import numpy as np, bpy

ELEV = math.radians(36)  # sama dengan CE dalam index.html
rnd = random.Random(7)
def U(a, b): return rnd.uniform(a, b)

class Jejaring:
    """Kumpul bucu dan muka; setiap bucu ada g (koordinat tempatan, paksi panjang = x) dan r (rawak bagi setiap kepingan)."""
    def __init__(s): s.v = []; s.f = []; s.m = []; s.g = []; s.r = []; s.mats = []; s.n = 0; s.sm = []
    def bahan(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def tambah(s, V, F, mat, G=None, r=None, licin=False):
        V = np.asarray(V, float).reshape(-1, 3); k = s.bahan(mat); r = rnd.random() if r is None else r
        s.v.append(V); s.g.append(V if G is None else np.asarray(G, float).reshape(-1, 3)); s.r.append(np.full(len(V), r) if np.isscalar(r) else np.asarray(r, float))
        for q in F: s.f.append([i+s.n for i in q]); s.m.append(k); s.sm.append(licin)
        s.n += len(V)
    def ke_objek(s, nama, kol=None):
        V = np.concatenate(s.v); V = V*[1, -1, 1]; me = bpy.data.meshes.new(nama)
        me.from_pydata(V.tolist(), [], [q[::-1] for q in s.f])
        a = me.attributes.new('g', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.concatenate(s.g).astype(np.float32).ravel())
        a = me.attributes.new('r', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.concatenate(s.r).astype(np.float32))
        for m in s.mats: me.materials.append(BAHAN[m]())
        me.polygons.foreach_set('material_index', s.m); me.polygons.foreach_set('use_smooth', s.sm); me.update()
        o = bpy.data.objects.new(nama, me); (kol or bpy.context.scene.collection).objects.link(o); return o

def putar(rz=0, rx=0, ry=0):
    c, s = math.cos(rz), math.sin(rz); Z = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    c, s = math.cos(rx), math.sin(rx); X = np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    c, s = math.cos(ry), math.sin(ry); Y = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]); return Z@Y@X

class Tempat:
    """Kerangka tempatan: titik (x,y,z) diputar rz dan dialih ke p."""
    def __init__(s, J, p, rz=0, k=1): s.J = J; s.p = np.array(p, float); s.R = putar(rz)*k; s.k = k
    def w(s, V): return (np.asarray(V, float).reshape(-1, 3)@s.R.T)+s.p
    def anak(s, p, rz=0): t = Tempat(s.J, s.w([p])[0], 0); t.R = s.R@putar(rz); t.k = s.k; return t
    def tambah(s, V, F, mat, G=None, r=None, licin=False): s.J.tambah(s.w(V), F, mat, V if G is None else G, r, licin)
    def kotak(s, c, sz, mat, b=.02, R=None, r=None):
        """Kotak bersudut serong; c = pusat, sz = saiz penuh."""
        h = np.array(sz, float)/2; b = min(b, h.min()*.45); V = []; idx = {}
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz_ in (-1, 1):
                    for ax in range(3):
                        p = np.array([sx, sy, sz_])*h; q = p-np.array([sx, sy, sz_])*b; q[ax] = p[ax]; idx[sx, sy, sz_, ax] = len(V); V.append(q)
        F = []
        for ax in range(3):
            u, v = (ax+1) % 3, (ax+2) % 3
            for sg in (-1, 1):
                q = []
                for a, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    k = [0, 0, 0]; k[ax] = sg; k[u] = a; k[v] = b_; q.append(idx[(*k, ax)])
                F.append(q if sg > 0 else q[::-1])
                for sg2 in (-1, 1):  # serong antara ax dan u
                    k = [0, 0, 0]; k[ax] = sg; k[u] = sg2; e = []
                    for a in (-1, 1): k[v] = a; e += [idx[(*k, ax)], idx[(*k, u)]]
                    q = [e[0], e[1], e[3], e[2]]; F.append(q if sg*sg2 > 0 else q[::-1])
        for sx in (-1, 1):
            for sy in (-1, 1):
                for z in (-1, 1): q = [idx[sx, sy, z, a] for a in range(3)]; F.append(q if sx*sy*z > 0 else q[::-1])
        V = np.array(V); o = np.argsort(-h); G = V[:, o]+[U(-50, 50), U(-50, 50), U(-50, 50)]
        if R is not None: V = V@np.asarray(R).T
        s.J.tambah(s.w(V+np.array(c, float)), F, mat, G, r)
    def balok(s, a, b, t, mat, r=None, bz=.02):
        """Balok dari titik a ke b, tebal t=(lebar, tinggi) atau nombor."""
        a, b = np.array(a, float), np.array(b, float); d = b-a; L = np.linalg.norm(d); d /= L; u = np.array([0, 0, 1.]) if abs(d[2]) < .95 else np.array([1., 0, 0])
        y = np.cross(u, d); y /= np.linalg.norm(y); z = np.cross(d, y); t = (t, t) if np.isscalar(t) else t; s.kotak((a+b)/2, (L, *t), mat, bz, np.stack([d, y, z], 1), r)
    def putaran(s, prof, mat, n=20, c=(0, 0, 0), r=None, licin=True, sudut=0):
        """Bentuk putaran daripada profil [(jejari, z)...]."""
        P = np.array(prof, float); a = np.arange(n)*2*math.pi/n+sudut; V = np.stack([np.outer(np.cos(a), P[:, 0]), np.outer(np.sin(a), P[:, 0]), np.tile(P[:, 1], (n, 1))], 2).reshape(-1, 3); m = len(P)
        F = [[i*m+j, ((i+1) % n)*m+j, ((i+1) % n)*m+j+1, i*m+j+1] for i in range(n) for j in range(m-1)]
        G = np.stack([np.tile(P[:, 1], n), np.repeat(np.cos(a), m)*.5, np.repeat(np.sin(a), m)*.5], 1)+U(-50, 50)
        s.J.tambah(s.w(V+np.array(c, float)), F, mat, G, r, licin)
    def tiub(s, pts, rad, mat, n=8, r=None):
        P = np.array(pts, float); m = len(P); rad = np.full(m, rad) if np.isscalar(rad) else np.array(rad); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9
        u = np.array([1., .13, .07]) if abs(T[0][0]) < .8 else np.array([0, 1., .1]); V = []; L = 0; G = []
        for i in range(m):
            x = np.cross(u, T[i]); x /= np.linalg.norm(x)+1e-9; y = np.cross(T[i], x); u = -np.cross(x, T[i]) if False else u; L += np.linalg.norm(P[i]-P[i-1]) if i else 0
            for k in range(n): a = k*2*math.pi/n; V.append(P[i]+(x*math.cos(a)+y*math.sin(a))*rad[i]); G.append([L, math.cos(a)*.3, math.sin(a)*.3])
        F = [[i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k] for i in range(m-1) for k in range(n)]
        s.J.tambah(s.w(V), F, mat, np.array(G)+U(-50, 50), r, True)
    def grid(s, fn, nu, nv, mat, r=None, licin=True, dua=False):
        uv = [(i/nu, j/nv) for i in range(nu+1) for j in range(nv+1)]; V = [fn(*q) for q in uv]; m = nv+1
        F = [[i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1] for i in range(nu) for j in range(nv)]
        s.J.tambah(s.w(V), F, mat, [(u, v, 0) for u, v in uv], r, licin)

# ---------- Bahan ----------
BAHAN = {}; _siap = {}
def bahan(nama):
    def d(f):
        def g():
            if nama not in _siap:
                m = bpy.data.materials.new(nama); m.use_nodes = True; N = Nod(m.node_tree); f(N, N.b); _siap[nama] = m
            return _siap[nama]
        BAHAN[nama] = g; return f
    return d
def lin(h): h = h.lstrip('#'); return tuple(((c/12.92) if c <= .04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2], 16)/255 for i in (0, 2, 4)))+(1,)
class Nod:
    """Pembantu pendek untuk nod bahan."""
    def __init__(s, t): s.t = t; s.b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); s.b.inputs['Specular IOR Level'].default_value = .3
    def n(s, typ, **k):
        x = s.t.nodes.new('ShaderNode'+typ)
        for a, v in k.items():
            if hasattr(x, a): setattr(x, a, v)
            else: s.set(x.inputs[a.replace('_', ' ')], v)
        return x
    def set(s, i, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, i)
        else: i.default_value = v
    def attr(s, a): x = s.n('Attribute', attribute_name=a); return x.outputs['Fac' if a == 'r' else 'Vector']
    def dunia(s): return s.n('NewGeometry').outputs['Position']
    def skala(s, v, k): x = s.n('VectorMath', operation='MULTIPLY'); s.set(x.inputs[0], v); x.inputs[1].default_value = k; return x.outputs[0]
    def campur_v(s, a, b): x = s.n('VectorMath', operation='ADD'); s.set(x.inputs[0], a); s.set(x.inputs[1], b); return x.outputs[0]
    def hingar(s, v, sc, d=5, rg=.6, dis=0): x = s.n('TexNoise'); s.set(x.inputs['Vector'], v); x.inputs['Scale'].default_value = sc; x.inputs['Detail'].default_value = d; x.inputs['Roughness'].default_value = rg; x.inputs['Distortion'].default_value = dis; return x.outputs[0]
    def m(s, op, a, b=0, c=False): x = s.n('Math', operation=op, use_clamp=c); s.set(x.inputs[0], a); s.set(x.inputs[1], b); return x.outputs[0]
    def julat(s, v, a, b, c=0, d=1): x = s.n('MapRange'); s.set(x.inputs[0], v); [s.set(x.inputs[i+1], q) for i, q in enumerate((a, b, c, d))]; return x.outputs[0]
    def ramp(s, v, *st):
        x = s.n('ValToRGB'); s.set(x.inputs[0], v); e = x.color_ramp.elements
        while len(e) < len(st): e.new(.5)
        for q, (p, c) in zip(e, st): q.position = p; q.color = lin(c)
        return x.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        x = s.n('Mix', data_type='RGBA', blend_type=mode); s.set(x.inputs[0], f); s.set(x.inputs[6], lin(a) if isinstance(a, str) else a); s.set(x.inputs[7], lin(b) if isinstance(b, str) else b); return x.outputs[2]
    def bump(s, h, k=.5, d=.05): x = s.n('Bump', Strength=k, Distance=d); s.set(x.inputs['Height'], h); s.set(s.b.inputs['Normal'], x.outputs[0]); return x
    def ao(s, d=.5): x = s.n('AmbientOcclusion', samples=4); x.inputs['Distance'].default_value = d; return x.outputs['AO']
    def siap(s, warna, kasar=.8, kotor=.55, d=.45, tint='#3a2f22'):
        """Warna akhir dengan kotoran pada celah (AO)."""
        if kotor: warna = s.mix(s.julat(s.ao(d), .25, .95, kotor, 0), warna, s.mix(1., warna, tint, 'MULTIPLY'))
        s.set(s.b.inputs['Base Color'], warna); s.set(s.b.inputs['Roughness'], kasar)

def kayu(nama, gelap, terang, urat=.5):
    @bahan(nama)
    def f(N, b):
        g = N.attr('g'); a = N.hingar(N.skala(g, (1.2, 14, 14)), 1, 6, .65, .6); h = N.hingar(N.skala(g, (.5, 2, 2)), 1.5, 3)
        c = N.ramp(a, (.28, gelap), (.72, terang)); c = N.mix(N.julat(N.attr('r'), 0, 1, 0, .5), c, gelap); c = N.mix(N.julat(h, .5, .75, 0, .4), c, '#8b8272')
        N.bump(a, urat, .03); N.siap(c, .72)
kayu('kayu', '#3b2415', '#8a5e38'); kayu('kayu_gelap', '#20130c', '#553621'); kayu('kayu_pudar', '#4d4335', '#9c8a6e'); kayu('kayu_merah', '#3c120c', '#81321f')

def batu(nama, a, b_, c_, sk=1., lumut=.35):
    @bahan(nama)
    def f(N, b):
        p = N.dunia(); n1 = N.hingar(p, 1.3*sk, 8, .7); n2 = N.hingar(p, 9*sk, 8, .75); c = N.ramp(n1, (.3, a), (.52, b_), (.75, c_))
        c = N.mix(N.julat(N.attr('r'), 0, 1, 0, .4), c, a); c = N.mix(N.julat(n2, .35, .7, .45, 0), c, a)
        if lumut: c = N.mix(N.julat(N.m('MULTIPLY', N.hingar(p, .8, 4), N.julat(N.ao(.6), .4, 1, 1.5, .85)), .56, .72, 0, lumut), c, '#59603a')
        v = N.n('TexVoronoi', feature='F1'); N.set(v.inputs['Vector'], p); v.inputs['Scale'].default_value = 11*sk
        N.bump(N.m('ADD', n2, N.m('MULTIPLY', v.outputs[0], .35)), .6, .05); N.siap(c, .85)
batu('batu', '#5f5647', '#94886f', '#b7ab90'); batu('batu_gelap', '#3d3932', '#676052', '#837b69'); batu('batu_cerah', '#877b64', '#b9ab8c', '#d6cbb0', 1, .15); batu('plaster', '#a08a66', '#cdb98f', '#ddcfae', .7, .1); batu('terakota', '#6b3a24', '#a0603d', '#b97a52', 1, .2)

@bahan('jubin_atap')
def _(N, b):
    r = N.attr('r'); p = N.dunia(); c = N.ramp(r, (0, '#4e2416'), (.35, '#6e3a26'), (.7, '#85503a'), (1, '#9a7158')); n = N.hingar(p, 7, 7, .7); c = N.mix(N.julat(n, .4, .72, .55, 0), c, '#2e1c14')
    c = N.mix(N.julat(N.hingar(p, .7, 5), .55, .72, 0, .55), c, '#6b6a48'); N.bump(n, .4, .03); N.siap(c, .7, .7, .3)
@bahan('jubin_hijau')
def _(N, b):
    r = N.attr('r'); p = N.dunia(); c = N.ramp(r, (0, '#1c3530'), (.4, '#2c5247'), (.75, '#3f6b58'), (1, '#6c8a6c')); n = N.hingar(p, 7, 7, .7); c = N.mix(N.julat(n, .4, .72, .5, 0), c, '#152420')
    c = N.mix(N.julat(N.hingar(p, .7, 5), .55, .72, 0, .5), c, '#77724a'); N.bump(n, .4, .03); N.siap(c, .5, .7, .3)
@bahan('emas')
def _(N, b): n = N.hingar(N.dunia(), 6, 6); N.siap(N.ramp(n, (.3, '#6b4715'), (.7, '#d7a748')), .38, .7, .15); b.inputs['Metallic'].default_value = .75
@bahan('besi')
def _(N, b): n = N.hingar(N.dunia(), 8, 6); N.siap(N.ramp(n, (.3, '#1c1b1a'), (.7, '#4c4742')), .5, .5); b.inputs['Metallic'].default_value = .6
def kain(nama, a, b2, jalur=0):
    @bahan(nama)
    def f(N, b):
        g = N.attr('g'); n = N.hingar(N.dunia(), 3, 7, .7); c = lin(a)
        if jalur:
            x = N.n('SeparateXYZ'); N.set(x.inputs[0], g); c = N.mix(N.m('GREATER_THAN', N.m('FRACT', N.m('MULTIPLY', x.outputs[0], jalur)), .5), a, b2)
        c = N.mix(N.julat(n, .35, .75, .5, 0), c, N.mix(1., c, '#7a6650', 'MULTIPLY')); N.bump(N.hingar(N.dunia(), 40, 2), .2, .01); N.siap(c, .9, .5)
kain('kain_merah', '#6b231d', '#b19f7a', 4); kain('kain_biru', '#2c4450', '#ab9d7c', 4); kain('kain_kunyit', '#a0722c', '#6b2c1f', 4); kain('kain_hijau', '#3b5238', '#ab9f7c', 4); kain('kain_putih', '#b9ab8d', '#b9ab8d'); kain('panji', '#6d1520', '#6d1520'); kain('guni', '#8d7449', '#8d7449')
def pukal(nama, a, b2, kasar=.6):
    @bahan(nama)
    def f(N, b): N.siap(N.mix(N.attr('r'), a, b2), kasar, .5, .2)
pukal('buah_oren', '#b9571a', '#d98a2c', .4); pukal('buah_merah', '#7a1712', '#b8352a', .35); pukal('buah_hijau', '#4e7a24', '#8aa83c', .4); pukal('rempah', '#a8631a', '#6b2a14', .95); pukal('ikan', '#6d7d83', '#a9b4b4', .3); pukal('tembikar', '#5a2f1d', '#8c5a3a', .45); pukal('seladon', '#4d7466', '#83a392', .25)
@bahan('lampu')
def _(N, b): b.inputs['Base Color'].default_value = lin('#e8a24a'); b.inputs['Emission Color'].default_value = lin('#ff9a3a'); b.inputs['Emission Strength'].default_value = 2.2
@bahan('gelap')
def _(N, b): b.inputs['Base Color'].default_value = lin('#120c08'); b.inputs['Roughness'].default_value = 1
def daun(nama, a, m_, c_, tembus=.35):
    @bahan(nama)
    def f(N, b):
        r = N.attr('r'); c = N.ramp(r, (0, a), (.55, m_), (1, c_)); N.set(b.inputs['Base Color'], c); b.inputs['Roughness'].default_value = .6
        t = N.n('BsdfTranslucent'); N.set(t.inputs[0], c); x = N.n('MixShader'); x.inputs[0].default_value = tembus; o = next(q for q in N.t.nodes if q.type == 'OUTPUT_MATERIAL'); N.set(x.inputs[1], b.outputs[0]); N.set(x.inputs[2], t.outputs[0]); N.set(o.inputs[0], x.outputs[0])
daun('daun', '#1d3015', '#405626', '#7c8a48'); daun('daun_tua', '#162612', '#2f4722', '#5c6f3c'); daun('daun_palma', '#2a3f1d', '#50692f', '#929a58'); daun('rumput', '#48622a', '#6d8838', '#a3a858', .4); daun('padi_muda', '#5f8a34', '#86b04a', '#b4cc6c', .45); daun('padi', '#4a7428', '#6f9a3a', '#a4b856', .45); daun('padi_kuning', '#7d7434', '#a89a52', '#c9bb80', .4); daun('bunga_merah', '#8c1d2c', '#c23a4a', '#e88a8a'); daun('bunga_kuning', '#b77c18', '#dcae3a', '#f0dc88'); daun('bunga_ungu', '#54307a', '#8456ac', '#bd98d6'); daun('bunga_putih', '#b8b096', '#dcd6c0', '#f2eee0')
@bahan('kulit')
def _(N, b): g = N.attr('g'); a = N.hingar(N.skala(g, (1.5, 9, 9)), 1, 7, .7, .8); N.bump(a, .9, .08); N.siap(N.ramp(a, (.3, '#2b2118'), (.7, '#786650')), .9)
@bahan('air')
def _(N, b):
    p = N.dunia(); b.inputs['Base Color'].default_value = lin('#2a4a48'); b.inputs['Roughness'].default_value = .06; b.inputs['Specular IOR Level'].default_value = .6; N.bump(N.hingar(p, 3.5, 4, .5, 1.), .25, .06)

def _batu_retak(N, p, sk, warna, sambung, w=.045):
    """Lantai batu tak sekata: sel voronoi dengan garis sambungan."""
    q = N.campur_v(p, N.skala(N.n('TexNoise').outputs[1], (.0, .0, 0))); wn = N.n('TexNoise'); N.set(wn.inputs['Vector'], p); wn.inputs['Scale'].default_value = 1.6; q = N.campur_v(p, N.skala(wn.outputs[1], (.3, .3, 0))); q = N.skala(q, (sk, sk, 0))
    e = N.n('TexVoronoi', feature='DISTANCE_TO_EDGE', voronoi_dimensions='2D'); N.set(e.inputs['Vector'], q); e.inputs['Scale'].default_value = 1; c = N.n('TexVoronoi', feature='F1', voronoi_dimensions='2D'); N.set(c.inputs['Vector'], q); c.inputs['Scale'].default_value = 1
    x = N.n('SeparateColor'); N.set(x.inputs[0], c.outputs['Color']); n = N.hingar(p, 6, 8, .72); n0 = N.hingar(p, .45, 5, .6)
    col = N.ramp(N.m('ADD', N.m('MULTIPLY', x.outputs[0], .55), N.m('MULTIPLY', n0, .45)), *warna); col = N.mix(N.julat(n, .35, .7, .4, 0), col, warna[0][1])
    ed = N.julat(N.m('ADD', e.outputs[0], N.m('MULTIPLY', N.m('SUBTRACT', n, .5), .06)), .0, w, 0, 1); col = N.mix(ed, sambung, col)
    N.bump(N.m('ADD', N.m('MULTIPLY', N.julat(e.outputs[0], 0, w*2.6, 0, 1), 1.), N.m('ADD', N.m('MULTIPLY', n, .5), N.m('MULTIPLY', x.outputs[1], .35))), .8, .06); return col, n0
@bahan('lantai')
def _(N, b): c, n0 = _batu_retak(N, N.dunia(), 1.25, [(.15, '#6f6553'), (.5, '#8a7e67'), (.85, '#a3967b')], '#574f3d', .05); N.siap(N.mix(N.julat(n0, .56, .72, 0, .35), c, '#5d6238'), .86, .5, .7)
@bahan('lantai_halus')
def _(N, b):
    p = N.dunia(); br = N.n('TexBrick', offset=.5); r = N.n('VectorRotate', rotation_type='Z_AXIS'); N.set(r.inputs[0], p); N.set(br.inputs['Vector'], r.outputs[0]); br.inputs['Scale'].default_value = 1; br.inputs['Brick Width'].default_value = 1.5; br.inputs['Row Height'].default_value = .75; br.inputs['Mortar Size'].default_value = .022; br.inputs['Mortar Smooth'].default_value = .6
    br.inputs['Color1'].default_value = lin('#8f8873'); br.inputs['Color2'].default_value = lin('#b0a68c'); br.inputs['Mortar'].default_value = lin('#443f31'); n = N.hingar(p, 5, 8, .72); n0 = N.hingar(p, .5, 5)
    c = N.mix(N.julat(n, .35, .7, .45, 0), br.outputs[0], '#6a6250'); c = N.mix(N.julat(n0, .5, .72, 0, .4), c, '#7c7150'); N.bump(N.m('ADD', N.m('MULTIPLY', N.m('SUBTRACT', 1, br.outputs[1]), 1.), N.m('MULTIPLY', n, .6)), .7, .05); N.siap(c, .82, .5, .7)
@bahan('tanah')
def _(N, b):
    p = N.dunia(); n = N.hingar(p, 1.2, 9, .7); m2 = N.hingar(p, 12, 6, .7); c = N.ramp(n, (.28, '#33421a'), (.46, '#4a5a26'), (.58, '#6a6638'), (.7, '#7a6846'), (.82, '#5a4a30')); c = N.mix(N.julat(m2, .35, .7, .5, 0), c, '#28310f'); N.bump(m2, .8, .08); N.siap(c, .95, .4)

# ---------- Kamera, cahaya dan pemapar ----------
def kamera(cx, cy, lebar, w, h):
    """Kamera ortografik sama sudut dengan game; (cx,cy) petak di tengah gambar, lebar dalam unit dunia."""
    s = bpy.context.scene; d = np.array([math.cos(ELEV)*math.sqrt(.5), -math.cos(ELEV)*math.sqrt(.5), math.sin(ELEV)]); c = bpy.data.cameras.new('k'); c.type = 'ORTHO'; c.ortho_scale = lebar if w >= h else lebar*h/w; c.clip_end = 900
    o = bpy.data.objects.new('k', c); s.collection.objects.link(o); o.location = np.array([cx, -cy, 0])+d*300; o.rotation_euler = (math.pi/2-ELEV, 0, math.radians(45)); s.camera = o; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; return o
def suasana(sampel=48):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; cy = s.cycles; cy.device = 'CPU'; cy.samples = sampel; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03; cy.use_denoising = True; cy.max_bounces = 5; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transmission_bounces = 2; cy.sample_clamp_indirect = 3; cy.caustics_reflective = cy.caustics_refractive = False; s.render.threads_mode = 'AUTO'
    L = bpy.data.lights.new('m', 'SUN'); L.energy = 4.6; L.angle = math.radians(1.2); L.color = (1, .9, .74); o = bpy.data.objects.new('m', L); s.collection.objects.link(o)
    from mathutils import Vector
    o.rotation_euler = Vector(MATAHARI).to_track_quat('Z', 'Y').to_euler()  # arah ke matahari
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .62, .8, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .85
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .45; s.render.image_settings.file_format = 'PNG'
MATAHARI = (-10, -11.4, 15.7)  # sama dengan sun.position dalam index.html
