import json,struct,numpy as np
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class G:
  def __init__(s,p):
    b=open(p,'rb').read();L=struct.unpack('<I',b[12:16])[0];s.j=json.loads(b[20:20+L]);o=20+L;s.BIN=b[o+8:o+8+struct.unpack('<I',b[o:o+4])[0]]
  def acc(s,i):
    a=s.j['accessors'][i];bv=s.j['bufferViews'][a['bufferView']];dt=np.dtype(CT[a['componentType']]);n=NC[a['type']]
    off=bv.get('byteOffset',0)+a.get('byteOffset',0);st=bv.get('byteStride',dt.itemsize*n)
    raw=np.frombuffer(s.BIN,dtype=np.uint8,count=st*(a['count']-1)+dt.itemsize*n,offset=off)
    arr=np.lib.stride_tricks.as_strided(raw,shape=(a['count'],dt.itemsize*n),strides=(st,1)).copy().view(dt).reshape(a['count'],n)
    if a.get('normalized'):arr=arr.astype(np.float32)/np.iinfo(dt).max
    return arr
def qm(q):
  x,y,z,w=q;return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def trs(n):
  if 'matrix' in n:return np.array(n['matrix']).reshape(4,4).T
  M=np.eye(4);M[:3,:3]=qm(n.get('rotation',[0,0,0,1]))*np.array(n.get('scale',[1,1,1]));M[:3,3]=n.get('translation',[0,0,0]);return M
def worlds(j,local=None):
  ns=j['nodes'];par={c:i for i,n in enumerate(ns) for c in n.get('children',[])};W={}
  def w(i):
    if i not in W:W[i]=(w(par[i]) if i in par else np.eye(4))@(local[i] if local and i in local else trs(ns[i]))
    return W[i]
  for i in range(len(ns)):w(i)
  return W,par
