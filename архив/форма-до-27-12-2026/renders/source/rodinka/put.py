import json,numpy as np,cv2,struct,base64
from scipy.optimize import least_squares
from PIL import Image
R='/home/claude/repos/okey-dokey/'
def b64(n):
    d=base64.b64decode(open(R+'source/'+n+'_shape.stl','rb').read());c=struct.unpack('<I',d[80:84])[0];return np.frombuffer(d,dtype=[('n','<f4',3),('v','<f4',(3,3)),('a','<u2')],count=c,offset=84)['v'].astype(float)
import trimesh
sh=trimesh.Trimesh(**dict(zip(('vertices','faces'),(lambda t:(t.reshape(-1,3),np.arange(len(t)*3).reshape(-1,3)))(b64('elytra_right')))),process=True)
sg=b64('sign').reshape(-1,3);vz=b64('visor').reshape(-1,3);O=np.array([0,2.,16])
best=None;cand=[]
for th in np.linspace(-1.15,-.45,36):
    for ph in np.linspace(.35,1.0,34):
        d=np.array([np.cos(ph)*np.cos(th),np.cos(ph)*np.sin(th),np.sin(ph)]);h,_,_=sh.ray.intersects_location([O+d*150],[-d]);
        if not len(h):continue
        p=h[np.argmax((h-O)@d)];a=np.linalg.norm(sg-p,axis=1).min();out=vz[((vz-p)@d)>-2.2];b=np.linalg.norm(out-p,axis=1).min() if len(out) else 99
        o=np.linalg.norm(p-np.array([40.24,-37.17,52.8]))
        if a>7 and b>7:cand.append((o,a,b,p,d))
o,a,b,p,d=min(cand,key=lambda t:t[0]);print('сдвиг',round(o,1),'до знака',round(a,1),'до лица',round(b,1),p.round(2))
pts=[]
u=np.cross(d,[0,0,1]);u/=np.linalg.norm(u);v=np.cross(u,d)
for r in(4.5,):
    for k in range(16):
        q=p+(u*np.cos(k*.3927)+v*np.sin(k*.3927))*r+d*30;h,_,_=sh.ray.intersects_location([q],[-d]);pts.append(h[np.argmax(h@d)])
