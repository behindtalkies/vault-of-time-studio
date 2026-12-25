import numpy as np, wave, subprocess, json, os
SR=44100; D=42.14; N=int(D*SR); rng=np.random.default_rng(5); S="/home/claude/sfx/"; IDX=json.load(open(S+"index.json"))
MUS=np.zeros((N,2)); FX=np.zeros((N,2))
def load(key, dur=None, nth=0):
    c=sorted((v,f) for f,v in IDX.items() if key in f)
    if dur is not None: c=sorted(c,key=lambda x:abs(x[0]-dur))
    f=c[min(nth,len(c)-1)][1]
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",S+f,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64)
    nz=np.where(np.abs(a).max(1)>0.004)[0]; a=a[nz[0]:nz[-1]+1] if len(nz) else a
    return a/max(1e-6,np.abs(a).max()), os.path.basename(f)
USED=[]
def put(t,key,vol,dur=None,nth=0,trim=None,fade=0.03,peak_at=None,end_at=None):
    a,name=load(key,dur,nth); USED.append((round(t,2),name))
    if trim: a=a[:int(trim*SR)]
    n=len(a); e=np.minimum(1,np.minimum(np.arange(n)/(fade*SR),(n-np.arange(n))/(fade*SR*3)))[:,None]; a=a*e
    if peak_at is not None: t=peak_at-np.argmax(np.abs(a).max(1))/SR
    if end_at is not None: t=end_at-n/SR
    i=max(0,int(t*SR)); m=min(n,N-i)
    if m>0: FX[i:i+m]+=a[:m]*vol
def pluck(f,d=1.1):
    n=int(d*SR); p=int(SR/f); buf=np.convolve(rng.uniform(-1,1,p),np.ones(7)/7,'same'); out=np.empty(n)
    for i in range(n): out[i]=buf[i%p]; buf[i%p]=0.994*0.5*(buf[i%p]+buf[(i+1)%p])
    return out*np.minimum(1,np.arange(n)/200)
def addm(t,sig,vol,pan=0.0):
    i=int(round(t*SR))%N; idx=(i+np.arange(len(sig)))%N      # wraps, so the bed loops without a seam
    np.add.at(MUS[:,0],idx,sig*vol*np.sqrt((1-pan)/2)); np.add.at(MUS[:,1],idx,sig*vol*np.sqrt((1+pan)/2))
BEAT=42.14/64; CH=[(110.0,[220.0,261.63,329.63]),(110.0,[220.0,261.63,329.63]),(87.31,[174.61,220.0,261.63]),(98.0,[196.0,246.94,293.66])]*4
cache={}
for bar,(bass,tri) in enumerate(CH):
    t0=bar*4*BEAT; x=np.arange(int(2.4*SR))/SR; addm(t0,np.sin(2*np.pi*bass*x)*np.exp(-x*1.6)*np.minimum(1,x*150),0.09)
    seq=[tri[0],tri[2],tri[1],tri[2],tri[0]*2,tri[2],tri[1],tri[2]] if bar%2==0 else [tri[0],tri[1],tri[2],tri[1],tri[2],tri[0]*2,tri[2],tri[1]]
    for k,f in enumerate(seq):
        if (bar%4==3 and k in (5,7)) or (bar%2==1 and k==1): continue
        if f not in cache: cache[f]=pluck(f)
        addm(t0+k*BEAT/2,cache[f],0.085*(1.0 if k%4==0 else 0.7),pan=0.3 if k%2 else -0.3)
    for k in (2,6):
        n=int(0.05*SR); addm(t0+k*BEAT/2,nz_:=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*90),0.012)
