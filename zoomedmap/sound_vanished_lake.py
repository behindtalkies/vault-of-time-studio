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
STOP,GO,END=17.06,17.26,54.0;bar=0;t=0.
while t<48.2:
    f0,tri=C1[bar%4];hot=0<=t<3.1 or 10.9<t<17 or 21.7<t<34 or 37<t<42.2 or 48<t;dark=45<t<48;drone(t,min(t+4*BT+.6,54.1),f0,.034 if dark else .029)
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
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,1.4,2.16,3.1,3.5,4.6,5.4,6.2,7.0,7.9,9.0,10.2,11.0,11.6,12.1,13.0,13.8,14.5,15.2,16.3,17.0,17.26,18.4,19.6,20.1,20.9,21.7,22.9,24.1,25.4,26.3,26.6,28.0,28.8,30.4,31.2,31.9,33.4,34.1,34.7,35.5,36.7,37.2,37.9,38.7,39.6,41.0,41.6,42.3,43.5,44.5,45.2,46.2,47.4,48.1,49.8,50.6,52.5,53.3,54.0,55.0],[1.6,1.5,1.8,1.3,1.4,1.1,1.4,1.1,1.5,1.1,1.1,1.2,1.7,1.3,1.4,1.6,1.1,1.4,1.4,1.8,.95,1.6,1.7,1.4,1.1,1.6,1.2,1.5,1.5,1.7,1.4,1.5,1.7,1.6,1.4,1.7,1.4,1.8,1.1,1.6,1.1,1.3,1.6,1.7,1.4,1.4,1.7,1.7,1.0,1.6,1.3,1.1,1.4,1.6,1.1,1.5,1.0,1.5,1.4,1.8,1.2]);g*=np.clip(np.maximum((17.07-x)/.05,(x-17.26)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(53.98*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(17.26*SR),int(34.0*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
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

put(0,THUD,.95,trim=1.0);impact(0,.9);put(0,"Water Splash Hands Big Splash 05.wav",.62,trim=3.0);rumble(0,3.0,1.0);swell(1.0,1.2,.5,900,90);put(2.18,THUD,1.0,trim=1.2);impact(2.18,1.0)
put(2.83,WS,.30,peak_at=3.12);put(3.46,THUD,.80,trim=.9);tk(3.5,.26,659);put(3.6,POP,.26);put(4.21,WC,.28,peak_at=4.5);swell(4.5,.9,.40,300,1800);put(4.74,THUD,.84,trim=.9);chime(5.4,.22)
put(5.86,WD,.28,peak_at=6.15);put(6.62,THUD,.84,trim=.9);impact(6.62,.5);[tk(6.3+i*.06,.13,392+30*i) for i in range(10)];put(6.7,POP,.24);put(6.9,POP,.24);put(6.2,"Water Splash Hands Big Splash 05.wav",.22,trim=1.6)
put(7.67,WC,.28,peak_at=7.96);put(8.05,POP,.24);rumble(9.0,2.0,.8);[put(9.0+i*.22,G_+"Stone Scrape Single .wav",.28,trim=.2) for i in range(9)];[tk(9.2+i*.09,.10,330+12*i) for i in range(20)];put(10.2,TAP,.22);put(10.98,THUD,1.0,trim=1.1);impact(10.98,1.0);[put(11.0+i*.13,G_+"Stone Scrape Single .wav",.36,trim=.12) for i in range(7)]
swell(11.95,.5,.34,200,900);put(12.06,TAP,.24);rumble(12.3,1.6,1.1);put(12.52,THUD,.90,trim=1.0);impact(12.52,.7);[put(12.4+i*.4,G_+"Stone Scrape Single .wav",.34,trim=.35) for i in range(4)]
put(13.51,WS,.28,peak_at=13.8);put(13.9,"Water Splash Hands Big Splash 05.wav",.26,trim=1.4);put(14.42,THUD,.72,trim=.9);tk(14.42,.24,659);rumble(15.1,1.7,1.4);put(15.52,THUD,.92,trim=1.0);impact(15.52,.8);put(15.95,"Water Splash Hands Big Splash 05.wav",.72,trim=1.0);put(16.36,THUD,1.0,trim=.7);impact(16.36,1.0)
put(17.28,THUD,.94,trim=1.0);swell(17.3,1.0,.5,150,1500);put(18.28,THUD,1.0,trim=1.1);impact(18.28,1.0);chime(18.3,.28);put(17.6,"Water Splash Hands Big Splash 05.wav",.26,trim=2.0)
put(19.49,WD,.28,peak_at=19.78);put(19.84,TAP,.24);wind(19.8,1.9,.30,120,700);put(20.82,THUD,.96,trim=.9);impact(20.82,.8)
put(21.41,WC,.28,peak_at=21.7);put(21.7,"Water Splash Hands Big Splash 05.wav",.62,trim=4.8);put(22.34,THUD,.92,trim=1.0);impact(22.34,.7);put(23.56,TAP,.24);put(24.12,THUD,.84,trim=.9);rumble(24.4,2.2,1.4);[put(24.6+i*.24,G_+"Stone Scrape Single .wav",.36,trim=.25) for i in range(7)];put(25.42,THUD,.98,trim=1.1);impact(25.42,.9)
put(26.23,WS,.32,peak_at=26.52);put(26.5,"Water Splash Hands Big Splash 05.wav",.64,trim=5.0);wind(26.5,5.4,.56,200,1300);rumble(26.5,5.2,1.0);put(26.64,THUD,.84,trim=.9);put(27.38,THUD,.84,trim=.9);tk(27.4,.24,659);put(28.82,THUD,.92,trim=1.0);impact(28.82,.7);put(29.52,THUD,.90,trim=1.0);impact(29.52,.6);put(30.44,TAP,.24);[put(30.4+i*.2,G_+"Stone Scrape Single .wav",.40,trim=.3) for i in range(6)];put(31.02,THUD,1.0,trim=.9);impact(31.02,1.0)
put(31.6,WD,.26,peak_at=31.8);put(31.86,THUD,.80,trim=.9);[tk(32.0+i*.09,.13,440+20*i) for i in range(11)];swell(32.1,.9,.5,900,90);put(33.02,THUD,1.0,trim=1.1);impact(33.02,1.0);wind(33.1,1.0,.36,300,1500)
put(33.76,WC,.28,peak_at=34.05);put(34.14,TAP,.24);put(34.62,THUD,.86,trim=.9);impact(34.62,.6);put(35.5,SWISH,.34);[tk(35.5+i*.08,.12,392+24*i) for i in range(12)];put(36.4,POP,.28);swell(36.5,.6,.4,1500,200);put(37.14,THUD,.90,trim=1.0);put(37.2,SWISH,.36);put(37.46,THUD,1.0,trim=1.1);impact(37.46,1.0);put(38.62,THUD,.80,trim=.9);tk(38.62,.24,523)
put(39.21,WS,.28,peak_at=39.5);put(39.4,"Water Splash Hands Big Splash 05.wav",.62,trim=2.8);rumble(39.5,2.6,1.0);put(40.02,THUD,.80,trim=.9);put(41.30,THUD,.98,trim=.9);impact(41.30,.9)
put(41.89,WD,.26,peak_at=42.18);put(42.28,TAP,.24);swell(42.6,.8,.40,120,1500);[put(43.35+i*.16,POP,.34) for i in range(5)];[put(43.35+i*.16,THUD,.40,trim=.5) for i in range(5)];put(43.4,"Water Splash Hands Big Splash 05.wav",.40,trim=1.4);chime(43.45,.26)
put(44.71,WC,.26,peak_at=45.0);swell(45.0,1.0,.46,150,1800);[tk(46.0+i*.055,.10,440+22*i) for i in range(20)];put(46.02,THUD,.76,trim=.9);put(46.9,THUD,.94,trim=1.1);impact(46.9,.7);chime(46.92,.36)
put(47.75,WS,.26,peak_at=48.04);put(48.12,TAP,.24);put(48.75,POP,.32);put(49.15,POP,.32);put(49.54,THUD,.92,trim=1.0);impact(49.54,.7)
put(50.25,WD,.26,peak_at=50.54);wind(50.5,2.4,.30,250,1500);put(52.22,TAP,.22);put(52.42,THUD,.88,trim=.9);chime(52.44,.24)
put(52.8,WC,.28,peak_at=53.05);swell(53.05,1.1,.50,900,70);[tk(53.1+i*.06,.13,880-36*i) for i in range(18)];put(54.0,THUD,1.0,trim=.95);impact(54.0,1.0)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
