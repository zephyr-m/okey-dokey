import json,numpy as np,bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
J=json.load(open('mesh.json'));V=np.array(J['V']);F=J['F'];B=BVHTree.FromPolygons([tuple(v) for v in V],F)
def gap(p):  # + внутри, - снаружи
    c,n,i,d=B.find_nearest(Vector(p));t=V[F[i]];nn=np.cross(t[1]-t[0],t[2]-t[0]);return d*(1 if (np.array(p)-np.array(c))@nn<0 else -1)
box={ # x0,x1,y0,y1,z0,z1
'аккумулятор':(-16.8,3.8,-26.7,50.3,12,28),'мотор П':(19.5,38.5,-9.2,18.9,15,43.2),'мотор Л':(-38.5,-19.5,-9.2,18.9,15,43.2),
'серва':(-17,5.7,-41.6,-29.4,18.2,40.9),'уши сервы':(-12.7,-7.2,-41.6,-29.4,13.4,45.7),'палец':(-29.6,-23.7,-45,-42,23,29),'кубик':(-31.8,-25.8,-46.5,-41,25.6,35.5),
'полка':(-38,38,2,32,47,50),'полка перед':(-31,8,-31,2,47,50),'ESP32':(-26.5,26.5,4,32.4,51,64),
'драйвер 1':(-27,8,-28.5,3.3,51,62),'драйвер 2':(5.5,40.5,-26,-16.7,14,46),'плата зарядки':(4.3,21.7,24.4,49.4,14.4,20),'выключатель':(15,29,-39,-29,12,27)}
for k,(a,b,c,d,e,f) in box.items():
    G=[(gap((x,y,z)),(x,y,z)) for x in(a,(a+b)/2,b) for y in(c,(c+d)/2,d) for z in(e,f)];print('%-14s %.1f'%(k,min(G)[0]),min(G)[1])
print('лицо у маркера:')
for z in range(10,70,5):
    h=B.ray_cast(Vector((-37.8,-120,z)),Vector((0,1,0)));print(z,h[0] and round(h[0].y,1),end=' | ')
print()
