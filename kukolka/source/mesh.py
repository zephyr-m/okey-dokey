# настоящий корпус -> треугольники -> развёртка. Мм, система модели робота.
import numpy as np,struct,json,math,sys
from scipy.spatial import ConvexHull,cKDTree
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D='../../cad/'
def load(n):
    b=open(D+n+'.stl','rb').read();c=struct.unpack('<I',b[80:84])[0];return np.frombuffer(b,dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')],count=c,offset=84)['v'].astype(float)
T=[load(n) for n in('elytra_left','elytra_right','visor')];lab=np.concatenate([np.full(len(t),i//2) for i,t in enumerate(T)]);T=np.concatenate(T)
bvh=BVHTree.FromPolygons([tuple(p) for p in T.reshape(-1,3)],[(3*i,3*i+1,3*i+2) for i in range(len(T))])
O=np.array([0,2.,16.]);ZB=9.5
def hit(d):
    d=d/np.linalg.norm(d);p=O+d*160
    h=bvh.ray_cast(Vector(p),Vector(-d),150)
    if h[0] is None:return None
    q=np.array(h[0]);
    return (q,lab[h[2]]) if (q-O)@d>25 else None
def surf(d):
    h=hit(d)
    if h:return h
    # дырка (арка колеса, шов): берём соседей по кругу
    d=d/np.linalg.norm(d);e=np.cross(d,[0,0,1.]);e/=np.linalg.norm(e);g=np.cross(d,e)
    for r in np.arange(.02,.9,.03):
        H=[hit(d+r*(math.cos(a)*e+math.sin(a)*g)) for a in np.arange(0,6.28,.5)];H=[x for x in H if x]
        if len(H)>=4:return O+d*np.mean([np.linalg.norm(x[0]-O) for x in H]),int(np.median([x[1] for x in H]))
rng=np.random.default_rng(int(sys.argv[1]));NV=int(sys.argv[2]);NB=int(sys.argv[3]);STEP=float(sys.argv[4])
# нижний контур
base=[]
for i in range(NB):
    a=2*math.pi*i/NB-math.pi/2;c,s=math.cos(a),math.sin(a);lo,hi=-.05,-.6
    p,_=surf(np.array([c,s,-.06]));p=p.copy()
    for _ in range(12):
        el=(ZB-O[2])/max(20,math.hypot(p[0]-O[0],p[1]-O[1]));p,_=surf(np.array([c,s,el]))
    p=np.array([p[0],p[1],ZB]);base.append(p)
base=np.array(base)
SP=[(-33,-14,67,11,6),(-47,24,57,8.5,5),(9,29,79,13,6),(-23,46,66,7,4),(43,0,63,10.5,6),(31,46,60,9,5),(15,-19,75,7,4)]
EY=[(-19.5,-58,37,9,6),(19.5,-58,37,9,6)]
FX=[];RG=[]
for q,(x,y,z,r,m) in enumerate(SP+EY):
    c,l=surf(np.array([x,y,z])-O);n=c-O;n/=np.linalg.norm(n);u=np.cross([0,0,1.],n);u/=np.linalg.norm(u);w=np.cross(n,u);R=[]
    for i in range(m):
        t=2*math.pi*i/m+(math.pi/2 if q>=len(SP) else .4+q);R.append(len(FX));FX.append(surf(c+r*(math.cos(t)*u+math.sin(t)*w)-O)[0])
    RG.append(R)
for el in np.arange(.16,2.0,STEP):
    d=np.array([0,math.cos(el),math.sin(el)]);p=surf(d)[0];p[0]=0
    if surf(d)[1]==0 and all(np.linalg.norm(p-q)>9 for q in FX):FX.append(p)
S=[]
for a in np.arange(-math.pi,0.001,.02):
    prev=None
    for el in np.arange(-.05,1.45,.015):
        d=np.array([math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)]);h=hit(d)
        if h:
            if prev and prev[1]==1 and h[1]==0:S.append((prev[0]+h[0])/2);break
            prev=h
S=np.array(S);S=S[S[:,1]<-22];mid=np.array([S[abs(S[:,0]-x).argmin()] for x in (-46,-33,-17,0,17,33,46)])
mid=(mid+mid[::-1]*[-1,1,1])/2
FX+=[surf(p-O)[0] for p in mid];BD=mid
FX=np.array(FX);P=[]
while len(P)<NV:
    d=rng.normal(size=3);d/=np.linalg.norm(d)
    if d[2]>.12:
        p=surf(d)[0]
        if np.linalg.norm(FX-p,axis=1).min()>9:P.append(p)
P=np.array(P)
CC=np.array([FX[r].mean(0) for r in RG])
for it in range(70):
    A=np.concatenate([P,base,FX,CC,CC]);F=np.zeros_like(P)
    for i in range(len(P)):
        v=P[i]-A;r=np.linalg.norm(v,axis=1);r[i]=1e9;w=np.exp(-(r/(15 if NV>30 else 20))**2);F[i]=(v*(w/r)[:,None]).sum(0)
    P=P+F*3.2
    for i in range(len(P)):
        d=P[i]-O;d[2]=max(d[2],.08*np.linalg.norm(d[:2])+4);P[i]=surf(d)[0]
P=np.concatenate([P,FX]);nf=NV;V=np.concatenate([P,base]);n0=len(P)
U=(V-O);U/=np.linalg.norm(U,axis=1)[:,None];h=ConvexHull(U);F=[]
for f in h.simplices:
    if all(i>=n0 for i in f):continue
    a,b,c=V[f];n=np.cross(b-a,c-a);
    if n@((a+b+c)/3-O)<0:f=f[::-1]
    F.append([int(x) for x in f])
col=[]
for f in F:
    c=V[f].mean(0);col.append(int(np.mean([surf(.6*c+.4*V[i]-O)[1] for i in f]+[surf(c-O)[1]])>.5))
spot=set();eye=set();rg={}
for i,f in enumerate(F):
    c=V[f].mean(0);x=abs(c[0]);yl=np.interp(x,BD[3:,0],BD[3:,1]);zl=np.interp(x,BD[3:,0],BD[3:,2]);r=lambda y,z:math.atan2(z-O[2],-(y-O[1]));col[i]=int(x<50 and c[1]<-22 and r(c[1],c[2])<r(yl,zl))
for q,R in enumerate(RG):
    R={x+nf for x in R}
    for i,f in enumerate(F):
        if set(f)<=R:(eye if q>=len(SP) else spot).add(i);col[i]=int(q>=len(SP));rg[i]=q
print('вершин',len(V),'треугольников',len(F),'чёрных',sum(col),'габарит',V.min(0).round(),V.max(0).round())

json.dump({'V':V.tolist(),'F':F,'col':col,'spot':sorted(spot),'eye':sorted(eye),'nb':NB,'n0':n0},open('mesh.json','w'))
