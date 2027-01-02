"""Sixteen generic objects, no logos. Each stands on z=0, about 1.6 high, faces -y."""
from lib import *
WHT='f4efe4'
def cola(g,lab=True):
    gl=mat('dff3ea',.03,trans=1.,ior=1.45);dk=mat('2a0d05',.12,coat=.6)
    P=crv([(.27,0),(.30,.04),(.30,.35),(.30,.86),(.285,1.0),(.20,1.2),(.125,1.42),(.11,1.62),(.11,1.74)],7)
    lathe(P,gl,g);lathe([(0,.03)]+[(r-.022,z) for r,z in P if .04<z<1.44]+[(0,1.44)],dk,g)
    ring(.115,.024,gl,g,(0,0,1.70))
    lathe([(0,1.72),(.137,1.72),(.137,1.76),(.118,1.82),(0,1.825)],mat('c8ccd0',.25,1.),g,flute=.05,nf=21,n=168)
    if lab:
        lathe([(.3035,.38),(.3035,.84)],mat('f2e6c8',.6,bump=.1),g,n=72);lathe([(.3045,.42),(.3045,.45)],mat('a5281b',.6),g,n=72);lathe([(.3045,.77),(.3045,.80)],mat('a5281b',.6),g,n=72)
def sport(g):
    b=emp(g,(-.28,.12,0));c=mat('ff7a12',.12,coat=.8,trans=.35);lathe(crv([(.24,0),(.27,.05),(.27,.45),(.235,.60),(.27,.75),(.27,1.02),(.16,1.2),(.14,1.25)],6),c,b)
    lathe([(.17,1.22),(.17,1.38),(.12,1.42),(.07,1.44),(.07,1.56),(0,1.57)],mat('e9ecee',.35),b,sharp=True)
    lathe([(.274,.78),(.274,.98)],mat(WHT,.5),b)
    f=emp(g,(.36,-.16,.30),(0,math.radians(-24),math.radians(28)));br=mat('7a3715',.55,bump=.9,scale=70.)
    lathe([(0 if i in(0,24) else .285*math.sin(pi*i/24)**.82,-.50+1.0*i/24) for i in range(25)],br,f,(0,0,0),(0,pi/2,0))
    for x in(-.28,.28):
        r=.285*math.sin(pi*(x+.5))**.82+.004;ring(r,.017,mat('f7f4ec',.6),f,(x,0,0),(0,pi/2,0))
    w=mat('ffffff',.6);tube([(-.15,-.03,.287),(.15,-.03,.287)],.012,w,f)
    for i in range(6):x=-.14+i*.056;tube([(x,-.085,.277),(x,0.025,.288)],.012,w,f)
def drum(par,loc,rot,s=1.):
    d=emp(par,loc,rot,s);m=mat('b5601c',.5,bump=1.,scale=22.,var=.45,coat=.15)
    lathe(crv([(0,0),(.14,.03),(.205,.16),(.18,.32),(.09,.47),(.055,.56)],6),m,d,n=40);cyl((0,0,.5),(0,0,.74),.038,mat('f3e6cf',.5),d);ball(.055,mat('f3e6cf',.5),d,(.03,0,.75));ball(.055,mat('f3e6cf',.5),d,(-.03,0,.75))
def chicken(g):
    lathe([(.36,0),(.50,.78)],mat('f6ead0',.55),g);ring(.50,.022,mat('f6ead0',.55),g,(0,0,.78));lathe([(.40,.24),(.443,.50)],mat('b23a22',.55),g,(0,-.0,0)).scale=(1.012,1.012,1)
    lathe([(0,.70),(.47,.70)],mat('8a4716',.6),g)
    for i,(x,y,a,b,z) in enumerate([(-.24,-.16,-.5,-.45,.62),(.05,-.24,-.55,.1,.60),(.27,-.08,-.3,.6,.62),(-.12,.14,.2,-.35,.70),(.14,.14,.25,.35,.72),(-.3,.1,.1,-.75,.62)]):drum(g,(x,y,z),(a,b,i),1.02)
