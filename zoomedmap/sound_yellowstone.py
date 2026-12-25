import re,numpy as np
src=open('/home/claude/vault-of-time-studio/zoomedmap/sound_louisiana.py').read()
a=src.index("import numpy");b=src.index("BEAT=42.14/64");c=src.index("def band(");d=src.index("put(0.0,WS,0.16")
exec(src[a:b].replace("D=42.14","D=61.2")+"\nfwd=lambda t:t\n"+src[c:d])
s5=open('/home/claude/v5/snd.py').read()
exec(s5[s5.index("x=np.arange(N)/SR"):s5.index("C1=[")].replace("BT=60/92","BT=60/88"))
exec(s5[s5.index("cache={}"):s5.index("STOP,GO,END")])
exec(s5[s5.index("def rumble("):s5.index("G=\"Liquid")])
# ---- music: suspense. ticking curiosity, dead stop on zero, courtroom pulse, darker for the professor, last chord resolves
C1=[(65.41,[261.63,311.13,392.0]),(65.41,[261.63,311.13,392.0]),(51.91,[207.65,261.63,311.13]),(49.0,[196.0,246.94,293.66])]
STOP,GO,END=8.42,9.86,57.4;bar=0;t=0.
while t<58.6:
    f0,tri=C1[bar%4];hot=GO<=t<34 or 42<t;dark=34.6<t<42.3;drone(t,min(t+4*BT+.6,61.),f0,.034 if dark else .029)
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
g=np.clip(np.maximum((STOP-x)/.05,(x-GO)/.12),0,1);ly=np.interp(x,[0,2.6,4.6,8.4,10,12,13,17.6,20,22.6,24,28,31,32.3,33.7,35,39,41.6,42.4,44.2,46.5,49,51.3,54,57.4,60,61.2],[1.0,.95,1.1,1.8,.95,1.45,.9,1.1,.95,1.4,.8,1.3,1.5,1.8,1.0,.9,1.5,1.8,1.15,.75,1.2,1.35,1.0,1.55,1.2,1.0,1.0]);g*=np.clip(np.maximum((34.08-x)/.05,(x-34.86)/.08),0,1)*np.clip(np.maximum((41.62-x)/.05,(x-42.46)/.08),0,1);MUS*=(g*ly)[:,None]
for f,v in((130.81,.055),(196.0,.04),(261.63,.05),(311.13,.03),(392.0,.02)):
    i=int(60.05*SR);y=x[:N-i];MUS[i:]+=(np.sin(2*np.pi*f*y)*np.exp(-y*1.6)*np.minimum(1,y*60)*v)[:,None]
i,j=int(34.6*SR),int(42.3*SR);y=x[:j-i];e=np.clip(np.minimum(y/1.5,(j-i)/SR-y),0,1)
for f,v in((32.7,.06),(65.41,.06),(69.3,.034),(130.81,.026),(138.59,.02)):MUS[i:j]+=(np.sin(2*np.pi*f*y+2*np.sin(2*np.pi*4.3*y)/max(1,f/70))*e*v*(.75+.25*np.sin(2*np.pi*.3*y)))[:,None]
# ---- effects
def wind(t0,d,vol,lo=160,hi=900):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,lo,hi)*np.clip(np.minimum(u*6,(1-u)*5),0,1)*(.65+.35*np.sin(2*np.pi*.35*np.arange(n)/SR+1));add2(FX,t0,s,vol)
def hiss(t0,d,vol):
    n=int(d*SR);u=np.linspace(0,1,n);s=band(n,1800,6500)*np.sin(np.pi*u)**.7;add2(FX,t0,s,vol,pan=u*1.6-.8)
