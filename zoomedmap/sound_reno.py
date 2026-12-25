import re,numpy as np
src=open('/home/claude/vault-of-time-studio/zoomedmap/sound_louisiana.py').read()
a=src.index("import numpy");b=src.index("BEAT=42.14/64");c=src.index("def band(");d=src.index("put(0.0,WS,0.16")
exec(src[a:b].replace("D=42.14","D=61.0")+"\nfwd=lambda t:t\n"+src[c:d])
s5=open('/home/claude/v5/snd.py').read()
exec(s5[s5.index("x=np.arange(N)/SR"):s5.index("C1=[")].replace("BT=60/92","BT=60/96"))
exec(s5[s5.index("cache={}"):s5.index("STOP,GO,END")])
exec(s5[s5.index("def rumble("):s5.index("G=\"Liquid")])
# ---- music: suspense. ticking curiosity, dead stop on zero, courtroom pulse, darker for the professor, last chord resolves
C1=[(65.41,[261.63,311.13,392.0]),(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(49.0,[196.0,246.94,293.66])]
STOP,GO,END=9.02,10.12,57.1;bar=0;t=0.
while t<58.6:
    f0,tri=C1[bar%4];hot=GO<=t<28.4 or 33.9<t<41 or 45.6<t;dark=41.0<t<45.6;drone(t,min(t+4*BT+.6,61.),f0,.034 if dark else .029)
    pat=[0,2,1,2,0,2,1,2] if bar%2==0 else [0,1,2,1,2,1,0,1]
    for k in range(8):
        tt=t+k*BT/2
        if STOP-.05<tt<GO-.05 or 58.7<tt:continue
        if dark:
            if k%4==0:low(tt,f0,.30,.65)
            if k%4==1:low(tt-.12,f0,.18,.5)
            if k%2==0:pl(tt,tri[pat[k]]*.5,.045,.3 if k%4 else -.3)
            continue
        pl(tt,tri[pat[k]]*(1 if k%4 else .5),.066*(1 if k%4==0 else .7),.35 if k%2 else -.35);low(tt,f0,(.13 if k%2==0 else .06) if hot else (.10 if k%4==0 else 0),.35)
        if tt<END:shk(tt+BT/4,.017 if hot else .010);shk(tt,.009)
    t+=4*BT;bar+=1
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,2,4,7.4,9,10.2,12,12.8,16.5,18.3,21.4,22.4,24.4,25.7,27.3,28.8,29.5,31.4,33.5,34.7,35.6,37.5,39.9,41.2,45.3,46.4,47.3,48.6,51,53,54,56.9,57.8,59.2,61],[1.0,1.05,.95,1.15,1.5,1.35,1.3,.85,1.0,1.1,1.45,1.15,1.3,1.5,1.35,1.0,.75,.85,1.15,1.35,1.1,1.1,1.5,.9,1.0,1.2,1.45,.85,1.15,1.1,.95,1.5,1.3,1.35,1.0]);g*=np.clip(np.maximum((57.16-x)/.05,(x-57.76)/.05),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(59.9*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(41.0*SR),int(45.6*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
for f,v in((32.7,.06),(65.41,.06),(69.3,.034),(130.81,.026),(138.59,.02)):MUS[i:j]+=(np.sin(2*np.pi*f*y+2*np.sin(2*np.pi*4.3*y)/max(1,f/70))*e*v*(.75+.25*np.sin(2*np.pi*.3*y)))[:,None]
# ---- effects
def wind(t0,d,vol,lo=160,hi=900):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,lo,hi)*np.clip(np.minimum(u*6,(1-u)*5),0,1)*(.65+.35*np.sin(2*np.pi*.35*np.arange(n)/SR+1));add2(FX,t0,s,vol)
def hiss(t0,d,vol):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,1800,6500)*np.sin(np.pi*u)**.7;add2(FX,t0,s,vol,pan=u*1.6-.8)
ST_,GV="Impact Object Dropped Ground Dull Thud 06.wav",THUD

G_="foley/Foley/Foley ";WCK=G_+"Wood Creak 03.wav";BLK=G_+"Movement Wood Slide On Wood Short 01.wav"
impact(0,.60);put(0,THUD,.42,trim=.8);put(-.0,WC,.24);hiss(0,4.1,.16);put(1.98,WC,.26,peak_at=2.06);put(2.04,TAP,.36);tk(2.04,.24,660);put(2.68,WC,.26,peak_at=2.86);put(2.84,TAP,.36);tk(2.84,.24,880)
put(4.0,WD,.28,peak_at=4.1);hiss(4.0,1.9,.34);wind(4.08,1.75,.20,220,700);put(4.72,POP,.24);put(5.7,WC,.28,peak_at=5.84);wind(5.8,1.7,.42);put(6.72,POP,.24)
put(7.42,WD,.26,peak_at=7.54);hiss(7.46,2.2,.30);put(7.72,TAP,.28);tk(8.8,.26,1320);swell(7.6,1.4,.22,70,240)
put(9.62,THUD,.95,trim=1.0);put(9.62,ST_,.8);impact(9.62,1.25);rumble(9.62,.5,.5);put(9.6,WW,.28)
put(9.98,WS,.32,peak_at=10.14);put(10.30,WC,.34,peak_at=10.5);put(10.42,TAP,.40);chime(10.42,.28);put(10.62,THUD,.70,trim=.8);impact(10.62,.6);put(11.1,SWISH,.30);put(11.55,TAP,.34);put(11.62,THUD,.48,trim=.8);impact(11.62,.4)
put(12.4,WD,.24,peak_at=12.62);put(12.72,POP,.26);put(13.9,WS,.24,peak_at=14.7);put(14.34,TAP,.34);tk(14.34,.24,660);put(15.4,WC,.30,peak_at=15.9);put(15.62,POP,.22);put(16.75,POP,.24)
put(17.1,WS,.22,peak_at=17.8)
for a,f in((18.46,660),(19.78,784),(20.59,988)):put(a,TAP,.38);tk(a,.30,f)
swell(20.4,1.15,.22,90,260)
for a in(21.58,21.68,21.78):put(a,SWISH,.40);put(a,TAP,.30)
put(21.58,THUD,.66,trim=.9);impact(21.58,.6)
put(22.1,WC,.28,peak_at=22.36);wind(22.3,4.4,.26,300,1500)
for a,f in((22.94,784),(24.38,988),(25.66,1175)):put(a,POP,.30);put(a,THUD,.38,trim=.7);tk(a,.32,f);tk(a+.09,.18,f*1.5)
put(26.6,WS,.34,peak_at=27.0);put(27.22,TAP,.32);put(27.24,SWISH,.30);put(28.80,THUD,.42,trim=.8);tk(28.8,.24,520)
put(29.16,WD,.26,peak_at=29.34)
def scratch(t0,d,vol,rate=9):
    n=int(d*SR);y=np.arange(n)/SR;q=band(n,1500,5200);e=(.45+.55*np.abs(np.sin(np.pi*rate*y+.8*np.sin(5*y))))*np.minimum(1,np.minimum(y*30,(d-y)*20));add2(FX,t0,q*e,vol)
scratch(29.58,1.36,.40,5);put(29.8,POP,.18);scratch(31.36,2.0,.62,3.5);put(31.44,TAP,.28);put(33.35,TAP,.26);put(33.75,WC,.28,peak_at=34.0)
put(34.5,WCK,.75);put(34.6,TAP,.26);put(35.55,THUD,.80,trim=1.0);impact(35.55,.7);put(35.55,ST_,.5)
put(36.2,TAP,.32);tk(36.2,.22,784);put(36.4,WS,.28,peak_at=37.0);put(37.24,TAP,.34);tk(37.24,.24,660);put(38.5,WC,.28,peak_at=39.2)
for i in range(9):tk(39.0+i*.08,.16+.012*i,1200+60*i)
put(39.72,THUD,.50,trim=.8);put(39.9,POP,.24)
put(40.85,WD,.26,peak_at=41.07);put(41.14,THUD,.46,trim=.8);rumble(41.0,4.5,.20);put(43.56,TAP,.26);put(44.5,POP,.26)
for i in range(10):tk(41.3+i*.42,.07,2100)
put(45.35,WC,.28,peak_at=45.57);put(45.6,TAP,.30);put(46.02,WD,.30,peak_at=46.3);put(46.38,TAP,.38);tk(46.4,.22,420);put(47.1,WC,.32,peak_at=47.4);put(47.42,TAP,.40);chime(47.44,.26);put(47.44,THUD,.42,trim=.8)
put(48.2,WD,.24,peak_at=48.37)
for i,a in enumerate((48.62,48.80,48.98,49.16,49.30,49.42)):put(a,TAP,.24);tk(a,.18,560+90*i)
put(50.2,WS,.22,peak_at=50.6);put(50.5,BLK,.5);put(51.12,THUD,.62,trim=.8);put(51.12,ST_,.6);impact(51.12,.45);put(51.4,TAP,.30);put(51.6,TAP,.30);put(52.28,POP,.26);put(52.53,POP,.28)
put(53.1,WS,.30,peak_at=53.7);put(53.92,THUD,.42,trim=.8);wind(54.3,2.8,.22);put(54.75,POP,.22);put(55.7,WC,.30,peak_at=56.1);put(55.86,TAP,.32);swell(55.6,1.55,.26,70,260)
for i,f in enumerate((523,587,659,784,880)):put(57.78+.08*i,TAP,.30);tk(57.78+.08*i,.34,f)
put(57.78,THUD,.70,trim=1.0);impact(57.78,.7);tk(58.18,.42,1175);chime(58.2,.30)
put(58.7,WS,.32,peak_at=59.1);put(59.18,THUD,.52,trim=1.0);chime(59.24,.42);impact(59.12,.35)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.50*mu");exec(m)