def crayon(g):
    bx=mat('e9b21c',.5);C=['d2232a','f28a1c','f7d51d','2f9e44','1c6fd0','6a35a8']
    P=[(-.46,-.17),(.46,-.17),(.46,.17),(-.46,.17)]
    box((0,-.19,.36),(.98,.03,.72),bx,g,.006);box((0,.19,.46),(.98,.03,.92),bx,g,.006)
    for x in(-.475,.475):box((x,0,.40),(.03,.38,.80),bx,g,.006)
    box((0,-.207,.37),(.80,.008,.34),mat('1d7a46',.5),g,.003)
    for r in(0,1):
        for i,c in enumerate(C):
            x=-.375+i*.15;y=-.085+r*.17;z=.02+.17*r+(.05 if i%2 else 0);m=mat(C[(i+r*3)%6],.5,sss=.15);p=mat(C[(i+r*3)%6],.75)
            lathe([(.066,z),(.066,z+.86)],p,g,(x,y,0),n=24);lathe([(.060,z+.86),(.060,z+.93),(.052,z+.935),(.022,z+1.07),(.018,z+1.075),(0,z+1.075)],m,g,(x,y,0),n=24,sharp=True);ring(.0665,.006,mat('1b1b1b',.6),g,(x,y,z+.80))
    k=emp(g,(.0,-.34,.07),(0,pi/2,math.radians(6)));lathe([(.066,-.5),(.066,.36)],mat('1c6fd0',.75),k,n=24);lathe([(.06,.36),(.06,.43),(.052,.435),(.022,.57),(0,.575)],mat('1c6fd0',.45,sss=.1),k,n=24,sharp=True)
def jello(g,wob=0.):
    lathe([(0,0),(.40,0),(.72,.06),(.74,.085),(.70,.09),(.40,.045),(0,.045)],mat(WHT,.15,coat=.8),g,n=72)
    j=emp(g,(0,0,.06));r=mat('f01828',.04,trans=.82,ior=1.34,coat=.5)
    P=crv([(.56,0),(.575,.08),(.52,.34),(.43,.52),(.40,.60),(.36,.76),(.24,.84),(0,.85)],6);P[-1]=(0,.85);o=lathe(P,r,j,n=144,flute=.075,nf=12);lathe([(0,.02)]+[(q*.55,z*.82+.02) for q,z in P[:-1]]+[(0,.72)],mat('b90a18',.5,emit=.25),j,n=72,flute=.07,nf=12)
    ball(.17,mat('fffaf0',.5,sss=.3),j,(0,0,.91),(1,1,.72));ball(.10,mat('fffaf0',.5,sss=.3),j,(0,0,1.02));ball(.085,mat('c4101d',.1,coat=1.),j,(0,0,1.14))
    return j
def flakes(g):
    lathe(crv([(.26,0),(.28,.05),(.50,.28),(.62,.55),(.64,.60),(.60,.59),(.48,.30),(.25,.10)],6)+[(0,.09)],mat('2f6fc2',.12,coat=1.),g,n=72)
    lathe([(0,.47),(0,.50),(.575,.505)],mat('fffdf6',.3),g,n=60)
    R=random.Random(4);ms=[mat(c,.6,bump=.8,scale=14.,var=.25) for c in('e39a2b','d98a1e','eeb04a')]
    for i in range(85):
        a=R.random()*2*pi;q=.54*math.sqrt(R.random());z=.52+.17*(1-(q/.56)**2)*R.random();s=R.uniform(.07,.12);V=[];n=9
        for k in range(n):t=2*pi*k/n;e=s*R.uniform(.72,1.15);V.append((e*math.cos(t),e*math.sin(t)*.8,.35*s*math.cos(2*t+i)))
        V.append((0,0,-.25*s));o=mesh(V,[(k,(k+1)%n,n) for k in range(n)],ms[i%3],g,(q*math.cos(a),q*math.sin(a),z),(R.uniform(-.6,.6),R.uniform(-.6,.6),a),smooth=True);w=o.modifiers.new('t','SOLIDIFY');w.thickness=.014
    sp=emp(g,(.42,-.12,.62),(0,math.radians(-52),math.radians(-35)));st=mat('d8dbe0',.15,1.);tube([(-.1,0,0),(.7,0,.02)],.022,st,sp)