ST_,GV="Impact Object Dropped Ground Dull Thud 06.wav",THUD
wind(0,9.9,.20);rumble(0,9.0,.26);impact(0,.55);put(1.70,POP,.22);put(2.72,THUD,.36,trim=.8);put(2.45,WD,.2,peak_at=2.7)
hiss(3.9,4.8,.12)
for i in range(12):tk(5.0+i*.31,.46+.016*i,1100+70*i);put(5.0+i*.31,TAP,.32+.02*i)
put(8.72,THUD,.80,trim=1.0);impact(8.72,.95);swell(7.4,1.3,.26,60,240)
put(9.7,WC,.3,peak_at=9.95);swell(10.4,1.8,.12,90,190);put(11.84,THUD,.40,trim=.8);put(11.86,TAP,.3)
for a,f in((13.14,784),(13.5,988),(13.84,1175)):put(a,TAP,.32);tk(a,.24,f);put(a,ST_,.24)
put(15.28,POP,.26);put(15.3,TAP,.26);put(16.0,WS,.3,peak_at=16.9);put(16.96,THUD,.36,trim=.7);put(17.6,WC,.24,peak_at=17.95)
swell(19.7,1.4,.20,80,220);put(19.84,POP,.22);put(20.64,TAP,.34);put(20.66,ST_,.30);put(21.71,THUD,.52,trim=.8);impact(21.71,.45)
put(22.4,WD,.26,peak_at=22.68);put(22.95,SWISH,.30);put(23.3,SWISH,.24);put(24.08,POP,.26);put(25.3,WC,.24,peak_at=25.5)
put(25.6,THUD,.50,trim=.8);put(25.6,TAP,.36);put(26.4,THUD,.56,trim=.8);put(26.4,TAP,.38);put(27.0,POP,.24)
put(27.9,WC,.3,peak_at=28.2);put(28.6,TAP,.34);tk(28.6,.26,784);put(28.62,ST_,.28);put(30.2,TAP,.36);tk(30.2,.28,988);put(30.22,ST_,.32);swell(30.2,1.0,.18,90,230)
put(31.2,WS,.34,peak_at=32.15);chime(32.28,.30);put(32.28,THUD,.46,trim=.8);tk(32.28,.32,1568)
wind(33.6,1.4,.42);put(33.5,WD,.2,peak_at=33.68);put(34.13,THUD,.56,trim=.9);impact(34.13,.42)
put(34.6,WC,.24,peak_at=34.82);put(35.0,TAP,.26);put(35.02,SWISH,.22);put(35.5,SWISH,.24);put(36.5,SWISH,.42);put(36.75,SWISH,.34);put(36.8,TAP,.3)
put(37.35,WS,.24,peak_at=37.6);put(38.4,SWISH,.36);put(38.75,SWISH,.36);put(38.5,THUD,.44,trim=.8);put(38.8,THUD,.52,trim=.8);impact(38.8,.35)
put(39.0,WD,.26,peak_at=39.17);rumble(39.15,3.3,.40);wind(39.15,3.3,.24,900,4200);put(40.1,POP,.24);put(41.7,THUD,.70,trim=1.0);impact(41.7,.75)
put(42.3,WC,.24,peak_at=42.44);swell(42.4,1.8,.30,90,420);put(43.3,THUD,.38,trim=.8);put(44.02,WD,.24,peak_at=44.18);put(44.22,THUD,.42,trim=.8);put(45.05,TAP,.34);put(45.07,ST_,.36)
GAV=47.47
put(46.5,WC,.22,peak_at=46.64);put(GAV,ST_,1.0);put(GAV,THUD,.75,trim=.6);impact(GAV,.55);tk(GAV,.40,420)
wind(48.62,1.2,.40);put(48.5,WD,.22,peak_at=48.64);put(49.2,POP,.24);put(49.8,WC,.26,peak_at=50.0);put(50.0,TAP,.34);tk(50.0,.24,880)
put(51.2,WD,.22,peak_at=51.32);put(51.5,SWISH,.24);put(52.72,POP,.24);put(53.90,THUD,.95,trim=.8);put(53.90,ST_,.80);impact(53.90,.65)
put(54.8,WC,.26,peak_at=55.0);put(55.75,THUD,.40,trim=.8);tk(55.75,.24,660);put(57.3,WD,.26,peak_at=57.52);wind(57.4,3.8,.30);rumble(57.4,3.5,.30);put(59.82,THUD,.55,trim=1.0);impact(59.82,.35)
# ---- mix
n0=int(34.6*SR)
m=s5[s5.index("v=np.frombuffer(subprocess"):];m=m.replace("MUS*1.75*mu","MUS*1.70*mu");exec(m)
