import cv2,numpy as np,cairocffi as C,math,re,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/v27');cv2.setNumThreads(1);DUR=50.4
_s=open('/home/claude/v26/r26.py').read()
exec(_s[:_s.index("class View:")].replace("DUR=1080,1920,30,55.0","DUR=1080,1920,30,50.4"))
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
LMP=[(k*19-8,(-6,6)[k%2],6.0,6.5,2.1,1.85,1.45,0) for k in range(10)]
# ---- scenes
def A(t):                                           # city, roads below light up
    v=K(t,(0,-420,60,2050,-97,68),(1.5,-700,160,3400,-91,62),(2.9,-1050,330,5600,-86,60));C_=cm(v);f=city(C_,glass=.96,grow=mix(1500,5200,1-(1-R(t,0,2.2))**2),t=t);c=ctx(f)
    glow(c,'100 miles',190,W/2,430,t,.46,2.02,YL);p=prj(C_,1500,-900);lay(c,'Detroit',150,clip(p[0],290,790),max(330,p[1]),t,2.0,2.78,-5);return f,c
def tun(t,u,sp=1.,L=[],P=[],z=2.5,y=-1.5,yaw=.02,pt=.02,f=900,am=.03):
    x=-16+u;return mine((x,y+.12*math.sin(t*2.1),z+.05*math.sin(t*4.2),yaw,pt,f),[l for l in LM2 if x-25<l[0]<x+120][:9]+L,P,amb=am)
LM2=[(k*19-27,(-6,6)[k%2],6.0,6.5,2.0,1.8,1.45,0) for k in range(20)]
def Bs(t):
    f=tun(t,7*(t-2.76));c=ctx(f);nosign(c,W/2,860,150*pop(t,3.62,.3));glow(c,'No visitors',165,W/2,1150,t,3.62,5.0,RE);return f,c
BX=(-230,470,-60,620);BC=(120,330)
def tower(c,C_,g,t):                                # Eiffel Tower at true size standing on the mine floor
    top=330*g
    if top<3:return
    P4=[prj(C_,x,y) for x,y in((BX[0],BX[2]),(BX[1],BX[2]),(BX[1],BX[3]),(BX[0],BX[3]))];c.save();c.move_to(*P4[0][:2]);[c.line_to(*p[:2]) for p in P4[1:]];c.close_path();c.clip();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    CE=lambda z:np.interp(z,[0,57,115,190],[50,27,13,5.0]);HF=lambda z:np.interp(z,[0,57,115,190],[12.5,8,5.4,4.6]);BO=lambda z:np.interp(z,[115,190,276,300,330],[18.4,9.6,5,3,.5])
    q=lambda x,y,z:prj(C_,BC[0]+x*Zs,BC[1]+y*Zs,-353+z);L=[]
    K4=((-1,-1),(1,-1),(1,1),(-1,1))
    def col(cx,cy_,h,z1,z2):                         # one lattice column between two heights
        A_=[q(cx(z1)+a*h(z1),cy_(z1)+b*h(z1),z1) for a,b in K4];B_=[q(cx(z2)+a*h(z2),cy_(z2)+b*h(z2),z2) for a,b in K4]
        for i in range(4):
            j=(i+1)%4;L.append((A_[i],B_[i],1.25));L.append((A_[i],B_[j],.6));L.append((A_[j],B_[i],.6))
    zs=lambda a,b,n:[z for z in np.linspace(a,b,n) if z<top]+([top] if a<top<b else [])
    for sx,sy in sorted(K4,key=lambda k:-prj(C_,BC[0]+k[0]*50,BC[1]+k[1]*50,-353)[2]):
        for Z_ in(zs(0,57,4),zs(57,115,5)):
            for z1,z2 in zip(Z_,Z_[1:]):col(lambda z:sx*CE(z),lambda z:sy*CE(z),HF,z1,z2)
    for Z_ in(zs(115,276,13),zs(276,330,4)):
        for z1,z2 in zip(Z_,Z_[1:]):col(lambda z:0,lambda z:0,BO,z1,z2)
    if top>57:                                       # arches between the feet
        for i in range(4):
            (a,b),(d,e)=K4[i],K4[(i+1)%4];pr=None
            for u in np.linspace(0,1,13):
                z=12+38*math.sin(math.pi*u);k=CE(z)+HF(z);w=mix(-1,1,u)*(CE(12)-HF(12));x,y=(w*(1 if d>a else -1),b*k) if b==e else (a*k,w*(1 if e>b else -1));p=q(x,y,z)
                if pr:L.append((pr,p,1.1))
                pr=p
    for z in(57,115,276):
        if z<top:
            k=(CE(z)+HF(z) if z<116 else 5)*1.06+1;P=[q(a*k,b*k,z) for a,b in K4];L+=[(P[i],P[(i+1)%4],2.3) for i in range(4)]
    for ww,cc,al in((8.5,(255,250,240),.8),(4.2,(104,52,26),1)):
        rgb(c,cc,al)
        for p,s,w in L:
            c.set_line_width(ww*w if ww<5 else 4.2*w+4.5);c.move_to(*p[:2]);c.line_to(*s[:2]);c.stroke()
    c.restore()
