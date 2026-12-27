import cv2,numpy as np,cairocffi as C,math,re,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/v29');sys.path.insert(0,'/home/claude/v27');cv2.setNumThreads(1);DUR=54.6
_s=open('/home/claude/v26/r26.py').read()
exec(_s[:_s.index("class View:")].replace("DUR=1080,1920,30,55.0","DUR=1080,1920,30,54.8"))
VG_=_s[_s.index("VG=np.zeros"):_s.index("TOPG=")];exec(VG_)
def ctx(f):
    s=C.ImageSurface.create_for_data(memoryview(f.reshape(-1)),C.FORMAT_RGB24,W,H);c=C.Context(s);c._s=s;return c
rgb=lambda c,col,al:c.set_source_rgba(*[x/255 for x in col],al)
from eng27 import *
_nl=open('/home/claude/v8/n8.py').read();_gc={};exec(_nl[_nl.index("def _glow("):_nl.index("def _gx(")])
def glow(c,s,q,x,y,t,a,b,col,rot=-3):              # GeoGlobeTales style: white letters with a coloured glow
    if not a<t<b:return
    f=ImageFont.truetype(XB,q);q=int(min(q,q*930/f.getlength(s)));su,w,h=_glow(s,q,col);al=R(t,a,a+.12)*(1-R(t,b-.14,b) if b<DUR-.1 else 1);z=(.80+.20*(1-(1-R(t,a,a+.28))**3))*(1+.010*math.sin(t*3.2));c.save();c.translate(x,y);c.rotate(math.radians(rot));c.scale(z,z);c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(al);c.restore()
def lay(c,s,q,x,y,t,a,b=99,rot=-4,al=.95):          # a place name lying on the map
    if not a<t<b:return
    su,w,h=text(s,q,WH,XB)[:3];al*=R(t,a,a+.2)*(1-R(t,b-.15,b));c.save();c.translate(x,y);c.rotate(math.radians(rot));c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(al);c.restore()
def note(c,s,t,a,b=99):lay(c,s,40,W/2,1640,t,a,b,0,.95)
def year(c,s,y,t,a,b):
    if not a<t<b:return
    u=1-(1-R(t,a,a+.5))**3;v=R(t,b-.22,b)**2;c.save();c.translate(W/2+1300*(1-u)-1300*v,y);c.rotate(math.radians(-3-9*(1-u)+5*v+1.2*math.sin(t*1.3)))
    for ww,cc,aa in((13,(10,20,34),.45),(6,(240,244,248),1)):c.set_line_width(ww);rgb(c,cc,aa);c.move_to(-900,0);c.line_to(900,0);c.stroke()
    rgb(c,(10,20,34),.45);c.arc(0,0,20,0,7);c.fill();rgb(c,WH,1);c.arc(0,0,15,0,7);c.fill();su,w,h=text(s,112 if len(s)<9 else 84,WH,XB)[:3];c.set_source_surface(su,-w/2,-84-h/2);c.paint();c.restore()
def nosign(c,x,y,r):
    if r<=1:return
    rgb(c,(10,16,26),.4);c.arc(x,y+6,r*1.2,0,7);c.fill();rgb(c,WH,1);c.arc(x,y,r*1.16,0,7);c.fill();rgb(c,(226,36,32),1);c.arc(x,y,r,0,7);c.fill();rgb(c,WH,1);c.rectangle(x-r*.6,y-r*.16,r*1.2,r*.32);c.fill()
GR,BL,YL,RE,OG=(30,235,110),(30,130,255),(255,190,30),(255,45,40),(255,120,30)
def K(t,*k):                                        # smooth camera path: (t, values...)
    T=[q[0] for q in k];P=np.array([q[1:] for q in k],float);n=len(k);i=int(np.clip(np.searchsorted(T,t,'right')-1,0,n-2));h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):return (P[1]-P[0])/(T[1]-T[0])*.7 if j==0 else (P[-1]-P[-2])/(T[-1]-T[-2])*.7 if j==n-1 else (P[j+1]-P[j-1])/(T[j+1]-T[j-1])
    return (2*w**3-3*w*w+1)*P[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*P[i+1]+(w**3-w*w)*h*m(i+1)
def cm(v,f=1500):return cam(v[:2],v[2],v[3],v[4],f,lz=v[5] if len(v)>5 else 0)
ed=lambda P,a,b,s0=1:None

exec(open('/home/claude/mapkit.py').read())
