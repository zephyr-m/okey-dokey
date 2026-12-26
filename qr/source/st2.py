import segno,math,random,json
from playwright.sync_api import sync_playwright as P
q=segno.make('https://okey-dokey.saltic.dev/app',error='h',micro=False);M=[list(map(int,r)) for r in q.matrix];N=len(M);print(q.designator,N)
K='#17150f'
def fin(r,c):return (r<7 and c<7) or (r<7 and c>=N-7) or (r>=N-7 and c<7)
def on(r,c,hole=None):return 0<=r<N and 0<=c<N and M[r][c] and not fin(r,c) and not(hole and hole(r,c))
def eye(x,y,shape='r'):
    if shape=='o':return f'<circle cx="{x+3.5}" cy="{y+3.5}" r="3" fill="none" stroke="{K}" stroke-width="1"/><circle cx="{x+3.5}" cy="{y+3.5}" r="1.55" fill="{K}"/>'
    return f'<rect x="{x+.5}" y="{y+.5}" width="6" height="6" rx="2.1" fill="none" stroke="{K}" stroke-width="1"/><rect x="{x+2}" y="{y+2}" width="3" height="3" rx="1.15" fill="{K}"/>'
def eyes(s):return eye(0,0,s)+eye(N-7,0,s)+eye(0,N-7,s)
def dots(h=None,r0=.43):return ''.join(f'<circle cx="{c+.5}" cy="{r+.5}" r="{r0}" fill="{K}"/>' for r in range(N) for c in range(N) if on(r,c,h))
def blob(h=None):   # слитые капли
    o=[]
    for r in range(N):
        for c in range(N):
            if not on(r,c,h):continue
            u,d,l,g=on(r-1,c,h),on(r+1,c,h),on(r,c-1,h),on(r,c+1,h);R=.5;a=[0 if(u or l) else R,0 if(u or g) else R,0 if(d or g) else R,0 if(d or l) else R]
            e=.02;x0,y0,x1,y1=c-e,r-e,c+1+e,r+1+e
            o.append(f'M{x0+a[0]} {y0}H{x1-a[1]}A{a[1]} {a[1]} 0 0 1 {x1} {y0+a[1]}V{y1-a[2]}A{a[2]} {a[2]} 0 0 1 {x1-a[2]} {y1}H{x0+a[3]}A{a[3]} {a[3]} 0 0 1 {x0} {y1-a[3]}V{y0+a[0]}A{a[0]} {a[0]} 0 0 1 {x0+a[0]} {y0}Z')
    return f'<path fill="{K}" d="{"".join(o)}"/>'
C=N/2
def filler(Rad,ok=lambda x,y:True,gap=1.6,r0=.43):
    random.seed(5);o=[]
    for r in range(-9,N+9):
        for c in range(-9,N+9):
            x,y=c+.5,r+.5
            if -gap<x<N+gap and -gap<y<N+gap:continue
            if math.hypot(x-C,y-C)<Rad and ok(x,y) and random.random()<.48:o.append(f'<circle cx="{x}" cy="{y}" r="{r0}" fill="{K}"/>')
    return ''.join(o)
def face(cx,cy,w):  # мордочка: купол, визор, глаза
    s=w/10
    return f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-5 2.6A5 5.4 0 0 1 5 2.6Z" fill="#ffc31c" stroke="{K}" stroke-width=".7" stroke-linejoin="round"/><path d="M0-2.7V-.2" stroke="{K}" stroke-width=".6"/><path d="M-4.7 2.6C-4.4-.9 4.4-.9 4.7 2.6Z" fill="{K}"/><ellipse cx="-1.8" cy="1.35" rx=".72" ry=".85" fill="#35d3ea"/><ellipse cx="1.8" cy="1.35" rx=".72" ry=".85" fill="#35d3ea"/></g>'