def pit(t):
    v=K(t,(4.98,100,160,2300,-96,66,0),(6.6,115,270,1600,-84,63,-90),(8.2,120,320,1330,-70,59,-110),(9.8,120,320,1240,-54,56,-110));C_=cm(v);d=353*(1-(1-R(t,5.05,6.7))**2.4);f=city(C_,BX,d,grow=3000,lit=R(t,6.2,6.8));c=ctx(f);tower(c,C_,1-(1-R(t,7.72,9.35))**2,t)
    n=int(round(1160*d/353/10)*10);glow(c,f'{n:,} ft' if n<1160 else '1,160 ft',185,W/2,330,t,5.3,7.25,YL);glow(c,'Eiffel Tower',150,W/2,300,t,8.05,9.8,OG);note(c,'Drawn at true size',t,7.4,9.7);return f,c
PEO=lambda x,s=1:person(x,-2.9,(240,110,30))+person(x+.9,-1.9,(240,120,30))+person(x+1.8,-3.7,(236,190,40))
def crew(t):
    u=t-9.76;P=PEO(-7.4)+truck(5,2.6,2.85);f=mine((-14.2+.75*u,-1.5,1.95,mix(.02,-.02,u/3),.015,900),LMP+[(2,-1,4.2,7,1.5,1.35,1.1,0)],P,amb=.05);c=ctx(f);glow(c,'Salt miners',170,W/2,420,t,11.55,12.83,YL);return f,c
