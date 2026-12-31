import size;size.tall(67.9)
from snowtrain import *
import snowtrain as SNT
CYN,WB=(50,200,255),(60,160,255);M=KIT+'data/s9maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def px(n,lo,la):m=QM[n];N=256*2**m['z'];return (lo+180)/360*N-m['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-m['y0']
def lat(n,y):m=QM[n];N=256*2**m['z'];return math.degrees(math.atan(math.sinh(math.pi*(1-2*(m['y0']+y)/N))))
RT_=[(74.87,32.70),(75.00,32.80),(75.13,32.92),(75.04,32.95),(74.937,32.985),(74.87,33.05),(74.845,33.10),(74.883,33.151),(74.93,33.21),(75.02,33.27),(75.10,33.34),(75.16,33.40),(75.20,33.44),(75.17,33.59),(75.14,33.73),(75.02,33.91),(74.92,33.98),(74.81,34.02)]
def smooth(P,n=14):
    P=np.array([P[0]]+P+[P[-1]],float);o=[]
    for a,b,c_,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(n):u=i/n;o.append(tuple(.5*((2*b)+(c_-a)*u+(2*a-5*b+4*c_-d)*u*u+(-a+3*b-3*c_+d)*u**3)))
    return o+[tuple(P[-1])]
RT=smooth(RT_);IK,IB=4*14,12*14                          # Katra, Banihal
ZK=np.load(M+'kh11.npz')['z'].astype(np.float32);ZK=np.clip(ZK,250,5600);ZK=cv2.medianBlur(ZK,5);kh,kw=ZK.shape;Zk=cv2.resize(ZK,(kw//2,kh//2),interpolation=cv2.INTER_AREA);KIM=cv2.resize(cv2.imread(M+'k11.png'),(kw//2*2,kh//2*2)).astype(np.float32);KIM=255*(KIM/255)**.72
gy,gx=np.gradient(cv2.resize(Zk,(kw//2*2,kh//2*2))/50.);LT=np.clip((1-gx*1.1-gy*.9)/np.sqrt(1+(gx*1.6)**2+(gy*1.6)**2),.25,1.45)[...,None];ZB=cv2.resize(Zk,(kw//2*2,kh//2*2));_n=cv2.GaussianBlur(np.random.default_rng(1).normal(size=ZB.shape).astype(np.float32),(0,0),5);_n/=_n.std()
_mc={}
def ktex(lv):                                              # lv = height above which everything is white
    k=int(lv/60)*60
    if k not in _mc:
        if len(_mc)>3:_mc.clear()
        a=np.clip((ZB+_n*130-k)/320,0,1)[...,None];sn=np.float32([252,246,240])*(.50+.50*LT)+np.float32([18,6,-4]);g=(KIM*(.55+.45*LT)*(1-a*.93)+sn*a*.93).clip(0,255).astype(np.uint8);_mc[k]=[np.ascontiguousarray(g if i==0 else cv2.resize(g,(kw>>i,kh>>i),interpolation=cv2.INTER_AREA)) for i in range(3)]
    return _mc[k]
KP=P3(Zk,ktex(9000)[0],1/62.*1.35,haze=(226,212,196));_mc.clear()
def kv(t,lv,*k):
    lo,la,a,d,h,f,ho=K(t,*k);x,y=px('kh11',lo,la);x/=2;y/=2;a=math.radians(a);v=KP.view(x+d*math.cos(a),y+d*math.sin(a),h,x,y,f,ho);v.T=ktex(lv);return v
def kp(p):x,y=px('kh11',*p);return x/2,y/2
def kroute(c,v,i0,i1,col,w=9,al=1.,up=60):
    for q in v.line([kp(p) for p in RT[i0:i1+1]],up,slack=1.14):gline(c,[a[:2] for a in q],col,w,al)
def klab(c,v,s,p,t,a,col=WH,b=99,up=300,q=74):
    P=v(*kp(p),100)
    if P:x,y=P[:2];k=pop(t,a)*(1-S(t,b-.2,b));
    if P and k>.02:path(c,[(x,y),(x,y-110*k)]);c.set_line_width(6);rgb(c,WH,.9);c.stroke();c.new_path();c.arc(x,y,13*k,0,7);rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();lay(c,s,q,x,y-150,t,a,b,0)
L11=Lay(ktex(1900)[0],74.3,lat('k11',0),256*2**11/360,240);_mc.clear()
def cross(c,x,y,q,a=1.):
    if q>.02:
        for w,col in((44,WH),(28,(236,44,44))):
            for s in(-1,1):path(c,[(x-70*q,y-70*q*s),(x+70*q,y+70*q*s)]);c.set_line_cap(1);c.set_line_width(w*q);rgb(c,col,a);c.stroke()
def plane(c,x,y,an,q):
    c.save();c.translate(x,y);c.rotate(an);c.scale(q,q);path(c,[(70,0),(30,-13),(14,-13),(-22,-68),(-42,-68),(-20,-13),(-52,-11),(-68,-32),(-80,-32),(-70,0),(-80,32),(-68,32),(-52,11),(-20,13),(-42,68),(-22,68),(14,13),(30,13)],True);rgb(c,WH,1);c.fill_preserve();c.set_line_width(5);rgb(c,(30,60,110),1);c.stroke();c.restore()
HW=smooth([(74.87,32.73),(75.12,32.93),(75.24,33.10),(75.24,33.25),(75.20,33.45),(75.15,33.62),(75.02,33.90),(74.82,34.05)])
# ---------- A ----------
def A(t):
    if t<1.75:v=kv(t,mix(3600,1300,S(t,.0,1.5)),(0,74.95,33.62,76,640,330,1200,520),(1.75,74.95,33.68,84,470,250,1250,520));f=v.draw(hz=(900,3000));c=ctx(f);snow(c,t,520,.45,1.3);label2(c,'KASHMIR|SNOWED IN!',165,W/2,300,t,.02,1.72,CYN);return f,c
    if t<4.2:
        v=kv(t,1300,(1.75,75.02,33.42,96,560,330,1250,470),(4.2,75.02,33.50,90,500,300,1250,470));f=v.draw(hz=(900,3000));c=ctx(f)
        for q in v.line([kp(p) for p in HW],70,slack=1.14):gline(c,[a[:2] for a in q],(255,150,40),11,1)
        x,y=v(*kp(HW[len(HW)//2]),80)[:2];cross(c,x,y,pop(t,2.15));hl(c,'HIGHWAY CLOSED',124,t,1.85,2.95,RE,y=270);snow(c,t,420,.45,1.3)
        if t>2.95:plane(c,mix(-100,560,S(t,2.95,3.6)),760,-.12,1.5);cross(c,600,750,1.5*pop(t,3.45));hl(c,'FLIGHTS CANCELLED',110,t,3.0,4.2,RE,y=270)
        return f,c
    if t<5.35:f,c,_=shot(t,mix(440,520,(t-4.2)/1.15),(361,556,3.6),(350,mix(452,530,(t-4.2)/1.15)),2000,960,5,520,1.5);hl(c,'BUT ONE TRAIN...',126,t,4.25,5.3,YE,y=290);return f,c
    y=mix(470,600,(t-5.35)/1.9);f,c,_=shot(t,y,(326,y+26,10),(350,y-12),1600,640,6,480,1.4);hl(c,'KEPT RUNNING!',148,t,5.4,6.48,YE,y=290);hl(c,'HOW?',230,t,6.56,7.3,CYN,y=300);return f,c
def B_(t):
    if t<10.4:
        v=kv(t,1500,(7.2,75.0,33.38,100,740,520,1250,430),(10.4,75.0,33.42,84,690,480,1250,430));f=v.draw(hz=(1000,3200));c=ctx(f);u=S(t,7.7,9.6);kroute(c,v,0,int(u*(len(RT)-1)),OG,10);klab(c,v,'From Jammu',RT[34],t,7.55,CYN);klab(c,v,'Srinagar',RT[-1],t,9.4,GR);snow(c,t,240,.3);hl(c,'JAMMU TO SRINAGAR',110,t,7.45,8.95,CYN,y=250);hl(c,'VANDE BHARAT',146,t,9.0,10.4,OG,y=260);return f,c
    u=(t-10.4)/4.2;y=mix(380,620,u);a=mix(.9,2.2,S(u,0,1));f,c,_=shot(t,y,(350+34*math.cos(a),y-6+34*math.sin(a),mix(13,5,u)),(350,y-10),1550,mix(640,860,u),6,480,1.2);hl(c,'SPECIALLY BUILT',126,t,10.5,11.65,CYN,y=290);label2(c,'FOR MINUS|20 DEGREES!',150,W/2,330,t,11.85,14.55,WB);return f,c
# ---------- C : what keeps it warm ----------
FR=cv2.GaussianBlur(np.random.default_rng(4).normal(size=(700,900)).astype(np.float32),(0,0),7);FR/=FR.std();FR2=np.random.default_rng(5).normal(size=(700,900)).astype(np.float32);FR=FR+.5*FR2
def glowline(c,P,col,w,al):
    for k,a in((5,.12),(3,.22),(1.7,.45),(1,1)):path(c,P);c.set_line_width(w*k);rgb(c,col if k>1 else (255,246,214),a*al);c.stroke()
def front(t,m):                                            # m = how far the glass is cleared 0..1
    f,c,_=shot(t,-60,(352,40,3),(350,300),1200,760,1,0);sw=8*math.sin(t*9);c.save();c.translate(W/2+sw*.3,1080+2*math.sin(t*21));c.scale(1.12,1.12)
    c.new_path();c.move_to(-390,620);c.curve_to(-420,100,-380,-300,-230,-470);c.curve_to(-120,-560,120,-560,230,-470);c.curve_to(380,-300,420,100,390,620);c.close_path();g=C.LinearGradient(-400,0,400,0)
    for o,q in((0,.62),(.25,1.),(.6,.95),(1,.55)):g.add_color_stop_rgb(o,.96*q,.42*q,.13*q)
    c.set_source(g);c.fill_preserve();c.set_line_width(8);rgb(c,(255,214,180),.7);c.stroke()
    c.new_path();c.move_to(-330,330);c.curve_to(-250,470,250,470,330,330);c.line_to(372,620);c.line_to(-372,620);c.close_path();rgb(c,(206,212,222),1);c.fill();rr_(c,-170,520,340,120,30);rgb(c,(46,50,60),1);c.fill()
    for s in(-1,1):
        path(c,[(s*230,300),(s*330,250),(s*340,330),(s*250,366)],True);rgb(c,(255,252,232),1);c.fill();gg=C.RadialGradient(s*286,312,5,s*286,312,260);gg.add_color_stop_rgba(0,1,.97,.8,.55);gg.add_color_stop_rgba(1,1,.97,.8,0);c.set_source(gg);c.new_path();c.arc(s*286,312,260,0,7);c.fill()
    def glass():c.new_path();c.move_to(-268,190);c.curve_to(-300,-60,-280,-260,-190,-400);c.curve_to(-100,-450,100,-450,190,-400);c.curve_to(280,-260,300,-60,268,190);c.curve_to(150,250,-150,250,-268,190);c.close_path()
    glass();rgb(c,(24,34,52),1);c.fill_preserve();c.save();c.clip();path(c,[(-300,-420),(-60,-420),(-240,240),(-340,240)],True);rgb(c,(120,170,220),.25);c.fill()
    c.new_path();c.arc(-70,40,54,0,7);rgb(c,(60,50,54),1);c.fill();rr_(c,-150,96,170,190,40);c.fill()
    h=S(t,15.4,16.6)
    for i in range(15):y=-420+i*46;glowline(c,[(-310,y),(310,y)],(255,120,30),4,h*(.75+.25*math.sin(t*5+i)))
    if m<1:                                                # frost, melting from the middle out
        yy,xx=np.mgrid[0:700,0:900].astype(np.float32);d=np.hypot((xx-450)/310,(yy-350)/360);a=np.clip((d+.16*FR-m*1.55+.25)/.16,0,1)*(.86+.10*FR2).clip(.5,1);im=np.empty((700,900,4),np.uint8);im[...,:3]=np.float32([255,248,238])*a[...,None];im[...,3]=a*255;c.set_source_surface(C.ImageSurface.create_for_data(np.ascontiguousarray(im),C.FORMAT_ARGB32,900,700),-450,-450);c.paint()
        if m>.1:
            for i in range(26):x=-260+i*21;L=(t*230+i*97)%560;k=math.sin(i*2.7)*.5+.5;c.new_path();c.arc(x,-380+L,5+5*k,0,7);rgb(c,(190,226,255),.8);c.fill()
    c.restore();glass();c.set_line_width(12);rgb(c,(18,22,32),1);c.stroke()
    an=.25+.55*math.sin(t*3.2)*S(m,.5,.9);[(path(c,[(s*60,214),(s*60+320*math.sin(an*.6-s*.35),214-320*math.cos(an*.6))]),c.set_line_width(11),rgb(c,(16,18,24),1),c.stroke()) for s in(-1,1)]
    c.restore();snow(c,t,520,.15,1.7);return f,c
def under(t):                                              # cutaway: tank with heating pad, warm pipe
    f=np.empty((H,W,4),np.uint8);k=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([150,112,80])*(1-k)+np.float32([236,224,212])*k)[:,None];f[...,3]=255;c=ctx(f);sw=3*math.sin(t*17);x0=mix(0,-560,S(t,21.0,21.7))
    c.rectangle(0,1572,W,H);rgb(c,(238,244,252),1);c.fill();c.rectangle(0,1572,W,16);rgb(c,(110,116,130),1);c.fill()
    for i in range(12):X=((i*240-t*900)%2880)-240;path(c,[(X,1690),(X+130,1690)]);c.set_line_width(26);rgb(c,(206,216,230),1);c.stroke()
    c.save();c.translate(x0,sw);rr_(c,-900,560,3000,560,60);rgb(c,SAF,1);c.fill();c.rectangle(-900,760,3000,360);rgb(c,GRYL,1);c.fill();c.rectangle(-900,620,3000,150);rgb(c,WINC,1);c.fill()
    for i in range(9):rr_(c,-820+i*330,640,250,110,16);rgb(c,(255,214,130),1);c.fill()
    c.rectangle(-900,1110,3000,26);rgb(c,DKG,1);c.fill();ht=S(t,19.5,20.4)
    for wx in(20,1840,2060):
        for q_,cc in((104,(48,52,62)),(80,(150,156,168)),(26,(60,64,74))):c.new_path();c.arc(wx,1470,q_,0,7);rgb(c,cc,1);c.fill()
        for a in range(5):path(c,[(wx,1470),(wx+74*math.cos(a*1.257+t*22),1470+74*math.sin(a*1.257+t*22))]);c.set_line_width(12);rgb(c,(96,102,116),1);c.stroke()
    # tank
    rr_(c,190,1150,700,330,60);rgb(c,(70,80,96),1);c.fill();rr_(c,216,1176,648,278,44);rgb(c,(206,232,255),1);c.fill_preserve();c.save();c.clip();c.new_path();c.move_to(200,1500);[c.line_to(X,1240+9*math.sin(X*.02+t*5)) for X in range(200,900,14)];c.line_to(900,1500);c.close_path();rgb(c,tuple(int(mix(a,b,ht)) for a,b in zip((170,214,250),(46,150,240))),1);c.fill()
    for i in range(16):
        if ht<1:X=230+i*40;path(c,[(X,1240),(X+34,1240),(X+17,1240+(60+30*math.sin(i*3))*(1-ht))],True);rgb(c,WH,.95*(1-ht));c.fill()
    for i in range(18):u=(t*.8+i*.137)%1;c.new_path();c.arc(236+i*36,1440-u*180,5+4*math.sin(i),0,7);rgb(c,WH,.65*ht*math.sin(math.pi*u));c.fill()
    c.restore();rr_(c,216,1484,648,34,14);rgb(c,(90,50,40),1);c.fill();P=[(230+i*24,1501+(11 if i%2 else -11)) for i in range(27)];glowline(c,P,(255,110,20),6,ht)
    # pipe
    hp=S(t,21.9,23.4);path(c,[(890,1310),(1660,1310)]);c.set_line_width(120);rgb(c,(70,80,96),1);c.stroke();c.set_line_width(92);rgb(c,tuple(int(mix(a,b,hp)) for a,b in zip((214,236,255),(46,150,240))),1);c.stroke()
    for i in range(16):X=900+((i*52+t*330*hp)%770);c.new_path();c.arc(X,1310+22*math.sin(i*2.3),9,0,7);rgb(c,WH,.7*hp);c.fill()
    for i in range(11):X=930+i*68;glowline(c,[(X,1246),(X+26,1374)],(255,110,20),7,hp*S(t,21.8+.08*i,22.2+.08*i))
    for i in range(13):
        L=(70+40*math.sin(i*2.2))*(1-hp);X=920+i*58
        if L>4:path(c,[(X-14,1370),(X+14,1370),(X,1370+L)],True);rgb(c,(224,242,255),1);c.fill()
    c.restore();snow(c,t,330,.9,1.5);hl(c,'HEATED WATER TANK',114,t,19.3,21.2,OG,y=290);hl(c,'WARM PIPES',160,t,21.6,23.2,OG,y=290);hl(c,'WATER NEVER FREEZES',98,t,23.35,24.85,CYN,y=290);return f,c
def Cc(t):
    if t<19.05:f,c=front(t,S(t,16.4,18.6));label2(c,'HEATER INSIDE|THE GLASS!',138,W/2,240,t,15.3,17.3,OG);hl(c,'NO ICE ON IT',150,t,17.45,19.0,CYN,y=240);return f,c
    return under(t)
# ---------- D : the real secret ----------
def Dd(t):
    if t<36.5:
        v=kv(t,2100,(24.9,75.05,33.30,150,470,330,1250,470),(27.8,75.06,33.20,125,420,330,1250,470),(31.8,75.07,33.20,105,400,330,1250,460),(36.5,75.07,33.21,82,370,310,1250,460));f=v.draw(hz=(800,2600));c=ctx(f);snow(c,t,200,.3)
        hl(c,'THE REAL SECRET',122,t,25.05,26.2,YE,y=250);label2(c,'IS INSIDE|THE MOUNTAIN',134,W/2,290,t,26.35,27.8,YE)
        if t>27.8:
            u=S(t,28.0,30.4);kroute(c,v,IK,IK+int(u*(IB-IK)),OG,10);klab(c,v,'Katra',RT[IK],t,27.95,YE);klab(c,v,'Banihal',RT[IB],t,29.2,GR);hl(c,'111 KM',180,t,29.6,31.8,CYN,y=270)
        if t>31.9:
            w=S(t,32.2,34.6);P=[v(*kp(p),60) for p in RT[IK:IB+1]];P=[p[:2] for p in P if p];path(c,part(P,max(.01,w)));c.set_line_width(15);c.set_dash((26,20));rgb(c,(20,24,34),1);c.stroke_preserve();c.set_line_width(8);rgb(c,YE,1);c.stroke();c.set_dash([]);label2(c,f'{int(round(97*w))} KM IS|TUNNELS + BRIDGES',116,W/2,290,t,32.1,36.45,YE)
        return f,c
    # slice through the mountain
    f=np.empty((H,W,4),np.uint8);k=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32([120,88,66])*(1-k)+np.float32([214,200,188])*k)[:,None];f[...,3]=255;c=ctx(f);sh=(t-36.5)*46
    top=lambda x:760+150*math.sin((x+sh)/260.)+70*math.sin((x+sh)/97.+1)-120*math.exp(-((x-560+sh*.4)/330)**2);pt=[(x,top(x)) for x in range(-20,W+40,16)]
    path(c,[(-20,H)]+pt+[(W+20,H)],True);g=C.LinearGradient(0,600,0,H);g.add_color_stop_rgb(0,.46,.43,.42);g.add_color_stop_rgb(1,.24,.21,.22);c.set_source(g);c.fill()
    for j in range(9):path(c,[(x,y+90+j*135+22*math.sin((x+sh)/120+j)) for x,y in pt]);c.set_line_width(5+3*(j%3));rgb(c,(150,136,128) if j%2 else (60,54,56),.35);c.stroke()
    dep=95+75*S(t,36.6,40);path(c,pt+[(x,y+34+10*math.sin((x+sh)/50)) for x,y in pt[::-1]]);path(c,[(x,y-dep*.55) for x,y in pt]+[(x,y+26+9*math.sin((x+sh)/50)) for x,y in pt[::-1]],True);rgb(c,(244,248,255),1);c.fill();path(c,[(x,y+20+9*math.sin((x+sh)/50)) for x,y in pt]);c.set_line_width(12);rgb(c,(186,206,232),1);c.stroke()
    c.rectangle(0,1300,W,300);g=C.LinearGradient(0,1300,0,1600);g.add_color_stop_rgb(0,.98,.80,.50);g.add_color_stop_rgb(.7,.86,.66,.42);g.add_color_stop_rgb(1,.40,.34,.32);c.set_source(g);c.fill()
    for y in(1300,1600):path(c,[(0,y),(W,y)]);c.set_line_width(24);rgb(c,(196,200,208),1);c.stroke();c.set_line_width(5);rgb(c,(90,94,104),1);c.stroke()
    for i in range(6):X=((i*230-t*520)%1380)-150;rr_(c,X,1322,110,14,7);rgb(c,(255,252,226),1);c.fill();gg=C.RadialGradient(X+55,1330,4,X+55,1330,150);gg.add_color_stop_rgba(0,1,.95,.75,.6);gg.add_color_stop_rgba(1,1,.95,.75,0);c.save();c.rectangle(0,1312,W,276);c.clip();c.set_source(gg);c.paint();c.restore()
    c.rectangle(0,1562,W,8);rgb(c,(70,66,70),1);c.fill();sidetrain(c,mix(-300,1500,clip((t-36.7)/4.2)**.9),1508,1.0,t);snow(c,t,520,.25,1.4)if False else None
    c.save();path(c,[(0,0),(W,0),(W,top(W)-60)]+[(x,y-dep*.5) for x,y in pt[::-1]]+[(0,top(0)-60)],True);c.clip();snow(c,t,620,.3,1.3);c.restore()
    hl(c,'HEAVY SNOW ABOVE',116,t,36.75,39.1,CYN,y=270);hl(c,'CLEAR TRACK INSIDE',106,t,39.3,41.2,YE,y=270);return f,c
def sidetrain(c,x,y,q,t,n=6):                              # simple side view, nose on the right
    c.save();c.translate(x,y);c.scale(q,q)
    for k in range(n-1,-1,-1):
        X=-k*372
        for wx in(-290,-240,-90,-40):c.new_path();c.arc(X+wx,46,17,0,7);rgb(c,(36,40,48),1);c.fill()
        def body():
            c.new_path()
            if k==0:c.move_to(-360,34);c.line_to(-360,-110);c.line_to(-130,-110);c.curve_to(-40,-106,10,-40,26,34);c.close_path()
            else:rr_(c,X-360,-110,364,144,10)
        body();rgb(c,GRYL,1);c.fill();c.save();body();c.clip();c.rectangle(X-370,-114,410,34);rgb(c,SAF,1);c.fill();c.rectangle(X-370,-80,410,56);rgb(c,WINC,1);c.fill();c.rectangle(X-370,14,410,24);rgb(c,DKG,1);c.fill()
        for j in range(5 if k==0 else 7):rr_(c,X-342+j*48,-70,36,36,6);rgb(c,(255,214,130),1);c.fill()
        if k==0:path(c,[(-84,-114),(40,-114),(40,34),(-30,34)],True);rgb(c,SAF,1);c.fill();path(c,[(-104,-92),(-62,-86),(-14,-28),(-96,-28)],True);rgb(c,(18,26,42),1);c.fill();c.new_path();c.arc(4,-4,9,0,7);rgb(c,(255,252,226),1);c.fill()
        c.restore();body();c.set_line_width(4);rgb(c,WH,.9);c.stroke()
    c.restore()
# ---------- E : the bridge ----------
def tower(c,x,y,h,al):                                     # plain iron tower, for size
    w=h*.20;c.save();c.translate(x,y);rgb(c,(60,48,46),al);
    for s in(-1,1):c.new_path();c.move_to(s*w,0);c.curve_to(s*w*.42,-h*.30,s*w*.14,-h*.55,s*w*.05,-h);c.line_to(0,-h);c.curve_to(s*w*.02,-h*.55,s*w*.2,-h*.3,s*w*.55,0);c.close_path();c.fill()
    for k,ww in((.20,.60),(.40,.34),(.80,.12)):c.rectangle(-w*ww,-h*k-7,2*w*ww,14);c.fill()
    c.restore()
def Ee(t):
    z=mix(1.35,1.0,S(t,41.2,43.9));f=np.empty((H,W,4),np.uint8);k=np.linspace(0,1,H)[:,None]**.8;f[...,:3]=(np.float32([160,116,78])*(1-k)+np.float32([240,228,214])*k)[:,None];f[...,3]=255;c=ctx(f);c.save();c.translate(W/2,900);c.scale(z,z);c.translate(-W/2,-900)
    def ridge(y0,am,wl,col,sh,sn):
        P=[(x,y0-am*(.6*math.sin((x+sh)/wl)+.4*math.sin((x+sh)/wl*2.7+1)+.25*abs(math.sin((x+sh)/wl*5.1)))) for x in range(-300,W+320,20)];path(c,[(-300,H)]+P+[(W+320,H)],True);rgb(c,col,1);c.fill();path(c,P+[(x,y+sn*(.6+.4*math.sin(x/31.))) for x,y in P[::-1]],True);rgb(c,(246,250,255),1);c.fill()
    ridge(700,170,250,(150,160,180),40+t*5,150);ridge(860,120,190,(122,130,148),300+t*9,110)
    for s in(-1,1):                                        # gorge walls
        xs=lambda y:W/2+s*(330-(min(y,1740)-900)*.33+20*math.sin(y/61.+s)+9*math.sin(y/23.));P=[(xs(y),y) for y in range(890,1741,12)];path(c,[(W/2+s*900,880)]+P+[(W/2+s*330,H+140),(W/2+s*900,H+140)],True);g=C.LinearGradient(0,880,0,1900);g.add_color_stop_rgb(0,.60,.58,.58);g.add_color_stop_rgb(1,.27,.26,.30);c.set_source(g);c.fill()
        for i in range(9):path(c,[(xs(y)+s*(30+i*46+10*math.sin(y/50.+i)),y) for y in range(930+12*i,1741,24)]);c.set_line_width(10);rgb(c,(44,42,50),.10+.05*(i%3));c.stroke()
        for i in range(13):
            y=950+i*61+14*math.sin(i*2.3);x=xs(y);L=50+38*math.sin(i*1.9+s)**2;path(c,[(x+s*4,y),(x+s*L*.5,y-9),(x+s*L,y-2)]);c.set_line_cap(1);c.set_line_width(13);rgb(c,(240,246,255),.92);c.stroke()
        path(c,[(W/2+s*900,860),(W/2+s*330,880),(W/2+s*322,912),(W/2+s*900,930)],True);rgb(c,(246,250,255),1);c.fill()
    path(c,[(W/2-66,1690),(W/2+66,1690),(W/2+330,H+140),(W/2-330,H+140)],True);rgb(c,(40,140,176),1);c.fill()
    for i in range(9):y=1712+((i*31+t*70)%230);x=W/2+(math.sin(i*2.7)*60)*(1+(y-1700)/140);path(c,[(x-26,y),(x+26,y)]);c.set_line_width(5);rgb(c,WH,.6);c.stroke()
    dk=850;ar=lambda u:dk+10+290*(2*u-1)**2                # deck, arch, columns
    A1=[(W/2-300+600*i/40,ar(i/40)) for i in range(41)];A2=[(x,y+34) for x,y in A1]
    for i in range(0,41,2):x,y=A1[i];path(c,[(x,dk),(x,y)]);c.set_line_width(7);rgb(c,(96,104,122),1);c.stroke()
    for P in(A1,A2):path(c,P);c.set_line_width(13);rgb(c,(76,84,104),1);c.stroke()
    for i in range(40):path(c,[A1[i],A2[i+1]] if i%2 else [A2[i],A1[i+1]]);c.set_line_width(5);rgb(c,(110,118,138),1);c.stroke()
    c.rectangle(-300,dk-10,W+600,20);rgb(c,(86,94,112),1);c.fill();c.rectangle(-300,dk-13,W+600,5);rgb(c,WH,.9);c.fill();sidetrain(c,mix(-120,1560,clip((t-41.2)/7.5)),dk-28,.32,t,8)
    if t>43.8:dim(c,(W/2-30,dk+10),(W/2-30,1700),S(t,43.9,45.4),YE)
    th=(1700-dk)*324/359.
    if t>46.6:tower(c,W/2+95,1700,max(1,th*pop(t,46.65)),1.)
    c.restore();snow(c,t,420,.4,1.1);hl(c,'ON THE WAY...',130,t,41.45,42.6,CYN,y=260);hl(c,'CHENAB BRIDGE',134,t,42.7,43.85,OG,y=260);label2(c,'359 METRES|ABOVE THE RIVER',120,W/2,280,t,44.0,46.55,YE);label2(c,'TALLER THAN THE|EIFFEL TOWER!',118,W/2,280,t,46.75,48.6,OG);return f,c
# ---------- F ----------
def plough(c,v,y,t):
    old=(SNT.SAF,SNT.GRYL,list(SNT.PCOL));SNT.SAF=(255,190,30);SNT.GRYL=(255,190,30);SNT.PCOL=[DKG,(255,190,30),(40,44,54),(255,190,30)]+[(236,170,24)]*4+[(255,190,30),(40,44,54),(255,190,30),DKG];SNT.vtrain(c,v,y,1,L=12.);SNT.SAF,SNT.GRYL,SNT.PCOL=old
    for i in range(300):
        a=SN[i];u=(t*1.25+a[0])%1.;s=-1 if i%5 else 1;p=v(350+s*(1+u*17*(.5+.6*a[1])),y+1.5-u*5*a[2],1.0+(17*u-15*u*u)*(.55+.5*a[3])*(1 if s<0 else .5),0.)
        if p:r=(.28+1.1*u)*v.f/p[2];g=C.RadialGradient(p[0],p[1],0,p[0],p[1],r);g.add_color_stop_rgba(0,1,1,1,.60*(1-u*.8));g.add_color_stop_rgba(1,1,1,1,0);c.set_source(g);c.new_path();c.arc(p[0],p[1],r,0,7);c.fill()
def worker(c,v,x,y,t,i):                                  # person with a shovel
    p=v(x,y,0)
    if not p:return
    k=v.f/p[2];X,Y=p[0],p[1];a=math.sin(t*4.2+i*1.7);c.save();c.translate(X,Y);c.scale(k,k);col=((250,120,30),(255,210,40),(40,150,220),(230,60,60),(250,120,30))[i%5];c.set_line_cap(1)
    for s_ in(-1,1):path(c,[(s_*.14,-.85),(s_*.2,0)]);c.set_line_width(.2);rgb(c,(40,46,62),1);c.stroke()
    path(c,[(0,-.9),(.12*a,-1.42)]);c.set_line_width(.46);rgb(c,col,1);c.stroke();c.new_path();c.arc(.14*a,-1.80,.19,0,7);rgb(c,(150,100,72),1);c.fill();c.new_path();c.arc(.14*a,-1.86,.2,math.pi,0);rgb(c,col,1);c.fill()
    hx,hy=-.9-.2*a,-.55-.45*max(0,a);path(c,[(.1*a,-1.35),(-.42,-.98-.2*a),(hx+.2,hy-.1)]);c.set_line_width(.13);rgb(c,col,1);c.stroke();path(c,[(-.2,-1.1),(hx-.25,hy+.2)]);c.set_line_width(.06);rgb(c,(120,80,50),1);c.stroke();rr_(c,hx-.55,hy+.05,.4,.32,.05);rgb(c,(70,80,96),1);c.fill()
    if a>.1:
        for j in range(5):c.new_path();c.arc(hx-.5-.25*j*a,hy-.35*a*j+.12*j*j*a,.12,0,7);rgb(c,WH,.95);c.fill()
    c.restore()
def Ff(t):
    if t<51.3:y=mix(700,860,(t-48.6)/2.7);f,c,_=shot(t,y,(388,y-60,mix(36,24,(t-48.6)/2.7)),(350,y+2),1700,480,6,420,1.2);hl(c,'IN THE OPEN VALLEY',106,t,48.75,51.25,CYN,y=280);return f,c
    if t<54.95:
        y=mix(900,945,(t-51.3)/3.65);v=VAL.view(364,y+20,5.5,350,y-1,1650,860);f=v.draw(hz=(140,900));c=ctx(f);trees(c,v,24,620);track(c,v,ya=y-90,yb=y+60);plough(c,v,y,t);[worker(c,v,wx,y+wy,t,i) for i,(wx,wy) in enumerate(((346.5,7),(346,3.5),(354,5.5),(355.2,2.2),(357.2,7.2)))];snow(c,t,460,.3,1.2);label2(c,'TEAMS KEPT|CLEARING SNOW',126,W/2,310,t,51.5,54.9,YE);return f,c
    v=kv(t,1300,(54.95,75.0,33.40,100,600,400,1250,430),(60.4,75.0,33.45,76,520,350,1250,430));f=v.draw(hz=(1000,3200));c=ctx(f);kroute(c,v,0,len(RT)-1,OG,10)
    for i in range(64):
        u=((t-55)*.10+i/64.)%1;p=v(*kp(RT[int(u*(len(RT)-1))]),130)
        if p and t>55.6:k=pop(t,55.6+.02*i);c.new_path();c.arc(p[0],p[1]-26,11*k,0,7);rgb(c,(YE,CYN,WH,OG)[i%4],1);c.fill();rr_(c,p[0]-12*k,p[1]-13,24*k,28*k,9);c.fill()
    snow(c,t,240,.3);hl(c,'IN JUST 3 DAYS',126,t,55.15,57.1,CYN,y=250);n=int(42000*S(t,57.25,58.7)/500)*500;label2(c,f'{n:,}+|PEOPLE MOVED!',142,W/2,290,t,57.25,60.35,YE);return f,c
# ---------- G : window seat ----------
def G(t):
    y=300+(t-60.4)*34;v=VAL.view(353,y,3.6,430,y+34,1050,1060);f=v.draw(hz=(140,900));c=ctx(f);trees(c,v,9,620);snow(c,t,620,-1.1,1.7);c.save();wx,wy,ww,wh=110,560,860,800
    c.new_path();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(0,0,W,H);k=90;c.new_sub_path();c.arc(wx+ww-k,wy+k,k,-math.pi/2,0);c.arc(wx+ww-k,wy+wh-k,k,0,math.pi/2);c.arc(wx+k,wy+wh-k,k,math.pi/2,math.pi);c.arc(wx+k,wy+k,k,math.pi,1.5*math.pi);c.close_path();g=C.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,.30,.20,.16);g.add_color_stop_rgb(.35,.80,.70,.60);g.add_color_stop_rgb(1,.52,.40,.33);c.set_source(g);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING);c.restore()
    rr_(c,wx,wy,ww,wh,90);c.set_line_width(26);rgb(c,(60,52,52),1);c.stroke_preserve();c.set_line_width(8);rgb(c,(230,220,210),1);c.stroke();path(c,[(wx+90,wy+30),(wx+260,wy+30),(wx+60,wy+430),(wx+30,wy+200)],True);rgb(c,WH,.12);c.fill()
    for i in range(3):gg=C.RadialGradient(200+i*340,470,4,200+i*340,470,230);gg.add_color_stop_rgba(0,1,.86,.56,.55);gg.add_color_stop_rgba(1,1,.86,.56,0);c.set_source(gg);c.paint()
    rr_(c,60,1420,W-120,70,26);rgb(c,(120,84,62),1);c.fill();rr_(c,60,1420,W-120,20,10);rgb(c,(176,130,98),1);c.fill();b=2*math.sin(t*15)
    for x,col in((330,(214,60,50)),(760,(40,120,190))):                    # two cups of tea
        path(c,[(x-62,1290+b),(x+62,1290+b),(x+46,1420),(x-46,1420)],True);rgb(c,col,1);c.fill();c.save();c.translate(x,1290+b);c.scale(1,.24);c.new_path();c.arc(0,0,62,0,7);c.restore();rgb(c,(150,92,48),1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke()
        for j in range(2):path(c,[(x-18+j*36+12*math.sin(k*.7+t*3+j),1270-k*15) for k in range(12)]);c.set_line_width(9);rgb(c,WH,.45);c.stroke()
    hl(c,'IMAGINE...',150,t,60.6,61.3,CYN,y=290);hl(c,'A SNOWSTORM OUTSIDE',98,t,61.4,62.95,CYN,y=290);hl(c,'YOU AT THE WINDOW',106,t,63.05,64.7,YE,y=290);label2(c,'WHO WOULD YOU|TAKE WITH YOU?',122,W/2,300,t,64.95,99,YE);return f,c
CUT=[7.2,14.65,24.9,41.2,48.6,60.4]
SCN=[A,B_,Cc,Dd,Ee,Ff,G]
