# Bakar klip Mixamo (GLB, tukar FBX dengan fbx2gltf) ke rangka watak pemain dan tulis anim-f.js.
# Guna: python3 bakar.py <folder glb> <rangka.glb (female1)> <hero-f.js> <anim-f.js keluaran> [senarai.json]
# senarai.json: {"nama": ["fail", ulang, kekal_xz, fps, mula, tamat]}; tanpa senarai, KLIP di bawah digunakan.
import sys, os, json, base64, re
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glbio import G, qm, worlds
from scipy.spatial.transform import Rotation as Rot, Slerp
from klip import KLIP, KEKAL
src, rig, hero, out = sys.argv[1:5]
lama = json.loads(re.search(r'const HERO_FA=(\{.*\});', open(out).read()).group(1))['clips'] if os.path.exists(out) else {}
clips = json.load(open(sys.argv[5])) if len(sys.argv) > 5 else KLIP
H = json.loads(re.search(r'const HERO_F=(\{.*\});', open(hero).read()).group(1)); BN = H['bones']; B = [b[0] for b in BN]; PI = [b[1] for b in BN]
a = G(rig); ns = a.j['nodes']; W, _ = worlds(a.j); mn = next(i for i, n in enumerate(ns) if 'mesh' in n); Y0 = W[mn][1, 3]
nama = lambda n: n.get('name', '').replace('mixamorig:', '')
rest = {nama(n): W[i][:3, :3]/np.linalg.norm(W[i][:3, :3], axis=0) for i, n in enumerate(ns)}
hipRest = np.array(BN[0][2:5]); e = lambda a: base64.b64encode(a.tobytes()).decode(); res = {k: lama[k] for k in KEKAL if k in lama}
for key, (f, loop, keepxz, fps, t0, t1) in clips.items():
    g = G(f'{src}/{f}.glb'); ns = g.j['nodes']; an = g.j['animations'][0]; idx = {nama(n): i for i, n in enumerate(ns)}; ch = {}
    for c in an['channels']:
        s = an['samplers'][c['sampler']]; ch[(c['target']['node'], c['target']['path'])] = (g.acc(s['input']).ravel().astype(float), g.acc(s['output']).astype(float))
    T = max(v[0].max() for v in ch.values()); t1 = min(t1 or T, T); n = max(2, int(round((t1-t0)*fps))+1); ts = np.linspace(t0, t1, n); L = [dict() for _ in ts]
    for i, nd in enumerate(ns):
        tr = np.tile(np.array(nd.get('translation', [0, 0, 0]), float), (n, 1)); q = np.tile(np.array(nd.get('rotation', [0, 0, 0, 1]), float), (n, 1))
        if (i, 'translation') in ch:
            x, y = ch[(i, 'translation')]; tr = np.stack([np.interp(ts, x, y[:, k]) for k in range(3)], 1)
        if (i, 'rotation') in ch:
            x, y = ch[(i, 'rotation')]; q = Slerp(x, Rot.from_quat(y))(np.clip(ts, x[0], x[-1])).as_quat() if len(x) > 1 else np.tile(y[0], (n, 1))
        for k in range(n):
            M = np.eye(4); M[:3, :3] = qm(q[k])*np.array(nd.get('scale', [1, 1, 1])); M[:3, 3] = tr[k]; L[k][i] = M
    Q = np.zeros((n, len(B), 4)); Hp = np.zeros((n, 3))
    for k in range(n):
        Wd, _ = worlds(g.j, L[k]); D = []
        for b in B:
            R = Wd[idx[b]][:3, :3]; D.append(R/np.linalg.norm(R, axis=0)@rest[b].T)
        for j in range(len(B)): Q[k, j] = Rot.from_matrix(D[j] if PI[j] < 0 else D[PI[j]].T@D[j]).as_quat()
        p = Wd[idx['Hips']][:3, 3].copy(); p[1] -= Y0; Hp[k] = p-hipRest
    if not keepxz: Hp[:, [0, 2]] = 0
    elif loop: Hp[:, [0, 2]] -= np.outer(np.linspace(0, 1, n), Hp[-1, [0, 2]]-Hp[0, [0, 2]])+Hp[0, [0, 2]]
    for k in range(1, n):
        s = (Q[k]*Q[k-1]).sum(1) < 0; Q[k, s] *= -1
    print(key, f, 'T', round(T, 2), 'n', n, 'pinggul', Hp.min(0).round(2), Hp.max(0).round(2))
    res[key] = {'n': n, 'T': round(t1-t0, 4), 'q': e(np.round(Q*32767).astype(np.int16)), 'h': e(np.round(Hp*10000).astype(np.int16))}
open(out, 'w').write('// Dijana oleh alat/gerakan/bakar.py. Jangan ubah dengan tangan.\nconst HERO_FA='+json.dumps({'bones': B, 'clips': res}, separators=(',', ':'))+';\n')
