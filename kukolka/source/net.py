# развёртка оболочки: клапан обязан влезать на каждый шов
import json,math,sys,numpy as np
from shapely.geometry import Polygon,Point,LineString,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
J=json.load(open('mesh.json'));V=np.array(J['V']);F=J['F'];col=J['col'];n0=J['n0'];spot=set(J['spot']);eye=set(J['eye'])
CAP=int(sys.argv[2])
rng=np.random.default_rng(int(sys.argv[1]))
E={}
for i,f in enumerate(F):
    for k in range(3):E.setdefault(tuple(sorted((f[k],f[(k+1)%3]))),[]).append(i)
def area(i):t=V[F[i]];return np.linalg.norm(np.cross(t[1]-t[0],t[2]-t[0]))/2
# вырезы: выпуклые призмы, срезаемые из граней (список плоскостей n·p<=d)
def box(x0,x1,y0,y1,z0,z1):return [((1,0,0),x1),((-1,0,0),-x0),((0,1,0),y1),((0,-1,0),-y0),((0,0,1),z1),((0,0,-1),-z0)]
def cylx(s,r=27.5,n=40):return [((0,math.cos(a),math.sin(a)),r+25.4*math.cos(a)+24*math.sin(a)) for a in np.arange(n)*2*math.pi/n]+[((-s,0,0),-34)]
CUTS=[cylx(1),cylx(-1),box(-37.8-7.1,-37.8+7.1,-46-7.1,-46+7.1,0,60),box(5.5,20.5,50,90,12.5,22),box(-47.6,-27.9,-57,-20,0,12.5)]
def clip(P,pl):
    for n,d in pl:
        n=np.array(n,float);Q=[]
        for i in range(len(P)):
            a,b=P[i-1],P[i];da,db=a@n-d,b@n-d
            if (da<=0)!=(db<=0):Q.append(a+(b-a)*(da/(da-db)))
            if db<=0:Q.append(b)
        P=Q
        if len(P)<3:return []
    return P
def loc(i):   # свои плоские координаты грани (вид снаружи)
    t=V[F[i]];u=(t[1]-t[0]);u=u/np.linalg.norm(u);n=np.cross(t[1]-t[0],t[2]-t[0]);n/=np.linalg.norm(n);w=np.cross(n,u);return t[0],u,w
SH={}
for i in range(len(F)):
    o,u,w=loc(i);pr=lambda p:((p-o)@u,(p-o)@w);g=Polygon([pr(p) for p in V[F[i]]]);h=[Polygon([pr(p) for p in c]) for c in (clip(list(V[F[i]]),c) for c in CUTS) if len(c)>=3];h=[x.buffer(0) for x in h if x.area>.01]
    r=g.difference(unary_union(h)) if h else g
    r=unary_union([p for p in (r.geoms if hasattr(r,'geoms') else [r]) if p.geom_type=='Polygon' and p.area>12]) if h else r
    if h:
        z=r.buffer(-.7,join_style=2,mitre_limit=30).buffer(.75,join_style=2,mitre_limit=30).intersection(r);r=unary_union([p for p in (z.geoms if hasattr(z,'geoms') else [z]) if p.geom_type=='Polygon' and p.area>12])
    SH[i]=r
def lay(i,pos,j):
    a,b=j;c=[x for x in F[i] if x not in j][0];pa,pb=pos[a],pos[b];L=np.linalg.norm(V[b]-V[a]);u=(V[b]-V[a])/L;w=V[c]-V[a];x=w@u;y=math.sqrt(max(0,w@w-x*x));e=(pb-pa)/L;k=F[i].index(a);s=1 if F[i][(k+1)%3]==b else -1
    return c,pa+e*x+np.array([-e[1],e[0]])*s*y
def place(i,q):   # афинно перенести SH[i] в развёртку
    o,u,w=loc(i);A=np.array([[(V[k]-o)@u,(V[k]-o)@w,1] for k in F[i]]);M=np.linalg.solve(A,np.array([q[k] for k in F[i]]));return affinity.affine_transform(SH[i],[M[0,0],M[1,0],M[0,1],M[1,1],M[2,0],M[2,1]])
