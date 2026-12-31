import sys
from soundkit import *
KIT_=KIT
start(63.2)
import re as _re,numpy as _n
_src=open(KIT+'scenes/h06.py').read();_o=eval(_re.search(r'^OLD=(.*)$',_src,_re.M)[1]);_w=eval(_re.search(r'^NEW=(.*)$',_src,_re.M)[1]);m=lambda t:float(_n.interp(t,_o,_w))
for _f in('H','swell','chime','cut','put','tick','rumble','hiss','wind'):globals()['_'+_f]=globals()[_f];globals()[_f]=(lambda g:lambda t,*a,**k:g(m(t),*a,**k))(globals()['_'+_f])
air_bed(.03)
music(key=0,prog=0,STOP=22.8,GO=25.3,END=61.8,hot=[(4.4,10.6),(25.3,38),(49,58.4)],dark=[(18.2,25)],ly=([0,4.4,11.5,21,25.3,38.4,45.3,48.8,58.6,63.2],[1.0,1.1,.95,.8,1.1,1.0,1.0,1.1,1.0,1.0]))
def clack(a,b,g=.16):                                      # wheels over rail joints: two quick double knocks
    t=m(a);b=m(b)
    while t<b:[_tick(t+d,g*(1 if i%2==0 else .7)) for i,d in enumerate((0,.075,.19,.265))];t+=.52
def horn(t,g=.15):[chime(t+d,g) for d in(0,.06)]
H(.1,.9,.6);H(.3,.95,.8);put(.1,SWISH,.35);swell(3.0,1.5,.34,250,2000);H(4.55,1.0,.95);clack(3.6,7.2,.12);H(8.25,.95,.8);H(10.65,1.0,1.0)
for a,b in((11.3,14.95),(26.6,34.3),(39.75,42.1),(57.25,60.6)):rumble(a,m(b)-m(a),.42);clack(a+.1,b)
cut(11.3,WS);H(11.5,.95,.8);H(12.75,.85,.5);horn(11.4);cut(14.95,WS);swell(15.4,2.3,.30,250,1700);H(18.45,.95,.8);swell(20.4,1.6,.42,250,2300);hiss(20.8,3.4,.07);put(22.1,WD,.7);H(22.1,1.0,1.0)
cut(24.4,WS);H(24.75,.9,.7);cut(26.6);H(26.85,.95,.8);cut(28.55,WS);H(28.8,.85,.5);H(29.9,.95,.8);cut(31.35);H(31.5,.9,.6);cut(32.35);H(32.5,.9,.6);hiss(32.4,1,.05);cut(33.35);H(33.5,.9,.6)
cut(34.3,WS)
for i in range(8):put(34.35+.13*i,POP,.24)
[tick(35.4+.045*i,.11) for i in range(29)];H(35.45,.95,.8);H(37.3,.9,.6);cut(39.75,WS);H(39.9,1.0,.9);H(41.15,1.0,.95)
for q in(40.2,41.0,41.75):chime(q,.16)
cut(42.1,WS);H(42.35,.85,.5);wind(42.8,2.6,.14,300,1300);put(45.0,POP,.4);H(44.65,1.0,1.0);cut(47.05,WS);H(48.95,.95,.8);H(50.95,.9,.7)
for i in range(6):put(52.0+.28*i,POP,.42)
H(52.1,1.0,.95);cut(57.25,WS);H(57.45,1.0,.95);horn(57.6,.18)
finish(sys.argv[1],lufs=-14.,peak=-2.4,voice=KIT_+'data/h06_voice.wav',music_level=.95)
