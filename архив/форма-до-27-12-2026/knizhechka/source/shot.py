import re
from playwright.sync_api import sync_playwright as P
U={'6f9afba2a30876b2076e2d072668aa3e':'box','31fdec4ca3c169326abba9b9507d4181':'qr','4bf775b1b6d73be5bd14ad4f42b832fb':'face','54219e87fafd26ae77c8b4238dad22f6':'press','7d1a5f5110b2861a54b520274e1aa8f6':'phone','2cb8821f0174fff52acbe38ff0e7ea30':'draw','818218470b23f2dc3c1321662cb6641e':'swap','59b9bfcf7cea32fa293a87adbd1925cf':'charge'}
h='';F=[]
for n in ['Main']+[f'p{i}' for i in range(2,17)]:
    s=open(f'project/{n}.dc.html').read();b=s[s.index('</helmet>')+9:s.index('</x-dc>')]
    for k,v in U.items():b=b.replace('/_blob/'+k,f'file:///home/claude/kniga/{v}.{"png" if v=="qr" else "jpg"}')
    h+=b
font=open('/home/claude/boxk/index.html').read();m=re.findall(r'@font-face\{.*?\}',font);print(len(m))
l=re.findall(r'<link[^>]*(?:fonts)[^>]*>',font);print(l[:2])
open('all.html','w').write('<meta charset=utf-8><style>'+'@font-face{font-family:Geologica;font-weight:300 499;src:url(file:///home/claude/vid/geologica-cyrillic-400-normal.woff2);unicode-range:U+400-4FF}@font-face{font-family:Geologica;font-weight:300 499;src:url(file:///home/claude/vid/geologica-latin-400-normal.woff2);unicode-range:U+0-2FF,U+2000-206F}@font-face{font-family:Geologica;font-weight:500 700;src:url(file:///home/claude/vid/geologica-cyrillic-600-normal.woff2);unicode-range:U+400-4FF}@font-face{font-family:Geologica;font-weight:500 700;src:url(file:///home/claude/vid/geologica-latin-600-normal.woff2);unicode-range:U+0-2FF,U+2000-206F}'+''.join(m) +'body{margin:20px;background:#8a8a8a;display:grid;grid-template-columns:repeat(4,397px);gap:20px}</style>'+h)
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':1688,'height':2360});g.goto('file:///home/claude/kniga/all.html');g.wait_for_timeout(800);g.screenshot(path='/home/claude/knizhechka.png')
    print(g.evaluate("[...document.body.children].map(e=>e.scrollHeight)"))
