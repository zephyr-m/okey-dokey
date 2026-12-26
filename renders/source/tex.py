import json,math
from PIL import Image,ImageDraw
A=json.load(open('/tmp/abc.json'))
def txt(d,s,cx,y,H,w,c):
    W=sum(A[k][0] for k in s)*H;x=cx-W/2
    for k in s:
        for l in A[k][1]:
            p=[(x+a*H,y+b*H) for a,b in l];d.line(p,fill=c,width=w,joint='curve')
            for q in(p[0],p[-1]):d.ellipse((q[0]-w/2,q[1]-w/2,q[0]+w/2,q[1]+w/2),fill=c)
        x+=A[k][0]*H
L=Image.new('RGBA',(2200,1200),(251,247,238,0));d=ImageDraw.Draw(L);c=(251,247,238,255)
arc=lambda cx,cy,rx,ry,a,b:[(cx+rx*math.cos(t*math.pi/180),cy-ry*math.sin(t*math.pi/180)) for t in [a+(b-a)*i/90 for i in range(91)]]
cx,cy=1100,520
d.line(arc(cx,cy,440,330,0,180)+[(cx+440,cy)],fill=c,width=16,joint='curve')
d.line(arc(cx,cy,440,170,0,180),fill=c,width=16,joint='curve');d.line([(cx,cy-330),(cx,cy-170)],fill=c,width=16)
for s in(-1,1):d.ellipse((cx+s*120-42,cy-112,cx+s*120+42,cy-14),outline=c,width=14)
txt(d,'okey-dokey',1100,900,250,20,c);L.resize((1100,600),3).save('lid.png')
H=Image.new('RGBA',(1240,800),(23,21,15,0));d=ImageDraw.Draw(H);txt(d,'Привет!',620,470,215,17,(23,21,15,255));H.save('hi.png')
