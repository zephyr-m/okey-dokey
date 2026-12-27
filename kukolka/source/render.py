import bpy,math,sys,json,numpy as np
CAD='../../cad/'
from mathutils import Vector,Matrix
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;C=sc.collection
def lin(h):h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255)/12.92 if int(h[i:i+2],16)/255<=.04045 else ((int(h[i:i+2],16)/255+.055)/1.055)**2.4) for i in(0,2,4))+(1,)
def mat(n,h,r=.75,m=0,e=0):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=lin(h);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if e:b.inputs['Emission Color'].default_value=lin(h);b.inputs['Emission Strength'].default_value=e
    return x
Y=mat('y','#f7b21a');K=mat('k','#1b1b1d',.6);E=mat('edge','#ffd980',.8);CY=mat('cy','#35d3ea',.5,0,.35);W=mat('w','#f3f1ec',.4);S=mat('s','#d9dcdf',.3,.8);BG=mat('bg','#efe5d6',.95)
def obj(n,v,f,ms,mi=None,par=None):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);[me.materials.append(m) for m in ms]
    if mi:me.polygons.foreach_set('material_index',mi)
    me.update();o=bpy.data.objects.new(n,me);C.objects.link(o);o.parent=par;return o

J=json.load(open('./mesh.json'));VV=np.array(J['V']);FF=J['F'];J['F3']=json.load(open('./net.json'))['S3']
BOT=bpy.data.objects.new('bot',None);C.objects.link(BOT)
E2=mat('e2','#55555b',.7);E3=mat('e3','#ffe3a6',.8);E4=mat('e4','#b8f2fa',.7);IN=mat('in','#26221c',.9)
def mt(i):return (CY,E4) if i in J['eye'] else (K,E2) if J['col'][i] or i in J['spot'] else (Y,E3)
def inset(P,k):   # отступ внутрь для светлого сгиба
    I=[]
    for i,p in enumerate(P):
        a=(P[i-1]-p).normalized();d=(P[(i+1)%len(P)]-p).normalized();I.append(p+(a+d)*(k/max(.25,a.cross(d).length)))
    return I
for i,ps in J['F3']:
    m,e=mt(i);t=[Vector(VV[k]) for k in FF[i]];n=(t[1]-t[0]).cross(t[2]-t[0]).normalized()
    for p in ps:
        P=[Vector(q) for q in p];tri=len(P)==3
        o=obj('b',[tuple(q) for q in P],[list(range(len(P)))],[e if tri else m],None,BOT);w=o.modifiers.new('s','SOLIDIFY');w.thickness=.6;w.offset=0
        if tri:obj('fc',[tuple(q+n*.42) for q in inset(P,.38)],[[0,1,2]],[m],None,BOT)
def cyl(p,r,h,m,ax='X',seg=48,par=BOT,sm=True):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=seg,location=p,rotation=(0,math.pi/2,0) if ax=='X' else (0,0,0));o=bpy.context.object;o.data.materials.append(m);o.parent=par
    b=o.modifiers.new('b','BEVEL');b.width=min(1.4,h*.2,r*.2);b.segments=3;b.limit_method='ANGLE'
    if sm:
        bpy.ops.object.shade_smooth_by_angle(angle=.6)
    return o