def moto(g):
    k=emp(g,(0,0,0),(0,0,math.radians(-22)),1.12);bk=mat('16171a',.35,coat=.6);ty=mat('17171a',.75,bump=.5);ch=mat('d5d9de',.10,1.);rd=mat('a8231c',.18,coat=1.)
    for x in(-.60,.62):
        ring(.305,.068,ty,k,(x,0,.37),(pi/2,0,0));ring(.245,.018,ch,k,(x,0,.37),(pi/2,0,0));cyl((x,-.075,.37),(x,.075,.37),.05,ch,k)
        for i in range(14):a=2*pi*i/14;s=.03*(-1)**i;tube([(x+.03*math.cos(a),s,.37+.03*math.sin(a)),(x+.245*math.cos(a+.25),0,.37+.245*math.sin(a+.25))],.005,ch,k)
        A=[(x+.40*math.cos(a),0,.37+.40*math.sin(a)) for a in [math.radians(q) for q in(range(20,171,10) if x>0 else range(10,181,10))]]
        for y in(-.05,0,.05):tube([(p[0],y,p[2]) for p in A],.030,rd,k)
    for y in(-.085,.085):tube([(.62,y,.37),(.40,y,1.00)],.026,ch,k)
    tube([(.40,0,1.0),(.05,0,.90),(-.28,0,.72),(-.60,.06,.37),(-.10,0,.26),(.22,0,.27),(.40,0,.92)],.027,bk,k)
    ball(.20,rd,k,(.12,0,.90),(1.45,.72,.78));cyl((.12,0,1.03),(.12,0,1.07),.045,ch,k)
    ball(.20,mat('3a2012',.5,bump=.3),k,(-.33,0,.83),(1.25,.85,.36))
    for a,x in((-.38,-.02),(.38,.10)):
        for i in range(8):
            u=.06+i*.036;cyl((x+math.sin(a)*u,-.0,.42+math.cos(a)*u),(x+math.sin(a)*(u+.018),0,.42+math.cos(a)*(u+.018)),.105,mat('b9bec4',.25,1.),k,n=28)
    cyl((.04,-.11,.37),(.04,.11,.37),.16,ch,k);cyl((-.22,-.09,.38),(-.22,.09,.38),.11,ch,k)
    for z in(0,.07):tube([(.08,-.12,.50-z),(.0,-.16,.34-z*.6),(-.25,-.16,.28-z*.6),(-.85,-.16,.30-z*.6)],.033,ch,k)
    tube([(.18,-.36,1.14),(.34,-.24,1.16),(.40,-.08,1.08),(.40,.08,1.08),(.34,.24,1.16),(.18,.36,1.14)],.020,ch,k)
    for s in(-1,1):tube([(.18,s*.36,1.14),(.07,s*.40,1.12)],.032,bk,k)
    cyl((.42,0,.96),(.55,0,.945),.085,ch,k,.105);ball(.095,mat('fff3c8',.1,emit=2.5),k,(.55,0,.945),(.3,1,1))
def tin(g):
    t=mat('cfd3d6',.22,1.);P=lambda w,d,r:[(sx*(w-r)+r*math.cos(a),sy*(d-r)+r*math.sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)) for a in[a0+i*pi/2/8 for i in range(9)]]
    shape(P(.50,.30,.13),.46,t,g,(-.16,.10,.50));shape(P(.505,.305,.13),.33,mat('d9a423',.4,coat=.4),g,(-.16,.10,.50));shape(P(.51,.31,.13),.13,mat('8c1f17',.4,coat=.4),g,(-.16,.10,.50))
    for z in(.04,.96):tube([(x,y,0) for x,y in P(.505,.305,.13)],.022,t,g,True,loc=(-.16,.10,z))
    shape(P(.44,.24,.1),.004,t,g,(-.16,.10,.967));ring(.10,.014,t,g,(-.06,.05,1.0),(.25,0,0));cyl((-.20,.1,.965),(-.20,.1,.985),.03,t,g)
    pk=mat('e58f86',.38,sss=.35,bump=.35,scale=26.,var=.16,coat=.35)
    for i,(x,a) in enumerate([(.34,0),(.46,.16),(.60,.32)]):shape(P(.27,.20,.08),.045,pk,g,(x+.06,-.38,.215+.0*i),(pi/2-.0,a*.9,-pi/2+.35),.012)
