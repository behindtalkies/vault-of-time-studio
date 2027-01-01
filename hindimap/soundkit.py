"""Zoomed Map sound kit: effects made by code, small sound files, and an optional suspense music bed.
Use:  from soundkit import *;  start(44.0);  whoosh, hit and pop calls ...;  finish('out.wav', lufs=-18)
Times are seconds in the video. If the owner's Adobe files are in sounds/adobe, they are used; otherwise the free ones in sounds/free."""
import numpy as np,wave,subprocess,json,os,glob,re
KIT=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'')
SR=44100;N=0;D=0;x=MUS=FX=None;rng=np.random.default_rng(5);USED=[];cache={};BT=60/92;STOP=GO=END=0;P={}
def start(seconds,seed=5):                           # call first: empties both tracks
    global N,D,x,MUS,FX,rng;D=seconds;N=int(round(D*SR));x=np.arange(N)/SR;MUS=np.zeros((N,2));FX=np.zeros((N,2));rng=np.random.default_rng(seed);USED.clear()
FREE={'Blast Short Hit 02':'bass_hit','Whoosh 02':'whoosh_soft','Whoosh 32':'whoosh_crisp','Whoosh Short 39':'whoosh_dry','Whoosh Short 01':'whoosh_whip','Whoosh Short 20':'pop','Click Mechanical 33':'bloop','Click Mechanical 43':'click','Pop Up Short 07':'swish','Telephone Book Set Down 01':'thud','Object Dropped Ground Dull Thud 06':'thud_dull','Water Splash Hands Big Splash 05':'splash'}
_pcm={}
def load(key,dur=None,nth=0):                        # Adobe name -> Adobe file if present, else the free stand-in
    if key not in _pcm:
        f=[p for p in glob.glob(KIT+'sounds/adobe/**/*.wav',recursive=True) if key in os.path.basename(p)] or [KIT+f'sounds/free/{v}.wav' for k,v in FREE.items() if k in key] or glob.glob(KIT+f'sounds/free/{key}*.wav')
        if not f:raise FileNotFoundError('no sound for '+key)
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f[0],'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(np.float64);nz=np.where(np.abs(a).max(1)>.004)[0];a=a[nz[0]:nz[-1]+1];_pcm[key]=(a/max(1e-6,np.abs(a).max()),os.path.basename(f[0]))
    return _pcm[key]
fwd=lambda t:t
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
def drone(t0,t1,f,vol):
    i,j=int(t0*SR),min(N,int(t1*SR));y=x[:j-i];e=np.clip(np.minimum(y/1.2,(t1-t0-y)/.8),0,1);s=(np.sin(2*np.pi*f*y)+.55*np.sin(2*np.pi*f*1.003*y+1)+.35*np.sin(2*np.pi*f*2*y)*(.6+.4*np.sin(2*np.pi*.23*y))+.12*np.sin(2*np.pi*f*3*y))*e*vol;MUS[i:j]+=s[:,None]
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
def horn(t,vol,f=98,d=1.7):
    n=int(d*SR);y=np.arange(n)/SR;e=np.minimum(1,y/.18)*np.minimum(1,(d-y)/.55);s=sum(np.sin(2*np.pi*f*h*y*(1+.0012*np.sin(2*np.pi*4*y)))*a for h,a in((1,1),(1.498,.7),(2,.55),(3,.4),(4,.22),(5,.12)))*e;s=np.convolve(s,np.ones(24)/24,'same');s/=np.abs(s).max();add2(FX,t,s,vol);add2(FX,t+.28,s*.35,vol,.4)
def rumble(t,d,vol):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,45,160)*np.clip(np.minimum(u*8,(1-u)*6),0,1);add2(FX,t,s,vol)
def wind(t0,d,vol,lo=160,hi=900):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,lo,hi)*np.clip(np.minimum(u*6,(1-u)*5),0,1)*(.65+.35*np.sin(2*np.pi*.35*np.arange(n)/SR+1));add2(FX,t0,s,vol)
def hiss(t0,d,vol):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,1800,6500)*np.sin(np.pi*u)**.7;add2(FX,t0,s,vol,pan=u*1.6-.8)

def scratch(t0,d,vol,rate=9):
    n=int(d*SR);y=np.arange(n)/SR;s=band(n,1500,5200);e=(.45+.55*np.abs(np.sin(np.pi*rate*y+.8*np.sin(5*y))))*np.minimum(1,np.minimum(y*30,(d-y)*20));add2(FX,t0,s*e,vol)
def crack(t0,vol,seed=1):
    g=np.random.default_rng(seed)
    for i in range(7):
        n=int(g.uniform(.02,.09)*SR);y=np.arange(n)/SR;s=band(n,500,6500)*np.exp(-y*g.uniform(40,110));add2(FX,t0+g.uniform(0,.35)*(i>0),s,vol*g.uniform(.4,1),pan=g.uniform(-.7,.5))


