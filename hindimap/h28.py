import size;size.tall(57.9)
from sunny import *
from zk import *
from people import *
YL=YE;RE=(255,70,60);DY=79;AR,GJ,MZ=(96.2,28.1),(69.6,22.4),(82.5,25.1)
def aclock(c,x,y,r,h,col=WH,k=1.,lab=None):                   # round clock, h in hours
    if k<=.02:return
    c.save();c.translate(x,y);c.scale(k,k);g=C.RadialGradient(0,0,r*.9,0,0,r*1.45);g.add_color_stop_rgba(0,*[q/255 for q in col],.55);g.add_color_stop_rgba(1,*[q/255 for q in col],0);c.set_source(g);c.new_path();c.arc(0,0,r*1.45,0,7);c.fill();c.new_path();c.arc(0,0,r,0,7);rgb(c,(250,250,244),1);c.fill_preserve();c.set_line_width(r*.11);rgb(c,col,1);c.stroke()
    for i in range(12):a=i*math.pi/6;path(c,[(r*.78*math.sin(a),-r*.78*math.cos(a)),(r*.88*math.sin(a),-r*.88*math.cos(a))]);c.set_line_width(r*(.07 if i%3==0 else .035));rgb(c,(30,36,50),1);c.stroke()
    for a,l,w in((h/12*2*math.pi,.48,.10),(h%1*2*math.pi,.72,.065)):path(c,[(-r*.10*math.sin(a),r*.10*math.cos(a)),(r*l*math.sin(a),-r*l*math.cos(a))]);c.set_line_width(r*w);rgb(c,(24,30,44),1);c.stroke()
    c.new_path();c.arc(0,0,r*.07,0,7);rgb(c,RE,1);c.fill();c.restore()
def wide(t,a=0,b=99):return zc(t,(a,82.5,20.5,32.5,0,0),(b,82.5,20.8,34.5,0,0))
def imap(t,cam,ist,al=1.,soft=.9,day=DY):f=paint(cam,[BA],fog=.15);f=lit(cam,f,sun(day,ist),1,soft);c=ctx(f);area(c,cam,B['INDIA'],YL,.05*al,5,.9*al);return f,c
def sunicon(c,x,y,r,t,k=1.,moon=False):
    if k<=.02:return
    if moon:
        c.save();c.translate(x,y);c.scale(k,k);c.push_group();c.new_path();c.arc(0,0,r,0,7);rgb(c,(232,238,255),1);c.fill();c.set_operator(C.OPERATOR_DEST_OUT);c.new_path();c.arc(r*.45,-r*.25,r*.86,0,7);c.set_source_rgba(0,0,0,1);c.fill();c.set_operator(C.OPERATOR_OVER);c.pop_group_to_source();c.paint();c.restore();return
    c.save();c.translate(x,y);c.scale(k,k)
    for i in range(12):a=i*math.pi/6+t*.4;path(c,[(r*1.25*math.cos(a),r*1.25*math.sin(a)),(r*1.65*math.cos(a),r*1.65*math.sin(a))]);c.set_line_width(r*.17);rgb(c,YE,1);c.stroke()
    g=C.RadialGradient(0,0,2,0,0,r);g.add_color_stop_rgb(0,1,.97,.70);g.add_color_stop_rgb(1,1,.80,.20);c.set_source(g);c.new_path();c.arc(0,0,r,0,7);c.fill();c.restore()
