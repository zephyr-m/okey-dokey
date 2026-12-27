import os,bpy,sys,math,json,numpy as np
from mathutils import Vector
out,W,H,SP,V=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;C=sc.collection
lin=lambda h:tuple(((c/255+.055)/1.055)**2.4 if c/255>.04045 else c/255/12.92 for c in bytes.fromhex(h.strip('#')))+(1,)
def mat(n,c,r=.5,m=0,e=0):
    x=bpy.data.materials.new(n);x.use_nodes=True;b=x.node_tree.nodes['Principled BSDF'].inputs;b['Base Color'].default_value=lin(c);b['Roughness'].default_value=r;b['Metallic'].default_value=m
    if e:b['Emission Color'].default_value=lin(c);b['Emission Strength'].default_value=e
    return x
def root(x,y,z=0,r=0,s=1,rx=0):e=bpy.data.objects.new('root',None);C.objects.link(e);e.location=(x,y,z);e.rotation_euler=(math.radians(rx),0,math.radians(r));e.scale=(s,s,s);return e
def add(f,R):
    with bpy.data.libraries.load(f'/home/claude/ce-site/b2/{f}.blend') as (a,b):b.objects=a.objects
    for o in b.objects:
        if o.type in('CAMERA','LIGHT') or o.name.startswith('floor'):continue
        C.objects.link(o)
        if o.parent is None:o.parent=R
