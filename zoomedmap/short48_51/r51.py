import cv2,numpy as np,cairocffi as C,math,re,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/v51');sys.path.insert(0,'/home/claude/v27');cv2.setNumThreads(1);DUR=54.6
_s=open('/home/claude/v26/r26.py').read()
exec(_s[:_s.index("class View:")].replace("DUR=1080,1920,30,55.0","DUR=1080,1920,30,64.4"))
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
exec(open('/home/claude/lib44.py').read());sys.path.insert(0,'/home/claude/v51')
from geo51 import DE,CTR,RAD
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150)
MT={h['n']:h for h in json.load(open('/home/claude/s48/m/meta.json'))}
def ml(n,fe):h=MT[n];S=256*2**h['z']/360;a=cv2.imread(f'/home/claude/s48/m/{n}.png');return Lay(a,h['x0']/S-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*h['y0']/(2**h['z']*256))))),S,fe)
WAT=shape(json.load(open('/home/claude/v51/water.json')));BB=bx(-77.2,37.6,-74,41);LAN=BB.difference(WAT)
D10,D12,D14,N16=ml('de10',220),ml('de12',240),ml('de14',160),ml('nc16',120)
match(D10,DAY,LAN,.95,60);match(D12,DAY,LAN,.95,150);match(D14,DAY,LAN,.95,300)
for l,sc in((DAY,3.),(D10,14.),(D12,40.),(D14,90.),(N16,260.)):
    if l is N16:match(N16,DAY,LAN,.95,420)
    if l is not DAY:flood(l,LAN,(124,74,26),(172,132,56),None,sc)
def tone(l,g=1.12,s=1.12):
    for i,a in enumerate(l.P):f=a.astype(np.float32)*g;m=f.mean(2,keepdims=True);l.P[i]=(m+(f-m)*s).clip(0,255).astype(np.uint8)
tone(N16,1.02,1.05)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[WO,WD_,DAY,D10,D12,D14,N16],al=[1,lz(cam,12,18),lz(cam,16,26),lz(cam,110,190),lz(cam,700,1100),lz(cam,3200,5200),lz(cam,9000,16000)],bg=(96,104,84),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
rDE=rings(DE,.0001);DL=DE.difference(WAT);PCS=[p for p in (DL.geoms if hasattr(DL,'geoms') else [DL])];EAS=[p for p in PCS if p.centroid.x>-75.60 and p.area<.01 and p.centroid.y>39.44];rE=[list(p.exterior.coords) for p in EAS if p.area>1e-6]
rNJ,rPA,rMD=rings(sg('NJ').union(bx(-75.5,39.5,-75.4,39.7)).difference(WAT).difference(DE).intersection(sg('NJ').buffer(.03)),.0005),rings(sg('PA').difference(DE).union(bx(0,0,.0001,.0001)),.01),rings(sg('MD').difference(DE),.01)
ARC=sorted([p for p in DE.exterior.coords if p[1]>39.7215 and p[0]<-75.40 and not(p[0]>-75.60 and p[1]<39.7959)],key=lambda p:-math.atan2(p[1]-CTR[1],(p[0]-CTR[0])*.77))
kx=math.cos(math.radians(CTR[1]))
def rad(a):                                              # border distance from the courthouse, degrees of latitude
    A_=[(math.degrees(math.atan2(p[1]-CTR[1],(p[0]-CTR[0])*kx)),math.hypot((p[0]-CTR[0])*kx,p[1]-CTR[1])) for p in ARC];A_.sort();return float(np.interp(a,[A_[0][0]-60]+[q[0] for q in A_]+[A_[-1][0]+50],[RAD/111050]+[q[1] for q in A_]+[RAD/111050])) if -90<a<=250 else RAD/111050
