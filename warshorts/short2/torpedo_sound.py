import sys,json
from soundkit import *
import numpy as np
K_=json.load(open('/home/claude/war/short2/words2.json'));w=lambda i:K_['w'][i][1];D_=K_['dur'];start(D_,seed=12);import soundkit as _sk;FX=_sk.FX
_l=[q for q in open('/home/claude/war/kit/scenes/torpedo.py') if q.startswith('T_M1=')][0];exec(_l)
def clang(t,vol,base=196.,d=2.2,pan=0.,wet=1.):                  # torpedo nose on a steel hull: struck plate, long ring
    n=int(d*SR);y=np.arange(n)/SR;s=np.zeros(n);r=np.random.default_rng(int(base))
    for k,(m,a,q) in enumerate(((1,1,1.5),(1.48,.8,1.9),(2.09,.75,2.3),(2.76,.6,2.8),(3.64,.5,3.6),(4.71,.38,4.6),(6.2,.25,6.5),(8.1,.16,9))):s+=a*np.sin(2*np.pi*base*m*(1+r.uniform(-.006,.006))*y+r.random()*6)*np.exp(-y*q)
    s=s*.28+.9*band(n,70,500)*np.exp(-y*16)+.45*band(n,700,4200)*np.exp(-y*34)+.8*np.sin(2*np.pi*62*y)*np.exp(-y*7);add2(FX,t,s,vol,pan)
    e=int(.19*SR);z=np.zeros(n+e);z[e:]=s*.35*wet;add2(FX,t,z,vol,-pan)
def whine(t0,d,vol,f0=150,f1=215):                              # torpedo motor and propellers, closer and closer
    n=int(d*SR);y=np.arange(n)/SR;f=np.linspace(f0,f1,n);ph=2*np.pi*np.cumsum(f)/SR;s=(.5*np.sin(ph)+.3*np.sin(2.01*ph)+.2*np.sin(3.98*ph))*(.75+.25*np.sin(2*np.pi*27*y))+.5*band(n,180,900)*(.6+.4*np.sin(2*np.pi*23*y));e=np.minimum(1,y/.15)*(.35+.65*(y/d)**1.5)*np.clip((d-y)/.03,0,1);add2(FX,t0,s*e,vol)
def deep(t0,d,vol):n=int(d*SR);y=np.arange(n)/SR;add2(FX,t0,band(n,30,170)*np.clip(np.minimum(y/.3,(d-y)/.25),0,1)*(.8+.2*np.sin(2*np.pi*.4*y)),vol)
def ping(t,vol,f=1180):
    n=int(1.7*SR);y=np.arange(n)/SR;s=np.sin(2*np.pi*f*y)*np.exp(-y*3.2)*np.minimum(1,y*200);add2(FX,t,s,vol,-.2);z=np.zeros(n);e=int(.42*SR);z[e:]=s[:-e]*.35;add2(FX,t,z,vol,.5)
def boom(t,vol,pan=0.,far=1.):
    n=int(2.6*SR);y=np.arange(n)/SR;s=np.sin(2*np.pi*np.cumsum(36+52*np.exp(-y*13))/SR)*np.exp(-y*1.9)+.7*band(n,50,380)*np.exp(-y*2.5)+.22*band(n,400,2200)*np.exp(-y*8/far);add2(FX,t,s,vol,pan)
def scrape(t0,d,vol,lo=900,hi=3800):n=int(d*SR);y=np.arange(n)/SR;add2(FX,t0,band(n,lo,hi)*np.sin(np.pi*np.clip(y/d,0,1))**.6*(.6+.4*np.sign(np.sin(2*np.pi*31*y))),vol)
def launch(t):put(t,SWISH,.34);boom(t,.22);deep(t,.6,.2)
def ticker(a,b,n,vol=.14):
    for i in range(n):u=i/max(1,n-1);tk(a+(b-a)*(1-(1-u)**1.7),vol,2300)
