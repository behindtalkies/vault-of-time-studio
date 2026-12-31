import size;size.tall(73.2)
from gx import *
T=lambda s,n=0,e=0:at(2,s,n,e)
SOIL=(176,150,112);GRASS=(112,154,72);BLUE=(30,110,180);NEU=(34,170,196)
# ground across the river: x left (city) to right; dug = new bed, ins = island height
def prof(dug,ins):
    n=-5.2*dug;h=3.0*ins
    return [(-70,0),(-27,0),(-25,1.7),(-23.6,1.7),(-21.5,-.5),(-19,-6),(-7,-6),(-4,-.4),(-2.6,.2+h*.7),(-.5,.2+h),(4.2,.2+h),(6.2,.2+h*.6),(8.4,mix(.2,-1.2,dug)),(10.2,.2+n),(18.6,.2+n),(20.6,mix(.2,-1.,dug)),(23,1.9),(24.6,1.9),(26.6,0),(70,0)]
ZB=-150.
def ground(m,P,wet=0):
    for i,((a,ya),(b,yb)) in enumerate(zip(P,P[1:])):
        m.quad((a,-60,0),(b,-60,0),(b,yb,0),(a,ya,0),SOIL,1,1.4);bed=min(ya,yb)<-1.5 or(max(ya,yb)<-.6);c_=(186,172,140) if bed else (150,148,142) if i in(1,2,3,16,17) else GRASS
        if 8<=i<=14 and not bed and P[9][1]<2.9 and P[13][1]<-.3:c_=(178,146,100)
        m.quad((a,ya,0),(b,yb,0),(b,yb,ZB),(a,ya,ZB),c_,4,1.8)
WCOL=((238,222,190),(226,206,176),(244,236,220),(214,190,160),(232,208,196));_r=np.random.default_rng(4);CT=M3()
def block(m,x,z,w,d,h,i):
    c_=WCOL[i%5];m.box(x-w/2,x+w/2,0,h,z-d/2,z+d/2,c_,7,1.15);r=((170,84,60),(146,76,56),(120,110,106))[i%3];a,b=w/2+.15,d/2+.15;P_=[(x-a,h,z-b),(x+a,h,z-b),(x+a,h,z+b),(x-a,h,z+b)];c1,c2=(x,h+1.5,z-b*.7),(x,h+1.5,z+b*.7)
    m.quad(P_[0],P_[3],c2,c1,r,4,.8);m.quad(P_[2],P_[1],c1,c2,r,4,.8);m.add([P_[3],P_[2],c2],(0,.5,.8),r,4,.8);m.add([P_[1],P_[0],c1],(0,.5,-.8),r,4,.8)
for k in range(17):
    for j in range(5):block(CT,-32.5-j*7.4,-5-k*8.4,5.2,6.6,4.6+3.4*_r.random(),int(_r.integers(30)))
    for j in range(5):block(CT,32-0+j*7.6,-5-k*8.4,5.4,6.2,3.6+(5 if (k*3+j)%7==0 else 2.6*_r.random()),int(_r.integers(30)))
