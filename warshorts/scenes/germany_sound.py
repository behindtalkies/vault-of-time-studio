import sys,json
from soundkit import *
import numpy as np
K_=json.load(open('/home/claude/war/short1/words2.json'));w=lambda i:K_['w'][i][1];D_=K_['dur'];start(D_,seed=11);import soundkit as _sk;FX=_sk.FX
T=dict(LAND=w(41)-.05,NOR=w(46)-.12,EAST=w(55)-.1,MID=w(78)-.1,TANK=w(112)-.12,FUEL=w(119)-.1,SLOW=w(132)-.12,JAN=w(180)-.12,BR=w(200)-.12,X=w(210)-.05,RH=w(214)+.12,MAR=w(215)-.1,END=w(254)-.15)
def engine(t0,d,vol,f0=46,f1=46,stall=None):                 # big petrol engine; stall = second when it starts to die
    n=int(d*SR);y=np.arange(n)/SR;f=np.linspace(f0,f1,n)*(1+.03*np.sin(2*np.pi*3.1*y));a=np.ones(n)
    if stall is not None:k=np.clip((y-stall)/(d-stall),0,1);f=f*(1-.55*k);a=(1-k)**.8*(1-.75*k*(np.sin(2*np.pi*(5-3*k)*y)>.1))
    ph=2*np.pi*np.cumsum(f)/SR;s=(.55*np.sign(np.sin(ph))*np.exp(-2.2*((ph/(2*np.pi))%1))+.5*np.sin(ph*.5)+.35*band(n,90,900)*(.5+.5*np.sin(ph)))*a;e=np.clip(np.minimum(y/.12,(d-y)/.25),0,1);add2(FX,t0,np.convolve(s,np.ones(9)/9,'same')*e,vol)
def boom(t,vol,pan=0.,far=1.):
    n=int(2.4*SR);y=np.arange(n)/SR;s=np.sin(2*np.pi*np.cumsum(38+50*np.exp(-y*14))/SR)*np.exp(-y*2.2)+.7*band(n,60,420)*np.exp(-y*2.9)+.25*band(n,400,2400)*np.exp(-y*9/far);add2(FX,t,s,vol,pan)
def ticker(a,b,n,vol=.16):
    for i in range(n):u=i/max(1,n-1);tk(a+(b-a)*(1-(1-u)**1.7),vol,2300)
