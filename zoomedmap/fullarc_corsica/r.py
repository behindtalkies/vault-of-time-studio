import cv2,numpy as np,cairocffi as C,math,re,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/fa');sys.path.insert(0,'/home/claude/v27');cv2.setNumThreads(1);DUR=44.0
_s=open('/home/claude/v26/r26.py').read()
exec(_s[:_s.index("class View:")].replace("DUR=1080,1920,30,55.0","DUR=1920,1080,30,44.0"))
VG_=_s[_s.index("VG=np.zeros"):_s.index("TOPG=")];exec(VG_)
def ctx(f):
    s=C.ImageSurface.create_for_data(memoryview(f.reshape(-1)),C.FORMAT_RGB24,W,H);c=C.Context(s);c._s=s;return c
rgb=lambda c,col,al:c.set_source_rgba(*[x/255 for x in col],al)
from eng27 import *
_nl=open('/home/claude/v8/n8.py').read();_gc={};exec(_nl[_nl.index("def _glow("):_nl.index("def _gx(")])
def glow(c,s,q,x,y,t,a,b,col,rot=-3):              # GeoGlobeTales style: white letters with a coloured glow
    if not a<t<b:return
    f=ImageFont.truetype(XB,q);q=int(min(q,q*1700/f.getlength(s)));su,w,h=_glow(s,q,col);al=R(t,a,a+.12)*(1-R(t,b-.14,b) if b<DUR-.1 else 1);z=(.80+.20*(1-(1-R(t,a,a+.28))**3))*(1+.010*math.sin(t*3.2));c.save();c.translate(x,y);c.rotate(math.radians(rot));c.scale(z,z);c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(al);c.restore()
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
exec(open('/home/claude/lib44.py').read())
import pickle
R_=lambda t,a,b:R(t,a,b)
ST_O,_LD,_SH=pickle.load(open('/home/claude/fa/states.pkl','rb'));del _LD
BA=Lay('/home/claude/fa/L_base.png',-30,66,60,0);MT={h['n']:h for h in json.load(open('/home/claude/fa/m/meta.json'))}
def ml(n,fe):h=MT[n];S_=256*2**h['z']/360;return Lay(f'/home/claude/fa/L_{n}.png',h['x0']/S_-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*h['y0']/(2**h['z']*256))))),S_,fe)
E8,C10,C12,A13=ml('eu8',260),ml('co10',150),ml('co12',220),ml('aj13',150)
FRC,GEC,ENC=(64,120,255),(235,60,70),(235,60,70)
NEU=dict(SARDINIA=(250,180,60),MILAN=(245,235,190),VENICE=(80,200,170),PARMA=(200,140,230),MODENA=(150,210,90),MASSA=(230,230,230),LUCCA=(255,150,110),TUSCANY=(190,120,70),PAPAL=(250,235,150),AVIGNON=(250,235,150),NAPLES=(150,130,230),SWISS=(230,110,110),DUTCH=(255,150,60),AUSNL=(245,235,190),EMPIRE=(210,205,180),SPAIN=(240,200,80),BRITAIN=(230,90,100),PORTUGAL=(90,190,120))
COR,FRA,GEN=ST_O['CORSICA'],ST_O['FRANCE'],ST_O['GENOA']
def pm(cam,fog=.25,dk=0):
    f=paint(cam,[BA,E8,C10,C12,A13],al=[1,lz(cam,34,60),lz(cam,190,330),lz(cam,700,1100),lz(cam,1900,2800)],bg=(150,96,40),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
def pol(c,cam,k=1.,tint=.16,fr=0.,ge=0.,co=None,ca=0.,w=3.):   # the states of the 1760s: faint colours and white borders
    if k<=0:return
    for n,L in ST_O.items():
        if n in('FRANCE','GENOA','CORSICA'):continue
        area(c,cam,L,NEU[n],tint*k)
    area(c,cam,FRA,FRC,max(tint*k,fr));area(c,cam,GEN,GEC,max(tint*k,ge))
    for n,L in ST_O.items():
        if n!='CORSICA':edge(c,cam,L,w,.62*k)
    if co is not None:area(c,cam,COR,co,ca,9,min(1,ca*2.2))
def nm(c,cam,s,q,lo,la,t,a,b=99,rot=-3,dx=0,dy=0,al=.97):x,y,_=cam(lo,la);lay(c,s,q,x+dx,y+dy,t,a,b,rot,al*clip((H-q*.45-y-dy)/45,0,1))
def hl(c,s,q,t,a,b,col,y=132):glow(c,s,q,W/2,y,t,a,b,col,-2)
GEO,AJ,PN,SF,BS,MA,BR_=(8.932,44.407),(8.737,41.919),(9.28,42.49),(9.303,42.681),(9.452,42.697),(5.37,43.296),(4.527,48.393)
_sm=lambda L,n=12:smooth(L,n)
@SC
def sail(c,t=0,fl=(240,240,250)):
    c.translate(0,4*math.sin(t*3));path(c,[(-92,14),(-60,30),(40,32),(96,8)]);c.set_line_width(7);rgb(c,WH,.55);c.stroke();path(c,[(-76,-6),(82,-12),(60,30),(-58,30)],True);rgb(c,(104,66,40),1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke();path(c,[(-70,8),(72,4)]);c.set_line_width(6);rgb(c,(226,190,110),1);c.stroke()
    for x,h_ in((-30,120),(24,140)):path(c,[(x,-8),(x,-8-h_)]);c.set_line_width(6);rgb(c,(90,60,40),1);c.stroke();c.new_path();c.move_to(x-34,-20);c.curve_to(x-6,-40,x-6,-h_+30,x-26,-h_+6);c.line_to(x+30,-h_+6);c.curve_to(x+52,-h_+30,x+52,-40,x+34,-20);c.close_path();rgb(c,(250,246,234),1);c.fill_preserve();c.set_line_width(3);rgb(c,(150,140,120),1);c.stroke()
    f_=6*math.sin(t*7);path(c,[(24,-150),(66,-142+f_),(24,-126)],True);rgb(c,fl,1);c.fill()
def boat(c,x,y,q,t,d=1,fl=(240,240,250)):             # d = -1 sails to the left
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(d,1);sail(c,0,0,q,t,fl);c.restore()
def city(c,cam,p,q,col=WH):x,y,_=cam(*p);dot(c,(x,y),q,col=col)
def pin(c,x,y,q,col=RE):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.arc(0,-88,42,math.pi*.86,math.pi*2.14);c.line_to(0,0);c.close_path();rgb(c,col,1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,-88,15,0,7);rgb(c,WH,1);c.fill();c.restore()
def dive_(t):                                          # flat camera for the dive
    return zc(t,(1.5,9.4,43.4,42,0,0),(2.4,9.2,42.8,92,3,0),(3.5,9.07,42.2,262,8,1),(4.8,9.06,42.13,322,10,2),(5.5,9.0,42.25,240,8,1),(6.9,8.0,43.55,112,4,-1),(9.9,7.7,43.75,104,2,-1))
def morph(g,G_,cam,q):                                  # globe turns into the flat map: both pictures bend to one shape, so coasts never double
    lo,la=np.meshgrid(np.linspace(-22,42,65),np.linspace(29,58,30));L=np.c_[lo.ravel(),la.ravel()]
    c2=Cam(9.2,43,cam.z);c2.H=np.array([[.56,0,W*.22],[0,.56,H*.22],[0,0,1.]])@cam.H
    pg=np.array([G_(*p)[:2] for p in L]);pf=np.array([cam(*p)[:2] for p in L]);pw=np.array([c2(*p)[:2] for p in L]);m=mix(pg,pf,q)
    k=(np.abs(m[:,0]-W/2)<W*.62)&(np.abs(m[:,1]-H/2)<H*.68);B=lambda p:(lambda x,y:np.stack([x**a*y**b for a in range(7) for b in range(7-a)],-1))((p[...,0]-W/2)/W*2,(p[...,1]-H/2)/H*2)
    X,Y=np.meshgrid(np.linspace(0,W-1,97),np.linspace(0,H-1,55));bs=B(np.dstack([X,Y]))
    def warp(img,tg):
        co=np.linalg.lstsq(B(m[k]),tg[k],rcond=None)[0];mp=(bs@co).astype(np.float32);xs,ys=np.meshgrid(np.linspace(0,96,W),np.linspace(0,54,H));mp=cv2.remap(mp,xs.astype(np.float32),ys.astype(np.float32),cv2.INTER_LINEAR)
        return cv2.remap(img,mp,None,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),mp
    G2=Globe(math.degrees(G_.lo),math.degrees(G_.la),G_.R*.88);g=G2.draw();a,_=warp(g,np.array([G2(*p)[:2] for p in L]));w_,_=warp(pm(c2),pw);f_,mp=warp(pm(cam),pf);d=np.minimum(np.minimum(mp[...,0],W-1-mp[...,0]),np.minimum(mp[...,1],H-1-mp[...,1]));e=np.clip(d/30,0,1)[...,None] if q<.98 else 1.
    f_=f_*e+w_*(1-e);o=(a*(1-q)+f_*q).clip(0,255).astype(np.uint8);o[...,3]=255;return np.ascontiguousarray(o)
def A(t):
    D0=180/math.pi/math.cos(math.radians(43.4))
    if t<2.1:
        u=S(t,0,1.7);G_=Globe(mix(-24,9.4,S(t,0,1.6)),mix(20,43.4,S(t,0,1.65)),math.exp(mix(math.log(330),math.log(dive_(1.7).z*D0),u)) if t<1.7 else dive_(t).z*D0);g=G_.draw() if t<1.7 else None
        if t<1.7:return g,ctx(g)
    cam=dive_(t);f=morph(g,G_,cam,S(t,1.7,2.1)) if t<2.1 else pm(cam)
    c=ctx(f);k=S(t,2.8,3.4);edge(c,cam,COR,3,.7*k);area(c,cam,COR,YL,.0,9,.9*k*(1-S(t,4.8,5.3)))
    pol(c,cam,S(t,5.0,6.0),.17)
    if t>5:area(c,cam,COR,YL,.30*S(t,5.0,5.8),8,S(t,5.0,5.8))
    nm(c,cam,'Corsica',150,9.09,42.13,t,2.95,5.05,-4)
    nm(c,cam,'Corsica',62,9.09,41.2,t,5.35,99,-3,0,16)
    nm(c,cam,'France',150,3.3,45.05,t,5.7,99,-3);nm(c,cam,'Italy',150,12.1,43.55,t,5.9,99,-3)
    a,b=cam(9.47,42.942),cam(10.478,42.99);dim(c,a,b,S(t,6.7,7.2),(110,255,150));lay(c,'50 miles',56,b[0]+126,b[1]+52,t,7.0,99,-3);a,b=cam(8.709,42.579),cam(7.42,43.735);dim(c,a,b,S(t,7.5,8.1),(255,120,100));lay(c,'100 miles',56,b[0]-104,b[1]+92,t,7.9,99,-3)
    hl(c,'Closer to Italy than to France',92,t,6.9,9.9,YL);return f,c
def Cc(t):
    cam=zc(t,(9.9,7.7,43.75,104,2,-1),(11.6,9.0,43.65,132,8,-2),(15.0,8.85,43.6,137,9,0),(17.0,7.0,44.1,112,5,-1),(19.4,7.2,44.0,115,4,0));f=pm(cam,.2,.06);c=ctx(f);g=S(t,10.4,11.1);fr=S(t,15.9,16.8);u=S(t,11.9,13.0);x0,y0,_=cam(*GEO)
    pol(c,cam,1,.13,fr=.16+.26*fr,ge=.16+.40*g*(1-.35*fr))
    if g>0:area(c,cam,GEN,GEC,0,10,g*(1-.6*fr))
    L=_sm([(8.93,44.36),(8.98,44.0),(9.12,43.5),(9.28,43.12)]);Q=P(cam,L)
    if u>0:
        X,Y,_=cam(9.4,43.05);r=2+S(t,12.7,13.8)*cam.z*2.6;area(c,cam,COR,YL,.30*(1-S(t,12.7,13.6)),6,1-S(t,12.7,13.6));c.save();c.new_path();c.arc(X,Y,r,0,7);c.clip();area(c,cam,COR,GEC,.56,11,1);c.restore()
        stream(c,Q,t,GEC,17,1-S(t,14.7,15.0),S(t,11.9,12.8),220)
    else:area(c,cam,COR,YL,.30,8,1)
    if t>16.6:
        X,Y,_=cam(8.5,42.9);r=2+S(t,16.9,18.0)*cam.z*2.9;c.save();c.new_path();c.arc(X,Y,r,0,7);c.clip();area(c,cam,COR,FRC,.72,12,1);c.restore()
    if t>16.0:                                       # the deal: gold goes to Genoa
        A_,B_=cam(5.2,46.1),cam(*GEO);M_=[(mix(A_[0],B_[0],s/40),mix(A_[1],B_[1],s/40)-60*math.sin(s/40*math.pi)) for s in range(41)];dash(c,part(M_,S(t,16.0,17.2)),5,.55*(1-S(t,18.8,19.2)),(255,220,120))
        for i in range(6):
            v=(t-16.15-.17*i)/1.35
            if 0<v<1:p=part(M_,S(v,0,1)+1e-3)[-1];coin(c,p[0],p[1],.62)
    q=pop(t,10.6,.3);c.new_path();c.arc(x0,y0,(40+7*math.sin(t*5))*q+.01,0,7);c.set_line_width(9);rgb(c,WH,.9*q*(1-fr));c.stroke();dot(c,(x0,y0),q)
    lay(c,'Genoa',104,x0,y0-92,t,10.65,99,-3);nm(c,cam,'Corsica',74,9.09,41.2,t,10.0,99,-3,0,22);nm(c,cam,'France',150,2.9,45.5,t,16.75,99,-3)
    hl(c,'Ruled by Genoa for centuries',92,t,12.2,15.0,RE);year(c,'1768',176,t,15.0,16.75);hl(c,'Genoa sells Corsica to France',90,t,16.8,19.4,FRC);return f,c
def trooper(c,x,y,q,t,ph,kind,al=1.,fall=0.):          # kind 0 = French, white coat and black tricorne; 1 = Corsican, brown jacket and cap
    if q<=.02 or al<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.3);c.new_path();c.arc(0,0,30,0,7);c.restore();rgb(c,(0,0,0),.35*al);c.fill();c.rotate(-1.45*fall);c.translate(0,-3*abs(math.sin(t*9+ph))*(1-fall));CO=((244,242,232),(122,78,44))[kind];s=math.sin(t*9+ph)*9*(1-fall)
    if al<1:c.push_group()
    for ww,o in((9,1),(0,0)):
        for k in(-1,1):path(c,[(k*8,-44),(k*8+k*s,0)]);c.set_line_width(12+ww);rgb(c,WH if o else ((236,234,224),(70,52,40))[kind],1);c.stroke()
        path(c,[(-18,-104),(18,-104),(24,-36),(-24,-36)],True);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(ww+1);rgb(c,WH if o else CO,1);c.fill_preserve();c.stroke();c.new_path();c.arc(0,-122,15+ww/2,0,7);c.fill()
    path(c,[(-13,-102),(13,-44)] if kind==0 else [(13,-102),(-13,-44)]);c.set_line_width(6);rgb(c,((40,70,170),(200,170,110))[kind],1);c.stroke();c.new_path();c.arc(0,-121,14,0,7);rgb(c,(230,184,150),1);c.fill()
    if kind==0:path(c,[(-27,-126),(0,-150),(27,-126),(12,-133),(-12,-133)],True);rgb(c,(26,26,34),1);c.fill();path(c,[(-27,-126),(0,-150),(27,-126)]);c.set_line_width(3);rgb(c,(240,220,150),1);c.stroke()
    else:c.new_path();c.arc(0,-126,16,math.pi,0);c.close_path();rgb(c,(40,34,34),1);c.fill()
    path(c,[(20,-60),(30,-176)]);c.set_line_width(6);rgb(c,(96,62,38),1);c.stroke();path(c,[(29,-164),(32,-196)]);c.set_line_width(4);rgb(c,(214,222,232),1);c.stroke()
    if al<1:c.pop_group_to_source();c.paint_with_alpha(al)
    c.restore()
def puff(c,x,y,r,al):
    if al<=0:return
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,.96,.95,.92,.85*al);g.add_color_stop_rgba(.6,.90,.88,.85,.5*al);g.add_color_stop_rgba(1,.9,.88,.85,0);c.set_source(g);c.new_path();c.arc(x,y,r,0,7);c.fill()
RT=[_sm([(9.303,42.665),(9.275,42.62),(9.262,42.57),(9.272,42.515)]),_sm([(9.445,42.69),(9.462,42.62),(9.43,42.555),(9.36,42.525),(9.305,42.51)])]
def D(t):
    cam=zc(t,(19.4,9.30,42.72,820,16,2),(21.4,9.33,42.625,1240,22,0),(24.7,9.33,42.595,1360,24,-1));f=pm(cam,.35);c=ctx(f);area(c,cam,COR,FRC,.10,6,.8);X,Y,_=cam(*PN)
    for i,L in enumerate(RT):
        Q=P(cam,L);u=S(t,20.3+.15*i,22.2+.05*i)
        if u>0:p_=part(Q,u);gline(c,p_,FRC,20,.85*(1-S(t,23.4,24.0)));head(c,p_,34,FRC) if len(p_)>5 and t<23.6 else 0
    # ships with troops
    for i,(a_,b_,s0,d) in enumerate((((9.20,42.86),(9.295,42.695),19.3,1),((9.17,42.82),(9.265,42.70),19.5,1),((9.66,42.80),(9.485,42.70),19.35,-1),((9.68,42.73),(9.49,42.665),19.55,-1))):
        u=S(t,s0,s0+1.25);p=cam(mix(a_[0],b_[0],u),mix(a_[1],b_[1],u));boat(c,p[0],p[1],.78,t+i,d)
    lost=S(t,23.0,24.0);rn=np.random.default_rng(8);k_=[]
    for i in range(9):                               # Paoli's men hold the bridge
        dx,dy=(i%3-1)*66+(i//3)*12,(i//3)*56+96;v=clip((t-22.95-.09*i)/.55,0,1);run=i%2;k_.append((Y+dy,X+dx-10+(run*v*190*(1 if i%4<2 else -1)),Y+dy+run*v*120,.98*pop(t,20.6+.04*i,.3),i,1,1-S(t,23.6+.05*i,24.3+.05*i)*.92,(0 if run else S(v,0,1))))
    for i,L in enumerate(RT):
        Q=P(cam,L)
        for j in range(7):
            u=S(t,20.3+.15*i,22.2+.05*i)-.13*(j//2) if t<22.3 else 1-.13*(j//2);
            if u<=0:continue
            p=part(Q,max(.002,u))[-1];k_.append((p[1],p[0]+(j%2)*58-29,p[1]+4,.92*min(1,u*8)*pop(t,20.3,.3),j+i,0,1,0))
    for y_,x,y,q,ph,kd,al,fa in sorted(k_,key=lambda z:z[0]):trooper(c,x,y,q,t if (t<22.3 or kd) else 0,ph,kd,al,fa)
    for i in range(16):                              # musket smoke and flashes
        a=22.15+.10*i;v=(t-a)/1.0
        if 0<v<1:
            x,y=X+(rn.random()-.5)*400,Y+30+(rn.random()-.5)*200;puff(c,x,y-70*v,36+96*v,.9*(1-v))
            if v<.10:path(c,[(x+(34 if k%2==0 else 12)*math.cos(k*math.pi/6+i),y+(34 if k%2==0 else 12)*math.sin(k*math.pi/6+i)) for k in range(12)],True);rgb(c,(255,226,120),.95);c.fill()
        else:rn.random(2)
    q=pop(t,21.0,.3);lay(c,'Ponte Novu',74,X-365,Y+30,t,21.0,99,-3);dot(c,(X-6,Y+36),q*.8) if t<21.6 else 0
    hl(c,"May 1769: Paoli's army crushed",88,t,21.9,24.7,RE);return f,c
LEG1=_sm([(9.29,41.59),(9.55,41.62),(9.86,42.2),(9.86,42.9),(10.02,43.35),(10.29,43.545)]);LAND_=_sm([(10.31,43.55),(10.4,44.3),(9.19,45.46),(10.79,45.16),(11.6,46.6),(13.2,47.7),(16.37,48.21),(13.0,48.7),(9.2,49.6),(6.6,51.2),(4.9,52.37),(4.13,51.83)]);LEG2=_sm([(4.12,51.84),(3.0,52.0),(2.0,51.98),(1.33,51.94)])
def F(t):
    cam=zc(t,(24.7,9.8,43.9,86,4,2),(26.1,9.4,47.0,56,2,0),(27.4,7.6,49.75,45,0,0),(29.2,6.0,49.8,46,0,0));f=pm(cam,.12,.05);c=ctx(f);pol(c,cam,1,.13,co=FRC,ca=.5);area(c,cam,ST_O['BRITAIN'],ENC,.36*S(t,27.6,28.2),8,S(t,27.6,28.2))
    a,b_,d=S(t,24.8,26.2),S(t,26.2,27.75),S(t,27.75,28.85);A1,A2,A3=P(cam,LEG1),P(cam,LAND_),P(cam,LEG2);dash(c,part(A1,a),8,.95) if a>0 else 0;dash(c,part(A2,b_),7,.95,(255,226,130)) if b_>0 else 0;dash(c,part(A3,d),8,.95) if d>0 else 0
    if t<26.4:p=part(A1,max(.002,a))[-1];boat(c,p[0],p[1]-8,.74*(1-S(t,26.2,26.4)),t,1,(230,40,50))
    elif t<27.7:p=part(A2,max(.002,b_))[-1];c.new_path();c.arc(p[0],p[1],30,0,7);rgb(c,YL,.35);c.fill();c.new_path();c.arc(p[0],p[1],16,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(p[0],p[1],10,0,7);rgb(c,OG,1);c.fill()
    if t>27.6:p=part(A3,max(.002,d))[-1];boat(c,p[0],p[1]-8,.62*pop(t,27.6,.25),t,-1,(230,40,50))
    nm(c,cam,'Corsica',66,9.09,41.2,t,24.75,99,-3,-70,18);nm(c,cam,'England',84,-1.9,53.0,t,27.35,99,-3);q=pop(t,28.75,.25);x,y,_=cam(-.12,51.51);dot(c,(x,y),q)
    hl(c,'Paoli escapes to England',96,t,25.6,29.2,YL);return f,c
def G(t):
    cam=zc(t,(29.2,8.62,42.05,260,6,-3),(31.0,8.728,41.925,2300,22,0),(33.4,8.735,41.921,3300,28,3),(34.6,8.55,41.98,900,16,1),(36.0,7.2,42.6,190,6,-1),(38.0,6.6,43.0,172,5,0),(40.9,5.0,46.55,92,2,1),(44.0,6.2,46.45,73,0,0));f=pm(cam,.3);c=ctx(f);k=S(t,34.5,35.4);X,Y,_=cam(*AJ)
    if t<34.6:area(c,cam,COR,FRC,.10*(1-S(t,30,30.6)),6,.8*(1-S(t,30,30.6)))
    pol(c,cam,k,.13,fr=.34*k);area(c,cam,FRA,FRC,0,6,.8*k);area(c,cam,COR,FRC,.5*k,9,k)
    if t<35.2:
        z=1-S(t,34.2,34.9);g_=S(t,31.2,31.8)*z*(.85+.15*math.sin(t*4))
        if g_>0:
            g=C.RadialGradient(X,Y,0,X,Y,300);g.add_color_stop_rgba(0,1,.86,.46,.75*g_);g.add_color_stop_rgba(.35,1,.76,.30,.32*g_);g.add_color_stop_rgba(1,1,.7,.2,0);c.set_source(g);c.new_path();c.arc(X,Y,300,0,7);c.fill()
            for i in range(3):v=((t-31.2)*.55+i/3)%1;c.new_path();c.arc(X,Y,30+230*v,0,7);c.set_line_width(7*(1-v)+1);rgb(c,(255,226,140),(1-v)*g_);c.stroke()
        pin(c,X,Y,1.15*pop(t,30.55,.3)*z,YL)
        lay(c,'Ajaccio',118,X,Y+92,t,30.6,34.5,-3)
    year(c,'15 August 1769',190,t,30.0,31.75);hl(c,'A boy is born',120,t,31.75,33.4,YL)
    if t>34.2:
        Q=P(cam,SEA_);u=S(t,34.5,37.9);dash(c,part(Q,u),9,.95) if u>0 else 0;p=part(Q,max(.002,u))[-1]
        if t<38.5:boat(c,p[0],p[1]-10,.92*pop(t,34.25,.3)*(1-S(t,38.0,38.3)),t,-1)
        lay(c,'Ajaccio',64,X+20,Y+58,t,35.2,39.8,-3,.97*clip((H-88-Y)/45,0,1));dot(c,(X,Y),S(t,34.9,35.2))
        x,y,_=cam(*MA);dot(c,(x,y),pop(t,37.3,.3));lay(c,'Marseille',80,x-20,y+66,t,37.35,99,-3)
        N_=P(cam,RD_);v=S(t,38.4,41.2);dash(c,part(N_,v),9,.95,(255,226,130)) if v>0 else 0
        if 38.4<t<41.35:p=part(N_,max(.002,v))[-1];c.new_path();c.arc(p[0],p[1],34,0,7);rgb(c,YL,.35);c.fill();c.new_path();c.arc(p[0],p[1],18,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(p[0],p[1],11,0,7);rgb(c,OG,1);c.fill()
        x,y,_=cam(*BR_);z=pop(t,41.1,.3)
        if z>.02:
            for i in range(2):w_=((t-41.1)*.6+i/2)%1;c.new_path();c.arc(x,y,20+110*w_,0,7);c.set_line_width(6*(1-w_)+1);rgb(c,(255,226,140),1-w_);c.stroke()
        pin(c,x,y,.9*z,YL);lay(c,'Brienne',100,x+215,y-6,t,41.15,99,-3);nm(c,cam,'France',130,1.6,46.3,t,38.6,99,-3)
        hl(c,'Age 9: sent to school in France',90,t,39.0,99,YL)
    return f,c
SEA_=_sm([(8.735,41.90),(8.60,41.86),(8.2,41.98),(7.4,42.45),(6.2,42.88),(5.50,43.10),(5.34,43.285)],14);RD_=_sm([(5.37,43.30),(5.44,43.53),(4.83,43.95),(4.80,44.75),(4.84,45.75),(4.83,46.31),(4.30,46.95),(4.55,47.55),(4.527,48.393)],14)
CUT=[9.9,19.4,24.7,29.2] and [19.4,24.7,29.2]
SCN=[lambda t:A(t) if t<9.9 else Cc(t),D,F,G]
def frame(t):
    f,c=SCN[sum(t>=k-1e-6 for k in CUT)](t);c.set_source_surface(VG);c.paint()
    for k in CUT:
        d=t-k
        if 0<=d<.2:
            z=1+.07*(1-d/.2)**2;c._s.flush();f=cv2.warpAffine(f,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;c=ctx(f)
            if d<.067:c.set_source_rgba(1,1,1,.14);c.paint()
    c._s.flush();return f
if __name__=='__main__':
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[3:]];n=len(ts);co=4;w,h=480,270;o=np.zeros((((n+co-1)//co)*h,co*w,3),np.uint8)
        for i,t in enumerate(ts):o[(i//co)*h:(i//co)*h+h,(i%co)*w:(i%co)*w+w]=cv2.resize(frame(t)[...,:3],(w,h),interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[2],o,[cv2.IMWRITE_JPEG_QUALITY,88])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',out],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('ok',a,b)
