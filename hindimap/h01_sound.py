import sys
from soundkit import *
KIT_=KIT
start(72.7)
air_bed(.04)
music(key=-2,prog=1,STOP=36.2,GO=38.5,END=71.15,hot=[(45.2,57.4)],dark=[(7.4,14),(31.8,36.2)],ly=([0,7,14,18.5,24,31,38,49,57,64,72.7],[1.0,.8,.95,1.1,.85,1.05,.85,1.1,.9,1.0,1.1]))
swell(0.1,1.8,.40,250,2100);H(3.2,.95,.9);put(2.55,POP,.35);put(5.2,SWISH,.4);put(5.45,TAP,.4)
swell(7.4,1.6,.34,300,1700);put(9.0,POP,.45);put(9.1,TAP,.3)
[put(10.9+.24*i,POP,.26) for i in range(5)];[put(11.1+.24*i,SWISH,.16) for i in range(5)]
swell(13.9,2.5,.44,250,2200);H(14.55,.8,.5);[tick(14.9+.22*i,.09) for i in range(13)];chime(17.75,.17);H(17.75,.85,.6)
cut(18.86,WS);put(19.95,SWISH,.35);wind(20,2.8,.10,200,900);H(21.6,.8,.5);put(22.55,POP,.35);chime(23.25,.16)
swell(23.6,2.8,.46,250,2300);H(25.9,.92,.8);hiss(26.2,3.2,.05);[tick(27.2+.19*i,.09) for i in range(8)];chime(28.55,.21);H(28.6,.85,.6)
cut(29.64);put(29.8,POP,.35);put(29.95,POP,.35);H(30.1,.95,.9)
put(33.4,SWISH,.3);put(33.7,SWISH,.3);put(34.5,SWISH,.35);put(34.9,TAP,.4);H(36.4,1.0,1.0)
cut(38.5,WS);rumble(39.4,1.3,.5);H(40.1,.85,.6);[put(38.85+.1*i,TAP,.18) for i in range(5)];put(40.95,POP,.3);put(41.15,POP,.3);H(42.6,.82,.5)
cut(45.2);swell(45.4,2.1,.34,250,1800);chime(47.5,.18);H(47.55,.95,.9)
cut(49.2,WD);put(49.45,SWISH,.4);swell(50.2,1.8,.3,1800,300);H(53.6,.8,.5);H(56.2,.8,.5);chime(54.2,.19);[tick(55.0+.2*i,.07) for i in range(6)];chime(56.6,.18)
cut(57.4);[put(57.5+.045*i,TAP,.20) for i in range(12)];[put(57.95+.28*i,POP,.22) for i in range(6)];[put(62.45+.07*i,TAP,.2) for i in range(8)];chime(63.5,.2)
cut(64.65,WS);H(64.9,.85,.6);[tick(66.6+.1*i,.08) for i in range(12)];[tick(69.5+.1*i,.08) for i in range(11)];H(70.6,.92,.9);chime(70.7,.3)
finish(sys.argv[1],lufs=-14.,peak=-2.4,voice=KIT_+'data/h01_voice.wav',music_level=.95)
