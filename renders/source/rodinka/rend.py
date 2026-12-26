import sys,math,numpy as np,bpy
src=open('/home/claude/kuk/render.py').read()
a=src.index("mx,my=");exec(src[:src.index("import json,numpy")])
a=src.index('def cyl(p');b=src.index('return o',src.index('shade_smooth',a));BOT=None;exec(src[a:b+8])
from fit import load
Z=np.load('/home/claude/boxk/mole/uni.npz')
OR=mat('or','#19bfdc',.55);BC=mat('bc','#2f63c4',.4);DK=mat('dk','#1b1d20',.5);DB=mat('db','#22577a',.5);AL=mat('al','#c9ced3',.35,.8);BL=mat('bl','#2f7fe0',.45);GR=mat('gr','#1d7a56',.5);PL=mat('pl','#f6a910',.33);VZ=mat('vz','#121317',.3);HXM=mat('hx','#2a2c30',.35,.9)
def mo(n,v,t,m,par,sm=.5):
    o=obj(n,[tuple(map(float,p)) for p in v],[list(map(int,q)) for q in t],[m],None,par)
    bpy.context.view_layer.objects.active=o;o.select_set(True)
    if sm:
        import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.003);bm.to_mesh(o.data);bm.free();bpy.ops.object.shade_smooth_by_angle(angle=sm)
    o.select_set(False);return o
def stl(n,m,par,dz=0,dy=0):
    T=load(n);v=T.reshape(-1,3)+np.array([0,dy,dz]);return mo(n,v,np.arange(len(v)).reshape(-1,3),m,par,.6)
def emp(x,y,r,z=0):e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=(x,y,z);e.rotation_euler=(0,0,math.radians(r));return e
CM={'аккумулятор':BC,'мотор П':AL,'мотор Л':AL,'ESP32':DK,'драйвер А':DB,'драйвер Б':DB,'серва':BL,'зарядка':GR}
def inn(par,dz=0,sk=()):
    for k,m in CM.items():
        if k not in sk:v=Z['v_'+k].copy();v[:,2]+=dz;mo(k,v,Z['t_'+k],m,par)
def core(par):mo('U',Z['v_U'],Z['t_U'],OR,par,.45)
def wheel(par,s,dx=0):
    for n,m in(('tyre',DK),('rim',DK)):
        T=load(n).reshape(-1,3).copy()
        if s<0:T[:,0]*=-1
        T+=np.array([s*(51.2+dx),11,24]);i=np.arange(len(T)).reshape(-1,3);mo(n,T,i[:,::-1] if s<0 else i,m,par,.6)
def shell(par,dz=0,dy=0,fz=0):
    for n in('elytra_left','elytra_right'):stl(n,PL,par,dz)
    for i in range(1,6):
        for s in'lr':stl(f'spot_{s}{i}',VZ,par,dz)
    stl('visor',VZ,par,fz,dy)
    for e in('eye_l','eye_r'):stl(e,CY,par,fz,dy)
exec(open('/home/claude/boxk/mole/scene.py').read())
