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
STOP,GO,END=23.94,24.02,54.3;bar=0;t=0.
while t<48.2:
    f0,tri=C1[bar%4];hot=0<=t<4.4 or 14.7<t<24 or 30.7<t<35 or 43.3<t<50 or 52<t;dark=10.7<t<14.7;drone(t,min(t+4*BT+.6,54.1),f0,.034 if dark else .029)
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
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,1.6,2.16,3.3,4.45,5.2,6.0,7.1,8.6,9.6,10.7,11.4,12.8,13.7,14.7,16.1,17.3,18.2,19.1,19.8,20.9,22.0,23.0,23.94,24.02,25.0,25.6,27.6,28.6,29.4,30.0,30.7,32.0,32.7,33.8,35.1,35.7,36.9,38.0,39.0,40.5,41.4,42.2,43.3,44.5,45.0,46.2,47.0,47.8,49.2,50.0,50.8,52.1,53.6,54.3,55.0],[1.6,1.4,1.7,1.4,1.1,1.3,1.1,1.3,1.2,1.7,1.0,1.4,1.2,1.7,1.0,1.4,1.7,1.4,1.5,1.7,1.4,1.7,1.6,.95,1.2,1.5,1.7,1.4,1.7,1.1,1.6,1.1,1.4,1.7,1.5,1.1,1.6,1.1,1.6,1.1,1.6,1.6,1.7,1.2,1.4,1.8,1.6,1.2,1.6,1.5,1.2,1.7,1.2,1.6,1.8,1.2]);g*=np.clip(np.maximum((23.95-x)/.05,(x-24.02)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(54.28*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(24.02*SR),int(35.1*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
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

put(0,THUD,.90,trim=1.0);rumble(0,4.2,1.0);put(0.00,THUD,.82,trim=.8);impact(0.00,.6);tk(0.00,.28,523);put(1.50,THUD,.82,trim=.8);impact(1.50,.6);tk(1.50,.28,587);put(2.40,THUD,.82,trim=.8);impact(2.40,.6);tk(2.40,.28,659);put(4.06,THUD,.82,trim=.8);impact(4.06,.6);tk(4.06,.28,784);put(2.18,THUD,.70,trim=.8);put(3.34,TAP,.24)
put(4.15,WS,.30,peak_at=4.45);put(4.54,THUD,.72,trim=.9);put(4.95,POP,.30);tk(4.95,.24,659);put(5.70,WC,.28,peak_at=6.0);rumble(6.0,.9,1.1);put(6.08,THUD,.90,trim=1.0);impact(6.08,.7);swell(7.1,1.0,.40,200,1500);put(7.3,POP,.28);put(8.0,POP,.28);put(9.64,THUD,.98,trim=1.1);impact(9.64,.9)
put(10.42,WD,.28,peak_at=10.72);[put(10.9+i*.09,POP,.18) for i in range(5)];chime(11.4,.30);put(11.44,THUD,.72,trim=.9);[(put(12.75+i*.22,POP,.32),tk(12.75+i*.22,.24,523+66*i)) for i in range(3)];put(13.72,THUD,1.0,trim=1.0);impact(13.72,1.0)
put(14.42,WS,.28,peak_at=14.72);rumble(14.8,6.0,1.1);put(14.8,TAP,.24);put(16.14,THUD,.80,trim=.9);put(17.02,THUD,.98,trim=1.0);impact(17.02,.9);tk(17.02,.28,523);wind(17.3,2.2,.40,250,1700);put(18.28,SWISH,.34);put(19.18,TAP,.24);put(19.84,THUD,.96,trim=1.0);impact(19.84,.9);tk(19.84,.28,659)
put(20.6,WC,.28,peak_at=20.9);[(put(20.92+i*.19,THUD,.66,trim=.6),tk(20.92+i*.19,.28,(523,587,659,784)[i])) for i in range(4)];chime(21.78,.26);put(22.1,WD,.28,peak_at=22.4);put(22.46,TAP,.24);put(23.04,THUD,.96,trim=.85);impact(23.04,.9)
swell(24.0,1.4,.40,120,900);put(25.04,THUD,.72,trim=.9);put(25.64,THUD,.98,trim=1.1);impact(25.64,.9);[put(26.9+i*.25,G_+"Stone Scrape Single .wav",.32,trim=.22) for i in range(8)];swell(26.9,1.9,.46,200,1800);put(28.64,THUD,.94,trim=1.0);impact(28.64,.8)
put(29.05,WC,.30,peak_at=29.35);put(29.44,TAP,.24);put(29.94,THUD,.84,trim=.8);put(30.42,WS,.28,peak_at=30.72);[put(30.7+i*.22,G_+"Stone Scrape Single .wav",.30,trim=.2) for i in range(5)];rumble(32.0,.9,1.3);put(32.08,THUD,.74,trim=.9);put(32.74,THUD,.98,trim=1.0);impact(32.74,.9);[tk(33.5+i*.06,.13,392+30*i) for i in range(8)];put(33.86,THUD,.80,trim=.9)
put(34.8,WD,.28,peak_at=35.1);put(35.16,TAP,.24);wind(35.1,1.8,.36,200,1200);put(35.64,THUD,.90,trim=.9);impact(35.64,.7)
put(36.54,WC,.28,peak_at=36.84);put(36.92,TAP,.22);[put(37.0+i*.055,POP,.13) for i in range(22)];[tk(37.5+i*.05,.12,440+24*i) for i in range(16)];put(38.04,THUD,.82,trim=.9)
put(38.7,WS,.28,peak_at=39.0);[put(39.05+i*.10,TAP,.20) for i in range(4)];put(39.3,POP,.36);chime(39.32,.30);put(40.70,THUD,.92,trim=.7);impact(40.70,.8);put(41.50,THUD,.92,trim=.7);impact(41.50,.8);put(42.30,THUD,.98,trim=.9);impact(42.30,1.0)
put(43.0,WD,.28,peak_at=43.3);put(43.46,THUD,.92,trim=1.0);impact(43.46,.8);rumble(43.4,1.2,.9);swell(44.4,.6,.5,1500,90);put(44.98,THUD,1.0,trim=1.2);impact(44.98,1.0);put(45.0,G_+"Telephone Book Set Down 01.wav",.55);put(45.58,TAP,.24);wind(45.4,1.6,.42,150,900);put(46.24,THUD,.90,trim=.9);impact(46.24,.7)
put(46.66,WC,.28,peak_at=46.96);put(46.9,"Water Splash Hands Big Splash 05.wav",.44,trim=3.1);put(47.04,TAP,.22);put(47.74,THUD,.86,trim=.9);chime(47.76,.26);put(49.24,THUD,.88,trim=.9);impact(49.24,.6)
put(49.7,WS,.30,peak_at=50.0);swell(50.0,.9,.50,150,1800);put(50.64,THUD,.98,trim=1.1);impact(50.64,1.0);put(51.78,WD,.28,peak_at=52.08);rumble(52.0,2.8,1.0);put(52.16,TAP,.22);put(52.94,THUD,.72,trim=.6);[(put(53.55+i*.24,THUD,.70,trim=.4),tk(53.55+i*.24,.28,(523,587,659,784)[i])) for i in range(4)];put(54.27,THUD,1.0,trim=.7);impact(54.27,1.0)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