st=(-47,-52);CT.box(st[0]-3,st[0]+3,0,11,st[1]-8,st[1]+6,(222,206,178),4,1.);CT.quad((st[0]-3.2,11,st[1]+6.2),(st[0]+3.2,11,st[1]+6.2),(st[0],16,st[1]+6.2),(st[0],16,st[1]+6.2),(206,190,162),4,1.);CT.quad((st[0]-3.2,11,st[1]+6.2),(st[0],16,st[1]+6.2),(st[0],16,st[1]-8),(st[0]-3.2,11,st[1]-8),(92,120,84),4,.7);CT.quad((st[0]+3.2,11,st[1]+6.2),(st[0],16,st[1]+6.2),(st[0],16,st[1]-8),(st[0]+3.2,11,st[1]-8),(214,176,70),4,.7);CT.tube((st[0]+4.6,0,st[1]+2),(st[0]+4.6,17,st[1]+2),1.6,1.2,(214,196,166),4,.8,n=8);CT.tube((st[0]+4.6,17,st[1]+2),(st[0]+4.6,29,st[1]+2),1.3,.05,(196,180,152),4,.8,n=8)
for i in range(26):tr3(CT,-28.6+.6*_r.random(),-3-i*5.6,3+1.2*_r.random(),i);tr3(CT,28.4,-4-i*5.5,3+1.2*_r.random(),i+50)
G3.keep('stadt',CT);IT=M3()
for i in range(46):tr3(IT,-.4+4.4*_r.random(),-4-i*3.1,2.4+1.4*_r.random(),i,(86,136,62),y=3.1)
G3.keep('baeume',IT);_c={}
def wq(w,x0,x1,y,yb,col,z1=ZB,z0=0.):w.quad((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),col,5,1.5);w.quad((x0,yb,z0+.02),(x1,yb,z0+.02),(x1,y,z0+.02),(x0,y,z0+.02),tuple(int(v*.82) for v in col),5,1.)
def person3(m,x,y,z,col,lie=0,ry=0):
    q=M3()
    if lie:q.box(-.95,.95,0,.10,-.42,.42,col,0);q.box(-.75,.35,.10,.30,-.2,.2,(226,178,142),0);q.box(-.35,.2,.11,.33,-.21,.21,(210,60,70),0);q.ball((.55,.24,0),.19,(120,80,50),0,n=8)
    else:q=man3(0,0,0,col=col,hat=0)
    m.join(q,x,y,z,ry=ry,q=1.25)
def umb(m,x,y,z,col):m.tube((x,y,z),(x,y+2.1,z),.05,.05,(240,240,240),n=6);m.tube((x,y+1.75,z),(x,y+2.35,z),1.35,.05,col,0,n=10,cap=0)
def digger(m,x,y,z,t,ry=0,col=(248,184,30),q=1.):
    d=M3();s_=math.sin(t*2.2);d.box(-1.6,1.6,.05,.85,-1.35,-.75,(46,46,50),0);d.box(-1.6,1.6,.05,.85,.75,1.35,(46,46,50),0);b=M3();b.box(-1.7,1.2,.95,2.0,-1.1,1.1,col,0);b.box(-.1,1.15,2.0,3.1,-1.0,.1,(70,100,130),0);b.box(-.15,1.2,3.1,3.2,-1.05,.15,col,0)
    p0,p1=(1.0,1.7,.5),(3.6,4.1+.5*s_,.5);p2=(5.6,1.9+1.4*s_,.5);b.tube(p0,p1,.26,.22,col,n=8);b.tube(p1,p2,.2,.16,col,n=8);b.box(p2[0]-.5,p2[0]+.4,p2[1]-1.,p2[1]+.05,-.1,1.1,(90,90,96),0);d.join(b,0,0,0,ry=.55*math.sin(t*1.1));m.join(d,x,y,z,ry=ry,q=q)
def dump(m,x,y,z,ry,q=1.):
    d=M3();d.box(-2.6,1.2,1.2,2.6,-1.2,1.2,(236,150,40),0);d.box(-2.4,1.,2.6,3.1,-1.,1.,(150,116,78),4,.6);d.box(1.4,2.8,.8,2.8,-1.1,1.1,(240,196,60),0);d.box(2.3,2.83,1.8,2.6,-1.,1.,(70,90,110),0);[d.tube((a,.5,b-.15),(a,.5,b+.15),.55,.55,(30,30,32),n=10) for a in(-1.8,-.6,2.) for b in(-1.1,1.1)];m.join(d,x,y,z,ry=ry,q=q)
