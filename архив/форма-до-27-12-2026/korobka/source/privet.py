# «Привет!» на 12 языках для внутренней стороны крышки: одна чёрная краска, строки выключены в одну ширину
from playwright.sync_api import sync_playwright as P
W,D=160,136
R=[['Hello!','你好'],['¡Hola!','مرحبًا!','Bonjour !'],['Привет!','Hallo!'],['こんにちは','Ciao!','Сәлем!'],['Γεια!','Salve!']]
L={'你好':'zh','مرحبًا!':'ar','こんにちは':'ja'}
html='''<link rel=stylesheet href="file:///home/claude/fn/node_modules/@fontsource/comfortaa/500.css"><link rel=stylesheet href="file:///home/claude/fn/node_modules/@fontsource/m-plus-rounded-1c/400.css"><link rel=stylesheet href="file:///home/claude/fn/node_modules/@fontsource/baloo-bhaijaan-2/400.css">
<style>body{margin:0;background:transparent;color:#17150f}#b{width:%dpx;height:%dpx;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:var(--g);transform:rotate(180deg)}#b div{display:flex;align-items:center;white-space:nowrap;gap:.62em;font:500 100px/1 Comfortaa}span[lang=zh],span[lang=ja]{font-family:"M PLUS Rounded 1c";font-weight:400;font-feature-settings:"palt"}i{font:500 1em Comfortaa;margin-left:.04em}span[lang=ar]{font-family:"Baloo Bhaijaan 2";font-weight:400;font-size:1.22em;line-height:.8}</style><div id=b>'''%(W*12,D*12)+''.join('<div>'+''.join(f'<span lang="{L.get(t,"x")}" dir="{"rtl" if L.get(t)=="ar" else "ltr"}">{t}{"<i>!</i>" if L.get(t) in("zh","ja") else ""}</span>' for t in r)+'</div>' for r in R)+'</div>'
if __name__=='__main__':
    open('/home/claude/korobka/privet.html','w').write('<meta charset=utf-8>'+html)
    with P() as p:
        g=p.chromium.launch().new_page(viewport={'width':W*12,'height':D*12});g.goto('file:///home/claude/korobka/privet.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(700)
        g.evaluate("""()=>{const T=118*12;document.getElementById('b').style.setProperty('--g','62px');for(const d of document.querySelectorAll('#b div'))d.style.fontSize=100*T/d.getBoundingClientRect().width+'px'}""");g.wait_for_timeout(200)
        print(g.evaluate("[...document.querySelectorAll('#b div')].map(d=>[d.style.fontSize,d.getBoundingClientRect().width|0,d.getBoundingClientRect().top|0,d.getBoundingClientRect().bottom|0])"))
        g.screenshot(path='/home/claude/korobka/tx/lidin.png',omit_background=True)
