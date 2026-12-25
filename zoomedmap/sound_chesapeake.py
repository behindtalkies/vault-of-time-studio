import re,numpy as np
src=open('/home/claude/vault-of-time-studio/zoomedmap/sound_louisiana.py').read()
a=src.index("import numpy");b=src.index("BEAT=42.14/64");c=src.index("def band(");d=src.index("put(0.0,WS,0.16")
code=src[a:b].replace("D=42.14","D=60.5")+"\nfwd=lambda t:t\n"+src[c:d]
exec(code)
x=np.arange(N)/SR
# ---- music: suspense, kept low. dark pulse and plucks in D minor, dead stop on the gap, then a driving pulse that resolves
BT=60/92; sec=lambda b:b*BT
def drone(t0,t1,f,vol):
    i,j=int(t0*SR),min(N,int(t1*SR));y=x[:j-i];e=np.clip(np.minimum(y/1.2,(t1-t0-y)/.8),0,1);s=(np.sin(2*np.pi*f*y)+.55*np.sin(2*np.pi*f*1.003*y+1)+.35*np.sin(2*np.pi*f*2*y)*(.6+.4*np.sin(2*np.pi*.23*y))+.12*np.sin(2*np.pi*f*3*y))*e*vol;MUS[i:j]+=s[:,None]
C1=[(73.42,[293.66,349.23,440.0]),(73.42,[293.66,349.23,440.0]),(58.27,[233.08,293.66,349.23]),(55.0,[220.0,277.18,329.63])]
cache={}
def pl(t,f,v,pan):
    if f not in cache:cache[f]=pluck(f,1.3)
    s=cache[f];i=int(t*SR);n=min(len(s),N-i)
    if n>0:MUS[i:i+n,0]+=s[:n]*v*np.sqrt((1-pan)/2);MUS[i:i+n,1]+=s[:n]*v*np.sqrt((1+pan)/2)
def low(t,f,v,d=.5):
    n=int(d*SR);y=np.arange(n)/SR;s=np.sin(2*np.pi*f*y+.4*np.sin(2*np.pi*f*2*y))*np.exp(-y*5)*np.minimum(1,y*220);i=int(t*SR);n=min(n,N-i)
    if n>0:MUS[i:i+n]+=(s[:n]*v)[:,None]
def shk(t,v):
    n=int(.05*SR);s=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*100);s=s-np.convolve(s,np.ones(6)/6,'same');i=int(t*SR);n=min(n,N-i)
    if n>0:MUS[i:i+n]+=(s[:n]*v)[:,None]
STOP,GO,END=32.02,33.44,57.45
bar=0;t=0.
while t<58.0:
    f0,tri=C1[bar%4];hot=t>=GO;drone(t,min(t+4*BT+.6,60.3),f0,.030 if not hot else .034)
    pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
    for k in range(8):
        tt=t+k*BT/2
        if STOP-.05<tt<GO-.05:continue
        if 24.4<tt<STOP:                                   # the fear: only a low heartbeat
            if k%4==0:low(tt,f0,.36,.7)
            if k%4==1:low(tt-.12,f0,.22,.55)
            continue
        pl(tt,tri[pat[k]]*(1 if k%4 else .5),.070*(1 if k%4==0 else .72)*(1.1 if hot else 1),.35 if k%2 else -.35)
        low(tt,f0,(.13 if k%2==0 else .07) if hot else (.10 if k%4==0 else 0),.35)
        if hot and tt<END:shk(tt+BT/4,.020);shk(tt,.010)
    t+=4*BT;bar+=1
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,1.3,3.4,8.4,9,13.5,14.4,19,22,24.4,33.4,38.9,42.4,43.4,46.4,49,51.8,53.4,57.4,60.5],[1.0,1.15,.75,.8,1.0,1.35,.65,.85,1.2,1.2,1.35,1.0,1.4,1.0,1.55,1.35,.8,1.35,1.75,1.1]);MUS*=(g*ly)[:,None]
for f,v in((146.83,.05),(220.0,.035),(293.66,.045),(349.23,.03),(440.0,.02)):          # final chord, left to ring
    i=int(58.96*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.5)*np.minimum(1,y*60)*v)[:,None]
