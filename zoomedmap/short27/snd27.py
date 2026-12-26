import re,numpy as np
src=open('/home/claude/vault-of-time-studio/zoomedmap/sound_louisiana.py').read()
a=src.index("import numpy");b=src.index("BEAT=42.14/64");c=src.index("def band(");d=src.index("put(0.0,WS,0.16")
exec(src[a:b].replace("D=42.14","D=50.4")+"\nfwd=lambda t:t\n"+src[c:d])
s5=open('/home/claude/v5/snd.py').read()
exec(s5[s5.index("x=np.arange(N)/SR"):s5.index("C1=[")].replace("BT=60/92","BT=60/92"))
exec(s5[s5.index("cache={}"):s5.index("STOP,GO,END")])
exec(s5[s5.index("def rumble("):s5.index("G=\"Liquid")])
# ---- music: suspense. ticking curiosity, dead stop on zero, courtroom pulse, darker for the professor, last chord resolves
C1=[(65.41,[261.63,311.13,392.0]),(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(49.0,[196.0,246.94,293.66])]
STOP,GO,END=47.50,47.62,48.75;bar=0;t=0.
while t<44.5:
    f0,tri=C1[bar%4];hot=0<=t<4.9 or 20<t<22.8 or 28.6<t<31.4 or 33.9<t<39.2 or 47.6<=t;dark=9.7<t<16.8;drone(t,min(t+4*BT+.6,50.2),f0,.034 if dark else .029)
    pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
    for k in range(8):
        tt=t+k*BT/2
        if STOP-.05<tt<GO-.05 or 45.2<tt:continue
        if dark:
            if k%4==0:low(tt,f0,.30,.65)
            if k%4==1:low(tt-.12,f0,.18,.5)
            if k%2==0:pl(tt,tri[pat[k]]*.5,.045,.3 if k%4 else -.3)
            continue
        pl(tt,tri[pat[k]]*(1 if k%4 else .5),.066*(1 if k%4==0 else .7),.35 if k%2 else -.35);low(tt,f0,(.13 if k%2==0 else .06) if hot else (.10 if k%4==0 else 0),.35)
        if tt<END:shk(tt+BT/4,.017 if hot else .010);shk(tt,.009)
    t+=4*BT;bar+=1
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,1.6,2.8,5,7,8.6,9.8,12.8,15,17,20,22.2,23,25,28.8,31,34,36,39.2,40.4,41.3,43,44.7,46.5,47.5,47.62,48.8,50.4],[1.6,1.6,1.3,1.4,1.5,1.6,1.3,1.3,1.5,1.3,1.5,1.8,1.3,1.4,1.7,1.4,1.3,1.4,1.4,1.7,1.2,1.4,1.4,1.7,1.3,1.8,1.9,1.6]);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(48.72*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(9.7*SR),int(16.8*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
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

H=lambda t,a=.90,m=.8:(put(t,THUD,a,trim=1.0),impact(t,m))
def CUTS(t,s=WC):put(t-.30,s,.28,peak_at=t)
fire=lambda t,d,g=.4:(wind(t,d,g,90,700),[put(t+.05+i*.11,TAP,.10+.06*(i%3==0)) for i in range(int(d/.11)-1)])
put(0,THUD,.90,trim=1.0);impact(0,.6);rumble(0,2.6,1.3);swell(.05,1.9,.42,150,1700);H(.48,.98,1.0);put(2.0,POP,.26)
SC_=G_+"Stone Scrape Single .wav"
CUTS(2.76,WD);wind(2.8,2.2,.44,80,450);[put(2.95+i*.42,TAP,.24) for i in range(5)];H(3.62,1.0,1.0)
CUTS(4.98,WS);rumble(5.0,1.8,1.7);[put(5.08+i*.13,SC_,.34,trim=.2) for i in range(12)];[tk(5.35+i*.09,.11,880-38*i) for i in range(14)];H(6.68,1.0,1.0);swell(7.7,1.6,.44,180,1600);[put(7.8+i*.14,TAP,.24) for i in range(10)];H(9.36,.92,.8);chime(9.4,.24)
CUTS(9.76,WD);wind(9.8,3.0,.36,80,450);[put(9.95+i*.36,TAP,.28) for i in range(5)];H(11.56,1.0,1.0)
CUTS(12.81);put(13.1,SWISH,.30);wind(14.7,2.2,.46,200,1500);put(14.78,"Water Splash Hands Big Splash 05.wav",.36);H(15.96,.8,.6);hiss(16.9,.9,.34);H(17.56,.94,.9)
CUTS(18.08,WS);[(put(18.5+i*.3,THUD,.56,trim=.5),chime(18.52+i*.3,.18)) for i in range(3)];H(18.62,.9,.8)
CUTS(20.05,WD);put(20.18,SWISH,.28);rumble(20.3,1.95,1.6);[put(20.3+i*.12,SC_,.36,trim=.2) for i in range(16)];swell(20.4,1.8,.38,200,1500);H(22.24,1.0,1.1);chime(22.3,.34)
CUTS(23.01);swell(23.3,2.0,.46,150,1600);rumble(23.3,1.9,1.0);H(24.32,1.0,1.0);[put(t_,POP,.30) for t_ in(25.92,26.57,27.64,27.92)]
put(28.86,SWISH,.30);[tk(28.9+i*.055,.10,440+16*i) for i in range(29)];[put(28.9+i*.11,POP,.13) for i in range(14)];H(29.12,1.0,1.0);H(30.04,.86,.7)
CUTS(31.42,WD);rumble(31.45,1.9,.9);swell(31.5,1.8,.34,1300,160);H(31.77,.92,.8);put(33.28,THUD,1.0,trim=.8);impact(33.28,.8)
CUTS(33.97,WS);put(34.1,TAP,.22);[put(34.78+i*.13,POP,.32) for i in range(7)];H(34.88,.98,1.0)
CUTS(35.75);H(35.86,.8,.6);[(put(36.52+i*.34,THUD,.72,trim=.5),impact(36.52+i*.34,.5)) for i in range(3)]
CUTS(37.25,WD);[(put(37.45+i*.15,TAP,.34),put(37.45+i*.15,POP,.24)) for i in range(7)];H(38.5,1.0,1.0);chime(38.52,.24)
CUTS(39.18);wind(39.2,2.0,.36,80,420);put(39.95,SWISH,.30);H(40.44,1.0,1.1);rumble(40.4,.9,1.1)
CUTS(41.22,WS);put(41.75,SWISH,.24);H(42.04,.94,.9)
CUTS(43.0);H(43.06,.94,.9);hiss(43.1,1.55,.40);wind(43.0,1.7,.30,60,320)
CUTS(44.69,WD);wind(44.7,2.9,.40,300,1800);hiss(45.2,2.0,.30);put(45.92,THUD,.6,trim=.6)
H(47.66,1.0,1.0);rumble(47.65,2.4,1.5);swell(47.7,1.1,.50,150,1700);H(48.74,1.0,1.1);chime(48.78,.34)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