def pitcher(g):
    gl=mat('eefaff',.02,trans=1.);rd=mat('e5102a',.06,trans=.55,coat=.4,emit=.12);P=crv([(.33,0),(.36,.05),(.46,.35),(.45,.62),(.34,.92),(.33,1.08),(.38,1.22)],7)
    lathe(P+[(r-.03,z) for r,z in P[::-1] if z>.08]+[(0,.07)],gl,g,n=72)
    lathe([(0,.085)]+[(r-.034,z) for r,z in P if .09<z<.90]+[(0,.90)],rd,g,n=72)
    tube([(.36,0,1.06),(.56,0,1.07),(.70,0,.92),(.70,0,.60),(.60,0,.40),(.44,0,.36)],.042,gl,g,res=10,rot=(0,0,-.5))
    ic=mat('f0fbff',.05,trans=.85,ior=1.31);R=random.Random(2)
    for i in range(6):a=i*1.05;box((.17*math.cos(a),.17*math.sin(a),.92+.04*(i%2)),(.15,.15,.15),ic,g,.025,(R.random(),R.random(),a))
    for s in(1,):
        l=emp(g,(-.30,-.06,1.22),(1.2,.2,.3));cyl((0,0,-.018),(0,0,.018),.16,mat('f6c81e',.5),l);cyl((0,0,-.02),(0,0,.02),.135,mat('fdf0a8',.4,sss=.2),l)
def pizza(g):
    k=emp(g,(0,.05,.70),(math.radians(62),0,0));pan=mat('3b3d42',.35,1.)
    lathe([(0,-.05),(.74,-.05),(.80,.03),(.77,.03),(.72,-.02),(0,-.02)],pan,k,n=72)
    def sect(r,a0,a1,z0,z1,m,bv=.02,n=40):
        P=[(0,0)]+[(r*math.cos(a0+(a1-a0)*i/n),r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)];return shape(P,(z1-z0)/2,m,k,(0,0,(z0+z1)/2),bev=bv)
    a0,a1=math.radians(-60),math.radians(-60-315);ch=mat('f3c04a',.35,bump=1.,scale=7.,var=.35,coat=.4)
    sect(.70,a0,a1,0,.03,mat('d1842f',.7,bump=.6,scale=12.,var=.3));sect(.62,a0,a1,.03,.062,ch)
    tube([(.67*math.cos(a0+(a1-a0)*i/50),.67*math.sin(a0+(a1-a0)*i/50),.045) for i in range(51)],.062,mat('c97a28',.7,bump=.8,scale=10.,var=.4),k,res=10)
    R=random.Random(5);pp=mat('a82318',.4,bump=.4,var=.25,coat=.4)
    for r,n in((.14,2),(.34,6),(.52,9)):
        for i in range(n):
            a=math.radians(-75)-math.radians(295)*(i+.5)/n;cyl((r*math.cos(a),r*math.sin(a),.07),(r*math.cos(a),r*math.sin(a),.092),.073,pp,k,n=28)
    gr=mat('3f8b2d',.5)
    for i in range(16):a=math.radians(-72)-math.radians(300)*R.random();r=.58*math.sqrt(R.random());box((r*math.cos(a),r*math.sin(a),.085),(.07,.02,.014),gr,k,.005,(0,0,R.random()*6))
    s=emp(k,(.04,-.13,.06));am=math.radians(-37.5)
    P=[(0,0)]+[(.70*math.cos(am-.36+.72*i/10),.70*math.sin(am-.36+.72*i/10)) for i in range(11)]
    shape(P,.015,mat('d1842f',.7,bump=.6,scale=12.,var=.3),s,(0,0,.03),bev=.01);shape([(x*.9,y*.9) for x,y in P],.014,ch,s,(0,0,.06),bev=.01);tube([(x*.96,y*.96,.05) for x,y in P[1:]],.058,mat('c97a28',.7,bump=.8,scale=10.,var=.4),s,res=10)
    for r,d in((.28,0),(.48,.17),(.48,-.17)):cyl((r*math.cos(am+d),r*math.sin(am+d),.075),(r*math.cos(am+d),r*math.sin(am+d),.097),.068,pp,s,n=28)