MI=cv2.cvtColor(cv2.imread('mich.png'),cv2.COLOR_BGR2BGRA);_y,_x=np.mgrid[0:H//4,0:W//4].astype(np.float32)
def sea(t):
    v=K(t,(12.81,640,1180,.98),(16.9,650,1230,1.13),(18.2,700,1300,1.45));k=v[2]*1.02;M=np.float32([[k,0,W/2-v[0]*k],[0,k,H*.47-v[1]*k]]);f=cv2.warpAffine(MI,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);f=np.ascontiguousarray(f)
    a=S(t,14.75,16.1);b=S(t,16.88,17.62)
    X,Y=(_x*4-W/2)/k+v[0],(_y*4-H*.47)/k+v[1];r=np.hypot((X-640)/560,(Y-1210)/900)+.05*np.sin(X/60+Y/90)+.04*np.sin(Y/47-X/75)
    wt=np.clip((a*1.75-r)*7,0,1);dry=np.clip((r-(1-b)*1.45)*6,0,1) if b>0 else 0*r
    w=np.sin(X/16+t*2.4+2*np.sin(Y/40))+np.sin(Y/13-t*2.1+2*np.sin(X/52));sh=np.clip(w-1.15,0,1)*70
    wat=np.dstack([188+sh*.9,132+sh,44+sh]);edge=np.exp(-((a*1.75-r)*9-.4)**2)*(a<.99)+np.exp(-((r-(1-b)*1.45)*8-.4)**2)*(0<b<.99);wat+=edge[...,None]*np.array([60,95,150])
    g=(np.sin(X/7+3*np.sin(Y/23))*np.sin(Y/6+3*np.sin(X/19)))*8;slt=np.dstack([238+g,236+g,232+g]);in_=np.clip((1.18-r)*5,0,1)
    al=wt*(1-dry)*.80;als=wt*dry*in_*.90
    al,als=[cv2.resize(q.astype(np.float32),(W,H))[...,None] for q in(al,als)];wat,slt=[cv2.resize(q.astype(np.float32),(W,H)) for q in(wat,slt)]
    F=f[...,:3].astype(np.float32);F=F*(1-al)+wat*al;F=F*(1-als)+slt*als;f[...,:3]=F.clip(0,255).astype(np.uint8);f[...,3]=255;c=ctx(f)
    year(c,'400 million years ago',560,t,13.0,14.95);lay(c,'Michigan',150,W/2+20,1010,t,15.95,16.95,-5);glow(c,'Salt',240,W/2,900,t,17.55,18.12,BL);return f,c
def wall(t):                                        # the side of the cut: salt layers appear
    v=K(t,(18.08,120,-60,1250,-97,9,-170),(20.05,120,-60,760,-88,3,-285));f=city(cm(v),BX,353,grow=3000,lit=0,salt=S(t,18.5,19.45),sec=1);c=ctx(f);C_=cm(v);glow(c,'Salt layers',175,W/2,380,t,18.62,20.05,BL);return f,c
def shaftln(c,C_,d,t,cage=None):
    x,y=60,BX[2]+2;P=[prj(C_,x,y,z) for z in np.linspace(4,-d,40)];P=[p for p in P if p]
    if len(P)<2:return
    for ww,cc,al in((40,(10,10,14),.55),(26,(14,14,18),1),(26,(255,200,60),.16)):
        c.set_line_width(ww*1000/P[0][2]);rgb(c,cc,al);c.move_to(*P[0][:2]);[c.line_to(*p[:2]) for p in P[1:]];c.stroke()
    for s in(-8,8):
        Q=[prj(C_,x+s,y,z) for z in np.linspace(4,-d,30)];c.set_line_width(3.5*1000/P[0][2]);rgb(c,(235,215,170),.9);c.move_to(*Q[0][:2]);[c.line_to(*p[:2]) for p in Q[1:]];c.stroke()
    H0=[(-26,0),(-9,58),(9,58),(26,0)];q=[prj(C_,x+a,y-6,z) for a,z in H0]              # head frame on top
    c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc in((13,(20,24,32)),(7,(240,240,245))):
        c.set_line_width(ww*1000/P[0][2]);rgb(c,cc,1);c.move_to(*q[0][:2]);[c.line_to(*p[:2]) for p in q[1:]];c.stroke();a1,a2=prj(C_,x-17,y-6,30),prj(C_,x+17,y-6,30);c.move_to(*a1[:2]);c.line_to(*a2[:2]);c.stroke()
    return P[-1]
def dig(t):
    d=mix(8,338,S(t,20.25,22.25));lz=-mix(60,318,S(t,20.35,22.3));v=(110,-60,mix(900,720,S(t,20.03,22.9)),-90,mix(9,4,R(t,20,23)),lz);C_=cam(v[:2],v[2],v[3],v[4],lz=v[5]);f=city(C_,BX,353,grow=3000,lit=0,sec=1);c=ctx(f);p=shaftln(c,C_,d,t)
    if t<22.25 and p:
        g=C.RadialGradient(p[0],p[1],0,p[0],p[1],90);g.add_color_stop_rgba(0,1,.85,.4,.95);g.add_color_stop_rgba(1,1,.6,.1,0);c.set_source(g);c.arc(p[0],p[1],90,0,7);c.fill()
        for i in range(12):a=i*2.4+t*9;r=30+((t*3+i*.37)%1)*80;rgb(c,(255,225,150),1-r/115);c.arc(p[0]+r*math.cos(a),p[1]+r*.7*math.sin(a),6,0,7);c.fill()
    else:
        u=R(t,22.25,22.8);rgb(c,WH,.5*(1-u));c.paint()
    year(c,'1910',1480,t,20.14,22.05);glow(c,'Salt!',230,W/2,420,t,22.26,23.03,BL);return f,c
def area(t):
    v=K(t,(23.0,-300,150,2600,-94,64),(25.2,-1150,330,6000,-88,64),(28.95,-1250,330,6700,-83,62));C_=cm(v);f=city(C_,glass=.96*R(t,23.0,23.5),grow=mix(400,5400,S(t,23.3,25.4)),t=t);c=ctx(f);glow(c,'1,500 acres',185,W/2,330,t,24.3,25.8,YL)
    for s,x,y,a,q in(('Detroit',1500,-700,25.9,120),('Dearborn',-2500,-2250,26.55,115),('Melvindale',-2300,1500,27.62,92),('Allen Park',-1500,2950,27.9,92)):p=prj(C_,x,y);lay(c,s,q,clip(p[0],q*len(s)*.31+20,W-20-q*len(s)*.31),p[1],t,a,29,-4)
    note(c,'Mine outline is approximate',t,24.0,28.9);return f,c
FF=[]
_fx,_fy=91.44*1.35177+18,48.8*1.35177+26
import eng27
for j in range(-50,60):
    for i in range(-40,40):
        x,y=SH[0]+i*_fx,SH[1]+j*_fy;a,b=int((x+3800)/5),int((y+2900)/5)
        if 0<=a<1200 and 0<=b<1200 and MK_[b,a]:FF.append((math.hypot(x-SH[0],y-SH[1]),x,y))
FF.sort()
def field(t):
    v=K(t,(28.83,-1250,330,6700,-83,62),(31.45,-1100,330,4600,-74,58));C_=cm(v);f=city(C_,glass=.55,grow=0,t=t);c=ctx(f);n=len(FF);m=n*S(t,28.86,30.5)
    for i,(r,x,y) in enumerate(FF[:int(m)+1]):
        k=clip((m-i)/40);a,b=(_fx-18)/2*k,(_fy-26)/2*k;P=[prj(C_,x+p,y+q) for p,q in((-a,-b),(a,-b),(a,b),(-a,b))]
        if None in P:continue
        c.move_to(*P[0][:2]);[c.line_to(*p[:2]) for p in P[1:]];c.close_path();rgb(c,((38,150,62),(46,168,72))[i%2],1);c.fill_preserve();c.set_line_width(1.6);rgb(c,WH,.95);c.stroke();A_,B_=prj(C_,x,y-b),prj(C_,x,y+b);c.move_to(*A_[:2]);c.line_to(*B_[:2]);c.stroke()
    glow(c,'1,000+',250,W/2,320,t,29.1,31.45,GR);glow(c,'football fields',150,W/2,510,t,30.02,31.45,GR);return f,c
HO=(19.,0.,2.6)
def cage(z,op=0):
    Y=(200,60,40);o=[B(19,0,z,1.9,1.9,.08,(90,94,104)),B(19,0,z+3,1.9,1.9,.08,(90,94,104))]
    for a in(-1.8,1.8):
        for b in(-1.8,1.8):o.append(B(19+a,b,z+1.5,.09,.09,1.5,Y))
    return o+[B(19,0,z+12,.05,.05,9,(60,60,66))]
def lift(t):
    z=mix(17,.1,1-(1-R(t,31.42,33.3))**1.6);P=cage(z);f=mine((mix(7.5,10,R(t,31.4,34)),-1.2,1.9,.08,mix(-.16,-.02,S(t,31.5,33.4)),900),[(19,0,5.2,9,2.4,2.1,1.6,0),(8,5,5,7,1.3,1.2,1,0),(28,5,5,7,1.3,1.2,1,0)],P,hole=HO,amb=.05,sh=.6);c=ctx(f);glow(c,'The only way in',150,W/2,1290,t,31.75,33.98,YL);return f,c
def apart(t):                                       # on the ground outside: the truck comes apart
    e=S(t,34.75,35.75);C_=(*(lambda a:(5+12.5*math.cos(a),-12.5*math.sin(a)))(mix(2.45,2.15,R(t,33.9,35.8))),6.4,0,0);yaw=math.atan2(0-C_[1],5-C_[0]);C_=(C_[0],C_[1],5.6,yaw,.27,1000);f=mine(C_,[],truck(5,0,-2.6,e*1.05),day=1);c=ctx(f);glow(c,'Taken apart',170,W/2,330,t,34.86,35.74,OG);return f,c
def down(t):                                        # pieces come down through the shaft
    P=[];seq=[(0,(0,0)),(3,(0,0)),(1,(0,0)),(4,(0,0)),(7,(0,0))];T0=35.62
    for i,(g,_) in enumerate(seq):
        u=(t-T0-i*.34)/.95
        if u<=0:continue
        z=mix(15,0,min(1,u)**1.0)
        # each piece hangs level under a cable, then rolls out of the way
        s=S(u,1.0,1.7)*(6+1.5*i)*(1 if i%2 else -1);cx={0:0,3:1.15,1:-2.75,4:-2.75,7:1.0}[g];cy_={4:-1.35,7:1.35}.get(g,0);h={0:.6,3:-.4,1:0,4:0,7:0}[g];Q=truck(19+cx*.72-0,s*.55+cy_,0,0,0,parts={g});dz=max(0,z)+h
        for q in Q:q=list(q);q[3]+=dz;P.append(q)
        if u<1:P.append(B(19,s*.55,dz+10+2.2,.045,.045,9.5,(50,50,56)))
    f=mine((6.8,-1.7,2.5,.10,mix(-.10,-.02,R(t,35.7,37.3)),900),[(19,0,5.4,9,2.4,2.1,1.6,0),(8,5,5,7,1.3,1.2,1,0),(28,5,5,7,1.3,1.2,1,0)],P,hole=HO,amb=.05,sh=.5);c=ctx(f);glow(c,'Piece by piece',150,W/2,1290,t,35.85,37.28,YL);return f,c
def build(t):
    e=1-S(t,37.3,38.55);a=mix(2.62,2.35,R(t,37.2,39.3));cx,cy_=6+14*math.cos(a),-14*math.sin(a)*.55;C_=(cx,cy_,3.4,math.atan2(-cy_,6-cx),.09,900);P=truck(6,0,2.8,e*1.0)+person(1.2,-3.2)+person(8.5,-4.2,(236,190,40));f=mine(C_,LMP+[(0,-3,5.4,8,1.7,1.5,1.25,0)],P,amb=.06,sh=1-.6*e);c=ctx(f)
    if t>38.5:rgb(c,(255,240,200),.35*(1-R(t,38.5,38.8)));c.paint()
    return f,c
def stay(t):
    k=1-.55*R(t,40.3,41.2);P=truck(5,3.0,2.95)+truck(14.5,3.2,2.9)+truck(24,3.0,2.95);f=mine((-9+1.3*(t-39.2),-3.4,2.3,.17,.02,900),[(l[0],l[1],l[2],l[3],l[4]*k,l[5]*k,l[6]*k,0) for l in LMP],P,amb=.05);c=ctx(f)
    p=pop(t,39.95,.3)
    if p>0:                                          # way up: crossed out
        c.save();c.translate(W/2,560);c.scale(p,p)
        for ww,cc in((64,(12,18,30)),(44,WH)):
            c.set_line_width(ww);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);rgb(c,cc,1);c.move_to(0,150);c.line_to(0,-120);c.stroke();c.move_to(-95,-30);c.line_to(0,-130);c.line_to(95,-30);c.stroke()
        q=pop(t,40.42,.25)
        for ww,cc in((62,WH),(40,(228,36,32))):
            if q>0:c.set_line_width(ww);rgb(c,cc,1);c.move_to(-150*q,-150*q);c.line_to(150*q,150*q);c.move_to(150*q,-150*q);c.line_to(-150*q,150*q);c.stroke()
        c.restore()
    glow(c,'Never come back up',150,W/2,860,t,40.0,41.24,RE);return f,c
