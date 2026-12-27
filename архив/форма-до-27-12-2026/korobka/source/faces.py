# печать в одну чёрную краску; прозрачное = крафт. Размер мм: ширина 160, глубина 136, высота 98
from playwright.sync_api import sync_playwright as P
import base64,math,re
W,D,H=160,136,98;K='#17150f'
F=lambda s,n:base64.b64encode(open(f'/home/claude/vid/geologica-{s}-{n}-normal.woff2','rb').read()).decode()
CSS='<style>'+''.join("@font-face{font-family:G;font-weight:%d;src:url(data:font/woff2;base64,%s);unicode-range:%s}"%(n,F(s,n),u) for n in(400,600) for s,u in(('cyrillic','U+400-4FF,U+2116'),('latin','U+0-2FF,U+2000-206F')))+'body{margin:0;background:transparent}text{font-family:G}</style>'
def candy(x,y,s,c=K,h='none'):
    t=''.join(f'<rect x="-10" y="-60" width="20" height="26" rx="5" transform="rotate({a})"/>' for a in range(0,360,45))
    return f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><path d="M-46 0-86-26q-6-4-6 4v44q0 8 6 4zM46 0 86-26q6-4 6 4v44q0 8-6 4z"/>{t}<path fill-rule="evenodd" d="M-45 0a45 45 0 1 0 90 0a45 45 0 1 0-90 0zM-17 0a17 17 0 1 0 34 0a17 17 0 1 0-34 0z"/></g>'
sp=lambda L:''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" transform="rotate({r} {x} {y})" fill="{K}"/>' for x,y,a,b,r in L)
EY=[(W/2-18.4,H-37.6),(W/2+18.6,H-37.6)]
hole=''.join(f'M{x-9} {y}a9 11 0 1 0 18 0a9 11 0 1 0-18 0z' for x,y in EY)
kont=re.sub(r'\s+',' ','')
A={}
A['front']=(W,H,f'<path fill-rule="evenodd" fill="{K}" d="M0 {H}V48C22 12 {W-22} 12 {W} 48V{H}Z {hole}"/><path d="M{W/2} 0V21" stroke="{K}" stroke-width="1"/>'+candy(W/2-19,H-11,.07,'#d3aa74')+f'<text x="{W/2-10}" y="{H-9.1}" font-size="5.4" font-weight="600" letter-spacing="-.1" fill="#d3aa74">Candy Engine</text>'+f'<circle cx="{W-13}" cy="24" r="5.4" fill="none" stroke="{K}" stroke-width="1.6"/>')
A['lid']=(W,D,f'<path d="M{W/2} 34V{D}" stroke="{K}" stroke-width="1"/>'+sp([(W/2,70,26,23,0),(24,64,12,16,14),(W-20,78,17,22,-14),(42,108,7,6.6,0),(W-54,112,10.5,9.8,0),(W-34,42,6,5.6,0),(6,112,9,14,8)])+f'<text x="{W/2}" y="24" text-anchor="middle" font-size="17" font-weight="600" letter-spacing="-.8" fill="{K}">okey-dokey</text>')
A['left']=(D,H,sp([(38,34,15,17,8),(92,22,8,7.4,0),(108,62,17,19,-10),(62,76,6.4,6,0),(6,80,10,14,0)]))
A['right']=(D,H,sp([(100,34,16,14,0),(40,24,7,6.6,0),(30,66,18,20,10),(78,78,7.4,7,0),(132,74,9,14,0)]))
qr=open('/home/claude/qr/kapli.svg').read();qr=re.sub(r'<rect x="-3.4"[^>]*>','',qr,1);qi=qr[qr.index('>')+1:qr.rindex('</svg>')].replace('#ffc31c','#d3aa74').replace('#35d3ea','#d3aa74')
A['back']=(W,H,f'<text x="12" y="22" font-size="11" font-weight="600" letter-spacing="-.4" fill="{K}">Внутри</text>'+''.join(f'<text x="12" y="{34+i*7.6}" font-size="5.4" fill="{K}">{t}</text>' for i,t in enumerate(('Коровка','Маркер','Кабель USB-C','Книжечка')))+candy(20,H-14,.085)+f'<text x="31" y="{H-12}" font-size="5.6" font-weight="600" fill="{K}">Candy Engine</text><g transform="translate({W-46} 14) scale(.92)">{qi}</g><text x="{W-12}" y="{H-12}" text-anchor="end" font-size="4.6" fill="{K}">okey-dokey.saltic.dev</text>')
PRIVET_ODIN=(W,D,f'<g transform="rotate(180 {W/2} {D/2}) translate({W/2-52} {D/2-12}) scale(.176)" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">'+re.search(r'<path d="M85 95[^>]*>',open('/home/claude/kniga/shell.html').read()).group(0)+'</path></g>')
if __name__=='__main__':
    with P() as p:
        g=p.chromium.launch().new_page()
        for k,(w,h,b) in A.items():
            z=12;g.set_viewport_size({'width':w*z,'height':h*z});g.set_content(CSS+f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*z}" height="{h*z}" viewBox="0 0 {w} {h}" style="display:block">{b}</svg>');g.wait_for_timeout(250);g.screenshot(path=f'tx/{k}.png',omit_background=True)
