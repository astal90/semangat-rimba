"""Fungsi menjadikan tekstur bersambung, diambil daripada gubah.py"""
import numpy as np, cv2
rs=np.random.RandomState(5)
def baca(f): 
    m=cv2.imread(f,cv2.IMREAD_UNCHANGED); assert m is not None,f; return m
def potong(e,awal=None):
    """laluan kos minimum dari baris 0 ke akhir; tamat pada lajur yang sama dengan mula"""
    n,w=e.shape; best=None
    for s in range(0,w,max(1,w//24)):
        D=np.full((n,w),1e12); D[0,s]=e[0,s]
        for i in range(1,n):
            p=np.pad(D[i-1],1,constant_values=1e12); D[i]=e[i]+np.minimum(np.minimum(p[:-2],p[1:-1]),p[2:])
        if best is None or D[-1,s]<best[0]: best=(D[-1,s],s,D)
    _,j,D=best; P=[j]
    for i in range(n-1,0,-1): lo=max(0,j-1); j=lo+int(np.argmin(D[i-1,lo:j+2])); P.append(j)
    return np.array(P[::-1])
def ulang_x(m,strip=300,licin=5):
    """jadikan gambar bersambung kiri-kanan: gulung separuh, tampal bahagian asal di tengah ikut laluan paling sepadan"""
    h,w=m.shape[:2]; r=np.roll(m,w//2,1); d=((r.astype(np.float32)-m)**2).sum(2); d=cv2.blur(d,(5,5)); k=2; dd=d[::k,::k]; c=w//2//k; q=strip//2//k
    L=potong(dd[:,c-q:c-8])+c-q; R=potong(dd[:,c+8:c+q])+c+8; X=np.arange(dd.shape[1])[None]; M=((X>=L[:,None])&(X<R[:,None])).astype(np.float32); M=cv2.resize(M,(w,h),interpolation=cv2.INTER_LINEAR); M=cv2.GaussianBlur(M,(0,0),licin/2)[...,None]
    return (r*(1-M)+m*M).astype(np.uint8)
def jubin(f,jenuh=1,terang=1):
    m=baca(f)[...,:3]; m=ulang_x(m); m=ulang_x(m.transpose(1,0,2)).transpose(1,0,2)
    if jenuh!=1 or terang!=1: g=m.mean(2,keepdims=True); m=np.clip((g+(m-g)*jenuh)*terang,0,255).astype(np.uint8)
    return np.ascontiguousarray(m)
def hingar(n,s): 
    a=rs.rand(n,n).astype(np.float32); return cv2.resize(a,(s,s),interpolation=cv2.INTER_CUBIC)
