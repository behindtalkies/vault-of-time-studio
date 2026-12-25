import re,numpy as np
src=open('/home/claude/vault-of-time-studio/zoomedmap/sound_louisiana.py').read()
a=src.index("import numpy");b=src.index("BEAT=42.14/64");c=src.index("def band(");d=src.index("put(0.0,WS,0.16")
exec(src[a:b].replace("D=42.14","D=58.9")+"\nfwd=lambda t:t\n"+src[c:d])
s5=open('/home/claude/v5/snd.py').read()
exec(s5[s5.index("x=np.arange(N)/SR"):s5.index("C1=[")].replace("BT=60/92","BT=60/92"))
exec(s5[s5.index("cache={}"):s5.index("STOP,GO,END")])
exec(s5[s5.index("def rumble("):s5.index("G=\"Liquid")])
# ---- music: suspense. ticking curiosity, dead stop on zero, courtroom pulse, darker for the professor, last chord resolves
C1=[(65.41,[261.63,311.13,392.0]),(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(49.0,[196.0,246.94,293.66])]
STOP,GO,END=29.86,30.36,55.2;bar=0;t=0.
while t<55.8:
    f0,tri=C1[bar%4];hot=0<=t<5 or 13<t<18.6 or 30.4<t;dark=28.3<t<29.9;drone(t,min(t+4*BT+.6,58.7),f0,.034 if dark else .029)
    pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
    for k in range(8):
        tt=t+k*BT/2
        if STOP-.05<tt<GO-.05 or 55.9<tt:continue
        if dark:
            if k%4==0:low(tt,f0,.30,.65)
            if k%4==1:low(tt-.12,f0,.18,.5)
            if k%2==0:pl(tt,tri[pat[k]]*.5,.045,.3 if k%4 else -.3)
            continue
        pl(tt,tri[pat[k]]*(1 if k%4 else .5),.066*(1 if k%4==0 else .7),.35 if k%2 else -.35);low(tt,f0,(.13 if k%2==0 else .06) if hot else (.10 if k%4==0 else 0),.35)
        if tt<END:shk(tt+BT/4,.017 if hot else .010);shk(tt,.009)
    t+=4*BT;bar+=1
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,.45,.6,1.6,2.3,3.6,5,6.6,7.5,9.6,11,12,13.1,14.6,17.4,18.6,20.5,22.4,24.5,25.4,27,28.3,29.2,29.9,30.5,31.6,33,34.3,35,36.2,38.4,39.7,41.3,42.2,44.9,46.7,47,48.7,50,51.7,52.6,54.7,55.6,57,58.3],[1.2,1.0,1.55,1.2,1.1,1.4,.95,1.15,1.05,1.3,1.05,1.45,1.0,1.4,1.4,1.0,1.1,1.35,1.0,1.15,1.0,1.1,1.4,1.0,1.6,1.3,1.15,1.6,1.05,1.4,1.1,1.4,1.05,1.3,1.1,1.0,1.55,1.4,1.05,1.5,1.0,1.25,1.0,1.4,1.0]);g*=np.clip(np.maximum((29.88-x)/.05,(x-30.34)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(57.04*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(28.3*SR),int(29.9*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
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

put(0,THUD,.46,trim=.8);impact(0,.6);wind(0,2.2,.34);swell(0,.5,.40,60,210);put(.42,SWISH,.42);put(.98,SWISH,.30);put(.50,THUD,1.0,trim=1.0);impact(.50,1.0);tk(.50,.40,180);tk(.62,.26,240);tk(.74,.18,200);put(1.2,WC,.22,peak_at=1.4)
put(1.95,WC,.32,peak_at=2.18);put(2.22,SWISH,.34);put(2.80,THUD,.52,trim=.8);tk(2.80,.26,660);put(3.05,POP,.26);put(3.3,POP,.26);tk(3.3,.24,880);put(3.60,THUD,.66,trim=.9);impact(3.6,.5)
put(4.9,WC,.28,peak_at=5.12);hiss(5.2,2.1,.24);put(5.28,TAP,.34);put(6.50,THUD,.60,trim=.8);tk(6.5,.24,784)
put(7.2,WS,.32,peak_at=7.6);put(7.46,THUD,.50,trim=.8);put(7.6,SWISH,.34);swell(7.5,2.4,.24,90,300);put(8.96,TAP,.32);put(9.60,POP,.26);tk(9.6,.24,880)
put(10.95,WS,.36,peak_at=11.6);put(11.22,THUD,.62,trim=.9);impact(11.22,.45);put(11.92,THUD,.86,trim=1.0);impact(11.92,.8)
put(13.05,SWISH,.38);put(13.2,TAP,.34);put(13.9,THUD,.44,trim=.8);put(14.54,THUD,.70,trim=.9);impact(14.54,.5)
for n in range(14):tk(14.0+n*.32,.12+.004*n,520+(n%3)*140)
put(15.17,THUD,.64,trim=.9);chime(15.18,.20);put(15.6,TAP,.30);put(16.72,WC,.30,peak_at=16.92);wind(16.9,1.6,.36);put(16.98,TAP,.32);put(17.42,THUD,.66,trim=.9);tk(17.42,.26,988)
put(18.35,WD,.34,peak_at=18.55);wind(18.6,3.7,.30);put(18.72,THUD,.52,trim=.8);chime(18.74,.18);put(20.64,TAP,.32);put(21.12,POP,.26)
put(22.14,WC,.28,peak_at=22.3);put(22.36,THUD,.60,trim=.8);wind(22.3,.8,.5);put(22.9,WC,.28,peak_at=23.06);put(23.10,THUD,.60,trim=.8);put(23.08,"Water Splash Hands Big Splash 05.wav",.40,trim=.8);put(23.7,WC,.28,peak_at=23.84);put(23.90,THUD,.60,trim=.8);hiss(23.84,.75,.40)
put(24.4,WD,.32,peak_at=24.56);wind(24.6,3.6,.22);put(25.04,POP,.24);chime(25.04,.30);put(25.75,WC,.26,peak_at=25.92);put(26.0,TAP,.42);tk(26.0,.30,1319);put(26.96,THUD,.46,trim=.8);tk(27.0,.22,1568)
put(28.05,WD,.38,peak_at=28.27);rumble(28.3,1.7,.60);wind(28.3,1.7,.40);put(28.48,THUD,.62,trim=.9);put(29.04,THUD,.80,trim=.9);impact(29.04,.7)
put(30.36,SWISH,.42);put(30.40,THUD,1.0,trim=1.0);impact(30.40,1.0);swell(30.4,1.0,.34,50,160);rumble(30.4,2.6,.42);tk(30.9,.24,1319);tk(31.35,.18,1319);put(31.28,TAP,.34);put(32.0,TAP,.32);put(32.48,THUD,.56,trim=.8);tk(32.5,.28,2093)
put(32.95,WD,.32,peak_at=33.14);put(33.2,TAP,.32);swell(33.3,.6,.32,70,260);put(33.76,SWISH,.42);put(33.84,THUD,.70,trim=.9);put(34.20,THUD,.92,trim=1.0);impact(34.2,.9);tk(34.22,.30,180)
put(34.7,WC,.30,peak_at=34.9);put(35.12,TAP,.34);put(35.7,POP,.30);tk(35.7,.28,880);put(35.75,SWISH,.28);put(36.08,THUD,.74,trim=.9);impact(36.08,.6);put(36.55,TAP,.34);tk(36.55,.26,1175);put(36.95,POP,.28);tk(36.95,.24,784);put(37.84,THUD,.46,trim=.8)
put(38.5,WS,.36,peak_at=39.1);put(39.55,POP,.30);tk(39.55,.28,440);put(39.6,THUD,.74,trim=.9);impact(39.6,.6);put(40.25,TAP,.34);tk(40.25,.26,587);put(40.0,POP,.26);put(40.4,THUD,.46,trim=.8)
put(41.2,WC,.30,peak_at=41.43);put(41.6,TAP,.36);put(42.08,THUD,.74,trim=.9);impact(42.08,.55);put(42.95,WC,.30,peak_at=43.12);put(43.2,THUD,.50,trim=.8);tk(43.2,.30,1175);put(44.08,TAP,.34);tk(44.08,.24,1175);put(44.62,WC,.30,peak_at=44.8);wind(44.8,2,.34);put(44.88,THUD,.50,trim=.8);tk(44.88,.30,740);put(45.84,TAP,.34);tk(45.84,.24,587)
put(46.80,SWISH,.34);put(46.86,THUD,1.0,trim=1.0);impact(46.86,1.0);chime(46.9,.28);put(47.8,WC,.28,peak_at=48.0);hiss(48,1.6,.30);put(48.24,TAP,.34);put(48.66,THUD,.86,trim=.9);impact(48.66,.7)
put(49.4,WD,.32,peak_at=49.62);wind(49.6,2.9,.34);put(49.65,TAP,.34);put(50.72,THUD,.66,trim=.9);put(51.34,TAP,.34);put(51.62,THUD,.88,trim=1.0);impact(51.62,.8)
put(52.25,WC,.26,peak_at=52.47);wind(52.5,5.8,.36)
for n in range(9):put(52.75+n*.56,TAP,.15,trim=.1)
put(53.36,TAP,.30);put(54.64,THUD,.52,trim=.8);put(55.40,SWISH,.30);tk(55.45,.24,880);put(56.40,THUD,.50,trim=.8);put(56.88,THUD,.80,trim=1.0);impact(56.88,.6);chime(57.04,.40)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
