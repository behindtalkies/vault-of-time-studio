"""German map Shorts: shared start. Use:  import size;size.tall(70.);from gm import *;W_=words(1)"""
from engine import *
import engine as _e
from laylist import L as LY
import json,unicodedata
BA=Lay(KIT+'data/map_dach.png',-14,66,60,0)
G_=json.load(open(KIT+'data/geo.json'))
B=json.load(open(KIT+'data/deutschland.json'))
_w=json.load(open(KIT+'data/words.json')) if os.path.exists(KIT+'data/words.json') else {}
WAT=(40,150,255)
def words(i):return _w[str(i)]
def at(i,s,nth=0,end=0):                              # second at which a phrase starts (or ends) in the narration
    n=lambda x:re.sub(r'[^a-zäöüß0-9]','',x.lower());W=[(a,b,n(w)) for a,b,w in _w[str(i)]];q=[n(x) for x in s.split()];k=0
    for j in range(len(W)-len(q)+1):
        if all(W[j+m][2].startswith(q[m]) for m in range(len(q))):
            if k==nth:return W[j+len(q)-1][1] if end else W[j][0]
            k+=1
    raise KeyError((i,s,nth))
def pm(cam,names,fog=.2,dark=0):                       # paint the map with every sharp layer of these places
    f=paint(cam,[BA]+LY(cam.z,names),fog=fog)
    if dark>0:f[...,:3]=(f[...,:3]*(1-dark)).astype(np.uint8)
    return f
def open_(t,lo,la,z,names,t1=1.7,lo0=-20,la0=35,R0=420,cam=None):   # globe -> map
    k=180/math.pi/math.cos(math.radians(la));u=S(t,0,t1);g=Globe(mix(lo0,lo,S(t,0,t1-.1)),mix(la0,la,S(t,0,t1-.05)),math.exp(mix(math.log(R0),math.log(z*k),u)))
    return g
PP=lambda cam,L:[cam(*p)[:2] for p in L]
def clipl(Q,m=2500):return [p for p in Q if -m<p[0]<W+m and -m<p[1]<H+m]
def riv(c,cam,L,t,w=12,al=1.,u=1.,sp=150):
    Q=clipl(PP(cam,L))
    if len(Q)>2:flow(c,Q,t,w,al,sp,u)
def spot(f,c,x,y,r,al):                                # darken all but a circle
    if al<=0:return
    g=C.RadialGradient(x,y,r*.7,x,y,r*1.5);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,al);c.set_source(g);c.paint()
def ringp(c,x,y,r,col,t,a,w=9):                        # pulsing ring on a place
    if t<a:return
    q=pop(t,a);u=((t-a)*.8)%1;c.new_path();c.arc(x,y,max(.01,r*q),0,7);c.set_line_width(w);rgb(c,col,1);c.stroke();c.new_path();c.arc(x,y,r*(1+u*.9),0,7);c.set_line_width(w*.6);rgb(c,col,(1-u)*.7);c.stroke()
def dotp(c,x,y,col,t,a,r=17):
    q=pop(t,a)
    if q<=0:return
    c.new_path();c.arc(x,y+4,r*1.35*q,0,7);rgb(c,(0,0,0),.4);c.fill();c.new_path();c.arc(x,y,r*1.3*q,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(x,y,max(.01,r*q),0,7);rgb(c,col,1);c.fill()
def label(c,s,x,y,t,a,b,q=56,col=WH,rot=-3):
    w=ImageFont.truetype(XB,q).getlength(s);x=clip(x,w/2+40,W-w/2-40)
    put_(c,s,q,x,y,t,a,b,col,XB,rot=math.radians(rot))
def num(v):return f'{int(round(v)):,}'.replace(',','.')
def blend(f,g,u):                                     # crossfade two pictures
    return f if u<=0 else g if u>=1 else cv2.addWeighted(f,1-u,g,u,0)
_lay0=lay
def lay(c,s,q,x,y,t,a,b=99,rot=-4,al=.95):             # a name on the map, never cut by the edge of the picture
    if not a<t<b or x<-260 or x>W+260:return
    w=ImageFont.truetype(XB,q).getlength(s);_lay0(c,s,q,clip(x,w/2+44,W-w/2-44),y,t,a,b,rot,al)