def rg(R):
    bd=mat('rb','#efeae0',.55);dk=mat('rs','#1c1d1e',.35);st=mat('rst','#4a4b4c',.6);cy=mat('rc','#2492a8',.45);w=mat('rw','#f3efe6',.5,0,.6)
    def bx(x,y,z,a,b,c,m,rad,seg=8):
        bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(a,b,c);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.location=(x,y,z);o.data.materials.append(m);o.parent=R
        if rad:
            import bmesh;bm=bmesh.new();bm.from_mesh(o.data);es=[e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co).normalized().y)>.9];bmesh.ops.bevel(bm,geom=es,offset=rad,segments=seg,affect='EDGES',profile=.5);bm.to_mesh(o.data);bm.free()
        q=o.modifiers.new('b','BEVEL');q.width=min(1.6,b*.3);q.segments=4;q.limit_method='ANGLE';q.angle_limit=.9
        for p in o.data.polygons:p.use_smooth=True
        o.modifiers.new('w','WEIGHTED_NORMAL');return o
    bx(0,0,45.5,56,13.5,91,bd,8);bx(0,-6.6,55.5,45,1.2,59,dk,5);bx(0,-6.75,19.6,56.1,.4,2.6,st,0)
    for x,m in((-17,st),(-5,st),(16.5,cy)):
        bpy.ops.mesh.primitive_cylinder_add(radius=4.7,depth=3,vertices=64,location=(x,-7,9.4),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(m);o.parent=R;q=o.modifiers.new('b','BEVEL');q.width=.7;q.segments=3
        for p in o.data.polygons:p.use_smooth=True
        o.modifiers.new('w','WEIGHTED_NORMAL')
    for tx,z,s,fn in(('ReinGame',58,7.6,'g6'),('начать\u00a0игру',51,3.5,'c4')):
        cu=bpy.data.curves.new('t','FONT');cu.body=tx;cu.size=s;cu.align_x='CENTER';cu.font=bpy.data.fonts.load(f'/home/claude/ce-site/{fn}.ttf');o=bpy.data.objects.new('t',cu);cu.materials.append(w);C.objects.link(o);o.parent=R;o.location=(0,-7.35,z);o.rotation_euler=(math.pi/2,0,0)
def tal(R):
    G='/home/claude/ce-site/tx/landing/geo/ready';j=json.load(open(G+'.json'));d=np.fromfile(G+'.bin','f4')
    P=dict(graphite=('#3b4047',.4,.6),trim=('#a9b0b8',.24,.95),dark=('#121316',.5,.1),ball=('#00b9d8',.25,0),ink0=('#8f969d',.4,.6),ink1=('#bcc2c8',.35,.6),ink2=('#eceff1',.35,.3),rope=('#08080a',.6,0),calm=('#3f454d',.4,.6),pad=('#0c0d0e',.7,0),tendon=('#b4bbc2',.3,.9))
    for k,(o,n) in j['parts'].items():
        o//=4;p=d[o:o+n*3].reshape(-1,3);q=d[o+n*3:o+n*6].reshape(-1,3);p=np.stack([p[:,0],-p[:,2],p[:,1]],1);q=np.stack([q[:,0],-q[:,2],q[:,1]],1)
        a=np.linalg.norm(np.cross(p[1::3]-p[::3],p[2::3]-p[::3]),axis=1)>1e-9;kk=np.repeat(a,3);p,q=p[kk],q[kk];N=len(p);me=bpy.data.meshes.new(k)
        me.vertices.add(N);me.vertices.foreach_set('co',p.astype('f4').ravel());me.loops.add(N);me.loops.foreach_set('vertex_index',np.arange(N,dtype='i4'));me.polygons.add(N//3);me.polygons.foreach_set('loop_start',np.arange(0,N,3,dtype='i4'));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(N//3,bool));me.normals_split_custom_set_from_vertices(q.astype('f4').tolist())
        ob=bpy.data.objects.new(k,me);me.materials.append(mat(k,*P.get(k,('#888888',.5,0))));C.objects.link(ob);ob.parent=R

BG='#e9dfcd'
def tex(f,r=.5):
    m=bpy.data.materials.new(f);m.use_nodes=True;n=m.node_tree;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f);b=n.nodes['Principled BSDF'];n.links.new(t.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=r;return m
PW,PH=105.,148.;PA=mat('pap','#fbf8f0',.8)
def rc(x,y,flat=()):return x,y
def leaf(R,f,side,z,th,curl,paper=True):   # половина разворота: лист с изгибом у корешка
    n,k=60,2;V=[];F=[];UV=[]
    def zz(u):return z+curl*(1-math.exp(-u*9))*math.exp(-u*1.5)*1.9
    for j in range(k):
        for i in range(n+1):
            u=i/n;x=side*u*PW;V.append((x,(j-.5)*PH,zz(u)))
    for i in range(n):
        q=[i,i+1,n+1+i+1,n+1+i];F.append(q if side>0 else q[::-1])
    me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);
    while me.uv_layers:me.uv_layers.remove(me.uv_layers[0])
    uv=me.uv_layers.new()
    for l in me.loops:
        i=l.vertex_index%(n+1);j=l.vertex_index//(n+1);u=i/n;uv.data[l.index].uv=(u if side>0 else 1-u,j)
    for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new('l',me);me.materials.append(tex(f));C.objects.link(o);o.parent=R
    for s in range(1,int(th/.35)+1):   # край стопки
        q=o.copy();q.data=me.copy();q.data.materials.clear();q.data.materials.append(PA);q.location=(-side*.22*0+side*.35*(s%3),0,-s*.35);C.objects.link(q);q.parent=R
def book(R,f,t=2.6):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(PW,PH,t);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    import bmesh;bm=bmesh.new();bm.from_mesh(o.data);es=[e for e in bm.edges if abs((e.verts[0].co-e.verts[1].co).normalized().z)>.9 and e.verts[0].co.x>0];bmesh.ops.bevel(bm,geom=es,offset=4,segments=10,affect='EDGES',profile=.5);bm.to_mesh(o.data);bm.free()
    o.location=(0,0,t/2);o.data.materials.append(PA);o.parent=R
    for dz,file in((t+.12,f),(-.0,None)):
        q=o.copy();q.data=o.data.copy();q.scale=(1,1,.14/t);q.location=(0,0,dz+.07);C.objects.link(q);q.parent=R;q.data.materials.clear();q.data.materials.append(tex(f,.42) if file else mat('yb','#ffc31c',.5))
        if file:
            uv=q.data.uv_layers.new() if not q.data.uv_layers else q.data.uv_layers[0]
            for l in q.data.loops:c=q.data.vertices[l.vertex_index].co;uv.data[l.index].uv=(c.x/PW+.5,c.y/PH+.5)

G='/home/claude/kniga/pg/';X='/home/claude/korobka/tx/'
W_,D_,H_=160.,136.,98.
BG=os.environ.get('BGC','#ffc31c')
def kraft(tex=None,dark=1.0):
    m=bpy.data.materials.new('kr');m.use_nodes=True;n=m.node_tree;L=n.links;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.86
    tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,1.6,.16);L.new(tc.outputs['Object'],mp.inputs['Vector'])
    t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.1;t.inputs['Detail'].default_value=9;L.new(mp.outputs[0],t.inputs['Vector'])
    r=n.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=lin('#bd9058');r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=lin('#d3aa74');L.new(t.outputs['Fac'],r.inputs['Fac']);out=r.outputs['Color']
    if tex:
        i=n.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(X+tex+'.png');i.extension='CLIP';x=n.nodes.new('ShaderNodeMixRGB');L.new(i.outputs['Alpha'],x.inputs[0]);L.new(out,x.inputs[1]);L.new(i.outputs['Color'],x.inputs[2]);out=x.outputs[0]
    L.new(out,b.inputs['Base Color']);return m