x=np.arange(N)/SR; MUS+=(sum(np.sin(2*np.pi*f*x) for f in (220,330))*0.006)[:,None]     # 220 and 330 Hz complete whole cycles in 20 s
g=np.ones(N); e=np.clip(np.minimum((x-35.45)/0.3,(36.08-x)/0.05),0,1); g=1-0.7*e; MUS*=g[:,None]
_WO=[0.0, 2.75, 3.21, 6.19, 6.73, 7.74, 7.94, 9.71, 9.94, 10.89, 11.25, 13.2, 13.57, 14.65, 15.07, 16.37, 16.58, 18.83, 19.6, 20.79, 21.29, 24.04, 24.44, 25.89, 26.29, 27.5, 27.6, 29.2, 29.33, 29.92, 30.38, 30.76, 31.17, 32.75, 33.12, 35.22, 35.76, 36.81, 37.18, 38.02, 38.41, 41.01, 41.22, 42.02, 42.4]
_WN=[0.0, 2.75, 3.05, 6.03, 6.23, 7.24, 7.34, 9.11, 9.23, 10.18, 10.4, 12.35, 12.5, 13.58, 13.8, 15.1, 15.22, 17.47, 17.77, 19.14, 19.358, 21.976, 22.091, 23.711, 23.908, 25.408, 25.628, 28.438, 28.891, 29.298, 29.755, 30.368, 30.772, 32.072, 32.222, 34.562, 34.812, 35.912, 36.062, 36.972, 37.192, 39.982, 40.302, 41.842, 42.14]
fwd=lambda t: float(np.interp(t,_WO,_WN))
_put=put
def put(t,key,vol,dur=None,nth=0,trim=None,fade=0.03,peak_at=None,end_at=None): _put(fwd(t),key,vol,dur,nth,trim,fade,None if peak_at is None else fwd(peak_at),end_at)
def band(n,lo,hi):
    x=rng.standard_normal(n); F=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR); m=np.exp(-((np.log(f+1)-np.log((lo*hi)**.5))**2)/(2*(np.log(hi/lo)/2.2)**2)); y=np.fft.irfft(F*m,n); return y/np.abs(y).max()
def add2(B,t,sig,vol=1.0,pan=0.0):
    i=int(fwd(t)*SR); n=min(len(sig),N-i)
    if n<=0 or i<0: return
    p=np.broadcast_to(np.asarray(pan,float),(len(sig),))[:n]; B[i:i+n,0]+=sig[:n]*vol*np.sqrt((1-p)/2); B[i:i+n,1]+=sig[:n]*vol*np.sqrt((1+p)/2)
# ---- effects, each a different texture ----
def air(t,d,vol,direction=1):
    n=int(d*SR); u=np.linspace(0,1,n); e=np.sin(np.pi*u)**2.2; s=e*((1-e)*band(n,300,1200)+e*band(n,900,3800)); add2(FX,t,s,vol,pan=direction*(u*1.2-0.6))
def paper(t,vol=0.2,d=0.22):
    n=int(d*SR); u=np.arange(n)/n; s=band(n,1800,7000)*np.minimum(1,u*30)*(1-u)**1.6*(0.6+0.4*np.sin(2*np.pi*23*u)); add2(FX,t,s,vol)
def water(t,d,vol):
    n=int(d*SR); u=np.linspace(0,1,n); s=band(n,500,2600)*(0.55+0.45*np.sin(2*np.pi*7.3*u*d)*np.sin(2*np.pi*1.9*u*d))*np.sin(np.pi*u)**0.6+0.5*band(n,2500,6000)*np.sin(np.pi*u)**0.6*(0.5+0.5*band(n,4,14)); add2(FX,t,s,vol,pan=u*0.5-0.25)
def tick(t,vol=0.3):
    n=int(0.05*SR); xx=np.arange(n)/SR; add2(FX,t,np.sin(2*np.pi*2600*xx)*np.exp(-xx*160),vol)
def coin(t,vol=0.3):
    n=int(0.9*SR); xx=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f*xx)*np.exp(-xx*d)*a for f,d,a in ((2093,9,1),(3136,12,.7),(4186,16,.5),(5274,22,.35),(6272,30,.2)))+band(n,3000,9000)*np.exp(-xx*120)*0.6
    add2(FX,t,s,vol); add2(FX,t+0.09,s*0.6,vol)