SPLASH='Water Splash Hands Big Splash 05.wav';DROP='Impact Object Dropped Ground Dull Thud 06.wav'
hit=H=lambda t,a=.90,m=.8:(put(t,THUD,a,trim=1.0),impact(t,m))          # headline or name lands
def cut(t,s=WC):put(t-.30,s,.28,peak_at=t)                              # whoosh that peaks on a scene change
CUTS=cut
def air_bed(vol=.045):                               # quiet open air under everything, so there is never dead silence
    b=band(N,110,1100);b=b/np.sqrt((b**2).mean());add2(FX,0,b*(.8+.2*np.sin(2*np.pi*.13*x))*np.minimum(1,x*3),vol)
def music(**p):                                      # suspense bed. key (semitones), prog 0/1, STOP/GO = dead stop on the twist, END = last chord, hot/dark = [(from,to)], ly = ([times],[loudness])
    global MUS,P,STOP,GO,END;P=dict(D=D,key=0,prog=0,STOP=D*.6,GO=D*.6+.4,END=D-1.8,hot=[],dark=[],ly=([0,D],[1.6,1.6]));P.update(p)
    TR=2**(P.get('key',0)/12);C1=[(f*TR,[q*TR for q in c]) for f,c in [[(65.41,[261.63,311.13,392.0]),(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(49.0,[196.0,246.94,293.66])],[(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(43.65,[174.61,207.65,261.63]),(49.0,[196.0,246.94,293.66])]][P.get('prog',0)]]
    inr=lambda t,k:any(p<=t<q for p,q in P[k]);STOP,GO,END=P['STOP'],P['GO'],P['END'];bar=0;t=0.
    while t<P['D']-.4:
        f0,tri=C1[bar%4];hot=inr(t,'hot');dark=inr(t,'dark');drone(t,min(t+4*BT+.6,D-.2),f0,.034 if dark else .029)
        pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
        for k in range(8):
            tt=t+k*BT/2
            if STOP-.05<tt<GO-.05 or tt>P['GO']+.6:continue
            if dark:
                if k%4==0:low(tt,f0,.30,.65)
                if k%4==1:low(tt-.12,f0,.18,.5)
                if k%2==0:pl(tt,tri[pat[k]]*.5,.045,.3 if k%4 else -.3)
                continue
            pl(tt,tri[pat[k]]*(1 if k%4 else .5),.066*(1 if k%4==0 else .7),.35 if k%2 else -.35);low(tt,f0,(.13 if k%2==0 else .06) if hot else (.10 if k%4==0 else 0),.35)
            if tt<END:shk(tt+BT/4,.017 if hot else .010);shk(tt,.009)
        t+=4*BT;bar+=1
    g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,*P['ly']);MUS*=(g*ly)[:,None]
    for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
        i=int((P['END']-.03)*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*TR*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
    for d0,d1 in P['dark']:
        i,j=int(d0*SR),int(d1*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
        for f,v in((32.7,.06),(65.41,.06),(69.3,.034),(130.81,.026),(138.59,.02)):MUS[i:j]+=(np.sin(2*np.pi*f*y+2*np.sin(2*np.pi*4.3*y)/max(1,f/70))*e*v*(.75+.25*np.sin(2*np.pi*.3*y)))[:,None]
def _loud(f):r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
def _save(f,y):
    w=wave.open(f,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes());w.close()
def finish(out,lufs=-18.,peak=-2.6,voice=None,music_level=1.5):
    """Effects + music (+ voice file). The music and effects dip under the voice. Loudness: -18 for a part of a long video, -14 for a finished Short."""
    M=FX*(.62 if voice else 1.);k=np.ones(N)
    if voice:
        v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',voice,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)[:N];V=np.zeros(N);V[:len(v)]=v;n=int(.22*SR);k=np.clip(np.convolve(np.abs(V),np.ones(n)/n,'same')/.05,0,1);M=FX*.62*(1-.42*k)[:,None]+MUS*music_level*(1-.45*k)[:,None]+V[:,None]
    else:M=M+MUS*music_level
    M=M*np.minimum(1,(D-x)/.35)[:,None];M=np.tanh(M/max(1e-9,np.abs(M).max())*1.6)*.7;_save(out,M)
    for _ in range(2):
        y=M*10**((lufs-_loud(out))/20) if _==0 else y*10**((lufs-_loud(out))/20);pk=10**(peak/20);a=np.abs(y);k_=.6*pk;y=np.where(a>k_,np.sign(y)*(k_+(pk-k_)*np.tanh((a-k_)/(pk-k_))),y);_save(out,y)
    print('sound: %.1f LUFS, %d file sounds'%(_loud(out),len(USED)))
__all__=[n for n in list(globals()) if not n.startswith('_')]
