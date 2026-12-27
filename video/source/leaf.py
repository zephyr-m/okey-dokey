import numpy as np,cv2
from scipy.interpolate import splprep,splev
S=4;N=512*S;k=N/25
def crv(p,s):
    q=np.array(p+[p[0]],float)*s;t,_=splprep(q.T,s=0,per=1);return np.array(splev(np.linspace(0,1,120)[:-1],t)).T
k_=1.75;a=np.radians(35);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
px=lambda p:np.int32((p@R.T+[0,-.5])*k+N/2)
m=np.zeros((N,N),np.uint8)
cv2.fillPoly(m,[px(crv([[0,4.6],[-2.3,2],[-2.7,-.6],[0,-2.7],[2.7,-.6],[2.3,2]],k_))],255);cv2.fillPoly(m,[px(crv([[0,3.6],[-1.8,1.8],[-2.1,-.5],[0,-2.1],[2.1,-.5],[1.8,1.8]],k_))],0)
w,h=.25*k_,3*k_;c=np.array([0,-1.6*k_]);cv2.fillPoly(m,[px(np.array([[-w,-h],[w,-h],[w,h],[-w,h]])+c)],255)
q=np.zeros_like(m);cv2.circle(q,(N//2,N//2),int(6.4*k_*k),255,-1);cv2.circle(q,(N//2,N//2),int(5.8*k_*k),0,-1);m=np.maximum(m,q)
m=cv2.resize(m,(512,512),interpolation=cv2.INTER_AREA);im=np.zeros((512,512,4),np.uint8);im[...,:3]=(234,241,244);im[...,3]=m;cv2.imwrite('leaf.png',im)