def swell(t,d,vol,f0=55,f1=105):
    n=int(d*SR); u=np.linspace(0,1,n); s=np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*u**2)/SR)*u**1.5*0.8+band(n,250,1400)*u**2.2*0.7+band(n,1500,5000)*u**3*0.35; add2(FX,t,s,vol)
def impact(t,vol=0.8):
    n=int(1.6*SR); xx=np.arange(n)/SR; s=np.sin(2*np.pi*np.cumsum(46+70*np.exp(-xx*18))/SR)*np.exp(-xx*2.8)+0.5*band(n,150,900)*np.exp(-xx*7)+0.25*band(n,1500,6000)*np.exp(-xx*18); add2(FX,t,s,vol)
def chime(t,vol=0.22):
    n=int(2.2*SR); xx=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f*xx)*np.exp(-xx*(2.2+i*0.5)) for i,f in enumerate((880,1108.7,1318.5,1760)))*np.minimum(1,xx*300); add2(FX,t,s,vol)

def tk(t,vol,f=2600):
    n=int(0.05*SR); xx=np.arange(n)/SR; add2(FX,t,np.sin(2*np.pi*f*xx)*np.exp(-xx*160),vol)

def tk(t,vol,f=2600):
    n=int(0.05*SR); xx=np.arange(n)/SR; add2(FX,t,np.sin(2*np.pi*f*xx)*np.exp(-xx*160),vol)