def gate(m,u,z=-34.):                                    # weir in the New Danube, u = open
    for x in(8.6,12.0,15.6,19.2):m.box(x-.5,x+.5,-5.2,4.6,z-1.6,z+1.6,(196,196,192),4,1.)
    m.box(8.,19.8,4.6,5.1,z-1.3,z+1.3,(170,172,172),4,1.)
    for a,b in((9.1,11.5),(12.5,15.1),(16.1,18.7)):m.box(a,b,-5+10.3*u,mix(-.1,7.4,u),z-.25,z+.25,(206,70,56),0)
def wien(t,cam,dug=1.,ins=1.,wl=-1.4,wr=-1.7,extra=None,flood=None,streak=1,mood={},trees=1,wcl=BLUE,wcr=NEU):
    d=M3();w=M3();P=prof(dug,ins);ground(d,P)
    if flood is not None:wq(w,-69,69,flood,-6,(84,138,170))
    else:
        wq(w,-21.6 if wl<-.5 else -24,-4.2 if wl<0 else -3.2,wl,-6,wcl)
        if wr is not None:wq(w,8.6,20.4,wr,-5,wcr)
    for k in range(46 if streak else 0):
        z=-((k*13.7-t*(11 if flood is None else 20))%140);x=-20+(k*5.3)%14.5
        if flood is not None:x=-66+(k*17.3)%130
        d.box(x,x+.12,(flood if flood is not None else wl)+.03,(flood if flood is not None else wl)+.05,z,z+2.6,(235,248,255),2,1.)
    if extra:extra(d,w)
    e,a,f=cam;return G3.draw(['stadt']+(['baeume'] if trees and ins>.9 else []),[d],e,a,fv=f,water=w,srange=80,sat=(0,0,-30),t=t,**{**dict(sun=(.5,.75,.45),fog=(110,260)),**mood})
STM=dict(sun=(.2,.8,.4),sunc=(.62,.66,.74),amb=(.38,.42,.5),bg=((70,84,104),(140,152,166)))
def rainy(c,t,al=.8):rain(c,t,-60,W+60,al)
t1=T('Schau mal');t2=T('Warum macht');t3=T('Im Juli');t4=T('Danach rechnen');t5=T('Damals kamen');t6=T('Also bekommt');t7=T('Und wohin');t8=T('Meistens');t9=T('Kommt aber');t10=T('So war es');t11=T('und die Donau blieb');t12=T('Im Sommer')
AT_=B['ÖSTERREICH'];WD_=G_['wdonau'];ND=G_['neue'];IN=max(G_['insel'],key=len);W0=(16.43,48.232)
def A(t):
    b=T('Bagger');f=wien(t,cam3(t,(-.8,(4,15,27),(1,-2,-14),52),(2.0,(5,11,24),(4,-2.4,-12),52),(t1+.1,(17,7,17),(12.5,-3.4,-10),52)),wr=(-3.9+2.2*S(t,-.2,1.2)) if t<2. else mix(-1.7,-5.1,S(t,2.0,2.7)) if t<2.7 else None,extra=lambda d,w:(digger(d,14.5,-5+20*(1-S(t,2.3,b)),-11,t,ry=2.6) if t>2.2 else 0))
    c=ctx(f);glow(c,'2 × Donau',215,W/2,275,t,-.3,2.2,WAT);glow(c,'Ausgebaggert!',165,W/2,275,t,b-.05,t1,YL)
    if t<2.2:label(c,'Nr. 1',*G3.pt(-13,1.5,-6)[:2],t,.45,2.1,84);label(c,'Nr. 2',*G3.pt(14.5,1.5,-6)[:2],t,.8,2.1,84)
    return f,c
