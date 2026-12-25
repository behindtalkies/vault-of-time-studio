import re,numpy as np
src=open('/home/claude/vault-of-time-studio/zoomedmap/sound_louisiana.py').read()
a=src.index("import numpy");b=src.index("BEAT=42.14/64");c=src.index("def band(");d=src.index("put(0.0,WS,0.16")
exec(src[a:b].replace("D=42.14","D=64.4")+"\nfwd=lambda t:t\n"+src[c:d])
s5=open('/home/claude/v5/snd.py').read()
exec(s5[s5.index("x=np.arange(N)/SR"):s5.index("C1=[")].replace("BT=60/92","BT=60/92"))
exec(s5[s5.index("cache={}"):s5.index("STOP,GO,END")])
exec(s5[s5.index("def rumble("):s5.index("G=\"Liquid")])
# ---- music: suspense. ticking curiosity, dead stop on zero, courtroom pulse, darker for the professor, last chord resolves
C1=[(65.41,[261.63,311.13,392.0]),(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(49.0,[196.0,246.94,293.66])]
STOP,GO,END=30.42,30.97,60.1;bar=0;t=0.
while t<61.6:
    f0,tri=C1[bar%4];hot=GO<=t;dark=16.6<t<23.4;drone(t,min(t+4*BT+.6,64.2),f0,.034 if dark else .029)
    pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
    for k in range(8):
        tt=t+k*BT/2
        if STOP-.05<tt<GO-.05 or 61.7<tt:continue
        if dark:
            if k%4==0:low(tt,f0,.30,.65)
            if k%4==1:low(tt-.12,f0,.18,.5)
            if k%2==0:pl(tt,tri[pat[k]]*.5,.045,.3 if k%4 else -.3)
            continue
        pl(tt,tri[pat[k]]*(1 if k%4 else .5),.066*(1 if k%4==0 else .7),.35 if k%2 else -.35);low(tt,f0,(.13 if k%2==0 else .06) if hot else (.10 if k%4==0 else 0),.35)
        if tt<END:shk(tt+BT/4,.017 if hot else .010);shk(tt,.009)
    t+=4*BT;bar+=1
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,2,4.2,5.8,9,10.8,12,15.4,16.8,17.7,21.3,23.4,25,27.4,29.6,30.4,31.2,32.4,34.4,35.6,38.4,39.4,40,44.6,46.5,47.6,49.6,50.6,52,53,55,56.4,57.4,60.2,61.7,63,64.4],[1.05,1.1,1.0,1.2,.9,1.1,.9,1.15,1.2,1.4,1.5,1.0,.9,1.0,1.2,1.5,1.6,1.1,1.2,1.45,1.25,1.5,1.0,1.25,1.4,1.0,1.35,1.05,1.1,1.0,1.55,1.5,1.2,1.05,1.3,1.35,1.0]);g*=np.clip(np.maximum((61.30-x)/.05,(x-61.75)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(62.9*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(16.6*SR),int(23.4*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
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
impact(0,.60);put(0,THUD,.42,trim=.8);wind(0,2.3,.26);put(0,WC,.34);put(.34,SWISH,.30);put(.42,TAP,.40);tk(.42,.28,880);put(.42,THUD,.42,trim=.7)
put(2.2,WC,.30,peak_at=2.35);wind(2.33,1.8,.30);put(2.98,TAP,.34);put(3.36,THUD,.85,trim=.9);impact(3.36,.6);put(3.95,WD,.26,peak_at=4.1);hiss(4.08,1.7,.30);put(4.32,POP,.24);put(4.90,THUD,.46,trim=.8)
put(5.6,WC,.28,peak_at=5.8);wind(5.8,3.4,.18);put(6.4,POP,.24);put(7.66,TAP,.36);tk(7.66,.26,784);put(8.36,TAP,.36);tk(8.36,.26,523)
put(8.8,WS,.34,peak_at=9.35);put(9.2,POP,.22);put(9.6,SWISH,.30);put(10.5,TAP,.30);put(10.78,THUD,.42,trim=.8);tk(10.78,.26,988)
put(11.6,WD,.26,peak_at=11.82);rumble(11.8,3.5,.30);put(11.85,"Water Splash Hands Big Splash 05.wav",.30,trim=1.3);put(12.82,POP,.26);put(14.02,THUD,.46,trim=.8);hiss(13.9,1.4,.22)
put(15.2,WC,.28,peak_at=15.4);put(15.45,POP,.24);put(16.2,TAP,.34);tk(16.2,.24,1175);wind(15.4,1.4,.24)
put(16.78,THUD,.62,trim=1.0);impact(16.78,.6);wind(16.7,6.8,.36,140,800);rumble(17.0,6.4,.42);put(17.72,THUD,.60,trim=.9);impact(17.72,.5);crack(17.75,.50,1);crack(18.7,.42,2);put(19.05,TAP,.32);crack(19.9,.55,3);crack(20.7,.45,4)
put(21.36,THUD,.90,trim=1.0);impact(21.36,.95);crack(21.38,.75,5);crack(22.2,.55,6);crack(22.9,.40,7)
put(23.3,WD,.28,peak_at=23.5);scratch(23.55,.6,.34,6);scratch(24.1,1.2,.40,5);scratch(25.4,.5,.30,7);put(23.97,POP,.24);put(26.05,SWISH,.30);put(26.32,TAP,.32);tk(26.32,.24,784);put(26.6,SWISH,.28)
put(27.15,WC,.28,peak_at=27.35);wind(27.3,2.3,.28);crack(27.8,.40,8);put(28.42,SWISH,.40);put(28.44,THUD,.44,trim=.8);crack(28.6,.42,9)
put(29.4,WD,.26,peak_at=29.58);put(29.6,THUD,.42,trim=.8);wind(29.6,2.7,.34);put(30.6,WS,.34,peak_at=31.0);put(31.22,THUD,.85,trim=1.0);impact(31.22,.9)
put(32.1,WC,.28,peak_at=32.32);put(32.42,POP,.24);put(32.9,WS,.24,peak_at=33.5);put(33.95,THUD,.40,trim=.7);tk(33.95,.26,420);put(34.3,SWISH,.30)
for i in range(11):tk(34.44+i*.085,.16+.012*i,1000+60*i)
put(35.4,THUD,.50,trim=.8);put(36.15,WC,.28,peak_at=36.36);put(36.5,POP,.24);put(38.0,THUD,.42,trim=.7);tk(38.0,.26,420);put(38.2,SWISH,.32)
for i in range(12):tk(38.36+i*.08,.17+.014*i,800+80*i)
put(39.3,THUD,.62,trim=.9);impact(39.3,.5)
put(39.7,WD,.26,peak_at=39.9);put(40.0,TAP,.34);tk(40,.22,660);put(41.2,SWISH,.34);put(41.3,POP,.22);put(41.9,TAP,.32);tk(41.9,.22,784);put(42.95,SWISH,.26)
put(44.42,JING,.0) if 0 else None;put(44.6,THUD,.56,trim=.8);tk(44.6,.34,1319);tk(44.72,.30,1568);tk(44.84,.26,1976);put(46.46,WD,.44,peak_at=46.6);put(46.52,THUD,.64,trim=.9);impact(46.52,.5)
put(47.3,WC,.28,peak_at=47.55);put(48.5,TAP,.30);put(49.05,WS,.36,peak_at=49.65);put(49.75,THUD,.72,trim=1.0);impact(49.75,.55)
for i in range(8):tk(50.45+.05*i,.20,1200+110*i)
put(50.66,POP,.26);put(51.42,TAP,.30)
put(51.85,WC,.26,peak_at=52.05);put(53.0,TAP,.36);chime(53.02,.26);put(53.9,WS,.34,peak_at=54.7);put(54.4,POP,.22);put(55.0,THUD,.85,trim=1.0);impact(55.0,.85);put(56.05,TAP,.32)
put(57.0,WC,.28,peak_at=57.2);wind(57.2,3.0,.34);put(57.38,THUD,.44,trim=.7);put(57.78,"Water Splash Hands Big Splash 05.wav",.24,trim=.9);put(57.80,THUD,.40,trim=.7);crack(58.5,.50,11);put(58.62,THUD,.44,trim=.7)
put(60.0,WD,.26,peak_at=60.18);wind(60.2,4.1,.34);put(60.62,POP,.22);put(61.75,WS,.24,peak_at=62.4);put(62.62,THUD,.70,trim=1.0);impact(62.62,.6);chime(62.95,.30)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