def live(i,e):   # какая часть ребра осталась после вырезов
    if SH[i].is_empty:return 0
    o,u,w=loc(i);l=LineString([((V[k]-o)@u,(V[k]-o)@w) for k in e]);return l.intersection(SH[i].buffer(.03)).length/l.length
SG={}
def seg(i,e):   # живой отрезок ребра в долях
    if (i,e) not in SG:
        o,u,w=loc(i);p=[np.array(((V[k]-o)@u,(V[k]-o)@w)) for k in e];l=LineString(p);x=l.intersection(SH[i].buffer(.05));gs=[g for g in (x.geoms if hasattr(x,'geoms') else [x]) if g.geom_type=='LineString'];g=max(gs,key=lambda g:g.length) if gs else None
        SG[i,e]=(0,1) if g is None or g.length>.985*l.length else tuple(sorted(l.project(Point(c))/l.length for c in (g.coords[0],g.coords[-1])))
    return SG[i,e]
def tab(i,q,e,w):
    a,b=[q[k] for k in e];s0,s1=seg(i,tuple(e));a,b=a+(b-a)*s0,a+(b-a)*s1;c=[q[k] for k in F[i] if k not in e][0];L=np.linalg.norm(b-a);u=(b-a)/L;m=np.array([-u[1],u[0]]);m=m if m@(c-a)<0 else -m;k=min(w*.95,L*.33)
    return Polygon([a+u*.25,b-u*.25,b-u*k+m*w,a+u*k+m*w])
grp=lambda i:2 if col[i] else 0
rg={}
for S in (spot,eye):
    S=set(S)
    while S:
        st=[S.pop()];k=st[0]
        while st:
            i=st.pop();rg[i]=k
            for e in [tuple(sorted((F[i][a],F[i][(a+1)%3]))) for a in range(3)]:
                for o in E[e]:
                    if o in S:S.discard(o);st.append(o)
alive={i for i in range(len(F)) if not SH[i].is_empty};left=set(alive);isl=[]
while left:
    s=max(left,key=lambda i:area(i)*rng.uniform(.4,1)+(200 if i in rg else 0));f=F[s];L=np.linalg.norm(V[f[1]]-V[f[0]]);pos={f[0]:np.zeros(2),f[1]:np.array([L,0.])};c,p=lay(s,pos,(f[0],f[1]));pos[c]=p
    I={s:pos};U=place(s,pos).buffer(.004);left.discard(s);T=[];bad=set()
    while True:
        cand=[]
        for i in I:
            for k in range(3):
                e=(F[i][k],F[i][(k+1)%3])
                for o in E[tuple(sorted(e))]:
                    if o in left and (o,i) not in bad and grp(o)==grp(s) and live(i,e)>.5:
                        c,p=lay(o,I[i],e);q={e[0]:I[i][e[0]],e[1]:I[i][e[1]],c:p};ctr=sum(q.values())/3
                        cand.append((np.linalg.norm(ctr-np.mean([sum(z.values())/3 for z in I.values()],axis=0))*rng.uniform(.8,1.2)+9*sum(1 for a in range(3) for z in E[tuple(sorted((F[o][a],F[o][(a+1)%3])))] if z in left)-(1000 if o in rg and rg.get(i)==rg[o] else 0),o,q,i))
        ok=False
        for _,o,q,i in sorted(cand,key=lambda t:t[0]):
            pl=place(o,q);good=len(I)<CAP and pl.buffer(-.06).intersection(U).area<.05
            if good:   # все остальные рёбра, замкнувшиеся внутри куска, должны вмещать клапан
                Un=unary_union([U,pl.buffer(.012)])
                for k in range(3):
                    e=tuple(sorted((F[o][k],F[o][(k+1)%3])))
                    for z in E[e]:
                        if z in I and z!=i and live(o,e)>.4:
                            if not any(tab(a,b,e,4.).buffer(-.2).intersection(Un).area<.05 for a,b in((o,q),(z,I[z]))):good=False
            if good:I[o]=q;U=Un;left.discard(o);T.append((i,o));ok=True;break
            bad.add((o,i))
        if not ok:break
    isl.append((I,T))