def Bq(t):
    l=T('Links');r=T('Rechts');i=T('eine Insel');v=T('noch gar');cam=dive(t,t1,t1+1.35,(13.6,47.8),W0,125,3300,(0,8),(0,2),1.012) if t<r+1.2 else zc(t,(r+1.2,16.43,48.232,3300*1.012**(r-t1-.15),8,2),(i,16.41,48.245,4600,12,-2),(t2+.1,16.41,48.24,5600,14,-6));f=pm(cam,['wie']);c=ctx(f)
    area(c,cam,AT_,RE,.25*(1-lz(cam,300,900)),6,1-lz(cam,300,900))
    k=S(t,l,l+.5);riv(c,cam,WD_,t,20,1,1) if k>=1 else riv(c,cam,WD_,t,20,max(.01,k));lay(c,'Donau',96,W*.27,1010,t,l+.35,r+1.1,40)
    if t>r:Q=clipl(PP(cam,ND));gline(c,part(Q,S(t,r+.1,r+1.0)),YL,17);lay(c,'Neue Donau',84,W*.70,640,t,r+.5,i-.1,40);glow(c,'21 km lang',175,W/2,300,t,T('einundzwanzig')-.05,i-.2,YL)
    if t>i:
        a=pop(t,i)*(1 if t<T('es vor') else mix(1,.0,S(t,T('es vor'),v)));area(c,cam,[IN],GR,.75*a,8,a);lay(c,'Donauinsel',88,W*.70,700,t,i+.1,v,40)
        if t>v-.3:Q=clipl(PP(cam,IN));dash(c,Q+Q[:1],8,S(t,v-.3,v),RE,(20,18))
        glow(c,'gab es nicht!',165,W/2,300,t,v,t2,RE)
    return f,c
def Cq(t):f=wien(t,cam3(t,(t2,(-6,24,26),(2,-1,-22),54),(t3+.1,(6,17,20),(3,-2,-22),54)));c=ctx(f);glow(c,'Warum?',240,W/2,275,t,t2+.05,t3,YL);return f,c
def Dq(t):
    y=mix(-1.4,1.05,S(t,t3+.4,T('Straße')+.2));u=T('stellenweise');flo=y if y>-.6 else None
    f=wien(t,cam3(t,(t3,(-10,9,14),(-26,1,-16),54),(T('in Wien'),(-17,6.4,8),(-29,1.2,-14),54),(t4+.1,(-22.4,4.2,3.5),(-30.5,1.2,-13),52)),0.,0.,wl=y,wr=None,flood=flo,mood=STM,wcl=(84,138,170),extra=lambda d,w:[d.join(car3(((60,90,140),(150,50,44),(210,200,180))[i]),-28.4+.12*math.sin(t*1.7+i),max(0,y-.62)+.04*math.sin(t*2+i),-9-i*9,ry=1.5+.12*math.sin(t+i),rz=.04*math.sin(t*1.6+i)) for i in range(3)])
    c=ctx(f);rainy(c,t);year(c,'Juli 1954',430,t,t3+.15,T('in Wien')+.4);glow(c,'50 cm hoch!',190,W/2,275,t,u+.1,t4-.02,WAT);return f,c
def Eq(t):
    j=T('fünfzehnhunderteins');g=T('noch viel');y=mix(1.05,2.7,S(t,g-.2,j+.3))
    f=wien(t,cam3(t,(t4,(-14,8,16),(-28,2,-14),54),(g,(-10,10.5,21),(-27,2.4,-14),54),(t5+.1,(-7,12.5,24),(-25,2.4,-14),54)),0.,0.,flood=y,mood=STM);c=ctx(f);rainy(c,t,.7);x,yy=G3.pt(-23,1.05,-3)[:2]
    for n,h,col,a in(('1954',1.05,WAT,t4+.3),('1501',2.7,RE,j)):
        p=G3.pt(-24.5,h+.05,-1);q=S(t,a,a+.35)
        if q>0:gline(c,[(40,p[1]),(40+(W-80)*q,p[1]-20*q)],col,9);label(c,n,(W-190) if n=='1501' else 190,p[1]-(74 if n=='1501' else -78),t,a+.15,t5,86)
    glow(c,'viel schlimmer',165,W/2,275,t,g,j-.05,RE);glow(c,'Hochwasser 1501',150,W/2,275,t,j+.05,t5,RE);return f,c