def cart(g):
    k=emp(g,(0,0,0),(0,0,math.radians(-28)),1.05);c=mat('c9cfd6',.16,1.);b=mat('1f63c8',.35,coat=.5)
    T=[(-.50,-.33,1.05),(.55,-.25,.98),(.55,.25,.98),(-.50,.33,1.05)];B=[(-.38,-.24,.58),(.45,-.18,.62),(.45,.18,.62),(-.38,.24,.58)];L=lambda p,q,u:tuple(a+(b-a)*u for a,b in zip(p,q))
    tube(T,.021,c,k,True);tube(B,.017,c,k,True)
    for i in range(4):
        p,q,r,s=T[i],T[(i+1)%4],B[i],B[(i+1)%4];n=11 if i%2==0 else 7
        for j in range(n+1):tube([L(p,q,j/n),L(r,s,j/n)],.0075,c,k)
        for j in(1,2,3):tube([L(p,r,j/4),L(q,s,j/4)],.0075,c,k)
    for j in range(1,9):tube([L(B[0],B[1],j/9),L(B[3],B[2],j/9)],.0075,c,k)
    for y in(-.21,.21):tube([(-.38,y,.58),(-.42,y,.22),(.50,y*.9,.17)],.019,c,k);tube([(.42,y*.8,.62),(-.40,y,.40)],.014,c,k)
    for x,y in((-.42,-.22),(-.42,.22),(.50,-.19),(.50,.19)):cyl((x,y-.022,.085),(x,y+.022,.085),.085,mat('222428',.6),k);tube([(x,y,.09),(x,y,.21)],.016,c,k)
    for y in(-.33,.33):tube([(-.50,y,1.05),(-.62,y,1.13)],.02,c,k)
    tube([(-.62,-.35,1.13),(-.62,.35,1.13)],.034,b,k)
    box((-.12,.02,.84),(.30,.24,.46),mat('d8402c',.5),k,.01,(0,.05,.2));box((.22,-.03,.80),(.22,.26,.34),mat('f0b429',.5),k,.01,(0,0,-.15));lathe([(.085,.62),(.085,1.0),(.04,1.1),(.04,1.16),(0,1.16)],mat('3aa25a',.3,coat=.6),k,(.40,.02,0))
def soda(g):
    gl=mat('f2fbff',.02,trans=1.);P=crv([(.27,0),(.28,.03),(.09,.10),(.085,.18),(.20,.30),(.25,.60),(.30,1.0),(.36,1.22)],7)
    lathe(P+[(r-.02,z) for r,z in P[::-1] if z>.30]+[(0,.29)],gl,g,n=72);lathe([(0,.305)]+[(r-.024,z) for r,z in P if .31<z<1.06]+[(0,1.06)],mat('4a0d0c',.08,trans=.25,coat=.6),g,n=72)
    f=mat('f0d9b5',.6,sss=.3,bump=.8,scale=34.);lathe([(0,1.04),(.295,1.04),(.335,1.18),(.33,1.27),(.22,1.36),(0,1.39)],f,g,n=60);ball(.19,mat('fff6e6',.5,sss=.3),g,(-.04,.02,1.42))
    cyl((.06,0,.9),(.26,.06,1.86),.030,mat('d9302a',.4),g)
    for u in range(5):cyl((.06+.2*(.62+u*.08),.06*(.62+u*.08),.9+.96*(.62+u*.08)),(.06+.2*(.655+u*.08),.06*(.655+u*.08),.9+.96*(.655+u*.08)),.0315,mat('ffffff',.4),g)
    ball(.085,mat('c4101d',.1,coat=1.),g,(-.10,-.06,1.62))