NOW=6+4/60
def clk(h):m=int(round(h*60));return '%d:%02d'%(m//60,m%60)
def HOOK(t):
    cam=wide(t,0,9.3);f,c=imap(t,cam,NOW-.05+.008*t);p,q=cam(*AR),cam(*GJ);sunicon(c,min(p[0],W-120),p[1]-150,58,t,pop(t,1.15));sunicon(c,q[0]+20,q[1]-170,62,t,pop(t,2.95),True);u=S(t,1.15,1.6);area(c,cam,B['ARUNACHAL PRADESH'],YE,.35*u,7,u);u=S(t,2.95,3.4);area(c,cam,B['GUJARAT'],(120,160,255),.35*u,7,u)
    hl(c,'SAME MOMENT...',132,t,.05,1.1,WH,y=230);L2(c,'ARUNACHAL:|MORNING!',t,1.15,2.9,YE);L2(c,'GUJARAT:|STILL NIGHT!',t,2.97,4.8,(150,180,255));return f,c
def SAME(t):
    cam=wide(t,0,9.3);f,c=imap(t,cam,NOW);p,q=cam(*AR),cam(*GJ);h=NOW+.0;k=pop(t,5.1)
    aclock(c,W-215,p[1]-60,150,h,YE,k);aclock(c,215,q[1]+40,150,h,(150,180,255),pop(t,5.5));lay(c,'ARUNACHAL',54,W-215,p[1]+130,t,5.2,9.3,0,1);lay(c,'GUJARAT',54,215,q[1]+235,t,5.6,9.3,0,1);L2(c,'BUT THE CLOCK IS|THE SAME!',t,CUT[0]+.05,8.2,CYN);L2(c,'WHY?',t,8.27,CUT[1],YE,230);return f,c
def SPIN(t):
    a,b=CUT[1],CUT[2];u=R(t,a+.2,b);sp=mix(128,58,u);g=Ball(0,sp,mix(430,500,S(t,a,b)),W*.44,H*.52);f=g.draw();c=ctx(f);P=[]
    for L_ in B['INDIA']:
        if len(L_)<60:continue
        Q=[g(*p) for p in L_[::2]];Q=[q[:2] for q in Q if q[2]>.02];len(Q)>6 and gline(c,Q,YL,5,1)
    sunicon(c,W-70,H*.52-10,105,t,1)
    for j in range(3):q=(t*.7+j/3)%1;x=mix(W-190,g.cx+g.R+10,q);arr2(c,(x+60,H*.52+(j-1)*170),(x,H*.52+(j-1)*170),12,YE,.85*math.sin(math.pi*q))
    for s_,p,col,t0 in(('EAST',AR,YE,13.8),('WEST',GJ,(160,190,255),14.6)):
        v=g(*p);k=pop(t,t0)
        if v[2]>.05 and k>0:c.new_path();c.arc(v[0],v[1],15*k,0,7);rgb(c,col,1);c.fill();lay(c,s_,56,v[0]+(86 if s_=='EAST' else -96),v[1]-52,t,t0,b,0,1)
    A=[(g.cx+g.R*1.16*math.sin(w),H*.52+g.R*.62+g.R*.22*math.cos(w)) for w in np.linspace(-.9,.9,30)];k=S(t,a+.5,a+1.5);n=max(2,int(30*k));path(c,A[:n]);c.set_line_width(16);rgb(c,CYN,.95);c.stroke()
    if k>.95:arr2(c,A[-3],A[-1],16,CYN)
    L2(c,'EARTH TURNS|WEST TO EAST',t,a+.05,12.05,WH);L2(c,'SUNLIGHT REACHES|THE EAST FIRST',t,12.15,b,YE);return f,c
def TWO(t):
    a,b=CUT[2],CUT[3];cam=zc(t,(a,82.5,20.8,32.5,0,0),(b,82.5,21,34.5,0,0));ist=mix(4.95,7.15,R(t,a+1.0,b-.9));f,c=imap(t,cam,ist);s=sun(DY,ist);la=np.linspace(6,37,40);o=[]
    for y in la:                                                  # sunrise line
        xs=np.linspace(60,105,181);al=alt(np.radians(xs),math.radians(y),s);i=np.where(al>-.6)[0];
        if len(i) and i[0]>0:o.append(cam(xs[i[0]],y)[:2])
    if len(o)>4:gline(c,o,(255,190,80),9,.95)
    aclock(c,W/2,1500,135,ist,YE,pop(t,a+.3));glow(c,clk(ist)+' AM',96,W/2,1700,t,a+.35,b,WH,0);tgm(c,cam,'ARUNACHAL',AR,t,a+.5,b,YE,44,90,-60);tgm(c,cam,'GUJARAT',GJ,t,a+.9,b,(160,190,255),44,90,30);L2(c,'INDIA IS|SO WIDE...',t,a+.05,18.2,WH);L2(c,'SUNLIGHT CROSSES IT|IN ALMOST...',t,18.3,20.45,CYN,118);hl(c,'2 HOURS!',240,t,20.5,b,YE,y=285);return f,c
def MATH(t):
    a,b=CUT[3],CUT[4];cam=zc(t,(a,82.5,20.5,33,0,0),(b,82.5,20.8,33.5,0,0));f,c=imap(t,cam,9.5);k=S(t,23.9,25.2)
    for i,lo in enumerate(range(68,99)):
        if (lo-68)/30<=k:p,q=cam(lo,36),cam(lo,7);path(c,[p[:2],q[:2]]);c.set_line_width(8 if lo in(68,98) else 3);rgb(c,YE if lo in(68,98) else CYN,.9 if lo in(68,98) else .5);c.stroke()
    u=S(t,28.2,29.2);p,q=cam(68,9.5),cam(98,9.5);arr2(c,(W/2,p[1]),(mix(W/2,p[0]+26,u),p[1]),14,YE,u) if u>0 else 0;arr2(c,(W/2,p[1]),(mix(W/2,q[0]-26,u),p[1]),14,YE,u) if u>0 else 0
    L2(c,'THE MATHS|IS EASY',t,a+.05,23.95,WH);L2(c,'1 DEGREE =|4 MINUTES',t,24.0,27.1,CYN);L2(c,'INDIA =|30 DEGREES WIDE',t,27.15,28.9,YE)
    if t>28.9:hl(c,'30 x 4 =',150,t,28.95,b,WH,y=200);glow(c,'120 MINUTES',150,W/2,375,t,29.1,b,YE,-3)
    return f,c
def LINE(t):
    a,b=CUT[4],CUT[5];cam=zc(t,(a,82.5,20.6,33,0,0),(31.5,82.5,20.6,33,0,0),(33.6,82.5,24.5,80,8,0),(35.2,82.5,24.5,84,8,0),(36.6,82.5,20.8,33,0,0),(b,82.5,20.8,34,0,0));f,c=imap(t,cam,8.5);u=S(t,31.6,33.2);p,q=cam(82.5,38),cam(82.5,5);u>0 and gline(c,[p[:2],(mix(p[0],q[0],u),mix(p[1],q[1],u))],RE,13,1);tgm(c,cam,'MIRZAPUR',MZ,t,33.6,b,YE,60,130,120);L2(c,'WHOSE TIME|TO FOLLOW?',t,a+.05,31.4,WH);L2(c,'ONE LINE IN|THE MIDDLE: 82.5 E',t,31.5,33.5,RE);L2(c,'IT PASSES NEAR|MIRZAPUR',t,33.6,35.5,YE);L2(c,"THE WHOLE COUNTRY'S|CLOCK!",t,35.6,b,CYN,120)
    k=S(t,35.7,36.5)
    if k>0:
        r=cam(82.5,16)
        for j in range(3):q=(t*.6+j/3)%1;c.new_path();c.arc(r[0],r[1],120+420*q,0,7);c.set_line_width(8);rgb(c,YE,k*(1-q)*.8);c.stroke()
        aclock(c,r[0],r[1],140,8.5,RE,pop(t,35.7))
    return f,c
def RESU(t):
    a,b=CUT[5],CUT[6];cam=zc(t,(a,82.5,20.8,32.5,0,0),(b,82.5,21,34,0,0));m=40.9;ev=t>m;ist=mix(4.9,6.5,R(t,39.2,m)) if not ev else mix(16.9,18.55,R(t,m,b-.3));f,c=imap(t,cam,ist);q=cam(*AR);hl(c,'RESULT?',170,t,a+.05,39.15,WH,y=270);L2(c,'EAST: EARLY|SUNRISE',t,39.2,m,YE);L2(c,'...AND EARLY|SUNSET TOO',t,m+.05,b,HOT);sunicon(c,min(q[0],W-130),q[1]-130,52,t,1,ev and t>42.0);aclock(c,W/2,1510,130,ist,HOT if ev else YE,1);h_=ist if ist<13 else ist-12;glow(c,clk(h_)+(' PM' if ev else ' AM'),92,W/2,1705,t,39.2,b,WH,0);return f,c
# ---------- tea garden
TK=dict(DAY,sun=(.55,.25,.42),sunc=(1.18,.98,.70),amb=(.48,.52,.56),top=(.30,.54,.84),hor=(1.,.88,.68),fog=.0045)
def tea():
    m=Mesh();g=np.random.default_rng(5);hz=lambda x,y:1.6*math.sin(x*.05+y*.03)+1.2*math.sin(y*.07)
    for j in range(26):
        y=1+j*1.9
        for i in range(44):
            x=-28+i*1.3+.3*g.random();
            if abs(x-1.2)<1.0+y*.01:continue
            m.ball(x,y,hz(x,y)+.42,.82,.72,.52,(int(50+34*g.random()),int(122+44*g.random()),44),n=8,m=5,j=.25,seed=i*40+j)
    for i in range(11):x,y=g.uniform(-22,22),g.uniform(8,48);o=Mesh();tree(o,0,0,1.1+.5*g.random(),i,(70,126,56));a=moved(o.arr(),x,y,hz(x,y));m.v.append(a[0]);m.n.append(a[1]);m.c.append(a[2]);m.m.append(a[3]);m.u.append(a[4])
    X,Y=np.meshgrid(np.linspace(-90,90,90),np.linspace(-8,190,90));Z=1.6*np.sin(X*.05+Y*.03)+1.2*np.sin(Y*.07)+np.clip((Y-70)/60,0,1)*(9+5*np.sin(X*.06));return join(m.arr(),sheet_(X,Y,Z,lambda T:np.tile(np.float32((.42,.56,.28)),(len(T),1)))),hz
TG,HZT=tea()
def TEA(t):
    a,b=CUT[6],CUT[7];u=S(t,a,b);v=V3((mix(-3,3.5,u),-7.5,mix(4.6,3.8,u)),(mix(0,1.5,u),8,1.2),1180,1420);m=Mesh()
    for i,(x,y,cc) in enumerate(((-2.0,1.95,(220,60,90)),(3.4,3.85,(60,120,210)),(-4.6,5.75,(240,180,60)),(1.2,9.5,(150,80,190)))):pman(m,x,y,HZT(x,y)+.10,cc,ph=.2,face=-60+40*i,arm=.9+.35*math.sin(t*4+i),hat=True)
    f=v.draw(join(TG,m.arr()),TK,t,sb=(0,3,26),rock=2.);c=ctx(f);h=7+(t-a)/60;L2(c,"ASSAM'S TEA|GARDENS",t,a+.05,45.1,GR);L2(c,'CLOCK SET 1 HOUR|AHEAD!',t,45.2,47.4,YE);L2(c,'IT IS CALLED|CHAI BAGAN TIME',t,47.48,b,CYN);aclock(c,W*.28,690,118,h,WH,pop(t,44.0));lay(c,'INDIA',52,W*.28,865,t,44.1,b,0,1);hh=h+S(t,45.3,46.4);aclock(c,W*.72,690,118,hh,GR,pop(t,44.4));lay(c,'TEA GARDEN',52,W*.72,865,t,44.5,b,0,1);return f,c
def ONE(t):
    a,b=CUT[7],CUT[8];cam=zc(t,(a,82.5,20.6,33,0,0),(b,82.5,20.8,34,0,0));f,c=imap(t,cam,6.1);r=cam(82.5,21);aclock(c,r[0],r[1],150,6.1,RE,pop(t,a+.1));L2(c,'ONE COUNTRY,|ONE CLOCK',t,a+.05,51.6,WH);L2(c,'BUT EVERYONE HAS|A DIFFERENT SUN!',t,51.7,b,YE)
    for i,(p,dy) in enumerate(((AR,-150),((88.4,23.5),-30),((77.2,29.5),40),(GJ,120))):q=cam(*p);sunicon(c,clip(q[0],100,W-100),q[1]+dy*.5,44,t,pop(t,51.7+.2*i),i==3)
    return f,c
def END(t):
    a=CUT[8];cam=zc(t,(a,82.5,21.5,33,0,0),(DUR,82.5,21.5,37,0,0));f,c=imap(t,cam,mix(5.0,7.4,R(t,a,DUR-.3)));L2(c,'SUNRISE AT YOUR|PLACE TODAY?',t,a+.1,99,YE);g=np.random.default_rng(7);P_=[(77.2,28.6),(85.1,25.6),(75.8,26.9),(80.9,26.8),(77.4,23.3),(88.4,22.6),(72.9,19.1),(78.5,17.4),(77.6,13.0),(91.7,26.1)]
    for i,p in enumerate(P_):q=cam(*p);k=pop(t,a+.5+.16*i);k>0 and (c.new_path(),c.arc(q[0],q[1],16*k*(1+.15*math.sin(t*5+i)),0,7),rgb(c,YE,1),c.fill_preserve(),c.set_line_width(5),rgb(c,WH,1),c.stroke())
    k=pop(t,56.0)
    if k>0:c.save();c.translate(W/2,1560);c.scale(k,k);rr_(c,-380,-74,760,148,40);rgb(c,(14,22,38),.88);c.fill_preserve();c.set_line_width(6);rgb(c,YE,1);c.stroke();c.restore();lay(c,'CITY + TIME IN COMMENTS',50,W/2,1560,t,56.05,99,0,1)
    return f,c
CUT=[4.82,9.07,16.07,22.5,29.92,38.1,42.7,49.88,53.78]
SCN=[HOOK,SAME,SPIN,TWO,MATH,LINE,RESU,TEA,ONE,END]