def splat(t,v=.3):put(t,THUD,v,trim=.45)
air_bed(.04);impact(0.0,1.0);put(0,THUD,.9);rumble(0,3.3,.45)
for k in range(30):u=k/29;tk(.75+2.33*u**.89,.13+.05*u,1900+900*u)                      # the days run out
for k in range(8):boom(.5+.33*k,.26+.03*k,(-.5,.4,-.2,.6,0,-.6,.3,.1)[k])
impact(3.1,.9);put(3.1,THUD,.8);air(3.35,.75,.42,-1);swell(3.3,.75,.30,210,70)                # and run back
put(w(13),SWISH,.3);swell(w(13)-.2,.9,.22);hit(w(17),.5,.35);swell(w(21)-.2,.9,.22);hit(w(25),.5,.35)
air(w(30)-.1,1.0,.25);ticker(w(30),w(33),14);hit(w(32)+.15,.9,.8);splat(w(36),.5)
cut(T['LAND']);engine(T['LAND'],T['NOR']-T['LAND']+.1,.30,58,62);water(T['LAND'],T['NOR']-T['LAND'],.035);boom(T['LAND']+.25,.55,-.4);boom(T['LAND']+1.0,.42,.5);horn(T['LAND']+.1,.10,87,1.5)
cut(T['NOR']);hit(w(49)-.05,.9,.7);crack(w(50),.16,2);crack(w(52),.14,3);boom(w(53),.3,.3)
hit(T['EAST']+.05,.8,.6)
for i in range(28):
    tk(T['EAST']+.15+.02*i,.05,1500);t=w(72)-.1+.055*i;put(t,TAP,.20)
    if i%4==0:boom(t,.26,(-.6,.5,-.2,.7)[i//4%4])
for i in(61,63,65):boom(w(i),.42,(-.5,.5,0)[(i-61)//2])
rumble(w(61),2.2,.5);hit(w(75),.95,.9)
cut(T['MID']);ticker(w(80),w(84),12);hit(w(84),.7,.5);chime(w(87),.16);put(w(85),POP,.4);ticker(w(94),w(97),16);hit(w(97),.8,.6);hit(w(103)-.1,.6,.4)
cut(T['TANK']);engine(T['TANK'],2.2,.46,44,40,stall=.55);put(w(113),POP,.4)
for k in range(3):tk(w(117)+.16*k,.16,900)
hit(w(116),.9,.7)
cut(T['FUEL'])
for k in range(22):put(T['FUEL']+.02+.035*k,THUD,.16,trim=.25)
engine(w(123),T['SLOW']-w(123),.15,70,64);put(w(123),SWISH,.3);hit(w(127)-.08,.7,.5)
cut(T['SLOW']);wind(T['SLOW'],3.6,.10);ticker(T['SLOW']+.3,w(141)+.6,22,.07);hit(w(144),.6,.6);engine(w(145),w(153)-w(145)+.4,.22,40,46);swell(w(150),1.1,.25)
put(w(154)-.05,SWISH,.3);hit(w(154),.9,.8);boom(w(157)-.1,.55,.3);hit(w(160),.9,.9);rumble(w(161),1.9,.7);boom(w(163),.5,-.3);boom(w(165),.5,.3);crack(w(164),.2,5);hit(w(165),.6,.4)
boom(w(168),.5,-.5);boom(w(169)+.1,.5,.4);put(w(167),SWISH,.3);put(w(171),POP,.4);engine(w(172),2.3,.30,46,40,stall=.7);hit(w(176)-.05,.9,.7)
cut(T['JAN']);hit(T['JAN']+.1,.9,.8)
for k in range(7):boom(w(183)-.1+.22*k,.42-.03*k,(-.6,.4,-.2,.6,0,-.5,.5)[k])
rumble(w(183),3.0,.75);put(w(185),SWISH,.3);hit(w(190),.7,.5);swell(w(191)-.1,1.0,.22);hit(w(195),.8,.7);put(w(198)-.3,SWISH,.25);hit(w(198),.7,.5)
cut(T['BR']);wind(T['BR'],T['RH']-T['BR'],.10);water(T['BR'],2.5,.02);hit(w(201),.9,.7);cut(T['X']);hit(w(210)-.05,.7,.5);rumble(T['X'],T['RH']-T['X'],.22)
for k in range(34):
    t=T['X']+.05+k*.066+.02*np.sin(k*7.);n=int(.06*SR);y=np.arange(n)/SR;add2(FX,t,band(n,180,1500)*np.exp(-y*70),.16+.05*np.sin(k*3),.5*np.sin(k*1.7))   # boots on planks
boom(T['X']+.5,.30,.6);boom(T["X"]+1.2,.34,-.5)
cut(T['RH']);put(T['RH'],SWISH,.3)
cut(T['MAR'],WD);hit(w(217),.7,.5);ticker(w(223),w(225),10);hit(w(225),.8,.6);ticker(w(227),w(229),12);hit(w(229),.9,.8)
swell(w(233),1.0,.25);hit(w(239),.8,.6);put(w(241),SWISH,.3);put(w(243),SWISH,.3);ticker(w(234),w(242),24,.10);hit(w(242),.9,.7);swell(w(246)-1.1,1.2,.35)
impact(w(248),1.0);put(w(248),THUD,1.);horn(w(248),.16,98,2.2);hit(w(253)-.05,.8,.7)
cut(T['END'],WS);hit(w(256)-.1,.7,.5);hit(w(261),.4,.3);ticker(w(266),w(270)+.3,13,.14);swell(w(270)-.5,1.0,.3);hit(w(271),1.,1.1);horn(w(271),.15,98,2.0);chime(w(272),.12)
music(D=D_,key=-3,prog=1,STOP=w(245)-.75,GO=w(248)+.02,END=w(272),hot=[(w(59),w(77)+.5),(w(161),w(169)),(w(182),w(190)+.4),(w(215),w(244))],dark=[(T['TANK'],T['FUEL']),(T['SLOW'],w(145)),(w(171),w(179))],ly=([0,4,T['LAND'],w(77),T['TANK'],T['SLOW'],w(154),w(171),T['JAN'],T['BR'],T['MAR'],w(244),w(248),T['END'],D_],[1.5,1.4,1.5,1.7,1.0,1.2,1.7,1.1,1.7,1.3,1.5,1.9,1.5,1.4,1.3]))
finish(sys.argv[1],lufs=-14.,peak=-1.8,voice='/home/claude/war/short1/voice_cut.wav',music_level=1.25)