pts=np.array(pts);c=pts.mean(0);n=np.linalg.svd(pts-c)[2][2];n*=np.sign(n@d);c=p;u=np.cross(n,[0,0,1]);u/=np.linalg.norm(u);v=np.cross(u,n);print('центр',c.tolist(),'нормаль',n.tolist());json.dump({'c':c.tolist(),'n':n.tolist()},open('btn.json','w'))
LM={k:np.array(q) for k,q in json.load(open('lm.json')).items()}
I={'hero.webp':dict(eye_l=(1549,618),eye_r=(1676,649),spot_r4=(1703,493),spot_r2=(1798,512),spot_l5=(1607,442),spot_r5=(1770,439.5),sign=(1794,616)),
'tall.webp':dict(eye_l=(725,900),eye_r=(803,920),spot_r4=(821,820),spot_r2=(884,831),spot_l5=(763.6,785),spot_r5=(870,783),sign=(880,899)),
'table.webp':dict(eye_l=(569,814),eye_r=(741,836),spot_r4=(783.6,629.7),spot_r2=(932,671),spot_l5=(666.7,594.8),spot_l1=(587.6,637.5),sign=(921,798.6)),
'box.webp':dict(eye_l=(294,676),eye_r=(406,695),spot_r4=(433,546),spot_r2=(534,563),spot_l5=(358,508.7),spot_l1=(305,539.5),spot_r5=(519,502.6),sign=(523,659)),
'cut.webp':dict(eye_l=(1139,430),eye_r=(1215,454),spot_r4=(1250.6,353.4),spot_r2=(1321.7,375.8),spot_l5=(1199.8,319),spot_l1=(1159,336),spot_r5=(1318,329),sign=(1303,443)),
'og.jpg':dict(eye_l=(884,381),eye_r=(992,407),spot_r4=(1015.6,274.8),spot_r2=(1096,291),spot_l5=(933,231),spot_r5=(1072,230),sign=(1092,380))}
circ=lambda r,h,m=96:np.array([c+n*h+(u*np.cos(t)+v*np.sin(t))*r for t in np.linspace(0,2*np.pi,m,endpoint=False)])
crops=[]
for f,L in I.items():
    im=np.array(Image.open(R+f).convert('RGB'));H,W=im.shape[:2];K=list(L);X=np.array([LM[k] for k in K]);Y=np.array([L[k] for k in K],float)
    def cam(q,P):
        r=cv2.Rodrigues(q[:3])[0];Z=(r@P.T).T+np.array([q[3],q[4],q[5]*1000]);return np.stack([q[6]*1000*Z[:,0]/Z[:,2]+W/2,q[6]*1000*Z[:,1]/Z[:,2]+H/2],1)
    bst=None
    for fl in(1.5,2.5,4):
        ok,rv,tv=cv2.solvePnP(X,Y,np.array([[fl*1000,0,W/2],[0,fl*1000,H/2],[0,0,1]]),None,flags=cv2.SOLVEPNP_SQPNP)
        s=least_squares(lambda q:np.r_[(cam(q,X)-Y).ravel(),(q[6]-2.5)*.05],np.r_[rv.ravel(),tv[0],tv[1],tv[2]/1000,fl],loss='soft_l1',x_scale=[.1,.1,.1,10,10,.1,.5],max_nfev=400)
        if bst is None or s.cost<bst.cost:bst=s
    q=bst.x;e=np.linalg.norm(cam(q,X)-Y,axis=1);print(f,'ошибка px',e.round(1),'f',round(q[6],2))
    S=8;b0=cam(q,circ(9,0));x0,y0=np.floor(b0.min(0)-14).astype(int);x1,y1=np.ceil(b0.max(0)+14).astype(int);w,h=x1-x0,y1-y0
    pol=lambda P:((cam(q,P)-[x0,y0])*S).astype(np.float32)
    def mask(*Ps):
        m=np.zeros((h*S,w*S),np.uint8);cv2.fillConvexPoly(m,cv2.convexHull(np.concatenate([pol(P) for P in Ps])).astype(np.int32),255);return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.
    A=im[y0:y1,x0:x1].astype(float);k=np.linalg.norm(cam(q,circ(5.5,0,2))[0]-cam(q,circ(5.5,0,2))[1])/11
    # мягкая тень у основания
    sd=cv2.GaussianBlur(mask(circ(5.9,0)),(0,0),max(.6,.45*k))[...,None];A=A*(1-.42*sd)
    A=A*(1-(m:=mask(circ(5.5,-.6),circ(5.5,.55))))+np.array([22,19,14])*m
    top=mask(circ(5.25,.75));A=A*(1-top)+np.array([38,34,28])*top
    # блик на ободке сверху
    arc=np.array([c+n*.8+(u*np.cos(t)+v*np.sin(t))*4.95 for t in np.linspace(.9,2.3,30)]);hl=np.zeros((h*S,w*S),np.uint8);cv2.polylines(hl,[pol(arc).astype(np.int32)],False,255,max(1,int(.38*k*S)),cv2.LINE_AA);hl=cv2.resize(hl,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.;A=A*(1-.55*hl)+np.array([225,215,195])*.55*hl
    cp=mask(circ(4.35,.7),circ(4.1,1.15));yy,xx=np.mgrid[0:h,0:w];cc=cam(q,(c+n*1.1)[None])[0]-[x0,y0];rr=np.hypot(xx+.5-cc[0]+.8*k,yy+.5-cc[1]+1.1*k)/(4.3*k);t=np.clip((rr-.2)/1.1,0,1)[...,None];col=np.array([255,252,242])*(1-t)+np.array([246,226,188])*t
    A=A*(1-cp)+col*cp
    gl=cv2.GaussianBlur(mask(circ(4.3,1)),(0,0),2.6*k)[...,None]*(1-cp);A=A+(255-A)*gl*np.array([.34,.30,.2])
    o_=im.copy();o_[y0:y1,x0:x1]=A.clip(0,255).astype(np.uint8);O_=Image.fromarray(o_);O_.save(f.split('.')[0]+'.png')
    ex=(max(0,int(Y[:,0].min()-60)),max(0,int(Y[:,1].min()-60)),min(W,int(Y[:,0].max()+80)),min(H,int(Y[:,1].max()+60)));z=O_.crop(ex);crops.append(z.resize((640,int(640*z.height/z.width)),3))
c_=Image.new('RGB',(1290,3*560));
for i,z in enumerate(crops):c_.paste(z,(i%2*645,i//2*560))
c_.save('/tmp/s.png')
