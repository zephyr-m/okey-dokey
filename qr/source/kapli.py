import segno,math,random,json
from playwright.sync_api import sync_playwright as P
q=segno.make('https://okey-dokey.saltic.dev/?from=qr',error='h',micro=False);M=[list(map(int,r)) for r in q.matrix];N=len(M);print(q.designator,N)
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
hole=lambda r,c:abs(c+.5-C)<5.1 and -3.6<r+.5-C<3.8
BG='#ffc31c'
def svg(vb,body):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body}</svg>'
R=C*math.sqrt(2)+1.9
V={}
V['kapli']=svg(f'-4 -4 {N+8} {N+8}',f'<rect x="-3.4" y="-3.4" width="{N+6.8}" height="{N+6.8}" rx="7.8" fill="#fffdf8"/>{blob(hole)}{eyes("r")}{face(C,C,9.1)}')
open('kapli.svg','w').write(V['kapli'])
import cv2,numpy as np,zxingcpp
U='https://okey-dokey.saltic.dev/?from=qr'
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':2400,'height':2400});g.set_content('<body style="margin:0;background:transparent">'+V['kapli'].replace('<svg ','<svg width=2400 height=2400 '));g.screenshot(path='kapli-final.png',omit_background=True);g.screenshot(path='/tmp/kb.png')
a=cv2.imread('/tmp/kb.png');res=[]
for s_ in(900,600,300,200,150,120):
    b=cv2.GaussianBlur(cv2.resize(a,(s_,s_),interpolation=cv2.INTER_AREA),(3,3),0);w=s_;T=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,w],[0,w]]),np.float32([[w*.08,w*.05],[w*.95,0],[w*.9,w],[0,w*.93]]));c=cv2.warpPerspective(b,T,(w,w),borderValue=(110,100,90))
    res.append((s_,*[any(x.text==U for x in zxingcpp.read_barcodes(z)) for z in(b,c)]))
print(res)
