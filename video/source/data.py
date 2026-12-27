import json,re
n=json.load(open('/home/claude/vid/novoe.json'))
b=[];g={}
for q in n['bodies']:
    i=q['id'].split('#')[-1].replace('screw_m3x10','screw_m3x8');b.append(dict(id=i,s=q['shape'],m=q['matrix'],c=q['color']));s=n['shapes'][q['shape']];g[q['shape']]=dict(p=s['positions'],n=s['normals'],i=s['indices'])
s=n['bodies'][0];print(len(b),len(g),b[0]['c'],[x['id'] for x in b if 'sole' in x['id']]);open('/home/claude/vid/new/data.js','w').write('window.D='+json.dumps(dict(b=b,g=g)))