IN=None
def panel(R,w,h,loc,rot,tex=None,tin=None,holes=(),t=1.6,r=0):   # лист в плоскости XY, лицо смотрит в +Z
    cu=bpy.data.curves.new('p','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=t/2;cu.bevel_depth=.25;cu.bevel_resolution=1
    def sp(P):
        s=cu.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
        for p,(x,y) in zip(s.points,P):p.co=(x,y,0,1)
    if r:sp([(sx*(w/2-r)+r*math.cos(a),sy*(h/2-r)+r*math.sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for a in[math.radians(a0+i*9) for i in range(11)]])
    else:sp([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)])
    for cx,cy,rx,ry in holes:sp([(cx+rx*math.cos(a),cy+ry*math.sin(a)) for a in np.linspace(0,-2*math.pi,49)[:-1]])
    o=bpy.data.objects.new('p',cu);C.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    me.materials.clear();me.materials.append(kraft(tex));me.materials.append(kraft(tin));
    while me.uv_layers:me.uv_layers.remove(me.uv_layers[0])
    uv=me.uv_layers.new()
    for p in me.polygons:
        back=p.normal.z<-.3;p.material_index=1 if back else 0
        for l in p.loop_indices:
            c=me.vertices[me.loops[l].vertex_index].co;u=c.x/w+.5;uv.data[l].uv=((1-u) if back else u,(c.y/h+.5))
    o=bpy.data.objects.new('p',me);C.objects.link(o);o.parent=R;o.location=loc;o.rotation_euler=rot;return o
pi=math.pi
EH=[(-18.4,37.6-H_/2,9,11),(18.6,37.6-H_/2,9,11)]
def walls(R,openlid=None):
    panel(R,W_,H_,(0,-D_/2,H_/2),(pi/2,0,0),'front',None,EH);panel(R,W_,H_,(0,D_/2,H_/2),(pi/2,0,pi),'back')
    panel(R,D_,H_,(W_/2,0,H_/2),(pi/2,0,pi/2),'right');panel(R,D_,H_,(-W_/2,0,H_/2),(pi/2,0,-pi/2),'left');panel(R,W_,D_,(0,0,1),(pi,0,0))
    a=openlid or 0
    h=bpy.data.objects.new('h',None);C.objects.link(h);h.parent=R;h.location=(0,D_/2,H_+.9);h.rotation_euler=(-math.radians(a),0,0)   # петля сзади
    panel(h,W_+1,D_+1,(0,-D_/2,0),(0,0,0),'lid','lidin')
    if a:
        panel(h,W_-4,34,(0,-D_-.6,-17),(pi/2-.12,0,0),r=9)
        for s in(1,-1):panel(h,D_-22,20,(s*(W_/2-.4),-D_/2,-9),(pi/2,0,s*(pi/2)),r=7)
def disc(R,x,y,z,rx,rz,m):
    n=48;me=bpy.data.meshes.new('d');me.from_pydata([(x+rx*math.cos(2*pi*i/n),y,z+rz*math.sin(2*pi*i/n)) for i in range(n)],[],[list(range(n))]);me.materials.append(m);o=bpy.data.objects.new('d',me);C.objects.link(o);o.parent=R
def cable(R):
    m=mat('cb','#f3efe6',.5);me_=mat('cm','#c9cdd2',.25,.9)
    P=[]
    for i in range(0,361*3,10):
        a=math.radians(i);k=i/1080;P.append(((30+3.2*math.sin(k*9))*math.cos(a),(23+2.6*math.cos(k*7))*math.sin(a),2.2+3.6*k+1.2*math.sin(a*2+k*4)))
    e0=P[0];e1=P[-1];P=[(30,-34,2.2),(31,-18,2.2)]+P+[(33,14,3.2),(44,26,2.2),(60,30,2.2)]
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=2.05;cu.bevel_resolution=8;s=cu.splines.new('NURBS');s.points.add(len(P)-1);s.order_u=4;s.use_endpoint_u=True
    for q,p in zip(s.points,P):q.co=(*p,1)
    o=bpy.data.objects.new('c',cu);cu.materials.append(m);C.objects.link(o);o.parent=R
    for (x,y,r) in((30,-45,0),(73,30.4,90)):
        for w,l,h,off,mm in((11,22,6.4,0,m),(8.4,7.5,2.6,-14.5,me_)):
            bpy.ops.mesh.primitive_cube_add(size=1);q=bpy.context.object;q.scale=(w,l,h);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=q.modifiers.new('b','BEVEL');b.width=h*.42;b.segments=5;q.data.materials.append(mm);q.parent=R;a=math.radians(r);q.location=(x-math.sin(a)*off*1,y+math.cos(a)*off,3.3);q.rotation_euler=(0,0,a)
            for p in q.data.polygons:p.use_smooth=True
def pen(R):
    for r,l,z,m in((5.5,82,0,mat('pw','#f3f1ec',.4)),(5.6,14,45,mat('pk','#1b1b1d',.5)),(5.75,1.6,37,mat('pc','#35d3ea',.4)),(4.4,16,-48,mat('pk2','#1b1b1d',.5)),(1.8,9,-59,mat('pk3','#1b1b1d',.5))):
        bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=l,vertices=64);o=bpy.context.object;o.rotation_euler=(0,pi/2,0);o.location=(z,0,5.8);o.parent=R;o.data.materials.append(m);b=o.modifiers.new('b','BEVEL');b.width=min(.8,r*.3);b.segments=3;b.limit_method='ANGLE'
        for p in o.data.polygons:p.use_smooth=True