_rr=[rad(a) for a in range(-90,271)];CIR=[(CTR[0]+r*math.cos(math.radians(a))/kx,CTR[1]+r*math.sin(math.radians(a))) for a,r in zip(range(-90,271),_rr)]
def dela(c,cam,col,al,w=0,la=1.):area(c,cam,rDL_,col,al*1.25);area(c,cam,rDE,col,0,w,la)
rDL_=rings(DL.difference(bx(-75.57,39.485,-75.3,39.637)).difference(bx(-75.545,39.637,-75.3,39.72)).difference(bx(-75.50,39.72,-75.3,39.765)),.00005)
OG_,BL_=(255,140,40),(70,150,255);COL_DE=(255,150,30)
def ln(c,cam,L,col,w,al=1.,u=1.):
    Q=[(clip(p[0],-9000,9000),clip(p[1],-9000,9000)) for p in P(cam,L)];Q=part(Q,u) if u<1 else Q
    if len(Q)>1 and al>0:gline(c,Q,col,w,al)
def pin(c,x,y,q,col=RE):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.new_path();c.arc(0,-88,42,math.pi*.86,math.pi*2.14);c.line_to(0,0);c.close_path();rgb(c,col,1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,-88,15,0,7);rgb(c,WH,1);c.fill();c.restore()
@SC
def chouse(c,t=0):                                       # old brick courthouse with a cupola
    BR,DB=(178,84,58),(128,54,40);c.save();c.scale(1,.12);c.new_path();c.arc(0,0,430,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill()
    def wall(x,y,w,h,col):
        c.rectangle(x,y,w,h);rgb(c,col,1);c.fill()
        for r in range(int(h//18)):
            path(c,[(x,y+r*18+9),(x+w,y+r*18+9)]);c.set_line_width(2);rgb(c,DB,.55);c.stroke()
    def win(x,y,w=34,h=58):c.rectangle(x-w/2-6,y-6,w+12,h+12);rgb(c,(240,236,226),1);c.fill();c.rectangle(x-w/2,y,w,h);rgb(c,(60,84,110),1);c.fill();path(c,[(x,y),(x,y+h)]);c.set_line_width(4);rgb(c,(240,236,226),1);c.stroke();path(c,[(x-w/2,y+h/2),(x+w/2,y+h/2)]);c.stroke()
    for s_ in(-1,1):
        wall(s_*265-115,-190,230,190,(164,76,54));path(c,[(s_*265-130,-188),(s_*265-90,-270),(s_*265+90,-270),(s_*265+130,-188)],True);rgb(c,(84,78,80),1);c.fill();[win(s_*265+d,-140) for d in(-62,0,62)]
    wall(-170,-300,340,300,BR);path(c,[(-190,-298),(-130,-400),(130,-400),(190,-298)],True);rgb(c,(96,88,90),1);c.fill();c.rectangle(-190,-304,380,12);rgb(c,(240,236,226),1);c.fill();[win(d,-260) for d in(-116,-58,0,58,116)];[win(d,-128) for d in(-116,-58,58,116)]
    c.rectangle(-34,-128,68,128);rgb(c,(240,236,226),1);c.fill();c.rectangle(-24,-116,48,116);rgb(c,(40,70,58),1);c.fill();c.rectangle(-52,-8,104,12);rgb(c,(200,196,188),1);c.fill()
    c.rectangle(-150,-404,300,10);rgb(c,(240,236,226),1);c.fill();[(path(c,[(x,-404),(x,-436)]),c.set_line_width(5),c.stroke()) for x in range(-146,150,24)];path(c,[(-150,-436),(150,-436)]);c.set_line_width(7);c.stroke()
    path(c,[(-46,-404),(-46,-510),(-24,-530),(24,-530),(46,-510),(46,-404)],True);rgb(c,(244,240,232),1);c.fill_preserve();c.set_line_width(4);rgb(c,(150,146,140),1);c.stroke();[(c.rectangle(x-10,-496,20,64),rgb(c,(70,92,116),1),c.fill()) for x in(-24,2+22)];c.new_path();c.move_to(-56,-512);c.curve_to(-50,-590,50,-590,56,-512);c.close_path();rgb(c,(110,104,110),1);c.fill();path(c,[(0,-566),(0,-660)]);c.set_line_width(6);rgb(c,(214,180,90),1);c.stroke();c.new_path();c.arc(0,-664,9,0,7);c.fill()
@SC
def court(c):                                            # Supreme Court front, drawn
    S_=(238,236,230);D_=(176,176,176);[(c.rectangle(-430-k*26,-14+k*22-60,860+k*52,24),rgb(c,tuple(int(v*(1-.05*k)) for v in S_),1),c.fill()) for k in range(4)];c.rectangle(-400,-440,800,366);rgb(c,(126,130,142),1);c.fill();c.rectangle(-60,-330,120,256);rgb(c,(92,70,52),1);c.fill()
    for i in range(8):x=-364+i*104;g=C.LinearGradient(x-26,0,x+26,0);g.add_color_stop_rgb(0,.80,.80,.79);g.add_color_stop_rgb(.4,.98,.98,.96);g.add_color_stop_rgb(1,.68,.68,.70);c.rectangle(x-25,-430,50,356);c.set_source(g);c.fill();c.rectangle(x-34,-440,68,18);rgb(c,S_,1);c.fill();c.rectangle(x-34,-90,68,16);c.fill()
    c.rectangle(-424,-490,848,52);rgb(c,S_,1);c.fill();path(c,[(-440,-490),(0,-640),(440,-490)],True);rgb(c,S_,1);c.fill();path(c,[(-340,-506),(0,-612),(340,-506)],True);rgb(c,D_,1);c.fill();path(c,[(-440,-490),(440,-490)]);c.set_line_width(6);rgb(c,(150,150,150),1);c.stroke()
@SC
def scroll(c,k=1.):                                       # deed with a seal
    c.rectangle(-150+10,-190+14,300,380);rgb(c,(0,0,0),.4);c.fill();c.rectangle(-150,-190,300,380);rgb(c,(244,230,194),1);c.fill_preserve();c.set_line_width(5);rgb(c,(150,120,70),1);c.stroke();[(path(c,[(-112,-140+i*34),(112 if i%3 else 60,-140+i*34)]),c.set_line_width(8),rgb(c,(150,126,90),1),c.stroke()) for i in range(6)];c.new_path();c.arc(70,120,40,0,7);rgb(c,(190,36,34),1);c.fill();c.new_path();c.arc(70,120,26,0,7);rgb(c,(224,80,70),1);c.fill();c.new_path();c.move_to(-110,130);c.curve_to(-80,90,-60,160,-30,120);c.curve_to(-20,110,-10,140,6,124);c.set_line_width(6);rgb(c,(50,50,80),1);c.stroke()
@SC
def penn(c,t=0,arms=0):gent.__wrapped__(c) if 0 else None
def mid(la):return -75.5
def A(t):
    cam=zc(t,(0,-75.52,39.28,820,10,-3),(3.0,-75.55,39.52,1300,14,0),(5.36,-75.555,39.62,1560,18,2));f=pm(cam,.2);c=ctx(f);dela(c,cam,COL_DE,.36,7,.9);ln(c,cam,ARC,WH,16,S(t,.35,.9)*(1-.5*S(t,3.9,4.5)));u=S(t,3.6,4.7)
    if u>0:ln(c,cam,CIR+CIR[:1],YL,12,1,u)
    x,y,_=cam(-75.63,39.45);lay(c,'Delaware',130,clip(x,290,790),y,t,.25,3.5,-3);glow(c,'Not straight',170,W/2,330,t,1.6,2.6,RE);glow(c,'Not a river',170,W/2,330,t,2.7,3.6,BL);glow(c,'A circle',190,W/2,330,t,3.95,4.8,YL);glow(c,'Why?',230,W/2,330,t,4.86,5.36,WH);return f,c
def B(t):
    cam=dive(t,5.36,9.9,(-75.555,39.62),(CTR[0],CTR[1]),1560,21000,(18,30),(2,-4));f=pm(cam,.3,.10*S(t,9.4,10));c=ctx(f);k=1-S(t,8.2,9);dela(c,cam,COL_DE,.26*k,7,.9*k);ln(c,cam,CIR+CIR[:1],YL,12,k);x,y,_=cam(*CTR);u=S(t,5.6,6.4)*(1-S(t,8.4,8.9))
    if u>0:c.new_path();c.arc(x,y,(30+10*math.sin(t*6))*u,0,7);c.set_line_width(12);rgb(c,RE,u);c.stroke()
    pin(c,x,y,1.1*pop(t,7.0,.3)*(1-S(t,9.5,9.75)));lay(c,'New Castle',130,W/2,y+130,t,7.65,9.6,-3);chouse(c,W/2,1430,1.12*pop(t,9.75,.35),t);glow(c,'The middle',165,W/2,330,t,5.7,7.4,YL);glow(c,'A courthouse',150,W/2,330,t,9.95,11.02,YL);return f,c
def man_(c,x,y,q,suit,hair,arms,t,hat=1,name=None,a=0,b=99):
    gent(c,x,y,q,suit,hair,arms,0,t,0)
    if hat and q>.02:c.save();c.translate(x,y-282*q);c.scale(q,q);path(c,[(-74,0),(74,0),(60,-12),(34,-14),(30,-58),(-30,-58),(-34,-14),(-60,-12)],True);rgb(c,(40,34,34),1);c.fill();c.rectangle(-33,-24,66,9);rgb(c,(120,100,70),1);c.fill();c.restore()
    if name:lay(c,name,92,x,y+80,t,a,b,0)
def Cc(t):
    cam=zc(t,(11.02,-76.2,40.2,155,12,-3),(14.0,-76.0,40.0,190,14,-1),(15.9,-75.45,39.45,420,16,0),(18.2,-75.56,39.55,1100,14,1),(20.36,-75.56,39.60,1420,16,0));f=pm(cam,.2);c=ctx(f);k=S(t,13.0,13.5);area(c,cam,rPA,BL_,.42*k,9,k);x,y,_=cam(-77.2,40.9);lay(c,'Pennsylvania',128,clip(x,440,640),y,t,13.2,14.35,-3)
    if 14.2<t<17.2:
        L=[p[:2] for p in P(cam,smooth([(-75.14,39.92),(-75.36,39.83),(-75.52,39.68),(-75.56,39.5),(-75.4,39.3),(-75.15,39.0),(-74.95,38.75)],12))];stream(c,L,t,BL,18,1-S(t,16.6,17.2),S(t,14.5,15.6),260);x,y,_=cam(-74.75,38.75);lay(c,'The sea',100,clip(x,250,800),y+60,t,15.55,17.0,-3)
    q=pop(t,12.1,.35)*(1-S(t,14.1,14.35));man_(c,W/2,1650,2.0*q,(70,62,52),(120,92,66),0,t,1,'William Penn' if q>.9 else None,12.4,14.1)
    x,y,_=cam(*CTR);u=S(t,18.4,19.4);
    if t>17.4:pin(c,x,y,.8*pop(t,17.5,.3));lay(c,'New Castle',84,x-10,y+64,t,17.6,18.5,-3)
    if u>0:
        CI=[(CTR[0]+(a-CTR[0])*u,CTR[1]+(b-CTR[1])*u) for a,b in CIR];area(c,cam,[CI],COL_DE,.36,10,1);e=CI[170];X,Y,_=cam(*e);dim(c,(x,y),(X,Y),1,WH);lay(c,'12 miles',104,(x+X)/2-20,(y+Y)/2-90,t,19.1,99,-3)
    q=pop(t,16.45,.35)*(1-S(t,18.2,18.45))
    if q>.02:duke(c,300,1600,1.65*q,t);scroll(c,700,1330,.9*pop(t,17.1,.3)*q)
    lay(c,'Duke of York',88,300,1690,t,16.7,18.2,0);year(c,'1682',470,t,11.1,12.6);glow(c,'A way to the sea',135,W/2,330,t,14.4,16.0,BL);glow(c,'A gift',190,W/2,330,t,16.6,18.2,YL);return f,c
def duke(c,x,y,q,t):
    c.save();c.translate(x,y);c.scale(q,q);[(path(c,[(s_*30,-290),(s_*52,-250),(s_*50,-190),(s_*28,-176)],True),c.set_line_join(C.LINE_JOIN_ROUND),c.set_line_width(20),rgb(c,(62,40,28),1),c.fill_preserve(),c.stroke()) for s_ in(-1,1)];c.restore();gent(c,x,y,q,(120,40,60),(62,40,28),1,0,t,0);c.save();c.translate(x,y-284*q);c.scale(q,q);path(c,[(-80,4),(80,4),(62,-14),(36,-16),(28,-50),(-28,-50),(-36,-16),(-62,-14)],True);rgb(c,(40,34,40),1);c.fill();c.new_path();c.move_to(20,-20);c.curve_to(60,-80,110,-70,116,-40);c.set_line_width(16);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(244,240,230),1);c.stroke();c.restore()
def D(t):
    cam=zc(t,(20.36,-75.50,39.25,620,14,-2),(23.4,-75.50,39.35,700,16,0),(26.09,-75.56,39.74,1500,20,2));f=pm(cam,.25);c=ctx(f);area(c,cam,rPA,BL_,.34,0);k=S(t,21.0,21.6);dela(c,cam,(BL_ if k<.5 else COL_DE),.36,9,1);x,y,_=cam(-75.5,39.05);lay(c,'Delaware',130,clip(x,290,790),y,t,21.6,24.6,-3);x,y,_=cam(-75.75,40.02);[lay(c,'Pennsylvania',110,clip(x,360,720),clip(y,500,1500),t,a_,b_,-3) for a_,b_ in((20.5,22.3),(24.3,99))]
    q=pop(t,22.0,.35)*(1-S(t,24.0,24.25))
    if q>.02:manor(c,W/2,1500,1.15*q)
    ln(c,cam,ARC,WH,17,1,S(t,24.3,25.3));glow(c,'Own assembly',150,W/2,330,t,22.4,24.1,YL);lay(c,'1704',104,W/2,450,t,22.9,24.1,-3);glow(c,'The border',175,W/2,330,t,24.9,26.09,WH);return f,c
def rivpart():
    g=WAT.intersection(Pg(CIR)).intersection(DE);return rings(g,.0002)
rRV=rivpart();CL=smooth([(-75.415,39.803),(-75.46,39.772),(-75.505,39.735),(-75.53,39.70),(-75.55,39.665),(-75.578,39.62),(-75.565,39.57),(-75.548,39.53),(-75.553,39.49),(-75.56,39.486)],10)
from geo51 import _v
_q=[(-77+a/1e4,38+b/1e4) for a,b in zip(_v[::2],_v[1::2])];EB=_q[[i for i,p in enumerate(_q) if abs(p[0]+75.5636)<1e-6 and abs(p[1]-39.483)<1e-6][0]:-1]+_q[:24]
def E_(t):
    cam=zc(t,(26.09,-75.58,39.66,1250,14,-2),(29.5,-75.54,39.64,1750,18,0),(33.2,-75.53,39.63,2100,20,1),(35.72,-75.53,39.60,2400,22,2));f=pm(cam,.3);c=ctx(f);k=S(t,28.4,29.2);dela(c,cam,COL_DE,.34,8,.8);area(c,cam,rRV,(255,214,60),.40*k,0)
    if k>0 and t<30.4:flow(c,[p for p in P(cam,CL)],t,16,k,200,1)
    x,y,_=cam(-75.70,39.70);lay(c,'Delaware',104,clip(x,260,400),y,t,26.3,99,-3);x,y,_=cam(-75.42,39.66);lay(c,'New Jersey',104,clip(x,640,810),y+120,t,29.6,99,-3)
    if t>31.2:Q=P(cam,CL);dash(c,part(Q,S(t,31.4,32.1)),13,1-.55*S(t,33,33.4));x,y,_=cam(-75.553,39.655);cross(c,x,y,80,pop(t,32.55,.25)*(1-S(t,33.3,33.6)))
    ln(c,cam,EB,WH,18,1,S(t,33.4,34.6));glow(c,'The strange part',135,W/2,330,t,26.5,28.0,WH);glow(c,'+ the river',175,W/2,330,t,28.4,29.6,BL);glow(c,'Not the middle',145,W/2,330,t,31.6,33.2,WH);glow(c,'All the way across',125,W/2,330,t,33.7,35.72,YL);return f,c
_n=lambda la,b:max([q for p in EAS for q in [p.intersection(b)] if q.geom_type=='Polygon' and not q.is_empty and abs(q.centroid.y-la)<.02],key=lambda q:q.area);KH=_n(39.612,bx(-75.6,39.59,-75.5,39.637));AI=_n(39.498,bx(-75.6,39.485,-75.5,39.512));KIL=[KH,AI];rE=[list(p.exterior.coords) for p in KIL]
def newland(c,cam,al,col,w=0,la=1):area(c,cam,rE,col,al,w,la)
def digger(c,x,y,q,t):                                   # dredge boat with a pipe
    if q<=.02:return
    c.save();c.translate(x,y+4*math.sin(t*2));c.scale(q,q);path(c,[(-130,-10),(130,-10),(104,40),(-104,40)],True);rgb(c,(70,80,96),1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke();c.rectangle(-90,-80,80,70);rgb(c,(240,240,236),1);c.fill();c.rectangle(-78,-66,56,26);rgb(c,(70,110,140),1);c.fill();path(c,[(30,-10),(70,-120),(130,-60)]);c.set_line_width(14);rgb(c,(240,170,40),1);c.stroke();path(c,[(-60,-80),(-60,-120)]);c.set_line_width(16);rgb(c,(60,60,70),1);c.stroke();c.restore()
def F(t):
    cam=zc(t,(35.72,-75.553,39.60,5200,20,-3),(40.3,-75.552,39.612,8200,26,0),(42.74,-75.552,39.610,9000,24,2));f=pm(cam,.3);c=ctx(f);k=S(t,36.8,39.6);g=S(t,39.3,40.2)
    MUD=(150,112,70)
    if 1:
        for p in [KH]:
            e=[cam(*q)[:2] for q in p.exterior.coords];cx,cy=np.mean(e,0);c.save();path(c,e,True);c.clip();rgb(c,(28,84,142),1-g);c.paint()
            r=np.random.default_rng(5)
            for i in range(70):
                a,b=r.random(2);x0,x1=min(q[0] for q in e),max(q[0] for q in e);y0,y1=min(q[1] for q in e),max(q[1] for q in e);u=S(k,.6*i/70,.6*i/70+.35)
                if u>0:c.new_path();c.arc(mix(x0,x1,a),mix(y0,y1,b),(60+90*r.random())*u*cam.z/6000,0,7);v=.85+.3*r.random();rgb(c,tuple(int(q*v) for q in MUD),1-.85*g);c.fill()
            c.restore()
    if t<40.2:
        a=cam(-75.572,39.603);b=cam(-75.5555,39.612);digger(c,a[0]-20,a[1],1.45*pop(t,35.95,.3),t);L=[(mix(a[0]+60,b[0],s_/14),mix(a[1]-90,b[1],s_/14)-110*math.sin(s_/14*math.pi)) for s_ in range(15)];u=S(t,36.4,37.0)
        if u>0:
            path(c,part(L,u));c.set_line_width(20);rgb(c,(60,60,66),1);c.stroke();path(c,part(L,u));c.set_dash((24,20),-t*120);c.set_line_width(11);rgb(c,(176,128,78),1);c.stroke();c.set_dash([])
    newland(c,cam,.52*S(t,41.4,41.9),COL_DE,10,S(t,39.6,40.1));x,y,_=cam(-75.5525,39.6135);lay(c,'Delaware!',118,clip(x+90,330,740),y,t,41.95,99,-3);x,y,_=cam(-75.532,39.598);lay(c,'New Jersey',90,clip(x+120,330,820),y+170,t,37.5,99,-3);glow(c,'Mud from the river',122,W/2,330,t,36.4,38.6,(230,170,100));glow(c,'New land',185,W/2,330,t,39.2,41.2,GR);return f,c
def G(t):
    cam=zc(t,(42.74,-75.542,39.555,3300,16,0),(44.5,-75.542,39.555,3600,18,0),(46.76,-75.550,39.609,11500,30,3));f=pm(cam,.3);c=ctx(f);dela(c,cam,COL_DE,.20*(1-S(t,44.4,45)),5,.6);newland(c,cam,.62,COL_DE,12,1)
    for i,p in enumerate(KIL):
        x,y,_=cam(p.centroid.x,p.centroid.y);u=pop(t,43.2+.15*i,.3)*(1-S(t,44.3,44.7))
        if u>.02:c.new_path();c.arc(x,y,(70+10*math.sin(t*6))*u,0,7);c.set_line_width(13);rgb(c,RE,1);c.stroke()
    a,b=cam(-75.536,39.603),cam(-75.5505,39.6095);u=S(t,44.9,46.7);man(c,mix(a[0],b[0],u),mix(a[1],b[1],u)+40,1.5*pop(t,44.75,.3),t);x,y,_=cam(-75.533,39.590);lay(c,'New Jersey',96,clip(x+140,350,800),clip(y+120,900,1560),t,44.6,99,-3);x,y,_=cam(-75.5585,39.6125);c.set_line_width(7);rgb(c,WH,S(t,45.2,45.4));path(c,[(260,y+190),(x+25,y+10)]);c.stroke();lay(c,'Delaware',100,260,y+240,t,45.2,99,-3);[(c.set_line_width(7),rgb(c,WH,S(t,43.4,43.6)*(1-S(t,44.4,44.6))),path(c,[(400,cam(*q_)[1]+20 if 0 else 1010),cam(*q_)[:2]]),c.stroke()) for q_ in((-75.557,39.612),(-75.543,39.499))];lay(c,'Delaware',92,250,1010,t,43.4,44.6,-3);glow(c,'Small pieces',160,W/2,330,t,43.2,44.5,YL);glow(c,'Only from New Jersey',112,W/2,330,t,45.0,46.76,WH);return f,c
def tank(c,x,y,q):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q)
    for d in(-150,150):c.rectangle(d-120,-170,240,170);rgb(c,(232,236,240),1);c.fill();c.save();c.translate(d,-170);c.scale(1,.42);c.new_path();c.arc(0,0,120,math.pi,0);c.close_path();c.restore();rgb(c,(206,212,220),1);c.fill();c.rectangle(d-120,-110,240,16);rgb(c,(214,60,50),1);c.fill()
    c.rectangle(-320,0,640,20);rgb(c,(110,110,116),1);c.fill();su,w,h=text('GAS',74,(40,60,90),XB)[:3];[(c.set_source_surface(su,d-w/2,-78),c.paint()) for d in(-150,150)];c.restore()
def H1(t):
    f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([206,142,74])*(1-y)+np.float32([240,214,176])*y)[:,None,:].reshape(H,1,3).astype(np.uint8);f[...,3]=255;c=ctx(f);[cloud(c,x+14*(t-46.7),yy,q,.0,.9) for x,yy,q in((120,640,1.0),(760,560,1.2),(420,820,.7))];c.rectangle(0,1500,W,H);rgb(c,(104,150,84),1);c.fill();z=1+.04*S(t,46.8,53.4);path(c,[(330,1500),(750,1500),(1000,H),(80,H)],True);rgb(c,(206,200,188),1);c.fill();court(c,W/2,1490,1.12*z)
    glow(c,'Supreme Court',150,W/2,300,t,47.9,49.1,WH);year(c,'1934',330,t,49.2,51.2);year(c,'2008',330,t,51.5,53.4)
    for a,b,s_ in((50.2,51.3,'Delaware won'),(52.55,53.5,'Won again')):
        q=pop(t,a,.3)*(1-R(t,b-.15,b))
        if q>.02:c.save();c.translate(W/2,1270);c.rotate(-.05);c.scale(q,q);su,w,h=text(s_,128,WH,XB)[:3];rr_(c,-w/2-46,-96,w+92,192,30);rgb(c,(236,120,20),1);c.fill_preserve();c.set_line_width(12);rgb(c,WH,1);c.stroke();c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore()
    q=pop(t,53.55,.3)
    if q>.02:a=min(1,q);c.push_group();g=C.LinearGradient(0,0,0,1300);g.add_color_stop_rgb(0,.30,.54,.80);g.add_color_stop_rgb(1,.72,.84,.94);c.set_source(g);c.paint();c.rectangle(0,1150,W,H);rgb(c,(42,120,190),1);c.fill();path(c,[(420,1150),(W+20,1120),(W+20,H),(700,H),(520,1500)],True);rgb(c,(96,146,80),1);c.fill();c.rectangle(110,1290,480,26);rgb(c,(130,120,110),1);c.fill();[(c.rectangle(x_,1310,16,90),c.fill()) for x_ in range(130,560,80)];[(path(c,[(20+30*i,1450+i*70+8*math.sin(t*2+i)),(220+40*i,1450+i*70+8*math.sin(t*2+i+1))]),c.set_line_width(7),rgb(c,WH,.5),c.stroke()) for i in range(5)];c.pop_group_to_source();c.paint_with_alpha(a);tank(c,700,1310,.95*q);lay(c,'New Jersey',80,790,1530,t,53.7,99,0);cross(c,690,1230,190,pop(t,54.35,.28));glow(c,'Stopped',190,W/2,330,t,54.0,56.26,RE)
    return f,c
def I(t):
    if t<59.7:
        f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([200,130,70])*(1-y)+np.float32([214,224,250])*y)[:,None,:].reshape(H,1,3).astype(np.uint8);f[...,3]=255;c=ctx(f);[cloud(c,x+14*(t-56),yy,q,.0,.9) for x,yy,q in((140,600,1.1),(820,720,.9))];c.rectangle(0,1480,W,H);rgb(c,(96,150,78),1);c.fill();path(c,[(470,1480),(610,1480),(820,H),(260,H)],True);rgb(c,(190,120,92),1);c.fill();z=1+.05*S(t,56.3,59.7);chouse(c,W/2,1500,1.22*z,t);[tree_(c,x,yy,q) for x,yy,q in((90,1540,1.2),(1000,1550,1.3))];glow(c,'Still standing',150,W/2,300,t,57.1,58.6,YL);0;return f,c
    cam=zc(t,(59.7,-75.56,39.60,3600,20,-3),(61.4,-75.56,39.63,1560,16,0),(64.4,-75.555,39.63,1380,14,2));f=pm(cam,.25);c=ctx(f);dela(c,cam,COL_DE,.36,8,.9);glow(c,'300+ years later',135,W/2,330,t,59.85,60.95,YL);x,y,_=cam(*CTR);ln(c,cam,ARC,WH,18,S(t,60.4,60.9));u=S(t,61.2,62.2)
    if u>0:X,Y,_=cam(*CIR[205]);dim(c,(x,y),(X,Y),u,YL);lay(c,'12 miles',112,(x+X)/2+235,(y+Y)/2-30,t,61.75,99,-3)
    chouse(c,x,y+60,.26*pop(t,59.9,.3),t);x,y,_=cam(-75.62,39.45);lay(c,'Delaware',130,clip(x,290,790),y,t,60.4,99,-3);x,y,_=cam(-75.68,39.89);lay(c,'Pennsylvania',100,clip(x,360,720),clip(y,430,900),t,60.9,99,-3);return f,c
def tree_(c,x,y,q):
    c.save();c.translate(x,y);c.scale(q,q);c.rectangle(-14,-130,28,130);rgb(c,(104,72,46),1);c.fill();[(c.new_path(),c.arc(a,b,r,0,7),rgb(c,col,1),c.fill()) for a,b,r,col in((0,-210,96,(52,116,58)),(-58,-170,66,(44,102,52)),(58,-176,68,(64,134,68)),(8,-262,60,(76,148,78)))];c.restore()
CUT=[5.36,11.02,20.36,26.09,35.72,42.74,46.76,56.26,59.7]
SCN=[A,B,Cc,D,E_,F,G,H1,I,I]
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
        ts=[float(x) for x in sys.argv[3:]];n=len(ts);co=8;w,h=234,416;o=np.zeros((((n+co-1)//co)*h,co*w,3),np.uint8)
        for i,t in enumerate(ts):o[(i//co)*h:(i//co)*h+h,(i%co)*w:(i%co)*w+w]=cv2.resize(frame(t)[...,:3],(w,h),interpolation=cv2.INTER_AREA)
        cv2.imwrite(sys.argv[2],o,[cv2.IMWRITE_JPEG_QUALITY,88])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',out],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();p.wait();print('ok',a,b)
