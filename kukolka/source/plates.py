# пластины из гофрокартона 3 мм и пеналы. Ключ: (контур shapely, плоскость, смещение)
import json,math,numpy as np
from shapely.geometry import Polygon,box,Point
from shapely import affinity
J=json.load(open('mesh.json'));V=np.array(J['V']);n0=J['n0'];R=lambda x0,x1,y0,y1:box(x0,y0,x1,y1);C=lambda x,y,d:Point(x,y).buffer(d/2,24)
base=Polygon(V[n0:,:2]).buffer(-1.2,join_style=2)
AX=25.4   # ось колёс
floor=base.difference(R(41.5,99,AX-29.5,AX+29.5)).difference(R(-99,-41.5,AX-29.5,AX+29.5)).union(R(-47.3,-28,-55.5,-28))
WB=[(AX-22,AX-13),(AX+5,AX+13)];WT=[(AX-10,AX-2),(AX+5,AX+13)]   # шипы стенок снизу и сверху
for a,b in WB:
    for s in(1,-1):floor=floor.difference(R(*sorted((s*38.5,s*42)),a-.1,b+.1))
floor=floor.difference(R(-37.8-7.05,-37.8+7.05,-46-7.05,-46+7.05)).difference(R(-10.2,-7.2,-42.1,-32.9)).difference(R(9.9,18.1,-16.7,-13.7)).difference(R(26.9,35.1,-16.7,-13.7)).difference(R(15.2,28.8,-38.3,-29.7))
shelf=R(-41.5,41.5,AX-14,AX+15).union(R(-31,8,-31,AX-14)).union(R(-16,-2,-35.5,-31))
for a,b in WT:
    for s in(1,-1):shelf=shelf.difference(R(*sorted((s*38.5,s*42)),a-.1,b+.1))
shelf=shelf.difference(R(-10.2,-7.2,-33.6,-27.9)).difference(R(-8,8,AX-1,AX+8)).difference(R(-18,-6,-12,-5))
wall=R(AX-24,AX+15,12,47)
for a,b in WB:wall=wall.union(R(a,b,9,12))
for a,b in WT:wall=wall.union(R(a,b,47,50))
wall=wall.difference(C(AX,24,10.6)).difference(C(AX+5.12,42.55,3.2)).difference(C(AX-17.38,15.73,3.2))
brk=R(-45,-27.2,12,47).union(R(-42,-33,9,12)).union(R(-33.5,-28,47,50)).difference(R(-41.9,-29.1,17.9,41.2)).difference(C(-35.5,15.55,1.6)).difference(C(-35.5,43.55,1.6))
part=R(6,38,12,46.8).union(R(10,18,9,12)).union(R(27,35,9,12))
PL={'Дно':(floor,'z',9),'Полка':(shelf,'z',47),'Стенка П':(wall,'x',38.5),'Стенка Л':(wall,'x',-41.5),'Скоба сервы':(brk,'x',-10.2),'Перегородка':(part,'y',-16.7)}
TB=dict(x=-37.8,y=-46,out=13.4,oz=(9,48),inn=11.7,iz=(12,54),slit=(-45.5,-40.6,25),block=(-45,-41.1,25.6,33.6))
if __name__=='__main__':
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    B=BVHTree.FromPolygons([tuple(v) for v in V],J['F'])
    for k,(g,ax,o) in PL.items():
        m=9
        for (a,b) in g.exterior.coords:
            for t in(o,o+3):
                p={'z':(a,b,t),'x':(t,a,b),'y':(a,t,b)}[ax]
                if k=='Дно' and b<-28 and a<-27:continue
                if p[2]<9.6:continue
                c,n,i,d=B.find_nearest(Vector(p));T=V[J['F'][i]];nn=np.cross(T[1]-T[0],T[2]-T[0]);d=d*(1 if (np.array(p)-np.array(c))@nn<0 else -1)
                if d<m:m=d;w=p
        print(k,g.geom_type,'зазор до оболочки %.1f'%m,np.round(w,1))
