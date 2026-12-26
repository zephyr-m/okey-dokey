import numpy as np,cv2
from PIL import Image,ImageFilter,ImageChops
from scipy import ndimage as N
R='/home/claude/repos/okey-dokey/'
def pieces(f,box,mina):
    a=np.array(Image.open(f).convert('RGB').crop(box));w=(a.min(2)>235)
    l,n=N.label(w);edge=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}
    m=~np.isin(l,list(edge));m=N.binary_opening(m,iterations=2);l,n=N.label(m);o=[]
    for i,s in enumerate(N.find_objects(l)):
        k=(l[s]==i+1)
        if k.sum()<mina:continue
        im=Image.fromarray(a[s]).convert('RGBA');im.putalpha(Image.fromarray((k*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.7)));o.append(im)
    return o
def put(C,im,x,y,r=0,s=1,sh=(9,12,9,.33)):
    if s!=1:im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),3)
    if r:im=im.rotate(r,3,expand=True)
    dx,dy,b,o=sh;p=Image.new('L',C.size,0);p.paste(im.getchannel('A'),(int(x-im.width/2+dx),int(y-im.height/2+dy)))
    p=p.filter(ImageFilter.GaussianBlur(b)).point(lambda v:int(v*o));C.paste(Image.new('RGB',C.size,(120,84,44)),(0,0),p)
    C.paste(im,(int(x-im.width/2),int(y-im.height/2)),im)
