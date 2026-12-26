import sys,base64,subprocess,os,json
from playwright.sync_api import sync_playwright as P
k,n=int(sys.argv[1]),int(sys.argv[2])
with P() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);g=b.new_page()
    g.goto('file:///home/claude/vid/scene2.html');g.wait_for_function('window.ready',timeout=180000);N=int(g.evaluate('DUR')*30)
    if k==0:json.dump(g.evaluate('HITS'),open('hits2.json','w'))
    a,z=(N*k//n,N*(k+1)//n);f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30',f'tn{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(a,z):
        g.evaluate(f'frame({i/30})');f.stdin.write(base64.b64decode(g.evaluate("document.getElementById('o').toDataURL('image/jpeg',.93)").split(',')[1]))
        if i%60==0:open(f'p{k}','w').write(f'{i-a}/{z-a}')
    f.stdin.close()
    if f.wait()==0:os.rename(f'tn{k}.mp4',f'n{k}.mp4')