joined={frozenset(x) for _,T in isl for x in T};wh={i:n for n,(I,_) in enumerate(isl) for i in I}
occ=[unary_union([place(i,q).buffer(.02) for i,q in I.items()]) for I,_ in isl];tabs=[[] for _ in isl];lab=[[] for _ in isl];num=lost=0;low=[]
for e in sorted(E,key=lambda e:tuple(-V[list(e)].mean(0)[[2,1,0]])):
    x=[i for i in E[e] if i in alive]
    if len(E[e])==1 or len(x)==1:
        if len(E[e])==1 and live(x[0],e)>.5 if x else False:low.append((e,x[0]))
        continue
    if not x or frozenset(x) in joined:continue
    i,o=x
    if live(i,e)<.45:continue
    num+=1;done=False
    for w in(5.5,4.5,3.5,2.6):
        for a in sorted((i,o),key=lambda a:len(tabs[wh[a]])/len(isl[wh[a]][0])):
            n=wh[a];t=tab(a,isl[n][0][a],e,w)
            if t.buffer(-.15).intersection(occ[n]).area<.03:occ[n]=unary_union([occ[n],t]);tabs[n].append([list(map(list,t.exterior.coords)),num]);done=True;break
        if done:break
    lost+=not done
    for a in(i,o):
        q=isl[wh[a]][0][a];s0,s1=seg(a,tuple(e));m=q[e[0]]+(q[e[1]]-q[e[0]])*(s0+s1)/2;c=place(a,q).representative_point();c=np.array([c.x,c.y]);v=c-m;lab[wh[a]].append([num,list(map(float,m+v/np.linalg.norm(v)*2.6)),a])
for e,a in low:   # нижний край загибается под дно
    n=wh[a]
    for w in(8,6,4.5):
        t=tab(a,isl[n][0][a],e,w)
        if t.buffer(-.15).intersection(occ[n]).area<.03:occ[n]=unary_union([occ[n],t]);tabs[n].append([list(map(list,t.exterior.coords)),0]);break
    else:lost+=1
dead=[n for n in range(len(isl)) if not lab[n]]
for n in dead:alive-=set(isl[n][0])
for L in (isl,tabs,lab):L[:]=[x for n,x in enumerate(L) if n not in dead]
P=lambda g:[[list(map(list,p.exterior.coords)),[list(map(list,h.coords)) for h in p.interiors]] for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon']
sc=len(isl)+3*lost+sum(len(I)==1 for I,_ in isl)
print('SC',sc,'seed',sys.argv[1],'кусков',len(isl),'по граням',sorted((len(I) for I,_ in isl),reverse=True),'швов',num,'без клапана',lost)
out=[]
for n,(I,T) in enumerate(isl):
    fo=[]
    for a,b in T:
        q=I[a];k=[x for x in F[a] if x in F[b]];g=LineString([q[x] for x in k]).intersection(place(a,q).buffer(.05))
        for z in (g.geoms if hasattr(g,'geoms') else [g]):
            if z.geom_type=='LineString' and z.length>.5:fo.append([list(c) for c in z.coords])
    out.append({'g':grp(next(iter(I))),'faces':[[i,P(place(i,q))] for i,q in I.items()],'tabs':tabs[n],'fold':fo,'lab':lab[n]})
S3=[]
for i in alive:
    o,u,w=loc(i);S3.append([i,[[(o+u*x+w*y).tolist() for x,y in p.exterior.coords[:-1]] for p in (SH[i].geoms if hasattr(SH[i],'geoms') else [SH[i]])]])
json.dump({'net':out,'S3':S3},open('net.json','w'))
