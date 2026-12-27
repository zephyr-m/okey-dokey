import sys,base64,subprocess,os,json
from playwright.sync_api import sync_playwright as P
A=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']
def page(p):
    g=p.chromium.launch(args=A).new_page();g.on('pageerror',lambda e:print('ОШИБКА',e));g.on('console',lambda m:m.type=='error' and print(m.text[:200]));g.goto('file:///home/claude/vid/new/scene.html');g.wait_for_function('window.ready',timeout=400000);return g
jpg=lambda g,t,q=.93:(g.evaluate(f'frame({t})'),base64.b64decode(g.evaluate(f"document.getElementById('o').toDataURL('image/jpeg',{q})").split(',')[1]))[1]
if __name__=='__main__':
  with P() as p:
    g=page(p);N=int(g.evaluate('DUR')*30)
    if sys.argv[1]=='views':
        json.dump(g.evaluate('views'),open('views.json','w'));json.dump(g.evaluate('HITS'),open('hits.json','w'));print(N,N/30,g.evaluate('EVN'));print([v[:2] for v in g.evaluate('views') if v[1]<.6]);sys.exit()
    a,z=int(sys.argv[1]),min(N,int(sys.argv[2]));n=f's{a:05d}'
    f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30','-threads','1',f'tmp-{n}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,z):
        f.stdin.write(jpg(g,i/30))
        if i%30==0:open('p'+n,'w').write(f'{i-a}/{z-a}')
    f.stdin.close()
    if f.wait()==0:os.rename(f'tmp-{n}.mp4',n+'.mp4')
