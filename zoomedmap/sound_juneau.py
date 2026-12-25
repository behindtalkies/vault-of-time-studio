import re,numpy as np
src=open('/home/claude/vault-of-time-studio/zoomedmap/sound_louisiana.py').read()
a=src.index("import numpy");b=src.index("BEAT=42.14/64");c=src.index("def band(");d=src.index("put(0.0,WS,0.16")
exec(src[a:b].replace("D=42.14","D=61.9")+"\nfwd=lambda t:t\n"+src[c:d])
s5=open('/home/claude/v5/snd.py').read()
exec(s5[s5.index("x=np.arange(N)/SR"):s5.index("C1=[")].replace("BT=60/92","BT=60/92"))
exec(s5[s5.index("cache={}"):s5.index("STOP,GO,END")])
exec(s5[s5.index("def rumble("):s5.index("G=\"Liquid")])
# ---- music: suspense. ticking curiosity, dead stop on zero, courtroom pulse, darker for the professor, last chord resolves
C1=[(65.41,[261.63,311.13,392.0]),(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(49.0,[196.0,246.94,293.66])]
STOP,GO,END=49.12,49.67,57.7;bar=0;t=0.
while t<59.2:
    f0,tri=C1[bar%4];hot=8<t<19 or 40.8<t;dark=33.4<t<38.5;drone(t,min(t+4*BT+.6,61.7),f0,.034 if dark else .029)
    pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
    for k in range(8):
        tt=t+k*BT/2
        if STOP-.05<tt<GO-.05 or 59.3<tt:continue
        if dark:
            if k%4==0:low(tt,f0,.30,.65)
            if k%4==1:low(tt-.12,f0,.18,.5)
            if k%2==0:pl(tt,tri[pat[k]]*.5,.045,.3 if k%4 else -.3)
            continue
        pl(tt,tri[pat[k]]*(1 if k%4 else .5),.066*(1 if k%4==0 else .7),.35 if k%2 else -.35);low(tt,f0,(.13 if k%2==0 else .06) if hot else (.10 if k%4==0 else 0),.35)
        if tt<END:shk(tt+BT/4,.017 if hot else .010);shk(tt,.009)
    t+=4*BT;bar+=1
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,2.6,3.4,4.4,8,9.6,10.7,13,15.4,17.8,19,22,24.4,28.4,30,31.9,33.5,34.6,36.8,38.6,39.9,41.2,43.7,45,47.2,48.5,49.1,50.4,52.6,53.4,55,55.8,58,59.2,59.7,60.8,61.9],[1.05,1.1,1.45,1.0,1.05,1.45,1.1,1.25,1.4,1.5,.95,1.1,1.0,1.1,1.35,1.2,1.0,1.4,1.45,1.05,1.5,1.05,1.35,1.2,1.4,1.0,1.5,1.4,1.5,1.0,1.4,.9,1.1,1.4,1.2,1.3,1.0]);g*=np.clip(np.maximum((59.24-x)/.05,(x-59.67)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(60.75*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(33.4*SR),int(38.5*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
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

impact(0,.55);put(0,THUD,.40,trim=.8);hiss(0,2.9,.34);rumble(0,2.8,.22);put(1.64,POP,.24);put(2.30,TAP,.32);tk(2.3,.22,660)
put(2.66,WC,.32,peak_at=2.84);put(3.34,THUD,.95,trim=1.0);impact(3.34,.95);put(3.80,TAP,.34);wind(2.9,1.4,.26)
put(4.1,WS,.34,peak_at=4.9);put(4.50,POP,.26);put(5.02,TAP,.36);tk(5.02,.24,784);put(6.46,POP,.24);put(8.0,SWISH,.34);put(8.7,SWISH,.24)
for a,f in((9.42,520),(9.56,620),(9.70,740)):put(a,TAP,.42);tk(a,.30,f)
put(9.44,THUD,.62,trim=.9);impact(9.44,.5)
put(10.5,WC,.28,peak_at=10.7);put(10.72,POP,.22);swell(10.7,1.3,.24,80,240);put(11.80,THUD,.46,trim=.8);put(11.8,"Water Splash Hands Big Splash 05.wav",.30,trim=1.2)
put(13.1,WC,.30,peak_at=13.4);put(13.34,POP,.22);wind(13.4,5.4,.30,500,3000);put(14.1,SWISH,.28)
for i in range(12):tk(14.26+i*.08,.16+.012*i,1000+60*i)
put(15.2,THUD,.50,trim=.8);put(16.3,WS,.32,peak_at=16.9);put(16.62,POP,.22);put(17.55,SWISH,.32);swell(17.5,.9,.30,90,300);put(17.92,THUD,.70,trim=1.0);impact(17.92,.5)
put(18.8,WD,.26,peak_at=19.0);wind(18.98,1.9,.24);rumble(18.98,1.9,.42);put(19.4,POP,.22);put(20.42,TAP,.36);tk(20.42,.24,880)
put(20.7,WC,.28,peak_at=20.88);hiss(20.9,3.5,.22);rumble(20.9,3.5,.30);put(21.0,THUD,.40,trim=.7)
for a,f in((21.78,660),(22.44,740),(23.32,988)):put(a,POP,.24);tk(a,.24,f)
put(24.3,WD,.28,peak_at=24.5);put(24.55,THUD,.44,trim=.8);chime(24.5,.18);put(26.3,WS,.28,peak_at=26.9);put(26.55,POP,.22);put(27.6,THUD,.50,trim=.8)
put(28.2,WC,.26,peak_at=28.4);put(28.52,TAP,.34);tk(28.52,.22,520);put(28.9,SWISH,.30);put(29.84,THUD,.64,trim=.9);impact(29.84,.4);chime(29.86,.26)
put(30.4,WS,.36,peak_at=31.1);put(31.78,THUD,.56,trim=.8);chime(31.8,.30);put(32.1,SWISH,.30);tk(32.12,.24,988)
put(33.3,WD,.28,peak_at=33.48);put(33.9,POP,.22);put(34.56,THUD,.90,trim=1.0);impact(34.56,.95)
for i in range(9):tk(33.6+i*.1,.09,1800)
put(36.76,THUD,.80,trim=1.0);impact(36.76,.8);put(37.5,TAP,.30)
put(38.4,WC,.28,peak_at=38.6);put(38.75,POP,.24);put(39.4,WS,.30,peak_at=39.9);put(39.82,THUD,.92,trim=1.0);impact(39.82,.9)
put(40.7,WC,.28,peak_at=40.95);put(41.2,THUD,.44,trim=.8);tk(41.2,.24,660);put(42.6,POP,.24);put(43.3,SWISH,.34);put(44.1,SWISH,.26)
for i in range(7):tk(43.70+i*.045,.18+.02*i,900+110*i)
put(43.99,THUD,.50,trim=.7);put(44.85,WC,.28,peak_at=45.05);wind(45,3.2,.34);rumble(45,3.2,.40);put(45.66,THUD,.66,trim=.9);tk(45.68,.34,1319);tk(45.80,.30,1568);tk(45.92,.26,1976)
put(48.0,WD,.28,peak_at=48.2);put(48.5,THUD,.46,trim=.8);swell(48.4,.75,.26,80,260);put(49.68,THUD,.80,trim=.9);impact(49.68,.7);put(50.0,TAP,.32);put(50.15,SWISH,.30);put(50.88,THUD,.50,trim=.7)
put(52.05,SWISH,.34);put(52.4,THUD,.70,trim=.9);put(52.42,"Water Splash Hands Big Splash 05.wav",.28,trim=1.2);impact(52.4,.4)
put(53.1,WC,.26,peak_at=53.3);put(53.42,TAP,.34);tk(53.42,.22,520);put(54.6,WD,.44,peak_at=54.8);put(54.85,THUD,.70,trim=.9);impact(54.85,.55)
put(55.35,WC,.28,peak_at=55.55);put(55.86,POP,.26);tk(55.86,.30,1568);tk(55.96,.26,2093);put(57.02,TAP,.32)
put(58.0,SWISH,.34);put(58.12,TAP,.28);put(58.5,WS,.34,peak_at=58.85);put(58.32,POP,.22);put(58.75,TAP,.34);tk(58.75,.26,880)
put(59.45,WC,.26,peak_at=59.67);hiss(59.67,2.2,.36);rumble(59.67,2.2,.46);put(59.76,POP,.20);put(60.72,THUD,.62,trim=1.0);impact(60.72,.45);chime(60.76,.32)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
