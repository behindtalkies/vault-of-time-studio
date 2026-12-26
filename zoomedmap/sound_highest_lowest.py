import re,numpy as np
src=open('/home/claude/vault-of-time-studio/zoomedmap/sound_louisiana.py').read()
a=src.index("import numpy");b=src.index("BEAT=42.14/64");c=src.index("def band(");d=src.index("put(0.0,WS,0.16")
exec(src[a:b].replace("D=42.14","D=55.0")+"\nfwd=lambda t:t\n"+src[c:d])
s5=open('/home/claude/v5/snd.py').read()
exec(s5[s5.index("x=np.arange(N)/SR"):s5.index("C1=[")].replace("BT=60/92","BT=60/92"))
exec(s5[s5.index("cache={}"):s5.index("STOP,GO,END")])
exec(s5[s5.index("def rumble("):s5.index("G=\"Liquid")])
# ---- music: suspense. ticking curiosity, dead stop on zero, courtroom pulse, darker for the professor, last chord resolves
C1=[(65.41,[261.63,311.13,392.0]),(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(49.0,[196.0,246.94,293.66])]
STOP,GO,END=20.82,20.96,54.08;bar=0;t=0.
while t<48.2:
    f0,tri=C1[bar%4];hot=0<=t<5.7 or 16.8<t<19 or 20.9<t<29.5 or 38<t<48 or 50.9<t;dark=34.7<t<38;drone(t,min(t+4*BT+.6,54.1),f0,.034 if dark else .029)
    pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
    for k in range(8):
        tt=t+k*BT/2
        if STOP-.05<tt<GO-.05 or 48.4<tt:continue
        if dark:
            if k%4==0:low(tt,f0,.30,.65)
            if k%4==1:low(tt-.12,f0,.18,.5)
            if k%2==0:pl(tt,tri[pat[k]]*.5,.045,.3 if k%4 else -.3)
            continue
        pl(tt,tri[pat[k]]*(1 if k%4 else .5),.066*(1 if k%4==0 else .7),.35 if k%2 else -.35);low(tt,f0,(.13 if k%2==0 else .06) if hot else (.10 if k%4==0 else 0),.35)
        if tt<END:shk(tt+BT/4,.017 if hot else .010);shk(tt,.009)
    t+=4*BT;bar+=1
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,1.4,2.44,3.6,4.8,5.8,6.4,7.9,9.6,10.5,11.4,12.1,13.9,15.6,16.1,16.9,17.5,18.4,19.1,20.2,20.8,20.98,22.3,23.6,25.0,26.2,27.2,27.9,28.8,29.6,31.0,32.3,32.8,34.0,34.7,36.3,37.2,38.1,38.8,39.8,40.5,41.2,42.1,43.0,44.9,46.4,47.3,48.1,49.3,50.0,51.0,52.0,53.1,54.08,55.0],[1.5,1.4,1.7,1.6,1.4,1.1,1.4,1.1,1.5,1.6,1.1,1.3,1.1,1.4,1.4,1.2,1.7,1.3,1.1,1.4,.95,1.6,1.6,1.3,1.6,1.4,1.5,1.5,1.4,1.0,1.4,1.2,1.5,1.2,1.0,1.5,1.3,1.2,1.8,1.4,1.7,1.4,1.1,1.3,1.4,1.6,1.4,1.0,1.4,1.1,1.4,1.4,1.5,1.7,1.2]);g*=np.clip(np.maximum((20.83-x)/.05,(x-20.96)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(54.06*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(20.96*SR),int(29.5*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
for f,v in((32.7,.06),(65.41,.06),(69.3,.034),(130.81,.026),(138.59,.02)):MUS[i:j]+=(np.sin(2*np.pi*f*y+2*np.sin(2*np.pi*4.3*y)/max(1,f/70))*e*v*(.75+.25*np.sin(2*np.pi*.3*y)))[:,None]
# ---- effects
def wind(t0,d,vol,lo=160,hi=900):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,lo,hi)*np.clip(np.minimum(u*6,(1-u)*5),0,1)*(.65+.35*np.sin(2*np.pi*.35*np.arange(n)/SR+1));add2(FX,t0,s,vol)
def hiss(t0,d,vol):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,1800,6500)*np.sin(np.pi*u)**.7;add2(FX,t0,s,vol,pan=u*1.6-.8)
G="Liquid Water " if 0 else "Water "
ST_,GV="Impact Object Dropped Ground Dull Thud 06.wav",THUD

G_="foley/Foley/Foley ";WCK=G_+"Wood Creak 03.wav";BLK=G_+"Movement Wood Slide On Wood Short 01.wav"

def scratch(t0,d,vol,rate=9):
    n=int(d*SR);y=np.arange(n)/SR;s=band(n,1500,5200);e=(.45+.55*np.abs(np.sin(np.pi*rate*y+.8*np.sin(5*y))))*np.minimum(1,np.minimum(y*30,(d-y)*20));add2(FX,t0,s*e,vol)
def crack(t0,vol,seed=1):
    g=np.random.default_rng(seed)
    for i in range(7):
        n=int(g.uniform(.02,.09)*SR);y=np.arange(n)/SR;s=band(n,500,6500)*np.exp(-y*g.uniform(40,110));add2(FX,t0+g.uniform(0,.35)*(i>0),s,vol*g.uniform(.4,1),pan=g.uniform(-.7,.5))

put(0,THUD,.90,trim=1.0);impact(0,.9);chime(.02,.24);wind(0,5.8,.44,200,1500);put(1.4,TAP,.22);swell(2.3,2.6,.62,120,1600);put(2.46,THUD,.98,trim=1.0);impact(2.46,.9);put(4.22,THUD,.82,trim=.9)
put(5.45,WC,.30,peak_at=5.74);put(5.84,THUD,.74,trim=.9);put(6.44,THUD,.70,trim=.9);tk(6.44,.24,659);wind(5.7,5.4,.38,300,2000)
put(7.57,WS,.30,peak_at=7.86);swell(8.0,2.5,.60,150,2000);[tk(8.2+i*.1,.13,392+28*i) for i in range(22)];put(10.42,THUD,.98,trim=1.1);impact(10.42,.9);chime(10.44,.34)
put(11.03,WD,.28,peak_at=11.32);put(11.40,THUD,.78,trim=.9);impact(11.40,.4);put(12.14,THUD,.66,trim=.9);put(12.2,G_+"Stone Scrape Single .wav",.24,trim=.3)
put(13.63,WC,.28,peak_at=13.92);swell(14.1,1.9,.50,900,110);[tk(14.3+i*.1,.13,880-34*i) for i in range(17)];put(15.8,THUD,.94,trim=1.0);impact(15.8,.8);put(16.08,TAP,.24)
put(16.58,WS,.30,peak_at=16.88);put(17.0,SWISH,.36);[tk(17.0+i*.06,.13,440+36*i) for i in range(15)];put(17.48,THUD,1.0,trim=1.1);impact(17.48,1.0);chime(17.5,.28)
put(18.76,WD,.28,peak_at=19.05);put(19.15,POP,.30);put(19.3,POP,.30);put(19.64,THUD,.84,trim=.9);impact(19.64,.5)
put(20.98,THUD,.98,trim=1.1);impact(20.98,.9);rumble(21.6,4.0,1.1);[put(21.9+i*.30,G_+"Stone Scrape Single .wav",.36,trim=.3) for i in range(12)];put(22.26,THUD,.92,trim=1.0);impact(22.26,.7);[put(23.2+i*.27,G_+"Telephone Book Set Down 01.wav",.30,trim=.16) for i in range(7)];put(24.98,THUD,.96,trim=1.0);impact(24.98,.9)
swell(26.1,1.2,.52,100,1400);put(26.14,THUD,.90,trim=1.0);rumble(26.1,3.0,1.0);put(26.6,POP,.30);chime(26.62,.22);swell(27.7,1.1,.50,900,90);put(27.78,THUD,.98,trim=1.1);impact(27.78,.8);put(28.1,POP,.26);put(28.7,THUD,.80,trim=.9)
put(29.23,WC,.28,peak_at=29.52);put(29.62,TAP,.24);put(31.0,THUD,.84,trim=.9);impact(31.0,.5);wind(31.8,2.8,.52,200,1600);put(32.74,THUD,.92,trim=1.0);impact(32.74,.7);put(32.8,"Water Splash Hands Big Splash 05.wav",.40,trim=1.8);put(33.3,POP,.32)
put(34.37,WS,.28,peak_at=34.66);wind(34.6,3.4,.34,500,2600);put(34.74,TAP,.22);put(36.26,THUD,.98,trim=1.1);impact(36.26,.9);swell(36.2,1.5,.40,300,1800);put(36.68,THUD,.70,trim=.9)
put(37.73,WD,.28,peak_at=38.02);put(38.04,"Water Splash Hands Big Splash 05.wav",.56,trim=2.8);put(38.48,THUD,.90,trim=1.0);put(38.74,THUD,.9,trim=1.4);rumble(38.7,1.6,1.4);impact(38.76,1.0);put(39.74,TAP,.24);put(39.2,"Water Splash Hands Big Splash 05.wav",.40,trim=2.0);put(40.42,THUD,.94,trim=1.0);impact(40.42,.7);chime(40.44,.26)
put(40.64,WC,.26,peak_at=40.92);put(41.22,THUD,.72,trim=.9)
put(41.78,WS,.28,peak_at=42.07);put(42.1,TAP,.24);put(42.92,THUD,.80,trim=.9);[put(42.4+i*.19,TAP,.13) for i in range(28)];[tk(43.0+i*.13,.11,440+16*i) for i in range(36)];put(44.92,THUD,.62,trim=.9);swell(45.2,2.4,.46,120,1500);put(47.19,THUD,.96,trim=1.0);impact(47.19,.8);put(47.1,POP,.34);chime(47.1,.26)
put(47.73,WD,.26,peak_at=48.02);put(48.12,TAP,.24);rumble(48.1,3.0,.9);[put(48.4+i*.4,G_+"Stone Scrape Single .wav",.26,trim=.3) for i in range(6)];put(48.52,THUD,.88,trim=1.0);impact(48.52,.6)
put(50.6,WC,.32,peak_at=50.9);wind(50.9,4.0,.40,200,1500);put(51.02,THUD,.84,trim=.9);swell(51.2,1.4,.50,120,1500);put(51.9,POP,.32);tk(51.9,.24,659);put(53.04,THUD,.92,trim=1.0);impact(53.04,.7);swell(53.2,.9,.44,900,110);put(53.4,POP,.32);put(54.08,THUD,1.0,trim=.9);impact(54.08,.9)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
