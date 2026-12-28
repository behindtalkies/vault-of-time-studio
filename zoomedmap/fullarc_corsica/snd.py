P=dict(D=44.0,key=0,prog=0,STOP=43.,GO=43.2,END=43.5,hot=[],dark=[],ly=([0,44],[0,0]))
BED=.045
exec(open('/home/claude/sndkit.py').read())
SP="Water Splash Hands Big Splash 05.wav"
CUTS=lambda t,s=WC:put(t-.30,s,.28,peak_at=t)
# bed: open air over the map, sea under the ship beats (never silent, never music)
_n=int(44*SR);_b=band(_n,110,1100);_b=_b/np.sqrt((_b**2).mean());_q=np.arange(_n)/SR;add2(FX,0,_b*(.8+.2*np.sin(2*np.pi*.13*_q))*np.minimum(1,_q*3),BED)
for a,d,v in((19.4,3.2,.20),(24.7,2.6,.20),(27.4,1.9,.18),(34.2,4.4,.26)):wind(a,d,v,250,2600);hiss(a+.2,d-.3,.05)
# 0 dive
impact(0,.8);wind(0,4.4,.30);swell(.2,1.6,.42,250,2000);swell(2.2,1.3,.40,1900,300);H(2.95,.86,.6);chime(3.0,.24)
# 4.8 pull back
swell(4.8,2.0,.40,1800,250);put(5.35,POP,.30);put(5.7,POP,.36);put(5.9,POP,.36);put(6.7,SWISH,.34);H(6.9,.84,.6);put(7.0,TAP,.4);put(7.5,SWISH,.34);put(7.9,TAP,.4)
# 9.9 Genoa
swell(9.9,1.4,.36,300,1800);H(10.65,.86,.7);chime(10.7,.18);put(11.9,SWISH,.36);H(12.2,.86,.6);swell(12.5,1.2,.36,300,2000);H(13.3,.9,.7)
# 15.0 1768
swell(15.0,.8,.34,300,1900);H(15.45,.96,.9);[put(16.15+.17*i+1.05,TAP,.34) for i in range(6)];[chime(16.15+.17*i+1.05,.07) for i in range(0,6,2)];H(16.8,.86,.6);swell(16.9,1.0,.38,250,1900);H(17.7,.94,.8)
# 19.4 landing and battle
CUTS(19.4,WS);put(20.45,SP,.26);put(20.75,SP,.20)
[put(20.6+.24*i,ST_,.16+.02*(i%2)) for i in range(7)]
put(21.0,POP,.30);rumble(21.3,3.2,.7);H(21.9,.92,.8)
g=np.random.default_rng(3)
for i in range(16):crack(22.15+.10*i,.34*g.uniform(.7,1),i+2)
H(22.2,.8,.8);H(22.75,.8,.7)
[put(23.2+.17*i,THUD,.40,trim=.7) for i in range(4)]
# 24.7 Paoli
CUTS(24.7,WD);put(24.8,SP,.22);H(25.6,.84,.6);put(26.2,POP,.34);[put(26.35+.2*i,TAP,.22) for i in range(7)];put(27.6,SP,.24);swell(27.4,.9,.30,300,1800);H(28.1,.86,.6);put(28.78,POP,.4)
# 29.2 Ajaccio
CUTS(29.2,WS);swell(29.25,1.5,.42,250,2200);H(30.0,.8,.5);H(30.6,.94,.9);swell(31.0,.7,.30,300,2000);H(31.75,1.0,.9);chime(31.8,.42);chime(32.3,.20)
# 33.4 to school
swell(33.4,2.0,.42,2000,250);put(34.3,SP,.26);put(36.1,SP,.12);put(37.35,POP,.42);H(37.9,.8,.4);put(38.0,THUD,.4,trim=.7)
[put(38.5+.23*i,TAP,.24) for i in range(12)];H(39.0,.86,.6);swell(40.3,.85,.34,300,2000);H(41.15,1.0,.9);chime(41.2,.36);wind(41.2,2.8,.12,300,1800)
y=FX[:int(44*SR)].astype(np.float64);f=np.ones(len(y));n=int(.35*SR);f[-n:]=np.linspace(1,0,n);y*=f[:,None]
y=np.tanh(y/np.abs(y).max()*1.6)*.7
import soundfile
soundfile.write('fx_raw.wav',y,SR,subtype='PCM_24')