PLX=[(-9,-8),(9,-8),(-9,-30),(9,-30),(0,-52)]
def Fq(t):
    a=T('mehr als fünf');f0=T('jede einzelne');d=M3();w=M3();d.box(-60,60,-1,0,-110,30,(196,190,176),4,1.6)
    for i,(x,z) in enumerate(PLX):
        d.box(x-7.4,x+7.4,.0,1.5,z-9,z-8.4,(236,238,240),0);d.box(x-7.4,x+7.4,.0,1.5,z+8.4,z+9,(236,238,240),0);d.box(x-7.4,x-6.8,.0,1.5,z-9,z+9,(236,238,240),0);d.box(x+6.8,x+7.4,.0,1.5,z-9,z+9,(236,238,240),0);d.box(x-6.8,x+6.8,.0,.06,z-8.4,z+8.4,(150,206,226),0);[d.box(x-6.8+k*2.26,x-6.65+k*2.26,.07,.10,z-8,z+8,(30,60,120),0) for k in range(1,6)]
        s_=a+.1+.26*i;u=S(t,s_,s_+.5) if t<f0 else ((t-f0)*1.0-i*.08)%1.0;u=min(1,u*1.35)
        if u>0:
            h=.1+1.25*u;w.quad((x-6.8,h,z+8.4),(x+6.8,h,z+8.4),(x+6.8,h,z-8.4),(x-6.8,h,z-8.4),(40,150,214),5,1.1)
            if u<.98:d.tube((x,h,z),(x,26,z),1.0,1.5,(120,200,245),2,.85,n=12)
    cam=cam3(t,(a-.4,(-8,19,33),(-3,0,-12),52),(f0,(0,30,36),(0,0,-22),52),(t6+.1,(6,33,38),(0,0,-23),52));f=G3.draw([],[d],cam[0],cam[1],fv=cam[2],water=w,srange=70,sat=(0,0,-20),t=t);c=ctx(f)
    glow(c,'5 Becken',215,W/2,275,t,a+.4,f0-.05,WAT);glow(c,'jede Sekunde!',175,W/2,275,t,f0,t6,YL);return f,c
def E2(t):                                               # 14.000 cubic metres
    f=wien(t,cam3(t,(t5,(-9,5.2,12),(-25,2.2,-24),56),(T('mehr als fünf')-.2,(-7,7,16),(-24,2.,-24),56)),0.,0.,flood=1.9+.12*math.sin(t*3),mood=STM);c=ctx(f);rainy(c,t,.7);z=T('vierzehntausend')
    v=mix(11000,14000,S(t,z-.35,z+.25));glow(c,num(round(v,-2))+' m³',200,W/2,275,t,z-.35,99,WAT);glow(c,'pro Sekunde!',165,W/2,470,t,T('Pro Sekunde'),99,RE);return f,c
def Gq(t):
    n=T('Neunzehnhundertzweiundsiebzig');b=T('rollen')
    u=S(t,b+.2,t7-.3)
    def ex(d,w):
        for i in range(4):digger(d,12.5+3.2*(i%2),.2-5.2*u,-7-i*11,t+i*1.3,ry=2.5+(i%2)*.7)
        for i in range(5):z=-4-((i*14+t*7)%66);dump(d,5.2,.2,z,math.pi/2)
    f=wien(t,cam3(t,(t6,(-4,22,30),(4,-2,-18),52),(n,(6,15,24),(9,-1.6,-14),52),(t7+.1,(13,11,21),(11,-3.4,-13),52)),u,0.,wr=None,extra=ex if t>n-.2 else None);c=ctx(f)
    glow(c,'ein zweites Bett',160,W/2,275,t,T('ein zweites'),n-.05,YL);s_=T('sechzehn');year(c,str(int(mix(1972,1988,S(t,s_-1.0,s_+.5)))),330,t,n+.05,t7-.02);glow(c,'16 Jahre',150,W/2,470,t,s_,t7,YL);return f,c
