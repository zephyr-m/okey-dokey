import json,numpy as np,wave
SR=48000;H=json.load(open('hits2.json'));D=141.35;x=np.zeros(int(SR*D)+SR);r=np.random.default_rng(3)
def click(f,dec,noise,amp,n=.16):
    t=np.arange(int(SR*n))/SR;w=np.sin(2*np.pi*f*t*(1-.15*t/n))*np.exp(-t*dec)+.45*np.sin(2*np.pi*f*2.71*t)*np.exp(-t*dec*1.7);z=r.normal(0,1,t.size)*np.exp(-t*420)*noise;return (w+z)*amp
for i,(t,k,_,t1) in enumerate(sorted(H,key=lambda h:h[0])):
    if k==2:
        for j in range(10):
            q=click(1050+22*j,190,.3,.045,.045);b=int((t1+(t-t1)*j/10)*SR);x[b:b+q.size]+=q
    f=[330,392,440,494,587,659][i%6]
    s=click(f*1.0,38,.35,.20) if k==0 else np.r_[click(260,70,.7,.24,.05),click(520,45,.5,.26)] if k==1 else click(420,50,.4,.18) if k==2 else np.r_[click(180,60,.8,.3,.09),click(660,9,.05,.16,.6)]
    a=int(t*SR);x[a:a+s.size]+=s[:max(0,x.size-a)]
x=x[:int(SR*D)];d=int(.031*SR);y=x.copy();y[d:]+=.22*x[:-d];y[2*d:]+=.1*x[:-2*d];y=np.tanh(y*1.3)*.8
w=wave.open('snd2.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32000).astype('<i2').tobytes());w.close();print(len(H),abs(y).max())