def pile(t):
    v=K(t,(41.2,0,0,1700,-70,62),(43.03,-265,-70,620,-96,56));C_=cm(v);f=city(C_);c=ctx(f);
    g=R(t,41.7,42.1);
    if g>0:
        E_=[prj(C_,-268+165*math.cos(a),-62+135*math.sin(a)) for a in np.linspace(0,6.283,60)]
        for ww,al in((22,.28),(8,1)):c.set_line_width(ww);rgb(c,(60,225,255) if 0 else YL,al*g);c.move_to(*E_[0][:2]);[c.line_to(*q[:2]) for q in E_[1:]];c.stroke()
    glow(c,'Mountain of salt',150,W/2,430,t,42.02,43.03,BL);note(c,'Real aerial photo at the mine',t,41.4,43.0);return f,c
_r=np.random.default_rng(3);SD=_r.uniform(0,1,(420,4))
def road(t):
    x=-6+9.5*(t-43.0);C_=(x-17,-6.2,6.2,.32,.19,1050);f=mine(C_,[],truck(x,-2.2,0),day=2,tx=x-3.5);c=ctx(f)
    for a,b,d,e in SD:
        age=((t*1.25+a)%1)*.8;px_=x-3.6-9.5*0-age*(8.5+3*b);py=-2.2+(d-.5)*7.5*min(1,age*2.4);pz=max(.04,1.2+e*.8*age*3-5.5*age*age);p=prm(C_,px_,py,pz)
        if p:rgb(c,WH,.95);c.arc(p[0],p[1],max(1.5,62/p[2]),0,7);c.fill()
    glow(c,'Icy roads',190,W/2,420,t,43.05,44.7,BL);return f,c
