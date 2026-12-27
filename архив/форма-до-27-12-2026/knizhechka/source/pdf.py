from playwright.sync_api import sync_playwright as P
s=open('/home/claude/kniga/all.html').read().replace('margin:20px;background:#8a8a8a;display:grid;grid-template-columns:repeat(4,397px);gap:20px','margin:0').replace('<style>','<style>@page{size:397px 559px;margin:0}body>div{break-after:page;break-inside:avoid}body>div:last-child{break-after:auto}',1)
open('/home/claude/kniga/pdf.html','w').write(s)
R='/home/claude/repos/okey-dokey/knizhechka/'
with P() as p:
    g=p.chromium.launch().new_page(viewport={'width':397,'height':559});g.goto('file:///home/claude/kniga/pdf.html');g.wait_for_timeout(700);g.pdf(path=R+'knizhechka-A6.pdf',width='397px',height='559px',print_background=True)
