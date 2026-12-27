MOL=mat('mol','#fff1d8',.5,0,.8)
s6=open('/home/claude/uni/s6.py').read();q=s6[:s6.index("PA=mat('pa'")];q=q.replace('ring(c,n,4.7,.8,VZ,.55,WG if kind else VZ)','stl("sign",VZ,P);ring(Vector([38.59489585367709, -33.95486834919572, 57.37489548355179]),Vector([0.5776709539358775, -0.5113435083253062, 0.6362578765503657]),4.7,.8,VZ,.55,MOL)');exec(q)
YB=mat('yb','#fbf7ee',.55);LID=mat('lid','#1d1a14',.5);PA=mat('pa','#fdfbf5',.8)
def img(f,w,h,mt):
    m=bpy.data.materials.new(f);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.6
    t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f);x=n.nodes.new('ShaderNodeMixRGB');x.inputs[1].default_value=lin('#1d1a14') if 0 else mt;n.links.new(t.outputs['Alpha'],x.inputs[0]);n.links.new(t.outputs['Color'],x.inputs[2]);n.links.new(x.outputs[0],b.inputs['Base Color'])
    return m
def dec(par,f,w,h,z,bg,flip=0):
    o=obj('dec',[(-w/2,-h/2,z),(w/2,-h/2,z),(w/2,h/2,z),(-w/2,h/2,z)],[[0,1,2,3]],[img(f,w,h,lin(bg))],None,par);u=o.data.uv_layers.new()
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):u.data[i].uv=c
# крышка и дно коробки, вид сверху
def slab(x,y,w,h,z,t,r,m,rad=3):
    o=card(x,y,w,h,z,r,m,rad,t);b=o.modifiers.new('b','BEVEL');b.width=1;b.segments=3;b.limit_method='ANGLE';return o.parent
P=slab(20,103,150,138,0,62,-7,YB,3);L=slab(20,103,154,142,62,14,-7,LID,3);dec(L,'/home/claude/boxk/lid.png',110,60,76.2,'#1d1a14')
B=slab(74,-62,76,104,0,3,9,PA,2);dec(B,'/home/claude/boxk/hi.png',62,40,3.1,'#fdfbf5')
bug((-44,-42,18),0,CY)
s2=src[src.index("g=obj('floor'"):];s2=s2.replace("(-10,-430,330)","(0,-330,640)").replace("Vector((4,-8,38))","Vector((6,24,20))").replace("c.lens=60","c.lens=62").replace('resolution_x=1320','resolution_x=1200').replace('resolution_y=1100','resolution_y=1500').replace('2000','8000').replace('4.2e6,(1,.96,.9)','2.5e6,(1,.985,.96)').replace('190,2.5e6','300,2.5e6').replace('9e5','1.3e6').replace('=.55','=.75');exec(s2)