def computer(g,on=1.):
    be=mat('d9cfb4',.55,bump=.15,scale=60.);dk=mat('2b2a28',.5)
    box((0,.10,.20),(1.22,.72,.40),mat('3d6ea8',.4,coat=.3),g,.03);box((0,-.267,.20),(1.14,.02,.34),mat('1e2126',.45),g,.008)
    for r,y in((0,.29),(1,.13)):
        for i in range(12):
            x=-.48+i*.087;cyl((x,-.28,y-.05),(x,-.32,y-.03),.010,mat('e6e9ec',.2,1.),g,n=12);ball(.014,mat('ff2a1c',.3,emit=(7. if (i*7+r*3)%5<3 else .1)),g,(x,-.28,y+.02))
    box((0,.14,.84),(.98,.62,.84),be,g,.07);box((0,-.175,.88),(.80,.03,.62),dk,g,.05)
    V=[];n=10
    for i in range(n+1):
        for j in range(n+1):u,v=i/n*2-1,j/n*2-1;V.append((.345*u,-.195-.03*(1-u*u)*(1-v*v),.88+.255*v))
    mesh(V,[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)],mat('06180c',.35,emit=.6),g,smooth=True)
    G=mat('4dff86',.4,emit=5.*on)
    for z,s in((1.02,'MEMORY 4K'),(.91,'READY'),(.80,'> RUN')):words(s,.088,G,g,(-.28,-.2285,z-.03),(pi/2,0,0),.0005,'Inter-ExtraBold.otf','LEFT',0.)
    box((.06,-.229,.80),(.045,.003,.07),G,g,.001)
def chips(g):
    lathe(crv([(.42,0),(.45,.04),(.60,.24),(.66,.34)],6)+[(.62,.34),(.55,.22),(0,.10)],mat('b8452c',.6,bump=.3),g,n=64)
    R=random.Random(11);ms=[mat(c,.6,bump=1.,scale=40.,var=.3) for c in('ef8a1d','f59d2a','e67a12')]
    def chip(x,y,z,s,rot,m):
        V=[];F=[];n=8;I={}
        for i in range(n+1):
            for j in range(n+1-i):
                a=i/n;b=j/n;px=(a-b)*.5*s;py=(1-a-b)*.87*s-.29*s;I[i,j]=len(V);V.append((px,py,.10*s*math.sin(px/s*4.5)+.05*s*math.cos(py/s*5)))
        for i in range(n):
            for j in range(n-i):
                F.append((I[i,j],I[i+1,j],I[i,j+1]))
                if i+j<n-1:F.append((I[i+1,j],I[i+1,j+1],I[i,j+1]))
        o=mesh(V,F,m,g,(x,y,z),rot,smooth=True);q=o.modifiers.new('t','SOLIDIFY');q.thickness=.022
    for i in range(34):
        a=R.random()*2*pi;r=.46*math.sqrt(R.random());chip(r*math.cos(a),r*math.sin(a),.28+.42*(1-(r/.5)**2)*R.random()+.05,R.uniform(.36,.44),(R.uniform(-1,1),R.uniform(-1,1),a),ms[i%3])
    for x,a,t in((-.24,1.25,.3),(.05,1.45,-.15),(.30,1.2,-.45)):chip(x,-.06,.82,.50,(a,t,0),ms[1])