i,j=int(22.6*SR),int(32.0*SR);y=x[:j-i];e=np.clip(np.minimum(y/2.2,(9.4-y)/.25),0,1)
for f,v in((36.71,.07),(73.42,.085),(77.78,.05),(146.83,.036),(155.56,.03),(293.66,.014),(311.13,.013)):MUS[i:j]+=(np.sin(2*np.pi*f*y+2.2*np.sin(2*np.pi*4.6*y)/max(1,f/70))*e*v*(.75+.25*np.sin(2*np.pi*.31*y)))[:,None]
for k in range(int(4.0/(BT/4))):shk(53.45+k*BT/4,.016+.00055*k)
for f in(146.83,220.,293.66,440.):
    i=int(53.4*SR);j=int(57.45*SR);y=x[:j-i];MUS[i:j]+=(np.sin(2*np.pi*f*y)*np.clip(y/4.0,0,1)**1.6*np.minimum(1,(4.05-y)/.05)*.022)[:,None]
# ---- extra sounds
def horn(t,vol,f=98,d=1.7):
    n=int(d*SR);y=np.arange(n)/SR;e=np.minimum(1,y/.18)*np.minimum(1,(d-y)/.55);s=sum(np.sin(2*np.pi*f*h*y*(1+.0012*np.sin(2*np.pi*4*y)))*a for h,a in((1,1),(1.498,.7),(2,.55),(3,.4),(4,.22),(5,.12)))*e;s=np.convolve(s,np.ones(24)/24,'same');s/=np.abs(s).max();add2(FX,t,s,vol);add2(FX,t+.28,s*.35,vol,.4)
