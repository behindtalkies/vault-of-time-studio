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
STOP,GO,END=27.24,27.80,56.4;bar=0;t=0.
while t<56.9:
    f0,tri=C1[bar%4];hot=8.4<t<16.5 or 35<t;dark=16.5<t<18.0;drone(t,min(t+4*BT+.6,58.7),f0,.034 if dark else .029)
    pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
    for k in range(8):
        tt=t+k*BT/2
        if STOP-.05<tt<GO-.05 or 57.0<tt:continue
        if dark:
            if k%4==0:low(tt,f0,.30,.65)
            if k%4==1:low(tt-.12,f0,.18,.5)
            if k%2==0:pl(tt,tri[pat[k]]*.5,.045,.3 if k%4 else -.3)
            continue
        pl(tt,tri[pat[k]]*(1 if k%4 else .5),.066*(1 if k%4==0 else .7),.35 if k%2 else -.35);low(tt,f0,(.13 if k%2==0 else .06) if hot else (.10 if k%4==0 else 0),.35)
        if tt<END:shk(tt+BT/4,.017 if hot else .010);shk(tt,.009)
    t+=4*BT;bar+=1
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,2.4,3,4.4,5.2,7,8.5,9.6,11,12.1,13.4,15,15.7,16.5,16.9,18,19.5,21,23,24,25.9,27.2,27.9,28.7,31,33.3,34.6,35.2,37.3,39.3,40.4,41.9,43.4,44.1,46.6,48.9,51.5,52,53.8,55,56.4,57.9,58.9],[1.1,1.1,1.4,1.0,1.15,1.05,1.45,1.05,1.15,1.4,1.1,1.25,1.5,1.0,1.4,1.0,1.4,1.1,1.25,1.05,.95,.8,1.5,1.0,1.15,1.45,1.3,1.0,1.4,1.45,1.05,1.25,1.5,1.1,1.2,1.2,1.5,1.25,1.35,1.55,1.1,1.3,1.0]);g*=np.clip(np.maximum((27.25-x)/.05,(x-27.80)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(57.62*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(16.5*SR),int(18.0*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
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

hiss(0,4.3,.40,);rumble(0,4.2,.16);put(0,TAP,.30);put(.12,"Water Splash Hands Big Splash 05.wav",.30,trim=1.2);put(0,THUD,.34,trim=.8);impact(0,.45);put(1.2,SWISH,.30);put(1.44,THUD,.56,trim=.8);impact(1.44,.45)
put(1.62,POP,.28);tk(1.62,.28,784);put(1.80,POP,.28);tk(1.80,.28,988);put(3.6,"Water Splash Hands Big Splash 05.wav",.18,trim=.9)
put(4.1,WS,.36,peak_at=4.8);put(4.56,THUD,.44,trim=.7);put(5.25,POP,.26);tk(5.25,.24,880);put(6.4,WS,.32,peak_at=7.1);put(7.14,TAP,.34);hiss(7.2,2.4,.26);put(8.42,THUD,.80,trim=.9);impact(8.42,.65);put(8.9,THUD,.50,trim=.7);put(8.92,"Water Splash Hands Big Splash 05.wav",.24,trim=1.)
put(9.5,WC,.32,peak_at=9.75);put(9.76,TAP,.30);hiss(9.8,3.4,.22);swell(9.9,1.9,.22,80,220);put(10.64,POP,.26);tk(10.64,.26,660)
for n in range(8):tk(11.45+n*.07,.16+.014*n,900+80*n)
put(12.02,THUD,.62,trim=.8);chime(12.02,.20)
put(13.2,WC,.32,peak_at=13.4);put(13.52,TAP,.30);hiss(13.5,2.9,.22);swell(13.5,1.9,.24,80,240);put(14.32,POP,.26);tk(14.32,.26,784)
for n in range(8):tk(15.03+n*.07,.17+.014*n,1000+90*n)
put(15.60,THUD,.72,trim=.9);impact(15.6,.5);chime(15.6,.22)
put(16.3,WD,.34,peak_at=16.5);wind(16.49,1.5,.50);put(16.8,THUD,.92,trim=1.0);impact(16.8,.9)
put(17.8,WC,.30,peak_at=18.0);rumble(18.2,1.8,.40);put(18.72,THUD,.44,trim=.8);swell(18.2,1.7,.24,60,180);put(19.44,THUD,.72,trim=.9);impact(19.44,.6);put(20.85,WS,.30,peak_at=21.2);put(21.44,TAP,.32);put(21.7,SWISH,.34);put(21.75,POP,.24);tk(21.7,.22,660);tk(21.85,.22,880)
put(22.9,WD,.30,peak_at=23.08);wind(23.04,2.8,.26);hiss(23.1,2.7,.20);put(23.92,THUD,.56,trim=.8);put(24.72,POP,.24);put(24.72,"Water Splash Hands Big Splash 05.wav",.34,trim=1.);put(24.5,WC,.26,peak_at=24.7)
put(25.75,WS,.30,peak_at=25.95);rumble(25.9,1.3,.40);put(26.16,TAP,.34);put(26.5,THUD,.50,trim=.8);put(27.81,THUD,.95,trim=1.0);put(27.80,"Water Splash Hands Big Splash 05.wav",.52,trim=1.2);impact(27.81,.95)
put(28.5,WC,.28,peak_at=28.7);put(28.72,POP,.26);tk(28.72,.24,660);chime(29.0,.20);put(29.68,POP,.24);put(30.3,SWISH,.30);hiss(30.3,1.6,.24);put(30.64,TAP,.30);put(31.2,THUD,.44,trim=.7);tk(31.2,.24,880);put(32.16,TAP,.30);put(32.46,"Water Splash Hands Big Splash 05.wav",.26,trim=1.);put(33.1,SWISH,.34);put(33.28,THUD,.80,trim=.9);impact(33.28,.7);put(34.46,THUD,.62,trim=.9);tk(34.46,.30,1319)
put(34.85,WD,.36,peak_at=35.06);hiss(35.04,5.2,.62);rumble(35.04,5.2,.55);put(35.6,POP,.22);put(36.95,SWISH,.32);put(37.28,THUD,.80,trim=.9);impact(37.28,.7);put(37.95,TAP,.34);put(39.2,THUD,.86,trim=.9);impact(39.2,.8);tk(39.2,.30,220)
put(40.1,WC,.30,peak_at=40.32);put(40.48,TAP,.30);put(41.2,POP,.26);put(41.5,SWISH,.30);swell(41.5,1.9,.28,90,330)
for n in range(10):tk(41.55+n*.18,.13+.008*n,700+60*n)
put(41.84,THUD,.50,trim=.8);chime(41.86,.22);put(42.96,TAP,.36);put(43.28,THUD,.80,trim=.9);impact(43.28,.65)
put(43.75,WD,.32,peak_at=43.97);wind(43.95,2.6,.60);put(44.02,THUD,.50,trim=.8);put(45.44,POP,.24);hiss(45.4,1.2,.26)
put(46.35,WC,.30,peak_at=46.55);hiss(46.5,2.4,.36);put(46.66,"Water Splash Hands Big Splash 05.wav",.30,trim=1.2);put(46.65,TAP,.30);put(47.84,THUD,.50,trim=.8);tk(47.84,.24,784)
put(48.72,WC,.28,peak_at=48.92);hiss(48.9,3.1,.42);put(49.12,TAP,.30);put(50.0,THUD,.44,trim=.8);put(50.05,"Water Splash Hands Big Splash 05.wav",.30,trim=1.2);put(50.7,WC,.26,peak_at=50.95);put(51.04,TAP,.34);put(51.44,THUD,.84,trim=.9);impact(51.44,.75)
put(51.75,WC,.30,peak_at=51.95);put(52.2,THUD,.46,trim=.8);hiss(52,1.9,.24);put(53.95,TAP,.32);put(53.6,WS,.38,peak_at=54.3);put(54.88,THUD,.92,trim=1.0);impact(54.88,.95);put(55.44,THUD,.56,trim=.8)
put(56.2,WC,.26,peak_at=56.45);hiss(56.43,2.5,.34);put(56.5,POP,.20);put(57.12,THUD,.56,trim=1.0);put(57.86,"Water Splash Hands Big Splash 05.wav",.22,trim=1.2);chime(57.62,.34)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
