import size;size.tall(68.1)
from gx import *
T=lambda s,n=0,e=0:at(1,s,n,e)
SOIL=(188,170,136);GRASS=(116,152,74);STONE=(206,198,180);DYE=(60,235,90);BLUE=(26,112,190)
XB_,XE=-9.,7.                                            # the water starts to sink at XB_, all gone at XE
wl=lambda x:-.45-1.05*S(x,XB_,XE)                       # water level
CR=[[(-6,-1.4),(-6.6,-5),(-5.2,-9),(-6.4,-14),(-4.5,-20)],[(-2.5,-1.4),(-1.6,-6),(-3,-10),(-1.2,-15),(-.6,-21)],[(1.2,-1.4),(2,-4.5),(.8,-8.5),(2.6,-13),(3.2,-22)],[(4.6,-1.4),(4,-6),(5.8,-10.5),(5,-16),(6.4,-23)],[(-6.2,-7),(-3,-9.8)],[(2.4,-12.6),(5.4,-14)],[(-1.4,-14.6),(2.8,-17.5)]]
CV=[(-9,-19.2),(-4.5,-20.6),(.0,-21.6),(5,-23.2),(12,-24.4),(26,-27.5),(48,-31)]
HO=[((*a,*b),.36 if i<4 else .24,0) for i,L in enumerate(CR) for a,b in zip(L,L[1:])]+[((*a,*b),1.7,0) for a,b in zip(CV,CV[1:])]
E0=M3();E0.quad((-70,-50,0),(70,-50,0),(70,-1.5,0),(-70,-1.5,0),SOIL,1,1.5)
E0.quad((-70,-50,-3.4),(70,-50,-3.4),(70,-1.6,-3.4),(-70,-1.6,-3.4),(92,78,60),4,1.2)          # wall behind the cracks
E0.quad((-70,-1.5,0),(70,-1.5,0),(70,-1.5,-13),(-70,-1.5,-13),STONE,4,.5);E0.quad((-70,-1.5,-13),(70,-1.5,-13),(70,0,-16),(-70,0,-16),(150,150,96),4,1.);E0.quad((-70,0,-16),(70,0,-16),(70,0,-140),(-70,0,-140),GRASS,4,2.2)
_r=np.random.default_rng(3)
for i in range(420):
    x=-3+50*_r.random()**1.1;z=-.3-12.5*_r.random();q=.12+.42*_r.random()**2;E0.ball((x,-1.45,z),q,(lambda k:tuple(int(v*k) for v in (214,206,190)))(.70+.34*_r.random()),0,n=7,sy=.6)
for i in range(70):x=-66+132*_r.random();z=-19-46*_r.random();(fir if i%3 else tr3)(E0,x,z,5+4*_r.random(),i)
for i in range(9):house(E0,-30+i*8.5+2*_r.random(),-27-9*_r.random(),.2*_r.random(),1.1,i)
G3.keep('ufer',E0)
def water3(w,g=lambda x:0.,x0=-70.):
    X=np.r_[np.linspace(x0,XB_-.1,14),np.linspace(XB_,XE,18)]
    for a,b in zip(X,X[1:]):
        c_=tuple(int(mix(p,q,g((a+b)/2))) for p,q in zip(BLUE,DYE));A_,B_=wl(a),wl(b);w.quad((a,A_,-.02),(b,B_,-.02),(b,B_,-13.6),(a,A_,-13.6),c_,5,1.4)
        if A_>-1.46:w.quad((a,-1.5,.01),(b,-1.5,.01),(b,B_,.01),(a,A_,.01),tuple(int(v*.8) for v in c_),5,1.)
def seep(m,t,g=0.,n=9,on=1.):                            # water running down the cracks and along the cave
    c_=tuple(int(mix(p,q,g)) for p,q in zip((70,170,240),DYE))
    for i,L in enumerate(CR):
        P3=[(*p,-.9) for p in L];poly3(m,P3,.36 if i<4 else .22,c_,2,.55,n=8)
        for k in range(n if i<4 else 4):u=((t*.42+k/n+i*.13)%1);p=along(P3,u);m.ball((p[0],p[1],-.5),.12,(225,244,255) if g<.5 else (210,255,214),2,1.25,n=6)
    P3=[(x,y-.75,-1.2) for x,y in CV]
    for a,b in zip(P3,P3[1:]):m.quad((a[0],a[1]-1,-.3),(b[0],b[1]-1,-.3),(b[0],b[1],-.3),(a[0],a[1],-.3),c_,2,.55);m.quad((a[0],a[1],-.3),(b[0],b[1],-.3),(b[0],b[1],-3),(a[0],a[1],-3),c_,2,.72)
    for k in range(26):p=along(P3,(t*.16+k/26)%1);m.ball((p[0],p[1]+.03,-.35-.08*(k%5)),.2,(230,246,255) if g<.5 else (216,255,220),2,1.2,n=6,sy=.4)