def bad(t,v=.5):put(t,THUD,v,trim=.5);low(t,52,.5,.35)
air_bed(.04)
# hook
T0=w(9)-.22;impact(0,.7);deep(0,T_M1,.30);whine(0,T0,.34,140,225);hit(w(4)-.05,.5,.35);clang(T0,1.25,174.);impact(T0,.9);hit(T0+.06,.7,.5);clang(w(15)+.79,.50,208.,1.8,.3)
# map
cut(T_M1);hit(w(17)-.05,.7,.5)
for i in range(6):put(T_M1+.05+.12*i,POP,.22);bad(w(17)+.30+.2*i,.28)
swell(w(23),1.4,.30);hit(w(24)-.05,.8,.6);ping(w(26),.16)
cut(T_TR);hit(w(29),.6,.5);put(w(39)-.1,POP,.4);low(w(37)-.1,55,.6,.6);ping(w(42)-.05,.2);swell(w(41),1.6,.22);hit(w(44)-.06,.8,.6)
cut(T_TK);horn(T_TK+.1,.17,82,2.6);water(T_TK,T_T1-T_TK,.03);wind(T_TK,T_T1-T_TK,.05);hit(w(50)-.05,.8,.6);hit(w(54)-.05,.9,.7);hit(w(58)-.05,.7,.5)
# two bad shots
cut(T_T1);ping(T_T1+.25,.16);hit(w(68)-.08,.7,.5);launch(w(65));launch(w(65)+.4);whine(w(65),w(72)-w(65),.16);boom(w(72),1.1,.25);crack(w(72),.2,3);boom(w(72)+.4,1.,.35);rumble(w(72),1.6,.5);chime(w(75)-.1,.10);hit(w(76)-.1,.7,.6)
cut(T_T2);swell(w(83)-.1,1.5,.2);ping(w(85),.13);put(w(89)-.1,SWISH,.28);put(w(95)-.08,POP,.45);hit(w(93)-.05,.8,.6);launch(w(98)-.05);whine(w(98)-.05,T_H1-w(98),.22)
Ta=w(100)+.28;cut(T_H1,WS);deep(T_H1,T_T3-T_H1,.25);whine(T_H1,Ta-T_H1,.32,190,235);clang(Ta,1.3,165.);impact(Ta,.9);bad(w(101)-.03,.7)
cut(T_T3);launch(w(103)-.05);whine(w(103),T_H2-w(103),.2);hit(w(104)-.06,.6,.5)
Tb=w(107)+.24;cut(T_H2,WS);deep(T_H2,T_T4-T_H2,.25);whine(T_H2,Tb-T_H2,.32,195,235);clang(Tb,1.3,156.);impact(Tb,.9);bad(w(108)-.04,.7)
cut(T_T4);hit(w(110)-.05,.6,.4)
for i in range(8):t=T_T4+.02+.19*i;put(t,SWISH,.10);clang(t+.34,.36,180+14*i,.9,(-.3,.3)[i%2],.4)
hit(w(115),.8,.6);chime(w(117),.2)
# the last one goes home
cut(T_L);hit(w(124)-.1,.8,.6);put(w(125)-.1,SWISH,.3);hit(w(126),.9,.8);scrape(w(125),.5,.05,500,2000);hit(w(129),.6,.4)
cut(T_RT);ticker(w(134)-.1,w(138),26);hit(w(138),.7,.5);put(w(140),POP,.35);impact(w(143)-.10,1.);put(w(143)-.10,THUD,.9)
cut(T_HW);swell(T_HW,1.5,.28);hit(w(145)-.05,.6,.5);put(T_HW+.25,POP,.35)
Tc=w(152)+.08;cut(T_CL,WS);deep(T_CL,T_P-T_CL,.25);whine(T_CL,Tc-T_CL,.30);boom(Tc,1.35);crack(Tc,.25,4);rumble(Tc,1.1,.6);put(Tc+.1,POP,.4);put(Tc+.32,POP,.4)
Td=w(156)-.05;whine(T_C2,Td-T_C2,.28);clang(Td,1.0,150.);bad(Td,.6)
# inside
cut(T_P);swell(T_P,1.0,.2);put(w(164)-.05,POP,.35);scrape(w(168),w(173)-w(168)+.1,.07);put(w(170)-.1,POP,.35);tk(w(173)+.02,.5,3200);put(w(173),POP,.4)
cut(T_J);hit(w(177)-.05,.6,.4);hit(w(183)-.1,.8,.6);whine(w(183),w(187)-w(183),.16,160,240);clang(w(187)+.30,1.2,140.);impact(w(187)+.30,1.);scrape(w(187)+.4,1.5,.13,500,2600);bad(w(194)-.05,.8);put(w(195),THUD,.5)
cut(T_G);clang(w(198),.45,230.,1.2);scrape(w(200),w(204)-w(200),.07);tk(w(204)+.06,.7,3200);crack(w(204)+.08,.22,2);boom(w(204)+.08,.5);chime(w(204)+.15,.22)
cut(T_D);air(w(211)-.1,w(214)-w(211)+.2,.34);hit(w(211)-.05,.7,.5);clang(w(214)+.34,1.4,122.,2.4);impact(w(214)+.34,1.)
for i in range(10):t=w(215)+.05+.085*i;(bad(t,.3) if i<7 else put(t,POP,.35))
hit(w(215)-.05,.7,.5)
cut(T_A);launch(T_A);hit(w(218)-.05,.6,.4);bad(w(222)-.1,.8);hit(w(229)-.1,.8,.6);launch(w(226));boom(w(226)+1.1,.9,.3);crack(w(226)+1.1,.16,6);chime(w(226)+1.15,.2);hit(w(231),.7,.5)
# the cure
cut(T_BN);scrape(T_BN+.2,1.2,.05,1500,5000);tk(w(239),.3,2800);hit(w(239)-.05,.7,.5);chime(w(240),.16);scrape(w(242),.9,.05,1500,5000);hit(w(246)-.35,.6,.4);swell(w(248)-.2,1.6,.28);hit(w(255)-.05,1.,.9);horn(w(255),.10,73,2.0);hit(w(260)-.08,.8,.7);boom(w(261),.35,-.4,.5);boom(w(262)+.1,.3,.4,.5)
cut(T_E);deep(T_E,T_BM-T_E,.28);whine(T_E,T_BM-T_E,.32,140,235);hit(w(269)-.08,.8,.6);hit(w(276)-.05,.7,.5);swell(w(276)-.3,1.4,.4)
impact(T_BM,1.2);boom(T_BM,1.7);boom(T_BM+.12,1.1,-.3);crack(T_BM,.35,9);rumble(T_BM,1.9,.9);put(T_BM,THUD,1.)
FX*=.80
music(D=D_,key=-4,prog=1,STOP=w(215)-.5,GO=w(217)-.1,END=T_BM,hot=[(w(64),w(77)),(w(97),w(121)),(T_E,T_BM)],dark=[(T_M1,w(23)),(T_L,T_RT),(w(187),T_G)],ly=([0,T0,T_M1,T_TK,T_T1,T_T4,T_L,T_RT,T_P,T_J,T_D,T_BN,T_E,T_BM,D_],[1.5,1.1,1.5,1.5,1.7,1.7,1.1,1.5,1.2,1.3,1.5,1.4,1.7,1.0,1.0]))
finish(sys.argv[1],lufs=-14.,peak=-1.8,voice='/home/claude/war/short2/voice_cut.wav',music_level=1.05)