def end(t):
    v=K(t,(44.69,300,-500,1500,-104,66),(47.5,-250,-60,1750,-99,68),(50.45,-420,60,2050,-97,68));C_=cm(v);g=S(t,47.55,48.9);f=city(C_,glass=g,grow=mix(200,1500,S(t,47.6,49.7)),t=t);a=S(t,45.2,47.0)*(1-S(t,47.7,49.2))
    if a>0:
        F=f[...,:3].astype(np.int16);mx,mn=F.max(2),F.min(2);m=np.clip((26-(mx-mn))/16,0,1)*np.clip((mx-70)/50.,0,1)*a;b=a*.13;m=(m*.72+b*(1-m*.8)).astype(np.float32);s=np.float32([250,246,240]);X=np.clip((_W0-a*1.5)*-5,0,1);m=(m*X)[...,None];f[...,:3]=(F*(1-m)+s*m).clip(0,255).astype(np.uint8)
    c=ctx(f);glow(c,'Detroit',185,W/2,520,t,45.9,47.6,BL,-4)
    if t<47.9:                                       # salt falling on the city
        for q,(x,y,z,w) in enumerate(SD[:300]):
            k=(t*(.55+.5*z)+y)%1;al=R(t,44.75,45.3)*(1-R(t,47.0,47.8));rgb(c,WH,.85*al);c.arc(x*W+40*math.sin(k*5+w*6),k*(H+60)-30,3+5*z,0,7);c.fill()
    return f,c
_W0=(np.hypot((np.mgrid[0:H,0:W][1]-W/2)/W,(np.mgrid[0:H,0:W][0]-H/2)/H)+.0).astype(np.float32)
CUT=[2.76,4.98,9.76,12.81,18.08,20.05,23.01,28.83,31.42,33.97,35.75,37.25,39.18,41.22,43.0,44.69]
SCN=[A,Bs,pit,crew,sea,wall,dig,area,field,lift,apart,down,build,stay,pile,road,end]
def frame(t):
    f,c=SCN[sum(t>=k-1e-6 for k in CUT)](t);c.set_source_surface(VG);c.paint()
    for k in CUT:
        d=t-k
        if 0<=d<.2 and k not in(28.83,):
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