def flowm(m,t,g=0):                                      # light streaks that show the current
    for k in range(34):
        x=((k*7.9+t*7.5)%68)-60
        if x<XE-3:z=-1.-((k*3.7)%11.4);m.box(x,x+1.5,wl(x)+.02,wl(x)+.05,z,z+.12,(235,248,255),2,1.05)
def river(t,cam,g=0.,gf=lambda x:0.,extra=None,sr=60,**k):
    d=M3();w=M3();seep(d,t,g);flowm(d,t);water3(w,gf)
    if extra:extra(d)
    e,a,f=cam;return G3.draw(['ufer'],[d],e,a,fv=f,holes=HO,water=w,srange=sr,t=t,sat=(0,0,-8),lights=[((x,y+.6,1.6),(.55,.75,1.) if g<.5 else (.4,1.,.5),9) for x,y in((-3,-9),(3,-13),(-2,-20),(8,-22.5),(16,-25))],**{**dict(fog=(70,190)),**k})
# ---- profile: high Danube on the left, deep spring on the right
hy=lambda x:17.5*(1-S(x,2,33))+1.4*math.sin(x*.32)*S(x,-14,-8)*(1-S(x,24,30))
PF=[(-22,14.6),(-20,9.5),(-13,6.5),(-5,3.),(4,.5),(13,-3.2),(22,-5.2),(29,-5.6),(34,-3.6),(36.5,-1.2)]
P0=M3();_X=np.linspace(-60,60,150)
for a,b in zip(_X,_X[1:]):
    ha,hb=hy(a),hy(b)
    if -27<a<-17:ha=hb=15.7
    if 34<a<41:ha=hb=-1.6
    P0.quad((a,-150,0),(b,-150,0),(b,hb,0),(a,ha,0),SOIL,1,1.8);P0.quad((a,ha,0),(b,hb,0),(b,hb,-14),(a,ha,-14),GRASS if not(-27<a<-17 or 34<a<41) else STONE,4,1.4);P0.quad((a,hy(a),-14),(b,hy(b),-14),(b,hy(b)+2.,-90),(a,hy(a)+2.,-90),GRASS,4,2.4)
for i in range(120):
    x=-58+116*_r.random();z=-4-60*_r.random()
    if not(-28<x<-16 and z>-15) and not(32<x<43 and z>-15):(fir if i%3 else tr3)(P0,x,z,3.4+2.6*_r.random(),i,y=hy(x)+max(0,(-14-z)/76*2.))
for i in range(6):house(P0,44+i*4.6,-9-5*(i%2),.1*i,.62,i,y=hy(46));house(P0,-54+i*4.4,-10-5*(i%2),.1*i,.62,i,y=hy(-50))
G3.keep('prof',P0);HP=[((*a,*b),1.0,0) for a,b in zip(PF,PF[1:])]
P1=M3();P1.quad((-60,-40,-3),(60,-40,-3),(60,22,-3),(-60,22,-3),(92,78,60),4,1.2)
def prof(t,cam,g,u):
    d=M3();w=M3();c_=tuple(int(mix(p,q,g)) for p,q in zip((70,170,240),DYE));P3=[(x,y,-.8) for x,y in PF]
    for i,(a,b) in enumerate(zip(P3,P3[1:])):
        if i/len(P3)<u:d.tube(a,b,.62,.62,c_,2,.62,n=8)
    for k in range(16):
        v=(t*.12+k/16)%1
        if v<u:p=along(P3,v);d.ball((p[0],p[1],-.1),.3,(230,255,234),2,1.25,n=7)
    for a,b in zip(P3,P3[1:]):d.quad((a[0],a[1]-1.6,-2.6),(b[0],b[1]-1.6,-2.6),(b[0],b[1]+1.6,-2.6),(a[0],a[1]+1.6,-2.6),(70,58,46),4,1.)
    for x0,x1,y,cc in((-27,-17,16.8,BLUE),(34,41,-.35,tuple(int(mix(p,q,g*S(u,.9,1.))) for p,q in zip(BLUE,DYE)))):w.quad((x0,y,.0),(x1,y,.0),(x1,y,-14),(x0,y,-14),cc,5,1.2);w.quad((x0,y-1.2,.02),(x1,y-1.2,.02),(x1,y,.02),(x0,y,.02),cc,5,1.)
    e,a,f=cam;return G3.draw(['prof'],[d],e,a,fv=f,holes=HP,water=w,srange=70,t=t,sat=(0,0,-10),lights=[((36.5,1,1),(.4,1.1,.5),13*S(u,.9,1.)+.01)])