X="Multimedia Internet CD-Rom Flash "
WS,WC,WD,WW=X+"Whoosh 02.wav",X+"Whoosh 32.wav",X+"Whoosh Short 39.wav",X+"Whoosh Short 01.wav"      # soft airy / crisp airy / dry swipe / whip
POP,BLOOP,TAP,SWISH=X+"Whoosh Short 20.wav",X+"Click Mechanical 33.wav",X+"Click Mechanical 43.wav",X+"Pop Up Short 07.wav"
CLINK,JING,COUNT="Flash Ding 35.wav","Coins Jingle In Hand 14.wav","Coins Movement Counting Multiple 39.wav"
SCR,SCRIB,THUD,BASS,BELL,PING="Coins Sliding On Wood Table Two Times 01.wav","Wood Box Closing Box 02.wav","Telephone Book Set Down 01.wav","Blast Short Hit 02.wav","Bell Chime 01.wav","Bell Hit 04.wav"
put(0.0,WS,0.16,peak_at=0.35); put(0.25,"Foley Paper Unroll 01.wav",0.16,trim=0.9); put(0.08,POP,0.22)
put(1.5,POP,0.22); put(1.62,BLOOP,0.26); put(1.75,CLINK,0.26,trim=0.8)
swell(3.2,0.7,0.08,90,160); put(3.28,POP,0.2); paper(3.5,0.13); put(3.52,TAP,0.14)
water(4.9,1.4,0.20); put(4.2,WC,0.10,peak_at=4.9); swell(6.7,2.9,0.11); put(9.93,POP,0.2); put(10.27,BLOOP,0.2)
put(11.2,WS,0.2,peak_at=12.3); put(13.57,TAP,0.22); put(13.68,POP,0.2); put(13.92,BLOOP,0.22); put(13.95,"Water Wave Splash Single 04.wav",0.13,trim=1.6)
put(14.9,WC,0.34,peak_at=15.9); put(16.9,TAP,0.24); put(17.36,POP,0.22); put(17.62,BLOOP,0.24); put(17.66,JING,0.30,trim=0.9)
put(19.6,THUD,0.34,trim=0.8); put(19.72,BLOOP,0.2); put(20.9,WC,0.26,peak_at=21.9); put(22.72,POP,0.2); put(22.9,THUD,0.3,trim=0.8)
put(24.3,WD,0.28,peak_at=24.9); put(25.15,BASS,0.34,trim=1.2); put(25.32,POP,0.2); put(25.62,BLOOP,0.18); put(26.42,BLOOP,0.2); put(26.46,CLINK,0.2,trim=0.7)
put(27.5,WC,0.34,peak_at=28.4); put(29.33,POP,0.2); put(29.6,SWISH,0.34); impact(29.85,0.12)
swell(30.0,0.45,0.16,90,170); put(30.4,BASS,0.3,trim=1.0); put(30.42,PING,0.16,trim=1.5)
put(31.66,POP,0.22); put(31.78,BLOOP,0.24); put(31.82,COUNT,0.30,trim=1.1)
swell(33.1,2.1,0.2,70,150)
for i,tt in enumerate(np.arange(33.15,35.2,0.11)): tick(tt,0.035+0.03*i/19)
put(35.22,TAP,0.26); put(35.3,WW,0.3,peak_at=35.56); put(35.6,"Foley Paper Unfold Fast 01.wav",0.2,trim=0.6); put(35.9,SCRIB,0.34,trim=1.15); put(36.0,SCR,0.2,trim=1.0)
put(36.95,WD,0.24,peak_at=37.14); impact(37.2,0.5); put(37.2,BASS,0.36,trim=1.2); put(37.22,BELL,0.2,trim=2.2)
for i in range(15): tk(38.5+i*0.15,0.15+0.008*i,1500*2**(i/14))
put(40.62,PING,0.14,trim=1.5); put(40.6,WS,0.14,peak_at=41.7)
_put(40.602,POP,0.22); _put(40.922,BLOOP,0.26); _put(41.002,CLINK,0.28,trim=0.9)
# ---- voice: the long pause after the hook is cut ----
v=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","voice/v11.wav","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(np.float64)[:N]
V=np.zeros(N); V[:len(v)]=v; env=np.abs(V); k=int(0.25*SR); env=np.convolve(env,np.ones(k)/k,'same'); duck=1-0.62*np.clip(env/0.04,0,1)
FX*=np.minimum(1,np.minimum(x/0.02,(D-x)/0.15))[:,None]
ten=np.clip(np.minimum((x-17.6)/0.5,(25.5-x)/0.5),0,1); Fm=np.fft.rfft(MUS,axis=0); fq=np.fft.rfftfreq(N,1/SR); LP=np.fft.irfft(Fm*(1/(1+(fq/600)**4))[:,None],N,axis=0); MUS=MUS*(1-ten)[:,None]+LP*(ten*0.9)[:,None]
sil=np.clip(np.minimum((x-28.38)/0.04,(28.93-x)/0.04),0,1); low=np.clip(np.minimum((x-28.9)/0.05,(30.74-x)/0.05),0,1); MUS*=((1-sil)*(1-0.62*low))[:,None]
for tt in np.arange(30.76,D-1.2,BEAT/4):
    n_=int(0.045*SR); addm(tt,rng.standard_normal(n_)*np.exp(-np.arange(n_)/SR*110),0.016 if int(round((tt-30.76)/(BEAT/4)))%2 else 0.028); MUS+=((np.sin(2*np.pi*55*x)+0.6*np.sin(2*np.pi*82.5*x)+0.3*np.sin(2*np.pi*110*x)*(0.6+0.4*np.sin(2*np.pi*0.7*x)))*0.05*ten)[:,None]
def out(name,mus):
    MIX=MUS*2.0*mus*duck[:,None]+FX*0.75; F=np.fft.rfft(MIX,axis=0); f=np.fft.rfftfreq(N,1/SR); F*=(1/np.sqrt(1+(90/np.maximum(f,1))**4))[:,None]; MIX=np.fft.irfft(F,N,axis=0)
    MIX=np.tanh(MIX*3.0)/np.tanh(3.0)*0.34+V[:,None]*1.15; MIX=np.tanh(MIX*1.1)/np.tanh(1.1)*0.8
    w=wave.open(name,"wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((MIX*32767).astype(np.int16).tobytes()); w.close()
out("sound11.wav",1.0); out("sound11-nomusic.wav",0.0); print(len(v)/SR)