def Hq(t):
    u=S(t,T('Die kippen'),T('Mitte')+.5)
    def ex(d,w):
        r=np.random.default_rng(3)
        for i in range(4 if t<T('So entsteht')+.35 else 0):dump(d,2.0+1.5*(i%2),.2+3*u,-6-i*13-3*math.sin(t+i),math.pi/2+(i%2)*math.pi)
        for i in range(80):v=(t*1.5+r.random())%1;d.ball((-1.5+6.5*r.random(),7-6*v+3*u,-3-50*r.random()),.16+.25*r.random(),(150,112,72),0,n=5) if .02<u<.97 else 0
        if u<.96:digger(d,14,-5,-9,t,ry=2.7);digger(d,15,-5,-26,t+1,ry=2.4)
    f=wien(t,cam3(t,(t7,(13,11,21),(8,-1,-14),52),(T('Mitte'),(4,12,24),(3,0,-16),52),(t8+.1,(-3,15,28),(2,.5,-20),52)),1.,u,wr=mix(-5,-1.7,S(t,T('So entsteht'),t8)) if t>T('So entsteht') else None,extra=ex);c=ctx(f)
    glow(c,'Wohin damit?',170,W/2,275,t,T('wohin'),T('in die Mitte')-.1,YL);glow(c,'in die Mitte!',170,W/2,275,t,T('in die Mitte')-.05,T('So entsteht')+.1,YL);glow(c,'Donauinsel',195,W/2,275,t,T('die Donauinsel'),t8,GR);return f,c
SC_=((230,70,60),(250,190,50),(60,140,220),(240,240,240),(90,180,110))
def beach(d,t,n=14):
    for i in range(n):
        z=-3-i*3.4;person3(d,6.4+.4*(i%2),1.75-.35*(i%2)*.6+.3,z,SC_[i%5],1,ry=.2*(i%3))
        if i%2==0:umb(d,5.2,2.55,z-1.2,SC_[(i+2)%5])
def swim(d,t,y):
    for i in range(9):x=10.5+(i*2.9)%8;z=-4-i*3.3+.5*math.sin(t*.8+i);d.ball((x,y+.12,z),.26,(226,178,142),0,n=8);d.ball((x,y+.26,z-.03),.25,SC_[i%5],0,n=8,sy=.6)
def Iq(t):
    f=wien(t,cam3(t,(t8,(15,5.5,6),(13.5,-1,-32),52),(T('Dann ist'),(17,6.4,7),(11.5,-1,-24),54),(t9+.1,(18.5,7.5,10),(8,-.6,-14),54)),wr=-1.7,extra=lambda d,w:(gate(d,0),beach(d,t),swim(d,t,-1.7)));c=ctx(f)
    glow(c,'Wehr zu',200,W/2,275,t,T('Wehre zu')-.05 if 0 else T('Wehre'),T('Dann ist')+.1,WH);glow(c,'ruhiger Badesee',160,W/2,275,t,T('ruhiger'),t9,WAT);return f,c
def Kq(t):
    g=T('gehen die');u=S(t,g,g+1.0);wl=mix(-1.4,.9,S(t,t9+.1,g+.2));wr=mix(-1.7,-.35,S(t,g+.4,t10))
    def ex(d,w):
        gate(d,u)
        if u>.05:
            for k in range(60):z=-34+((k*7.7+t*17)%34);x=9.2+(k*3.1)%9.6;d.box(x,x+.16,wr+.03,wr+.07,z,z+1.7,(240,250,255),2,1.1)
    f=wien(t,cam3(t,(t9,(-15,7,9),(-10,-.6,-26),54),(g,(4,9,6),(10,-.8,-32),54),(t10+.1,(12,10,14),(9,-1.6,-26),56)),wl=wl,wr=wr,extra=ex,mood=STM,wcl=(70,110,130),wcr=(70,120,136));c=ctx(f);rainy(c,t,.6)
    glow(c,'Hochwasser!',180,W/2,275,t,t9+.15,g-.05,RE);glow(c,'Tore auf!',215,W/2,275,t,g+.05,t10,GR);return f,c