# ---- map things
IM=(8.735,47.928);AT=(8.8578,47.8465);WI=(16.42,48.22)
_d=G_['donau'];_i=min(range(len(_d)),key=lambda i:math.hypot(_d[i][0]-IM[0],_d[i][1]-IM[1]));D1,D2=G_['breg'][600:]+_d[:_i+1],_d[_i:]
_t=min(range(len(D2)),key=lambda i:math.hypot(D2[i][0]-8.775,D2[i][1]-47.957));DRY,D3=D2[:_t+1],D2[_t:]
UG=smooth([IM,(8.752,47.912),(8.775,47.893),(8.80,47.878),(8.83,47.862),AT])
KB=smooth([(8.722,47.995),(8.738,47.984),(8.752,47.972),(8.762,47.962),(8.772,47.9575)]);EL=smooth([(8.735,48.045),(8.765,48.025),(8.785,48.005),(8.797,47.992),(8.806,47.983)])
_l=G_['donau_l'];_li=min(range(len(_l)),key=lambda i:abs(_l[i][0]-8.73));_wi=min(range(len(_l)),key=lambda i:abs(_l[i][0]-16.4))
RH=[list(AT),[8.9,47.79],[8.935,47.735],[9.0,47.70],[9.05,47.67]]+G_['rhein_l'][3:]
def seepmap(c,cam,t,col=DYE,u=1.,w=13):
    Q=part(PP(cam,UG),u);dash(c,Q,w,1.,col,(24,20))
t1=T('Das passiert');t2=T('Aber wo');t3=T('Unter dem');t4=T('wollte es')-1.75;t5=T('Nach sechzig');t6=T('Das ist der');t7=T('Und jetzt kommt');t8=T('Der Rhein klaut');t9=T('Und die Donau');t10=T('An solchen Tagen');END=T('Wien',0,1) if 0 else T('Wien an',0,1)
def A(t):                                                # hook
    f=river(t,cam3(t,(-.6,(-19,8.5,25),(-1.5,-3.2,-4),56),(1.6,(-11,6.4,22),(1.5,-3.4,-4),55),(t1+.1,(4,4.4,19),(6,-3.2,-5),54)));c=ctx(f);glow(c,'Wo ist die Donau?',150,W/2,262,t,-.3,2.0,YL);glow(c,'Einfach weg!',185,W/2,250,t,T('einfach weg')-.05,t1,RE);return f,c
def B2(t):                                               # the dry bed
    a=T('nur noch Steine');b=T('An rund');f=river(t,cam3(t,(a,(17,3.2,7),(25,-1.6,-9),56),(b,(21,4.2,9),(29,-1.4,-9),56),(t2+.1,(30,7.5,15),(18,-1.6,-9),58)));c=ctx(f);glow(c,'nur noch Steine',150,W/2,262,t,a+.05,b-.05,(255,214,150));glow(c,'150 Tage im Jahr',150,W/2,262,t,b+.35,t2-.05,YL);return f,c
def B_(t):                                               # where it is
    i_=T('Immendingen');cam=dive(t,i_-.75,i_+.95,(9.6,49.2),(8.757,47.938),mix(120,172,S(t,t1,i_)),4700,(0,14),(0,2-5*R(t,i_+1,t2)),1.022)
    f=pm(cam,['don']);c=ctx(f);k=1-lz(cam,900,2600)
    area(c,cam,B['BADEN-WÜRTTEMBERG'],YL,.34*k*S(t,t1+.1,t1+.7),7,k*S(t,t1+.1,t1+.7))
    lay(c,'Baden-Württemberg',74,*cam(9.2,48.5)[:2],t,t1+.3,T('Immendingen')-.2)
    riv(c,cam,D1,t,15,S(t,i_-.1,i_+.4));x,y=cam(*IM)[:2]
    s_=T('Ein paar Schritte');u=S(t,s_,s_+1.3)
    if u>0:dash(c,part(clipl(PP(cam,DRY)),u),15,1.,(236,222,190),(16,22))
    if t<s_:riv(c,cam,DRY,t,15,S(t,i_-.1,i_+.4))
    dotp(c,x,y,RE,t,i_+.05);label(c,'Immendingen',max(250,x-60),y+96,t,i_+.15,t2,62)
    return f,c
