import sys;sys.path.insert(0,'.')
from cut import *
S=Image.open('p-1.png').size
A=pieces('p-1.png',(0,int(S[1]*.08),S[0],int(S[1]*.9)),4000);B=pieces('p-3.png',(0,int(S[1]*.13),S[0],int(S[1]*.55)),2500)
K=Image.open(R+'kit.webp').convert('RGB');k=np.array(K).astype(float)
BG=(248,240,228)
# Куколка
C=Image.new('RGB',(1200,1500),BG)
big=[(0,190,190,8,.47),(1,600,180,-6,.48),(2,1000,190,4,.52),(4,205,500,-12,.45),(3,610,490,0,.45),(6,990,500,8,.43)]
for i,x,y,r,s in big:put(C,A[i],x,y,r,s)
put(C,B[0],975,800,-5,.42);put(C,B[1],205,805,6,.32);put(C,B[2],470,800,-4,.5);put(C,B[4],690,805,4,.48)
def lay(x0,y0,x1,y1,cx,cy,s):
    c=k[y0:y1,x0:x1];b=np.array([np.median(np.r_[c[:4].reshape(-1,3),c[-4:].reshape(-1,3),c[:,:4].reshape(-1,3),c[:,-4:].reshape(-1,3)],0)])
    q=np.clip(c/b,0,1.09);d=np.abs(c-b).max(2);q[d<5]=1;w,h=int((x1-x0)*s),int((y1-y0)*s);q=cv2.resize(q,(w,h),interpolation=cv2.INTER_AREA)
    X,Y=int(cx-w/2),int(cy-h/2);o=np.array(C).astype(float);o[Y:Y+h,X:X+w]*=q;C.paste(Image.fromarray(o.clip(0,255).astype('uint8')))
lay(110,610,470,780,205,1070,.95);lay(550,625,750,755,505,1070,1.0);lay(840,620,1125,750,765,1070,.95);lay(1240,620,1550,770,1040,1070,.95)
lay(100,870,475,985,215,1320,1.0);lay(785,850,910,990,520,1315,1.05);lay(1020,885,1285,1005,770,1320,1.0);lay(1385,850,1545,975,1040,1320,1.0)
C.save('k2.png')
# Яйцо: листы файлов
C=Image.new('RGB',(1200,1500),BG)
def page(im,w):
    im=im.convert('RGB').resize((w,int(w*im.height/im.width)),3).convert('RGBA');return im
ink=(23,21,15)
def draw_page():
    P=Image.new('RGB',(3308,2339),'white')
    for f,x,y,h in(('l_front.webp',380,480,1250),('l_side.webp',1800,480,1250)):
        a=Image.open(R+f).getchannel('A');w=int(h*a.width/a.height);a=a.resize((w,h),3);P.paste(Image.new('RGB',a.size,ink),(x,y),a)
    return P
put(C,page(draw_page(),900),590,390,5,1,(10,16,14,.3))
put(C,page(Image.open('p-3.png'),900),640,800,-7,1,(10,16,14,.3))
put(C,page(Image.open('p-1.png'),980),580,1170,3,1,(10,16,14,.3))
C.save('k3.png')
