import os
M=os.environ['MODE']
dsrc=open('/home/claude/boxk/scene.py').read()
s6=open('/home/claude/uni/s6.py').read();q=s6[:s6.index("PA=mat('pa'")]
CAP=mat('cap','#f4f1ea',.45,0,.25);RED=mat('red','#e5432d',.4);BLU=mat('blu','#2b6fd6',.4);GRN=mat('grn','#2fa35a',.4);YF=mat('yf','#ffc31c',.9)
MZ=0;CO=K
q=q.replace("WG if kind else VZ)","CAP)\n    stl('sign',VZ,P)")
i=q.index("X,Y_=-37.8,-46;");j=q.index("return P",i)
q=q[:i]+"pen(P,-37.8,-46,MZ,CO);"+"\n    "+q[j:]
def pen(P,X,Y_,z,co):
    cyl((X,Y_,62+z),5.5,82,W,'Z',par=P);cyl((X,Y_,106+z),5.6,14,co,'Z',par=P);cyl((X,Y_,97+z),5.75,1.6,CY if co is K else co,'Z',par=P);cyl((X,Y_,14+z),4.4,16,co,'Z',par=P);cyl((X,Y_,5+z),1.8,9,co,'Z',par=P)
a=dsrc.index("def img(");b=dsrc.index("# крышка");q2=dsrc[a:b]
exec(q);exec(q2)
def lying(x,y,r,co):
    e=emp(x,y,0,5.8);e.rotation_euler=(math.pi/2,0,math.radians(r));pen(e,0,0,-60,co)
def plane(f,w,h,z,x,y,r):
    e=emp(x,y,r);dec(e,f,w,h,z,'#fbfaf7');return e
cam,tgt,fl="(0,-430,330)","Vector((0,0,30))",60
if M=='draw':
    D=__import__('json').load(open('/tmp/dw.json'))['fish'];ex,ey=D[-1][-1]
    pp=emp(0,0,0);o=card(0,0,297,210,.02,0,mat('pa','#fbfaf6',.9),.6,.2);dec(pp,'/home/claude/boxk/mole/paper.png',297,210,.3,'#fbfaf7')
    r=math.radians(-8);px,py=ex*10,-ey*10;mx_,my_=-37.8,-46
    bug((px-(mx_*math.cos(r)-my_*math.sin(r)),py-(mx_*math.sin(r)+my_*math.cos(r))-0,-8),1,CY);cam,tgt,fl="(-20,-420,500)","Vector((22,26,10))",54
if M=='phone':
    bug((-48,40,14),1,CY)
    P=slab(66,-62,74,152,0,8,-12,mat('ph','#17181b',.3),9) if 'slab' in globals() else card(66,-62,74,152,0,-12,mat('ph','#17181b',.3),9,8).parent
    dec(P,'/home/claude/boxk/mole/screen.png',68,146,8.15,'#fffdf8');cam,tgt,fl="(20,-400,470)","Vector((12,-14,24))",80
if M=='swap':
    MZ=52;CO=RED;bug((-6,30,12),1,CY);lying(70,-62,60,BLU);lying(78,-88,68,GRN);cam,tgt,fl="(30,-430,300)","Vector((20,0,52))",68
if M=='charge':
    bug((0,20,205),1,CY)
    a=math.radians(205);d=Vector((-math.sin(a),math.cos(a),0));b0=Vector((0,20,38.95))+d*61
    e=bpy.data.objects.new('plug',None);C.objects.link(e);e.location=b0;e.rotation_euler=(0,0,a)
    WC=mat('wc','#f4f1ea',.5)
    p=card(0,0,11,24,-3.2,0,WC,2.6,6.4);pe=p.parent;pe.parent=e;pe.location=(0,16,0)
    m0=p.modifiers.new('b','BEVEL');m0.width=2.4;m0.segments=4;m0.limit_method='ANGLE'
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=1.9;cu.bevel_resolution=8;s_=cu.splines.new('BEZIER');s_.bezier_points.add(2)
    A=b0+d*26;pts=[(A,d*26),(b0+d*78+Vector((-18,0,-36.8)),Vector((-26,-10,-4))),(Vector((-240,-190,2)),Vector((-60,0,0)))]
    for bp,(p_,t_) in zip(s_.bezier_points,pts):bp.co=p_;bp.handle_right=p_+t_;bp.handle_left=p_-t_
    oc=bpy.data.objects.new('cable',cu);cu.materials.append(WC);C.objects.link(oc);cam,tgt,fl="(0,-420,330)","Vector((6,-6,40))",80
s2=src[src.index("g=obj('floor'"):].replace('[BG]','[YF]').replace("(-10,-430,330)",cam).replace("Vector((4,-8,38))",tgt).replace("c.lens=60",f"c.lens={fl}").replace('resolution_x=1320','resolution_x=1240').replace('resolution_y=1100','resolution_y=1240').replace('2000','8000').replace('4.2e6,(1,.96,.9)','2.6e6,(1,.985,.96)').replace('=.55','=.65')
exec(s2)