def Cq(t):                                               # question, then into the ground
    f=river(t,cam3(t,(t2,(16,6.5,20),(3,-2.6,-4),54),(t3,(10,3.4,17),(1.5,-3.5,-3),53),(t3+1.3,(3,-3.5,17),(0,-7,-1),50),(T('Da läuft'),(1.5,-9,17.5),(.2,-10.5,0),50),(t4+.1,(5,-18.5,18),(4,-20,0),52)))
    c=ctx(f);glow(c,'Wohin?',220,W/2,330,t,t2+.1,t3,YL);glow(c,'Kalkstein',190,W/2,330,t,T('Kalkstein')-.05,T('Kalkstein')+1.6,(255,226,180));glow(c,'wie im Abfluss',150,W/2,330,t,T('Abfluss')-.5,t4,WAT);return f,c
def pour(d,t):
    a=T('Er kippte')
    for j,x in enumerate((-13.5,-10.2)):
        k=S(t,a+.1+j*1.2,a+.7+j*1.2);d.join(man3(t,j,0,col=((70,66,84),(120,84,56))[j],hat=((44,40,40),(150,110,64))[j],arm=.7*k),x,0,-16.6,ry=-math.pi/2,q=1.75)
        if j==0:d.tube((x,2.0+.1*k,-15.2),(x,2.0-.9*k+1.1*(1-k)*0+.0,-14.0-.0),.42,.42,(130,84,46),n=12)
        if k>.3:
            for i in range(14):v=((t*1.6+i/14)%1);d.ball((x+.12*math.sin(i*5),1.3-2.*v*v-.2,-13.9+.8*v),.13,DYE if j==0 else (250,250,250),2,1.1,n=6)
    for i in range(18):x=-7.6+(i%6)*.95+.45*((i//6)%2);y=.0+.52*(i//6);d.ball((x,y+.3,-17.2-.6*(i%2)),.55,(238,234,224),0,n=8,sy=.6)
def Dq(t):                                               # 1877
    a=T('Er kippte');sp=lambda x:S(x,-15,-12.5)*(1-S(x,-15+max(0,t-a-.3)*7,-11+max(0,t-a-.3)*7)) if t>a+.3 else 0.
    g=S(t,a+2.6,a+4.2);f=river(t,cam3(t,(t4,(-20,5.2,2),(-11.5,.4,-16),46),(a,(-16.5,3.6,-3.5),(-11.5,.7,-16),44),(T('Salz'),(-14,4.6,.5),(-9,.2,-14.5),48),(T('Dann hieß')+.1,(-9,7.6,20),(-2,-3,-5),52),(t5+.1,(-1,-4,24),(1.5,-10,-2),56)),g,sp,lambda d:pour(d,t),sun=(.3,.8,.6));c=ctx(f)
    year(c,'1877',460,t,t4+.1,a-.05);glow(c,'10 kg Farbstoff',150,W/2,330,t,T('zehn Kilo'),T('und zwanzig')-.05,DYE);glow(c,'20 Tonnen Salz',155,W/2,330,t,T('und zwanzig')+.1,T('Dann hieß')-.05,WH);return f,c
def Eq(t):                                               # 60 hours on the map
    z=T('Zwölf');cam=zc(t,(t5,8.76,47.915,4600,10,0),(T('leuchtete'),8.80,47.885,5200,14,3),(z,8.835,47.862,5600,16,4),(z+1.,8.80,47.885,4300,8,1),(t6+.1,8.805,47.885,4500,8,-1));f=pm(cam,['don']);c=ctx(f);riv(c,cam,D1,t,13);dash(c,clipl(PP(cam,DRY)),12,.9,(236,222,190),(16,22))
    e=T('leuchtete');u=S(t,t5,e+.1);seepmap(c,cam,t,u=u);riv(c,cam,G_['aach'],t,13)
    if t>e:x,y=cam(*AT)[:2];r=C.RadialGradient(x,y,0,x,y,210);q=pop(t,e)*(.8+.2*math.sin(t*7));r.add_color_stop_rgba(0,.3,1,.45,.85*q);r.add_color_stop_rgba(1,.3,1,.4,0);c.set_source(r);c.arc(x,y,210,0,7);c.fill();Q=clipl(PP(cam,G_['aach']));gline(c,part(Q,S(t,e,e+1.2)),DYE,16)
    dotp(c,*cam(*IM)[:2],RE,t,t5-1);dotp(c,*cam(*AT)[:2],(30,170,70),t,e)
    if t<e+1.3:v=60*S(t,t5-.2,T('Stunden')-.05);glow(c,f'{int(round(max(v,40)))} Stunden',175,W/2,330,t,t5,e+1.2,YL)
    dim(c,cam(*IM),cam(*AT),S(t,z-.05,z+.6),YL) if t>z-.05 else 0;glow(c,'12 km',210,W/2,330,t,z+.05,t6,YL);return f,c
def Fq(t):                                               # the height difference
    h=T('hundertfünfundsiebzig');f=prof(t,cam3(t,(t6,(33,8,34),(36,-.5,-4),46),(T('Er liegt'),(24,13,62),(24,3,-3),52),(h+.4,(9,15,108),(7.5,9.5,-2),58),(t7+.1,(6,12,109),(7.5,9.,-2),58)),1.,1.);c=ctx(f)
    lay(c,'Aachtopf',92,*G3.pt(37.5,5.,-6)[:2],t,t6+.3,h-.3);x0,y0=G3.pt(-22,16.8,0)[:2];x1,y1=G3.pt(37.5,-.3,0)[:2]
    if t>h-.3:
        u=S(t,h-.3,h+.3);X=mix(x0,x1,.80);dash(c,[(x0,y0),(mix(x0,X+40,u),y0)],6,1.,WH,(18,16));dim(c,(X,y0),(X,y1),S(t,h,h+.6),YL);label(c,'Donau',x0+8,y0-120,t,h-.2,t7,62);label(c,'Aachtopf',min(x1,W-190),y1+150,t,h-.2,t7,62);glow(c,'175 m tiefer',165,W/2,330,t,h+.1,t7,YL)
    return f,c
def Gq(t):                                               # two seas
    n1=T('nicht ins');n2=T('Es fließt in den');n3=T('dann in den');n4=T('am Ende');cam=zc(t,(t7,9.4,47.9,260,0,0),(T('Von hier'),13.,47.4,70,0,0),(n1+.5,19.4,46.8,45,0,1),(n2,18.6,47.0,47,0,1)) if t<n2-.05 else dive(t,n2-.05,n2+.8,(18.6,47.0),(8.98,47.74),47,820,(0,5),(1,0)) if t<n3+.1 else zc(t,(n3+.1,8.98,47.74,820,5,0),(n3+.75,8.5,48.6,240,2,-1),(n4+.2,7.6,50.2,100,0,-1),(t8+.1,7.4,50.4,95,0,-2));f=pm(cam,['don']);c=ctx(f)
    k=1-lz(cam,120,400)
    if t<n2+.4:
        u=S(t,T('Von hier')-.6,n1+.35);Q=PP(cam,_l[_li:]);riv(c,cam,_l[_li:],t,11,.95*k*(1 if u<1 else 1),max(.02,u));x,y=cam(29.6,45.05)[:2];cross(c,x-10,y,74,pop(t,n1+.1));lay(c,'Schwarzes Meer',62,W-250,y-130,t,n1+.05,n2-.05)
    if t>n2-.1:
        u=mix(0,1,S(t,n2,n4+1.0)**1.0);L=[p for p in RH];Q=PP(cam,L);n=len(L);kx=S(t,n2,n2+.7)*.012+S(t,n3-.1,n4+.9)*.988;flow(c,clipl(part(L and Q,1.),40000),t,13,.9,150,max(.004,kx))
        lay(c,'Bodensee',80,*cam(9.33,47.52)[:2],t,n2+.6,n3+.3);lay(c,'Rhein',86,*cam(9.35,50.1)[:2],t,n3+.55,t8);lay(c,'Nordsee',96,*cam(5.0,54.0)[:2],t,n4+.25,t8)
    dotp(c,*cam(*AT)[:2],(30,170,70),t,t7-1);return f,c
def Hq(t):                                               # the Rhine steals
    h=T('Heimlich');cam=zc(t,(t8,9.0,48.1,330,0,0),(h,8.85,47.93,1500,10,2),(t9+.1,8.80,47.89,4300,16,3));f=pm(cam,['don']);c=ctx(f);riv(c,cam,_l[_li-14:] if cam.z<900 else D1,t,13,.95);riv(c,cam,RH if cam.z<2500 else G_['aach'],t,13,.95) if cam.z<2500 else riv(c,cam,G_['aach'],t,13)
    a=1-lz(cam,900,1700);lay(c,'Donau',92,*cam(9.75,48.42)[:2],t,t8+.1,T('klaut')-.02);lay(c,'Rhein',92,*cam(8.28,48.5)[:2],t,t8+.15,h)
    x0,y0=cam(*IM)[:2];x1,y1=cam(*AT)[:2]
    if t<h+.6:arrow(c,(x0,y0),(mix(x0,x1,1.0),y1+40+90*a),RE,15,S(t,T('klaut')-.1,T('klaut')+.25))
    if t>h-.2:seepmap(c,cam,t,WAT,S(t,h-.2,h+.7),16);dotp(c,x0,y0,RE,t,h-.2);dotp(c,x1,y1,WAT,t,h+.4)
    glow(c,'geklaut!',210,W/2,330,t,T('klaut')+.05,h-.05,RE);glow(c,'unter der Erde',160,W/2,330,t,h+.1,t9,WAT);return f,c
def Iq(t):                                               # small streams
    b=T('aus kleinen');v=T('von vorne');cam=zc(t,(t9,8.745,47.945,5200,12,0),(v,8.775,47.968,5200,14,-2),(t10+.1,8.80,47.985,4300,10,-4));f=pm(cam,['don']);c=ctx(f);dash(c,clipl(PP(cam,DRY)),14,1.,(236,222,190),(16,22));riv(c,cam,D1,t,14)
    s0=v-.5
    for L,a in((KB,s0),(EL,s0+.5)):riv(c,cam,L,t,9,1. if t>a else 0,S(t,a,a+.7))
    riv(c,cam,D3,t,17,1. if t>v else 0,S(t,v,b+.8));dotp(c,*cam(*IM)[:2],RE,t,t9-1);glow(c,'Neustart',200,W/2,330,t,v,b+.2,WAT);label(c,'kleine Bäche',*[q+d_ for q,d_ in zip(cam(8.752,48.012)[:2],(-40,-60))],t,b,t10,58);return f,c
def Jq(t):                                               # the last line
    w=T('Wien an');s_=T('aus dem Schwarzwald');cam=zc(t,(t10,8.9,48.0,620,4,0),(s_,10.6,48.2,150,0,0),(w-.2,12.6,48.35,112,0,1),(size.DUR,12.7,48.35,104,0,2));f=pm(cam,['don','wie']);c=ctx(f);area(c,cam,B['ÖSTERREICH'],RE,.16*S(t,s_+.5,w),4,.6*S(t,s_+.5,w))
    Q=_l[:_li+1];riv(c,cam,Q,t,15);dash(c,clipl(PP(cam,_l[_li:_li+4])),13,1.,(236,222,190),(14,16));riv(c,cam,_l[_li+3:_wi+1],t,13,.55);x,y=cam(*IM)[:2];cross(c,x+6,y,52,pop(t,T('kein einziger')))
    lay(c,'Schwarzwald',72,*cam(8.55,47.35)[:2],t,s_-.05);dotp(c,*cam(*WI)[:2],RE,t,w-.1,20);lay(c,'Wien',100,cam(*WI)[0]-10,cam(*WI)[1]-92,t,w-.05);glow(c,'0 Tropfen',200,W/2,330,t,T('kein einziger')+.1,99,YL);return f,c
CUT=[t1,T('nur noch Steine'),t2,t4,t5,t6,t7,t8,t9,t10];SCN=[A,B_,B2,Cq,Dq,Eq,Fq,Gq,Hq,Iq,Jq]
BIG=['Einfach weg!','175 m tiefer','geklaut!','0 Tropfen','60 Stunden'];WATER=[(0,t1),(t2,t4),(T('Er kippte'),t5),(T('leuchtete'),t6)];SWELL=[(T('Immendingen')-1.0,T('Immendingen')+.7),(T('Es fließt in den')-.1,T('Es fließt in den')+.7)];STOP_=T('Und jetzt kommt')-.05;DARK=[(T('Unter dem'),t4)];HOT=[(t8,t10)]