hole=lambda r,c:abs(c+.5-C)<4.6 and -3.2<r+.5-C<3.4
BG='#ffc31c'
def svg(vb,body):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body}</svg>'
R=C*math.sqrt(2)+1.9
V={}
V['pyatno']=svg(f'{C-R-1.5} {C-R-1.5} {2*R+3} {2*R+3}',f'<circle cx="{C}" cy="{C}" r="{R+.9}" fill="#fffdf8"/>{filler(R)}{dots()}{eyes("o")}')
V['kapli']=svg(f'-4 -4 {N+8} {N+8}',f'<rect x="-3.4" y="-3.4" width="{N+6.8}" height="{N+6.8}" rx="7" fill="#fffdf8"/>{blob(hole)}{eyes("r")}{face(C,C,8.2)}')
# Коровка сверху: круглая спина с кодом, голова, усики, лапки
Rb=R+.6
legs=''.join(f'<path d="M{C+s*Rb*math.cos(a)} {C+Rb*math.sin(a)}l{s*3.1} {b}l{s*.6} {2.2}" fill="none" stroke="{K}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>' for s in(1,-1) for a,b in((-.42,-1.8),(.05,0),(.5,1.6)))
head=f'<path d="M{C-3} {C-Rb-5}q-1.4-4-4.6-4.6M{C+3} {C-Rb-5}q1.4-4 4.6-4.6" fill="none" stroke="{K}" stroke-width="1.3" stroke-linecap="round"/><path d="M{C-10.5} {C-Rb+3.2}C{C-10} {C-Rb-7.6} {C+10} {C-Rb-7.6} {C+10.5} {C-Rb+3.2}Z" fill="{K}"/><ellipse cx="{C-4.1}" cy="{C-Rb-1.9}" rx="1.35" ry="1.6" fill="#35d3ea"/><ellipse cx="{C+4.1}" cy="{C-Rb-1.9}" rx="1.35" ry="1.6" fill="#35d3ea"/>'
V['zhuk_old']=svg(f'{C-Rb-6} {C-Rb-11.5} {2*Rb+12} {2*Rb+14}',f'{legs}{head}<circle cx="{C}" cy="{C}" r="{Rb}" fill="#ffc31c" stroke="{K}" stroke-width="1.3"/>{filler(R-.8)}{dots()}{eyes("o")}')

del V['zhuk_old']
q=segno.make('https://okey-dokey.saltic.dev/app',error='m',micro=False);M=[list(map(int,r)) for r in q.matrix];N=len(M);C=N/2;R=C*math.sqrt(2)+1.2;Rb=R+1
random.seed(11);S=set()
for r in range(-10,N+10):
    for c in range(-10,N+10):
        x,y=c+.5,r+.5
        if -1.7<x<N+1.7 and -1.7<y<N+1.7:continue
        if math.hypot(x-C,y-C)<R-.7 and random.random()<.46:S.add((r,c))
def on2(r,c):return (r,c) in S or on(r,c)
def blob2():
    o=[];
    for r in range(-10,N+10):
        for c in range(-10,N+10):
            if not on2(r,c):continue
            u,d,l,g=on2(r-1,c),on2(r+1,c),on2(r,c-1),on2(r,c+1);Q=.5;a=[0 if(u or l) else Q,0 if(u or g) else Q,0 if(d or g) else Q,0 if(d or l) else Q];e=.02;x0,y0,x1,y1=c-e,r-e,c+1+e,r+1+e
            o.append(f'M{x0+a[0]} {y0}H{x1-a[1]}A{a[1]} {a[1]} 0 0 1 {x1} {y0+a[1]}V{y1-a[2]}A{a[2]} {a[2]} 0 0 1 {x1-a[2]} {y1}H{x0+a[3]}A{a[3]} {a[3]} 0 0 1 {x0} {y1-a[3]}V{y0+a[0]}A{a[0]} {a[0]} 0 0 1 {x0+a[0]} {y0}Z')
    return f'<path fill="{K}" d="{"".join(o)}"/>'
