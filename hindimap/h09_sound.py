import sys
from soundkit import *
KIT_=KIT
start(63.6)
air_bed(.03);wind(0,3.6,.16,250,1000);wind(7.3,6.6,.15,250,1000);wind(16.1,6.5,.10,250,900)
hiss(7.4,6.4,.05);hiss(16.2,6.4,.07);hiss(22.9,4.4,.05);hiss(52.0,6.5,.07)
music(key=2,prog=0,STOP=19.4,GO=21.8,END=62.4,hot=[(3.6,7),(21.8,32),(38.3,51),(56.4,62)],dark=[(7.3,13.8)],ly=([0,3.7,7.2,14,19.5,22.8,34,40.5,52,58.6,63.6],[.95,1.1,.9,1.0,.85,1.1,.95,1.1,1.0,1.05,1.0]))
for t in(3.62,7.2,14.05,15.98,22.78,27.45):swell(t-.75,.8,.5,250,2600);cut(t,WS)
H(.1,.95,.8);H(1.9,1.0,1.0);H(4.05,1.0,.9);swell(4.3,1.5,.25,300,1800);put(7.45,POP,.4);H(8.75,.95,.8);H(12.05,1.0,.95);H(14.4,.9,.6)
put(16.3,POP,.4);H(17.5,.95,.8);swell(18.8,1.4,.4,250,2300);H(20.25,1.0,1.0);H(21.85,1.0,1.0);chime(21.85,.28);put(23.0,POP,.35);put(24.0,POP,.35);H(25.15,1.0,.9)
put(28.4,POP,.35);put(30.0,POP,.35);H(30.65,1.0,.9);put(32.4,SWISH,.4);put(33.5,POP,.35);H(34.5,1.0,.95);put(36.5,SWISH,.4);H(36.65,.95,.8);put(37.9,SWISH,.4);swell(37.6,.9,.35,250,2200);H(38.4,1.0,1.0);chime(39.1,.22)
put(40.4,SWISH,.4);put(40.7,POP,.35);put(42.0,SWISH,.35);H(42.95,1.0,1.0);H(45.2,.95,.8);swell(44.4,2.2,.25,300,1700);H(48.0,1.0,.9);put(48.6,SWISH,.35);put(49.2,POP,.35);H(49.8,.95,.8);put(51.4,SWISH,.4);put(52.2,POP,.35);H(53.65,.95,.8)
swell(54.8,1.6,.45,250,2500);H(56.5,1.0,1.0);chime(56.5,.28);[put(58.95+.17*i,POP,.32) for i in range(6)];H(60.15,1.0,1.0);H(61.9,.95,.8)
finish('/tmp/h09_full.wav',lufs=-14.,peak=-2.4,voice=KIT_+'data/h09_voice.wav',music_level=.95)

import subprocess
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i','/tmp/h09_full.wav','-filter_complex','[0:a]atrim=end=22.89,asetpts=PTS-STARTPTS[x];[0:a]atrim=start=23.75,asetpts=PTS-STARTPTS[y];[x][y]acrossfade=d=0.04[z];[z]atempo=%.6f,apad,atrim=end=59.7[s]'%(62.7/59.7),'-map','[s]','-ar','48000',sys.argv[1]],check=True)