def stl(f,m,par,s):   # колесо Коровки: шина, обод и голубое кольцо
    b=open(CAD+f+'.stl','rb').read();n=int.from_bytes(b[80:84],'little');v=np.frombuffer(b,dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')],count=n,offset=84)['v'].reshape(-1,3).astype(float)
    u,k=np.unique(v.round(4),axis=0,return_inverse=True);k=k.reshape(-1,3);k=k[(k[:,0]!=k[:,1])&(k[:,1]!=k[:,2])&(k[:,0]!=k[:,2])];u=u*[s,s,1]+[s*51.2,25.4,24]
    o=obj(f,u.tolist(),k.tolist(),[m],None,par);bpy.context.view_layer.objects.active=o;o.select_set(True);bpy.ops.object.shade_smooth_by_angle(angle=.5);o.select_set(False)
RM=mat('rm','#2b2c30',.42);TY=mat('ty','#161618',.8);RI=mat('ri','#22c3dd',.4,0,.25)
def wheels(par):
    for s in(1,-1):stl('tyre',TY,par,s);stl('rim',RM,par,s);stl('ring',RI,par,s)
wheels(BOT)
# маркер в гранёной «руке»
mx,my=-37.8,-46
def ring(z0,z1,ro,ri,m,n=6):
    vs=[];fs=[]
    for z in(z0,z1):
        for rr in(ro,ri):vs+=[(mx+rr*math.cos(2*math.pi*i/n+.5),my+rr*math.sin(2*math.pi*i/n+.5),z) for i in range(n)]
    for i in range(n):
        j=(i+1)%n;fs+=[[i,j,2*n+j,2*n+i],[n+j,n+i,3*n+i,3*n+j],[2*n+i,2*n+j,3*n+j,3*n+i],[j,i,n+i,n+j]]
    o=obj('ring',vs,fs,[K],None,BOT);b=o.modifiers.new('b','BEVEL');b.width=.4;return o

sys.path.insert(0,'.')
import plates as PP
from shapely.geometry import Polygon as PG
from mathutils.geometry import tessellate_polygon
KR=mat('kr','#c99f68',.95);KE=mat('ke','#a97f4b',.95);WH=mat('wh','#f1ece1',.8);BL=mat('bl','#2f6fd0',.45);GR=mat('gr','#1d7a56',.5);DB=mat('db','#22577a',.5);AL=mat('al','#c9ced3',.35,.8);BC=mat('bc','#2f63c4',.4);DK=mat('dk','#1b1d20',.5)
def plate(g,ax,o,par,t=3,m=KR,me=KE):
    f={'z':lambda a,b,z:(a,b,z),'x':lambda a,b,z:(z,a,b),'y':lambda a,b,z:(a,z,b)}[ax]
    R=[list(r.coords)[:-1] for r in [g.exterior]+list(g.interiors)];P=[p for r in R for p in r];n=len(P);T=tessellate_polygon([[Vector((*p,0)) for p in r] for r in R])
    v=[f(*p,o) for p in P]+[f(*p,o+t) for p in P];fs=[list(q) for q in T]+[[i+n for i in q][::-1] for q in T];mi=[0]*len(fs);k=0
    for r in R:
        for i in range(len(r)):j=(i+1)%len(r);fs.append([k+i,k+j,k+j+n,k+i+n]);mi.append(1)
        k+=len(r)
    ob=obj('pl',v,fs,[m,me],mi,par);import bmesh;bm=bmesh.new();bm.from_mesh(ob.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(ob.data);bm.free();return ob
def bx(x0,x1,y0,y1,z0,z1,m,par):return plate(PG([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]),'z',z0,par,z1-z0,m,m)
def tube(w,z0,z1,m,par,slit=None):
    X,Y0,h=PP.TB['x'],PP.TB['y'],w/2;t=.45
    bx(X-h-t,X-h,Y0-h-t,Y0+h+t,z0,z1,m,par);bx(X-h,X+h,Y0-h-t,Y0-h,z0,z1,m,par);bx(X-h,X+h,Y0+h,Y0+h+t,z0,z1,m,par)
    if slit:bx(X+h,X+h+t,Y0-h-t,slit[0],z0,z1,m,par);bx(X+h,X+h+t,slit[1],Y0+h+t,z0,z1,m,par);bx(X+h,X+h+t,slit[0],slit[1],z0,slit[2],m,par)
    else:bx(X+h,X+h+t,Y0-h-t,Y0+h+t,z0,z1,m,par)
def guts(par,ml):
    for k,(g,ax,o) in PP.PL.items():plate(g,ax,o,par)
    B=PP.TB;tube(B['out'],*B['oz'],K,par,B['slit']);tube(B['inn'],B['iz'][0]+ml,B['iz'][1]+ml,WH,par)
    a,b,c,d=B['block'];bx(-31.6,-25.7,a,b,c+ml,d+ml,KR,par)
    m0=ml;cyl((mx,my,62+m0),5.5,82,W,'Z',par=par);cyl((mx,my,106+m0),5.6,14,K,'Z',par=par);cyl((mx,my,97+m0),5.75,1.6,CY,'Z',par=par);cyl((mx,my,14+m0),4.4,16,K,'Z',par=par);cyl((mx,my,3.4+m0),1.8,6.8,K,'Z',par=par)
    cyl((4,-45,6),8,6,KR,'Z',par=par);cyl((4,-45,1.6),4.5,2.8,S,'Z',par=par)
def elec(par,ml):
    bx(-16.8,3.8,-27.7,49.3,12,16,DK,par);o=cyl((-6.5,10.8,22),9.2,65,BC,'X',par=par);o.rotation_euler=(math.pi/2,0,0)
    for s in(1,-1):
        cyl((s*29,19.3,29.1),14,19,AL,par=par);bx(*sorted((s*20,s*36)),1.9,7.4,22,37,BL,par)
        plate(PG([(y+14.4,z) for y,z in((5,29.1),(6,12.6),(-8,12.6),(-9,20),(12,45.7),(19,45.7),(19,38))]),'x',37.7 if s>0 else -38.5,par,.8,AL,AL)
    bx(-17,5.7,-41.6,-29.4,18.2,40.9,BL,par);bx(-12.7,-10.2,-41.6,-29.4,13.4,45.7,BL,par);cyl((-19,-35.5,24.1),5.9,4,WH,par=par)
    an=math.radians(0 if ml==0 else 24);py,pz=-35.5-8*math.cos(an),24.1+8*math.sin(an)
    for q in(0,.33,.66,1):cyl((-24.4,-35.5+(py+35.5)*q,24.1+(pz-24.1)*q),3-1*q,1.2,WH,par=par)
    cyl((-26.8,py,pz),1,5.6,AL,par=par)
    bx(-26.5,26.5,11.8,40.2,51,52.6,DK,par);bx(2,20,17.8,33.8,52.6,55.6,AL,par)
    for y in(13.3,38.8):bx(-19,19,y-1.2,y+1.2,52.6,60,K,par)
    bx(-27,8,-28.5,3.3,51,52.6,DB,par);bx(-19,1,-16,-9,52.6,57,DK,par);bx(1.5,7.5,-20,-5,52.6,60,WH,par)
    bx(5.5,38,-18.4,-16.8,14,46,DB,par);bx(12,30,-22.5,-18.4,25,32,DK,par)
    bx(4.3,21.7,25.5,50.5,14.4,16,GR,par);bx(8.5,17.5,46,52.6,16,19.2,AL,par)
guts(BOT,0)
SK=bpy.data.objects.new('sk',None);C.objects.link(SK);BO2=BOT;guts(SK,3.2);elec(SK,3.2)
SK.rotation_euler=(0,0,math.radians(float(sys.argv[6])));SK.location=(-66,-6,3 if 0 else 0)
wheels(SK)
BOT.rotation_euler=(0,0,math.radians(float(sys.argv[3])));BOT.location=(78,-10,0)

g=obj('floor',[(-2000,-2000,0),(2000,-2000,0),(2000,2000,0),(-2000,2000,0)],[[0,1,2,3]],[BG])
def area(loc,size,e,col,t=(0,20,20)):
    l=bpy.data.lights.new('l','AREA');l.size=size;l.energy=e;l.color=col;o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler();C.objects.link(o)
area((-320,-180,420),190,4.2e6,(1,.96,.9));area((380,-160,200),260,9e5,(.92,.95,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.97,.92,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
c=bpy.data.cameras.new('c');c.lens=56;c.clip_end=9000;co=bpy.data.objects.new('c',c);co.location=(-10,-430,330);co.rotation_euler=(Vector((4,-8,38))-co.location).to_track_quat('-Z','Y').to_euler();C.objects.link(co);sc.camera=co
sc.render.engine='CYCLES';sc.cycles.samples=int(sys.argv[2]);sc.cycles.use_denoising=True;sc.view_settings.view_transform='Standard';sc.view_settings.exposure=float(sys.argv[4])
sc.render.resolution_x=1320;sc.render.resolution_y=1100;sc.render.resolution_percentage=int(sys.argv[5]);sc.render.filepath=__import__('os').path.abspath(sys.argv[1]);bpy.ops.render.render(write_still=True)