def spot(x,y):return f'<circle cx="{x+3.5}" cy="{y+3.5}" r="3" fill="none" stroke="{K}" stroke-width="1"/><circle cx="{x+3.5}" cy="{y+3.5}" r="1.7" fill="{K}"/>'
legs=''.join(f'<path d="M{C+s_*Rb*math.cos(a)} {C+Rb*math.sin(a)}l{s_*2.9} {b}l{s_*.7} 2.3" fill="none" stroke="{K}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>' for s_ in(1,-1) for a,b in((-.42,-1.8),(.05,0),(.5,1.6)))
T=C-Rb
head=f'<path d="M{C-3.4} {T-5}q-1.2-4-4.6-4.6M{C+3.4} {T-5}q1.2-4 4.6-4.6" fill="none" stroke="{K}" stroke-width="1.5" stroke-linecap="round"/><path d="M{C-10} {T+2.9}C{C-9.5} {T-7.8} {C+9.5} {T-7.8} {C+10} {T+2.9}Z" fill="{K}"/><ellipse cx="{C-3.9}" cy="{T-2}" rx="1.45" ry="1.75" fill="#35d3ea"/><ellipse cx="{C+3.9}" cy="{T-2}" rx="1.45" ry="1.75" fill="#35d3ea"/>'
def bugsvg(bg):return svg(f'{C-Rb-5.5} {T-11} {2*Rb+11} {2*Rb+12.5}',f'{legs}{head}<circle cx="{C}" cy="{C}" r="{Rb}" fill="{bg}" stroke="{K}" stroke-width="1.5"/>{blob2()}{spot(0,0)}{spot(N-7,0)}{spot(0,N-7)}')
V={'zhuk':bugsvg('#ffc31c'),**V};open('zhuk-white.svg','w').write(bugsvg('#fffdf8'))
for k,v in V.items():open(k+'.svg','w').write(v)
import cv2,numpy as np,zxingcpp
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1000,'height':1100})
    for k,v in V.items():
        for bg,sf in(('#fffdf8',''),('#f7b21a','-y')):
            g.set_content(f'<body style="margin:0;background:{bg};display:grid;place-items:center;height:1100px">{v.replace("<svg ","<svg width=900 height=1000 ")}</body>');g.screenshot(path=f'{k}{sf}.png')
    for k in V:
        res=[]
        for sf in('','-y'):
            a=cv2.imread(f'{k}{sf}.png')
            for s in(600,300,200,150):
                b=cv2.resize(a,(s,int(s*1.1)),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(b,(3,3),0)
                h,w=b.shape[:2];T=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([[w*.08,h*.05],[w*.95,0],[w*.9,h],[0,h*.93]]));c=cv2.warpPerspective(b,T,(w,h),borderValue=(200,230,240))
                res.append((''.join(str(int(any(x.text.endswith('/app') for x in zxingcpp.read_barcodes(z)))) for z in(b,c)))+str(int(cv2.QRCodeDetector().detectAndDecode(b)[0].endswith('/app'))))
        print(k,res)
    g.set_viewport_size({'width':1560,'height':620});g.set_content('<body style="margin:0;background:#ffc31c;display:grid;grid-template-columns:repeat(3,1fr);place-items:center;height:620px;font:600 30px sans-serif">'+''.join(f'<div style="text-align:center">{V[k].replace("<svg ","<svg width=440 height=480 ")}<div style="margin-top:14px">{t}</div></div>' for k,t in(('zhuk','1. Коровка'),('pyatno','2. Пятнышко'),('kapli','3. Капли')))+'</body>');g.screenshot(path='/home/claude/qr-tri-formy.png')

    g.set_viewport_size({'width':1200,'height':1250});g.set_content('<body style="margin:0;background:transparent">'+V['zhuk'].replace('fill="#ffc31c"','fill="none"').replace("<svg ","<svg width=1200 height=1250 ")+'</body>');g.screenshot(path='decal.png',omit_background=True)
