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
STOP,GO,END=20.86,21.02,54.2;bar=0;t=0.
while t<48.2:
    f0,tri=C1[bar%4];hot=0<=t<3.1 or 21<t<28.7 or 42.6<t<47.2 or 49<t;dark=10.2<t<18.7;drone(t,min(t+4*BT+.6,54.1),f0,.034 if dark else .029)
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
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,1.5,2.2,3.1,3.8,4.6,5.0,5.5,7.2,7.9,8.7,9.4,10.2,11.1,12.0,13.2,14.0,14.8,16.2,17.1,17.9,18.7,19.6,20.4,20.86,21.02,21.8,23.1,24.4,25.8,27.1,28.0,28.8,30.0,30.6,31.7,33.1,34.4,35.1,36.5,37.6,38.0,39.6,40.5,41.8,42.6,43.6,44.5,45.1,46.2,47.2,48.6,49.1,49.9,51.0,51.9,52.9,53.7,54.2,55.0],[1.5,1.4,1.7,1.2,1.4,1.2,1.1,1.5,1.1,1.6,1.3,1.5,1.0,1.2,1.2,1.4,1.0,1.2,1.4,1.1,1.4,1.2,1.4,1.6,.95,1.5,1.7,1.4,1.7,1.4,1.7,1.4,1.1,1.6,1.1,1.6,1.1,1.6,1.1,1.6,1.3,1.0,1.4,1.1,1.5,1.4,1.4,1.7,1.2,1.6,1.1,1.6,1.1,1.8,1.0,1.4,1.3,1.6,1.7,1.2]);g*=np.clip(np.maximum((20.87-x)/.05,(x-21.02)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(54.18*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(21.02*SR),int(28.75*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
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

put(0,THUD,.92,trim=1.0);impact(0,.8);[put(.15+i*.13,TAP,.12) for i in range(20)];put(1.54,TAP,.24);put(1.94,THUD,1.0,trim=1.1);impact(1.94,1.0);chime(1.96,.26)
put(2.78,WS,.30,peak_at=3.07);put(3.28,THUD,.80,trim=.9);swell(3.1,.8,.4,200,1500);put(3.95,POP,.30);tk(3.95,.24,659)
put(4.71,WC,.28,peak_at=5.0);wind(5.0,5.2,.44,250,1700);put(5.4,THUD,.84,trim=.9);chime(5.4,.22);put(6.91,WD,.26,peak_at=7.2);rumble(7.2,1.0,1.0);swell(7.2,.8,.46,120,1500);put(7.94,THUD,1.0,trim=1.1);impact(7.94,1.0);[tk(8.6+i*.058,.14,392+34*i) for i in range(14)];put(9.4,THUD,.80,trim=.9);impact(9.4,.5)
put(9.91,WC,.26,peak_at=10.2);put(10.26,TAP,.22);put(11.14,POP,.34);tk(11.14,.26,523);put(11.14,THUD,.56,trim=.7);put(12.02,POP,.34);tk(12.02,.26,587);put(12.02,THUD,.56,trim=.7);put(13.22,POP,.34);tk(13.22,.26,659);put(13.22,THUD,.66,trim=.8);chime(13.24,.26);put(11.6,SWISH,.24);put(12.6,SWISH,.24)
put(13.73,WS,.26,peak_at=14.02);put(14.1,TAP,.22);put(14.76,THUD,.72,trim=.9);[put(14.6+i*.21,TAP,.12) for i in range(19)];wind(15.6,1.6,.46,300,2000);put(16.24,THUD,.84,trim=.9);put(17.1,TAP,.24);put(17.88,THUD,.84,trim=.9);chime(17.9,.24)
put(18.43,WD,.26,peak_at=18.72);[put(19.3+i*.16,POP,.28) for i in range(6)];put(19.62,THUD,.74,trim=.9);put(20.34,THUD,.90,trim=.6);swell(20.3,.5,.4,1500,120)
put(21.04,THUD,.92,trim=1.0);wind(21.0,7.8,.62,250,1900);put(21.74,THUD,.98,trim=1.1);impact(21.74,.9)
put(22.78,WS,.26,peak_at=23.07);[tk(23.15+i*.06,.13,330+22*i) for i in range(22)];put(24.5,THUD,.98,trim=1.1);impact(24.5,.9);put(25.8,TAP,.24);swell(25.8,1.3,.58,300,2400);wind(26.0,2.8,.60,500,3000);[tk(26.2+i*.07,.11,440+20*i) for i in range(14)];put(27.2,THUD,.96,trim=1.0);impact(27.2,.8)
put(28.46,WC,.28,peak_at=28.75);put(28.82,TAP,.24);put(29.4,THUD,.96,trim=1.0);impact(29.4,.8);swell(29.5,.9,.36,200,1500)
put(30.33,WD,.28,peak_at=30.62);rumble(30.6,2.3,1.4);[put(30.7+i*.36,G_+"Telephone Book Set Down 01.wav",.24,trim=.16) for i in range(6)];put(31.64,THUD,.98,trim=1.1);impact(31.64,.9)
put(32.76,WS,.26,peak_at=33.05);put(33.14,POP,.30);put(33.44,POP,.30);put(33.74,POP,.30);put(33.84,POP,.30);put(34.36,THUD,.94,trim=.8);impact(34.36,.8)
put(34.84,WC,.26,peak_at=35.13);put(35.2,THUD,.76,trim=.9);rumble(35.5,1.3,1.3);[put(35.5+i*.18,G_+"Stone Scrape Single .wav",.34,trim=.2) for i in range(7)];put(36.66,THUD,.94,trim=1.0);impact(36.66,.8)
put(37.71,WS,.26,peak_at=38.0);[put(38.05+i*.10,TAP,.20) for i in range(12)];put(39.28,TAP,.22);[put(39.2+i*.09,TAP,.16) for i in range(12)];put(39.64,THUD,.86,trim=.9);chime(39.66,.26)
put(40.21,WD,.26,peak_at=40.5);wind(40.5,2.1,.34,250,1600);put(40.8,THUD,.66,trim=.9);[tk(40.8+i*.09,.13,392+24*i) for i in range(15)];put(41.8,THUD,.84,trim=.9);impact(41.8,.6)
put(42.36,WC,.30,peak_at=42.6);wind(42.6,1.1,.62,150,1500);rumble(42.6,1.0,1.0);put(42.94,THUD,.92,trim=.8);impact(42.94,.8);put(43.34,WS,.28,peak_at=43.6);[put(43.7+i*.26,G_+"Stone Scrape Single .wav",.36,trim=.24) for i in range(5)];put(44.44,THUD,.98,trim=1.0);impact(44.44,.9)
put(44.78,WD,.26,peak_at=45.05);rumble(45.95,1.3,1.5);[put(46.0+i*.13,G_+"Telephone Book Set Down 01.wav",.24,trim=.13) for i in range(9)];put(45.84,THUD,.84,trim=.9);put(45.2,SWISH,.34)
put(46.88,WC,.26,peak_at=47.15);[tk(47.3+i*.08,.14,392+26*i) for i in range(16)];swell(47.3,1.3,.40,150,1600);put(48.6,THUD,.94,trim=1.0);impact(48.6,.7)
put(48.76,WS,.26,peak_at=49.03);put(49.1,TAP,.24);swell(49.3,.6,.46,1200,90);put(49.95,THUD,1.0,trim=1.2);impact(49.95,1.0);put(49.97,G_+"Telephone Book Set Down 01.wav",.60)
put(50.73,WD,.26,peak_at=51.0);wind(51.0,4.0,.44,250,1500);put(51.5,G_+"Stone Scrape Single .wav",.30,trim=.4);put(51.88,THUD,.80,trim=.9);put(52.9,THUD,.90,trim=.9);impact(52.9,.7);put(53.62,TAP,.24);put(54.2,THUD,1.0,trim=.8);impact(54.2,.9)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
