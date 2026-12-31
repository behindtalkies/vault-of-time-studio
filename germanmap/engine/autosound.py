"""Sound of a Short from its events.  python3 autosound.py scene.py voice.wav out.wav"""
import sys,json,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
p,v,out=sys.argv[1:4];j=out+'.json';subprocess.run([sys.executable,'-W','ignore',os.path.dirname(os.path.abspath(__file__))+'/evs.py',p,j],check=True);J=json.load(open(j))
from soundkit import *
import soundkit as sk
D=J['dur'];start(D);air_bed(.035);last=-9
for t in J['cut']:cut(t)
for k,s,t in J['ev']:
    t=max(.02,t)
    if k in('glow','year'):
        if s in J['big'] or k=='year':put(t,THUD,.62,trim=1.);impact(t,.42)
        else:put(t,POP,.42);impact(t,.16)
        last=t
    elif t-last>.12:
        if k in('lay','label'):put(t,POP,.26)
        elif k=='dotp':put(t,BLOOP,.26)
        elif k=='cross':put(t,THUD,.7,trim=1.);impact(t,.5)
        elif k=='dim':put(t,WD,.24)
        last=t
for a,b in J['swell']:swell(a,b-a,.30)
for a,b in J['water']:water(a,b-a,.10);
for f in J['fx']:getattr(sk,f[0])(*f[1:])
S_=J['stop'] or D*.6
music(D=D,key=J.get('key',0),STOP=S_,GO=S_+.45,END=D-1.7,hot=J['hot'],dark=J['dark'],ly=([0,D],[1.45,1.45]))
finish(out,lufs=-14.,peak=-2.4,voice=v,music_level=1.25)
