import numpy as np,json,bpy,struct
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D='/home/claude/repos/okey-dokey/cad/'
def load(n):
    b=open(D+n+'.stl','rb').read();c=struct.unpack('<I',b[80:84])[0];return np.frombuffer(b,dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')],count=c,offset=84)['v'].astype(float)
T=np.concatenate([load(n) for n in('elytra_left','elytra_right','visor')]);B=BVHTree.FromPolygons([tuple(p) for p in T.reshape(-1,3)],[(3*i,3*i+1,3*i+2) for i in range(len(T))])
O=np.array([0,2.,16])
def room(p):   # запас до внутренней стороны стенки 2.4 мм, по лучу из центра
    p=np.array(p,float);d=p-O;L=np.linalg.norm(d);d/=L;h=B.ray_cast(Vector(O+d*160),Vector(-d),150);return None if h[0] is None else np.linalg.norm(np.array(h[0])-O)-L-2.4
bx={'ESP a':(-17,-1,-22,31,33,61.5),'ESP b':(-17,-1,-14,39,31,59.5),'драйвер2 a':(5,17,-10,25,31,63),'драйвер2 b':(5,17,-18,17,31,63),'драйвер2 c':(5,17,-10,25,30,62)}
if __name__=='__main__':
    for k,(a,b,c,d,e,f) in bx.items():
        r=[(room((x,y,z)),(x,y,z)) for x in(a,b) for y in(c,d) for z in(e,f)];r=[q for q in r if q[0] is not None];print(k,min(r))
    for y in range(-30,50,10):
        print(y,[(x,round(16+max([z for z in range(5,80) if (room((x,y,16+z)) or -1)>1] or [0]))) for x in(-20,-10,0,10,20)])