def jeans(g):
    dn=mat('34527f',.95,bump=1.2,scale=90.,var=.28);st=mat('e39a35',.6);cu=mat('d07a3c',.22,1.)
    P=[(-.36,1.66),(.36,1.66),(.45,1.22),(.44,.85),(.40,.45),(.43,.02),(.13,.02),(.11,.45),(.085,.80),(0,1.06),(-.085,.80),(-.11,.45),(-.13,.02),(-.43,.02),(-.40,.45),(-.44,.85),(-.45,1.22)]
    Q=[]
    for i,p in enumerate(P):
        q=P[(i+1)%len(P)]
        for k in range(4):Q.append((p[0]+(q[0]-p[0])*k/4,p[1]+(q[1]-p[1])*k/4))
    k=emp(g,(0,.06,0),(math.radians(-7),0,0));shape(Q,.035,dn,k,(0,0,0),(pi/2,0,0),.085)
    f=lambda L,r=.008:tube([(x,-.125,z) for x,z in L],r,st,k)
    box((0,0,1.67),(.86,.27,.13),dn,k,.03);tube([(-.42,-.139,1.625),(.42,-.139,1.625)],.008,st,k);tube([(-.42,-.139,1.715),(.42,-.139,1.715)],.008,st,k)
    f([(0,1.55),(0,1.05)]);f([(.075,1.55),(.075,1.22),(.0,1.10)])
    for s in(-1,1):
        f([(s*.15,1.55),(s*.17,1.42),(s*.27,1.34),(s*.43,1.32)]);f([(s*.43,1.2),(s*.42,.85),(s*.385,.45),(s*.41,.05)],.007);f([(s*.13,.09),(s*.43,.09)],.007)
        for x,z in((s*.155,1.50),(s*.40,1.335),(s*.30,1.35)):cyl((x,-.118,z),(x,-.142,z),.026,cu,k,n=20);ball(.013,cu,k,(x,-.143,z))
        box((s*.28,-.142,1.67),(.05,.02,.17),dn,k,.008)
    cyl((0,-.13,1.67),(0,-.165,1.67),.045,cu,k,n=24)
def waffle(g,lift=1.,op=1.):
    ir=mat('2c2e33',.32,1.);ch=mat('cfd4d9',.14,1.);w=mat('dfa24a',.6,bump=.5,var=.2)
    lathe([(0,0),(.50,0),(.60,.05),(.62,.17),(.57,.19),(0,.19)],ch,g,n=64);lathe([(0,.19),(.53,.19),(.53,.215),(0,.215)],ir,g,n=64)
    def grid(par,R,z,h,m,s=.125,w_=.045):
        for i in range(-4,5):
            for j in range(-4,5):
                x,y=i*s,j*s
                if x*x+y*y<(R-.05)**2:box((x,y,z+h/2),(s-w_,s-w_,h),m,par,.008)
    grid(g,.53,.215,.05,ir);L=emp(g,(0,.60,.24),(math.radians(-106*op),0,0));
    l2=emp(L,(0,-.60,0),(0,0,0));lathe([(0,-.0),(.53,0),(.57,0),(.62,.03),(.60,.15),(.50,.20),(0,.21)],ch,l2,n=64);grid(l2,.53,-.05,.05,ir)
    cyl((-.12,.62,.2),(.12,.62,.2),.05,ch,g);cyl((0,-.58,.13),(0,-.80,.13),.045,mat('5a3217',.5,coat=.5),g)
    s=emp(g,(0,-.10,.28+.56*lift),(math.radians(68*lift),0,0),max(.01,min(1,.35+.65*lift) if lift>0 else .01));g['lid']=L.name;g['sole']=s.name
    P=crv([(.02,-.66),(.17,-.60),(.20,-.40),(.145,-.10),(.17,.15),(.235,.40),(.20,.62),(.05,.74),(-.10,.70),(-.21,.50),(-.215,.25),(-.15,-.05),(-.17,-.40),(-.13,-.60),(.02,-.66)],6)[:-1]
    shape(P,.035,mat('e8541f',.5,coat=.2),s,bev=.012)
    def inside(x,y):
        c=False;n=len(P);j=n-1
        for i in range(n):
            if (P[i][1]>y)!=(P[j][1]>y) and x<(P[j][0]-P[i][0])*(y-P[i][1])/(P[j][1]-P[i][1])+P[i][0]:c=not c
            j=i
        return c
    for i in range(-3,4):
        for j in range(-8,9):
            x,y=i*.088,j*.088
            if all(inside(x+a,y+b) for a in(-.038,.038) for b in(-.038,.038)):box((x,y,.075),(.058,.058,.07),mat('e8541f',.5,coat=.2),s,.01)
B=[cola,sport,chicken,crayon,jello,flakes,moto,tin,pitcher,pizza,cart,soda,computer,chips,jeans,waffle]