CYE=mat('cye','#35d3ea',.4,0,.75);BK=mat('bk','#131417',.35)
if V=='closed':
    R=root(0,0,0,-27);walls(R)
    disc(R,0,-D_/2+6,37,66,34,BK)
    for x in(-18.4,18.6):disc(R,x,-D_/2+5.6,37.6,8.4,10.4,CYE)
    cam,tgt,ln,sh=(-40,-760,300),(0,0,46),96,(0,0)
if V=='front':
    R=root(66,92,0,-24);walls(R);disc(R,0,-D_/2+6,37,66,34,BK)
    for x in(-18.4,18.6):disc(R,x,-D_/2+5.6,37.6,8.4,10.4,CYE)
    add('kor',root(-86,-58,0,-2,1));book(root(76,-92,0,-14),G+'1.png')
    cam,tgt,ln,sh=(-30,-800,400),(-2,0,40),80,(0,0)
if V=='kit':
    R=root(14,96,0,-9);walls(R,106);panel(R,W_-5,D_-5,(0,0,2.4),(0,0,0))
    add('kor',root(-74,-84,0,6,1));book(root(92,-92,0,-10),G+'1.png');cable(root(-62,-232,0,-4))
    cam,tgt,ln,sh=(10,-720,800),(6,-10,66),57,(0,0)
if V=='open':
    R=root(-54,40,0,-16);walls(R,104)
    k=root(0,-3.6,2.8,0);k.parent=R;add('kor',k)
    for o in list(bpy.data.objects):
        if o.parent==k and o.type=='EMPTY':print('E',o.name,tuple(o.location),tuple(o.rotation_euler),tuple(o.scale));o.location=(0,0,0);o.rotation_euler=(0,0,0)
    for o in list(bpy.data.objects):   # маркер лежит отдельно
        if o.type=='MESH' and o.name not in('p','d') and len(o.data.vertices) and o.parent and o.parent.parent==k:
            z=[v.co for v in o.data.vertices];mx=sum(v.x for v in z)/len(z);my=sum(v.y for v in z)/len(z);w=max(v.x for v in z)-min(v.x for v in z)
            if abs(mx)<1 and abs(my)<1 and w<13:o.hide_render=True
    panel(R,W_-5,D_-5,(0,0,2.4),(0,0,0))
    book(root(146,-46,0,-12),G+'1.png');pen(root(-112,-100,0,12));cable(root(-2,-124,0,0))
    cam,tgt,ln,sh=(30,-820,560),(20,14,74),62,(0,0)
pf=[(-3000,0),(560,0)]+[(560+420*math.sin(t*math.pi/48),420*(1-math.cos(t*math.pi/48))) for t in range(1,25)]+[(980,4000)]
g=bpy.data.meshes.new('f');g.from_pydata([(x,y,z) for y,z in pf for x in(-6000,6000)],[],[[2*i,2*i+1,2*i+3,2*i+2] for i in range(len(pf)-1)]);o=bpy.data.objects.new('f',g);g.materials.append(mat('fl',BG,.9));C.objects.link(o)
for p in g.polygons:p.use_smooth=True
def area(l,s,e,c,t=(40,0,60)):
    q=bpy.data.lights.new('l','AREA');q.size=s;q.energy=e;q.color=c;a=bpy.data.objects.new('l',q);a.location=l;a.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler();C.objects.link(a)
area((-520,-420,820),420,7.2e6,(1,.98,.95));area((760,-300,460),500,2.4e6,(.95,.98,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;B=w.node_tree.nodes['Background'].inputs;B[0].default_value=lin('#dff6f8') if V!='lab' else (1,.99,.97,1);B[1].default_value=.55
c=bpy.data.cameras.new('c');c.lens=ln;c.clip_end=60000;c.shift_x,c.shift_y=sh;co=bpy.data.objects.new('c',c);co.location=cam;co.rotation_euler=(Vector(tgt)-co.location).to_track_quat('-Z','Y').to_euler();C.objects.link(co);sc.camera=co
sc.render.engine='CYCLES';sc.cycles.samples=SP;sc.cycles.use_denoising=True;sc.view_settings.view_transform='Standard';sc.view_settings.exposure=-.1;sc.render.resolution_x,sc.render.resolution_y=W,H;sc.render.filepath=out;bpy.ops.render.render(write_still=True)