def rumble(t,d,vol):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,45,160)*np.clip(np.minimum(u*8,(1-u)*6),0,1);add2(FX,t,s,vol)
def carp(t,vol,d=.8,pan=1):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,180,900)*np.sin(np.pi*u)**2;add2(FX,t,s,vol,pan=pan*(u*1.4-.7))
G="Liquid Water "
impact(0,.80);horn(.03,.72,74,2.6);horn(.03,.30,111,2.4);put(.0,THUD,.24,trim=.7);rumble(0,3.4,.60);water(0,3.4,.10);carp(.8,.18);carp(1.9,.18,pan=-1)
put(3.3,WD,.26,peak_at=3.44);carp(3.7,.13);carp(4.5,.15);put(4.9,G+"Water Splash Hands Big Splash 05.wav",.24,trim=1.3);put(5.02,POP,.18);put(5.6,G+"Water Blow Bubbles Into Water 08.wav",.13,trim=1.2)
put(5.8,WC,.22,peak_at=6.02);put(6.1,TAP,.26);put(7.56,TAP,.28);put(7.58,BLOOP,.2)
put(8.4,WS,.3,peak_at=9.2);put(9.2,POP,.17);put(10.24,BLOOP,.18);put(10.6,WC,.22,peak_at=11.5);put(11.5,SWISH,.26);put(11.5,POP,.2);put(12.6,TAP,.3)
for i in range(16):tk(11.3+i*.08,.10+.008*i,1400+55*i)
put(13.55,TAP,.24);put(13.8,TAP,.26);put(13.64,BLOOP,.2)
put(14.3,WC,.32,peak_at=15.2);put(15.75,TAP,.24);put(15.89,POP,.18);put(16.55,BLOOP,.2);horn(17.42,.08,110,1.1)
swell(19.2,2.4,.10,80,150);water(19.2,2.6,.10);put(21.6,TAP,.22);put(21.9,WD,.2,peak_at=22.15);put(22.72,THUD,.26,trim=.8);swell(23.4,1.0,.24,60,130);tick(23.63,.2)
impact(24.42,.85);impact(24.95,.40);put(24.38,"Impact Sliding Crash Car Crash 01.wav",.20,trim=1.8);put(24.5,"Foley Metal Creak Long 01.wav",.36,trim=2.6);rumble(24.42,4.4,.46);swell(30.3,1.7,.26,60,190);put(24.9,G+"Water Splash Wave Two Waves 01.wav",.20,trim=2.4);water(24.5,4.3,.07)
swell(26.3,1.4,.30,70,260);put(27.72,THUD,.60,trim=.9);impact(27.72,.36);rumble(26.88,1.9,.42)
put(28.8,WD,.22,peak_at=28.95);put(29.52,THUD,.34,trim=.7);tk(29.52,.2,500);put(31.75,SWISH,.24)
chime(32.51,.26);put(32.50,WW,.34,peak_at=32.52);tk(32.51,.34,1900);put(32.51,TAP,.34);water(32.55,1.0,.07)
put(33.3,WC,.2,peak_at=33.46);rumble(33.6,1.1,.28);put(34.5,THUD,.36,trim=.8);put(34.45,G+"Water Wave Splash Single 04.wav",.2,trim=1.5)
swell(35.25,1.6,.12,150,70);put(35.3,G+"Water Jug Bubbles In Bucket Of Water 02.wav",.16,trim=2.2);put(36.2,POP,.2);rumble(36.9,1.0,.28);put(37.85,THUD,.38,trim=.8);put(37.8,G+"Water Wave Splash Single 05.wav",.2,trim=1.5);put(38.05,TAP,.2)
put(38.8,WS,.3,peak_at=39.9);swell(39.3,2.5,.12,80,170);water(39.4,2.4,.08);put(41.84,POP,.22);put(41.86,TAP,.22);put(42.5,WC,.32,peak_at=43.0);put(43.36,TAP,.24);put(44.96,TAP,.27);put(45.28,THUD,.34,trim=.8);put(45.3,BLOOP,.2)
for i in range(4):put(46.48+i*.2,THUD,.24+.05*i,trim=.6);put(46.48+i*.2,TAP,.22+.02*i);tk(46.48+i*.2,.22,(880,988,1175,1319)[i])
put(49.0,WC,.28,peak_at=49.21);water(49.2,2.6,.07)
for i in range(4):put((50.4,50.6,50.8,51.0)[i],"Impact Object Dropped Ground Dull Thud 06.wav",.40+.03*i);put((50.4,50.6,50.8,51.0)[i],TAP,.30+.03*i);tk((50.4,50.6,50.8,51.0)[i],.30,(880,988,1175,1319)[i])
put(51.7,WS,.2,peak_at=51.86);put(52.4,THUD,.32,trim=.8);tick(52.4,.2);put(51.83,"Click Mechanical 24.wav",.46,trim=.3);put(51.93,TAP,.36);put(51.9,'Foley Metal Creak 01.wav',.12,trim=1.2);water(51.9,1.5,.08);put(53.3,WC,.22,peak_at=53.47);carp(53.6,.12);carp(54.3,.13,pan=-1);carp(54.9,.13);put(54.0,POP,.18)
put(55.3,WD,.22,peak_at=55.46);rumble(55.45,1.2,.32);carp(55.5,.18,1.1);swell(55.5,.8,.2,60,160);put(55.45,THUD,.5,trim=.7);impact(55.45,.55);carp(55.2,.30,.6);put(56.15,WC,.26,peak_at=56.33);put(56.32,THUD,.55,trim=.7);impact(56.32,.70);carp(56.05,.32,.6,pan=-1);swell(56.4,1.0,.18,80,170);put(57.0,G+"Water Splash Hands Big Splash 05.wav",.18,trim=1.2)
rumble(57.5,2.9,.28);horn(57.65,.20,82,2.2);carp(57.8,.13);carp(58.5,.12,pan=-1);water(57.6,2.8,.09)
# ---- mix
v=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i","voice.wav","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(np.float64)[:N]
V=np.zeros(N);V[:len(v)]=v;env=np.abs(V);k=int(.22*SR);env=np.convolve(env,np.ones(k)/k,'same');dk=np.clip(env/.05,0,1);FX*=np.minimum(1,np.minimum(x/.01,(D-x)/.35))[:,None];MUS*=np.minimum(1,(D-x)/.25)[:,None]
def out(n,vo=1,mu=1,fx=1):
    M=MUS*1.75*mu*(1-.45*dk)[:,None]+FX*.62*fx*(1-.42*dk)[:,None];F=np.fft.rfft(M,axis=0);f=np.fft.rfftfreq(N,1/SR);F*=(1/np.sqrt(1+(38/np.maximum(f,1))**4))[:,None];M=np.fft.irfft(F,N,axis=0);M=np.tanh(M*1.6)/1.6
    Y=M+V[:,None]*1.0*vo;w=wave.open(n,"wb");w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(Y*.72,-1,1)*32767).astype(np.int16).tobytes());w.close()
    return M
M=out('mix_raw.wav');out('bed.wav',0)
r=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9);sp=dk>.6;print('voice rms %.1f  bed under voice %.1f  bed in pauses %.1f'%(r(V[sp]),r(M[sp]),r(M[~sp])));print(sorted({n for _,n in USED}))