def Lq(t):
    z=T('zehntausend');cam=zc(t,(t10,14.2,48.0,118,0,0),(z,14.9,48.15,170,4,2),(t11+.1,15.6,48.2,240,6,3));f=pm(cam,['wie'],dark=.12);c=ctx(f);area(c,cam,AT_,WH,.05,5,.8);riv(c,cam,_l2,t,mix(12,24,S(t,t10,z)))
    for i,(lo,la) in enumerate(((13.3,49.0),(14.7,49.15),(16.2,49.0),(14.4,47.25))):storm(c,*cam(lo,la)[:2],.9*pop(t,t10+.1+i*.16),t+i,i%2)
    dotp(c,*cam(16.4,48.22)[:2],RE,t,t10+.3,22);lay(c,'Wien',90,cam(16.4,48.22)[0]+30,cam(16.4,48.22)[1]+92,t,t10+.35,t11);year(c,'September 2024',420,t,T('im September'),z-.1);v=mix(8000,10000,S(t,z-.4,z+.2));glow(c,num(round(v,-2))+' m³ pro Sekunde',140,W/2,300,t,z-.05,t11,WAT);return f,c
_l2=[p for p in G_['donau_l'] if 12.4<p[0]<17.3]
def Mq(t):
    f=wien(t,cam3(t,(t11,(-14,8,16),(-6,-1,-24),56),(t12+.1,(-4,14,26),(1,-1,-22),56)),wl=.75,wr=-.35,mood=STM,extra=lambda d,w:gate(d,1),wcl=(70,110,130),wcr=(70,120,136));c=ctx(f);rainy(c,t,.4);glow(c,'im Bett geblieben',150,W/2,275,t,T('blieb'),t12,GR);return f,c
def Nq(t):
    e=T('Auf genau');f=wien(t,cam3(t,(t12,(12,4.8,5),(5.6,1.7,-8),50),(e,(16,7,9),(4,1.4,-12),52),(size.DUR,(10,25,34),(1,-1.5,-20),52)),extra=lambda d,w:(beach(d,t),swim(d,t,-1.7),gate(d,0)));c=ctx(f)
    glow(c,'Sommer in Wien',155,W/2,275,t,T('Sommer'),e-.05,YL);label(c,'Donau',*G3.pt(-20,.0,-14)[:2],t,T('ihre Stadt')+.2,99,72);label(c,'Neue Donau',*G3.pt(14.6,-1.5,-1)[:2],t,T('ihre Stadt')+.35,99,60);return f,c
CUT=[t1,t2,t3,t4,t5,T('mehr als fünf')-.25,t6,t7,t8,t9,t10,t11,t12];SCN=[A,Bq,Cq,Dq,Eq,E2,Fq,Gq,Hq,Iq,Kq,Lq,Mq,Nq]
BIG=['Ausgebaggert!','gab es nicht!','viel schlimmer','14.000 m³','Tore auf!','Donauinsel'];WATER=[(0,t1),(t3,t6),(t9,t12)];SWELL=[(t1,t1+1.3),(T('Tore'),T('Tore')+1.2)];STOP_=t6-.45;DARK=[(t3,t6-.5)];HOT=[(t9,t11)];FX_=[['rumble',t3+.3,5.8,.25],['rumble',t6+2.6,6.,.16],['rumble',t9+.4,4.2,.25],['hiss',t3,6.2,.05],['hiss',t9,4.6,.05]]
