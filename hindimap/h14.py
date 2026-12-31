import size;size.tall(65.2)
from land3d import *
from g3d import *
M=KIT+'data/b3maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,HOT=(60,210,255),(255,120,40);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
z0=np.load(M+'kuh12.npz')['z'].astype(np.float32);z0=cv2.GaussianBlur(cv2.medianBlur(z0,3),(0,0),1.0);ZS=.046
def tex(img,g=.62,sat=1.2):
    f=cv2.imread(img).astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);f=l+(f-l)*sat;f=cv2.resize(f.clip(0,255),(z0.shape[1]*3,z0.shape[0]*3),interpolation=cv2.INTER_CUBIC);gy,gx=np.gradient(cv2.resize(z0,(f.shape[1],f.shape[0]))*ZS/3);sh=np.clip((1-gx*1.0-gy*.8)/np.sqrt(1+(gx*1.5)**2+(gy*1.5)**2),.42,1.35)[...,None];return (f*(.40+.60*sh)*1.06).clip(0,255).astype(np.uint8)
TX=tex(M+'ku13.png');LN=P3(z0,TX,ZS,haze=(226,212,196),sky=((172,112,56),(232,218,200)));LG=P3(z0,(TX*np.float32((.74,.66,.60))).astype(np.uint8),ZS,haze=(150,138,128),sky=((78,64,54),(142,130,120)))
_q=np.load(M+'kuflow.npz');FL,AC=_q['F'],_q['A'];FW=FL.shape[1]
def down(x,y,n=900):                                      # follow the water downhill from one place (height-map pixels)
    c=int(y/2)*FW+int(x/2);o=[]
    while c>=0 and len(o)<n:o.append((c%FW*2+1.,c//FW*2+1.));c=FL.flat[c]
    P=np.array(o,float)
    if len(P)>8:k=np.ones(5)/5;P=np.stack([np.convolve(np.pad(P[:,i],2,'edge'),k,'valid') for i in(0,1)],1)
    return P
C0=(640.,545.);_g=np.random.default_rng(5);SD=[]
while len(SD)<150:
    a,r=_g.random()*6.28,_g.random()**.5*125;SD.append(down(C0[0]+r*math.cos(a)*1.15,C0[1]+r*math.sin(a)*.62,420))
JN=(470.,535.)                                             # where the small stream leaves the slopes
def lv(L,t,*k):                                           # target x,y, angle, distance, height, focal, horizon
    x,y,a,d,h,f,ho=K(t,*k);a=math.radians(a);return L.view(x+d*math.cos(a),y+d*math.sin(a),L.H(x,y)*L.zs+h,x,y,f,ho)
# ---------- clouds made of lit noise balls
def _spr(seed,n=256):
    g=np.random.default_rng(seed);y,x=np.mgrid[-1:1:n*1j,-1:1:n*1j].astype(np.float32);r=np.hypot(x,y);h=np.sqrt(np.clip(1-r*r,0,1));ns=np.zeros((n,n),np.float32)
    for s,a in((60,.55),(28,.32),(13,.20),(6,.10)):q=cv2.GaussianBlur(g.normal(size=(n,n)).astype(np.float32),(0,0),s/2.2);ns+=a*q/q.std()
    d=np.clip((h*1.25-.30+.17*ns)/.85,0,1);al=(d*d*(3-2*d))*np.clip((1-r)/.3,0,1)*.92;hh=cv2.GaussianBlur(h*64+ns*9,(0,0),7.0);gx,gy=np.gradient(hh.T)[0].T*.0,np.gradient(hh)[0];gx=np.gradient(hh)[1];l=np.clip(.62+(gx*.22+gy*.50)/np.sqrt(1+gx*gx+gy*gy)+.03*ns,0,1.1);return al,l
SPR=[_spr(i) for i in range(7)]
def _tone(k,lo,hi):al,l=SPR[k];c=np.float32(lo)*(1-l[...,None])+np.float32(hi)*l[...,None];return np.dstack([c.clip(0,255),al*255]).astype(np.uint8)
TN=[[surf(np.ascontiguousarray(_tone(k,lo,hi))) for k in range(7)] for lo,hi in(((206,184,170),(255,255,255)),((166,146,134),(236,230,226)),((112,98,92),(190,180,174)),((66,58,56),(134,124,118)))]
def cloud3(c,v,Q,al=1.):                                   # Q: x,y,z(px units above sea), r, tone, seed
    o=[]
    for x,y,z,r,tn,s in Q:
        a,b=x-v.cx,y-v.cy;d=a*v.fx+b*v.fy
        if d<r*.4+4:continue
        X=W/2+(-a*v.fy+b*v.fx)/d*v.f;Y=v.hor-(z-v.cz)*v.f/d;R_=r*v.f/d
        if -R_<X<W+R_ and -R_<Y<H+R_:o.append((d,X,Y,R_,tn,s))
    for d,X,Y,R_,tn,s in sorted(o,key=lambda q:-q[0]):c.save();c.translate(X,Y);k=R_/128;c.scale(k,k);c.set_source_surface(TN[int(clip(tn,0,3))][s%7],-128,-128);c.get_source().set_filter(1);c.paint_with_alpha(al);c.restore()
def tower(t,cx,cy,zb,top,R0=70,dark=0.,n=150,seed=3,spread=1.):   # a storm cloud: flat dark base, bubbling tower, wide top
    g=np.random.default_rng(seed);o=[]
    for i in range(n):
        u=g.random()**.8;a=g.random()*6.28;rr=g.random()**.5;w=R0*(1.05-.35*math.sin(u*2.9)+(.75*max(0,u-.72)/.28 if spread>1 else 0));z=zb+u*(top-zb);r=R0*(.44+.24*g.random())*(1+.05*math.sin(t*1.1+i));o.append((cx+rr*w*math.cos(a+t*.05)+2*math.sin(t*.6+i),cy+rr*w*math.sin(a+t*.05),z,r,clip((1-u)*2.2*dark+(dark-.5)*1.4*(1-u)+(0 if u>.35 else 1.0),0,3),i))
    return o
def rainc(c,v,x,y,zt,zg,R_,t,al,n=520):                    # rain falling from the cloud on the slopes
    for i in range(n):
        a=RD[i%520];q=6.28*a[0]+i//520;rr=R_*a[1]**.5;X,Y_=x+rr*math.cos(q),y+rr*math.sin(q);u=(t*(1.7+.6*a[2])+a[3])%1;p=[]
        for z in(zt+(zg-zt)*u,zt+(zg-zt)*min(1,u+.10)):
            A,b=X-v.cx,Y_-v.cy;d=A*v.fx+b*v.fy
            if d<6:break
            p.append((W/2+(-A*v.fy+b*v.fx)/d*v.f,v.hor-(z-v.cz)*v.f/d))
        if len(p)==2:path(c,p);c.set_line_width(2.0+2.2*a[2]);rgb(c,(206,232,255),al*(.35+.4*a[2])*math.sin(math.pi*clip(u*.94+.03))**.8*(1-.75*a[1]**3));c.stroke()
def drop(c,x,y,q,col=(70,170,255),al=1.):
    if q<=.02:return
    r=30*q;c.new_path();c.move_to(x,y-r*2.4);c.curve_to(x+r*.35,y-r*1.4,x+r,y-r*.75,x+r,y);c.arc(x,y,r,0,math.pi);c.curve_to(x-r,y-r*.75,x-r*.35,y-r*1.4,x,y-r*2.4);c.close_path();g=C.RadialGradient(x-r*.35,y-r*.35,r*.1,x,y,r*1.6);g.add_color_stop_rgba(0,.80,.94,1,al);g.add_color_stop_rgba(1,*[k/255 for k in col],al);c.set_source(g);c.fill_preserve();c.set_line_width(max(1.5,r*.10));rgb(c,WH,.75*al);c.stroke()
def balloon(c,x,y,r,t,al=1.):
    w=1+.035*math.sin(t*9);c.save();c.translate(x,y);c.scale(w,2-w);c.new_path();c.move_to(0,r*1.12);c.curve_to(-r*1.25,r*.55,-r*1.15,-r,0,-r);c.curve_to(r*1.15,-r,r*1.25,r*.55,0,r*1.12);g=C.RadialGradient(-r*.35,-r*.4,r*.08,0,0,r*1.25);g.add_color_stop_rgba(0,.86,.96,1,.97*al);g.add_color_stop_rgba(.4,.36,.68,1,.93*al);g.add_color_stop_rgba(1,.08,.30,.72,.96*al);c.set_source(g);c.fill_preserve();c.set_line_width(7);rgb(c,WH,.8*al);c.stroke();path(c,[(-16,r*1.12),(16,r*1.12),(0,r*1.26)],True);rgb(c,(40,96,190),al);c.fill();c.restore()
ZG=LN.H(*C0)*ZS
def HOOK(t):
    v=lv(LG,t,(0,640,545,200,250,52,1150,1010),(5.6,640,545,186,215,46,1150,1010));f=v.draw(hz=(330,1000));c=ctx(f);cloud3(c,v,tower(t,C0[0]+20,C0[1],ZG+92,ZG+250,86,.9,150,3)+tower(t,C0[0]+120,C0[1]-150,ZG+100,ZG+200,70,.7,60,8)+tower(t,C0[0]+110,C0[1]+170,ZG+100,ZG+210,70,.7,60,9))
    if .9<t<1.02 or 1.1<t<1.16:c.set_source_rgba(1,1,1,.45);c.paint()
    label2(c,'WHAT IS A|CLOUDBURST?',150,W/2,250,t,.05,1.75,CYN)
    if t>1.55:
        k=pop(t,1.55,.4);pp=S(t,3.95,4.12);x,y=W/2,1190
        if pp<1:balloon(c,x,y,250*k*(1+.10*S(t,3.2,3.95)),t,1)
        else:
            for i in range(70):
                a=RD[i];u=t-4.1;q=6.28*a[0];s=420+620*a[1];drop(c,x+math.cos(q)*s*u,y+math.sin(q)*s*u+900*u*u,.5+.7*a[2],al=clip(1.6-u*1.2))
    label2(c,'DOES IT POP LIKE|A WATER BALLOON?',112,W/2,250,t,1.95,4.6,YE)
    if t>4.7:k=pop(t,4.72);c.save();c.translate(W/2,1190);c.scale(k,k);nosign(c,0,0,210);c.restore();hl(c,'NO!',300,t,4.72,99,RE,y=330)
    return f,c
def WIND(t):
    if t<8.95:
        cam=zc(t,(5.5,74.0,19.5,48,30,0),(7.4,75.5,24.5,66,36,2),(9.0,77.1,29.4,150,42,3));f=paint(cam,[BA],fog=.5);c=ctx(f);area(c,cam,B['INDIA'],YL,.04,5,.6);u=S(t,6.5,8.6)
        for i,P_ in enumerate(([(66,13),(70,19),(73.2,25.2),(76.4,31.0)],[(70,10),(73,17),(75,24),(77.0,31.0)],[(90,13),(88.6,20),(84.5,25.6),(78.2,30.6)],[(86,11),(85.5,19),(82,25.6),(77.8,30.8)])):
            q=[cam(*p)[:2] for p in bez(P_)];q=part(q,clip(u*1.15-.05*i))
            if len(q)>3:gline(c,q,CYN,15,.95);head(c,q,44,(40,150,235));path(c,q);c.set_dash((30,60),-t*300);c.set_line_width(7);rgb(c,WH,.9);c.stroke();c.set_dash([])
        hl(c,"IT'S THE MOUNTAIN",118,t,5.75,7.3,YE,y=250);label2(c,'WET AIR FROM|THE SEA...',130,W/2,260,t,7.45,8.95,CYN);return f,c
    v=lv(LN,t,(8.9,600,545,176,300,70,1200,960),(12.4,620,545,168,250,58,1200,960));f=v.draw(hz=(420,1100));c=ctx(f)
    for i in range(9):                                      # air runs into the slope and climbs
        y=470+i*19;P_=[]
        for j in range(60):
            x=380+j*6.;g_=max(LN.H(min(x+30,1000),y),LN.H(x,y));h=(g_-z0.min())*0+6+S(t,9.4,10.4)*0;P_.append((x,y,g_*ZS+9+max(0,x-600)*.55))
        u=((t-8.95)*.55+i*.07)%1.0;a,b=int(max(0,u*60-22)),int(min(60,u*60+1));q=[]
        for x,y_,z in P_[a:b]:
            p=v(x,y_,0,h=z/ZS)
            if p:q.append(p[:2])
        if len(q)>4:gline(c,q,CYN,8,.95*math.sin(math.pi*clip(u)));head(c,q,24,(40,150,235))
    label2(c,'...HITS THE|MOUNTAIN',134,W/2,260,t,9.05,10.45,YE);label2(c,'AND SHOOTS|UP!',170,W/2,290,t,10.6,12.35,CYN)
    cloud3(c,v,tower(t,C0[0]+60,C0[1],ZG+110,ZG+mix(115,170,S(t,10.8,12.4)),50,.1,60,3),S(t,10.8,11.8));return f,c
def GROW(t):
    u=S(t,14.4,18.3);v=lv(LN,t,(12.3,650,545,180,430,96,1150,1130),(15,650,545,176,620,150,1080,1230),(19.4,650,545,170,700,170,1060,1270));f=v.draw(hz=(900,1900));c=ctx(f);top=mix(150,560,u);cloud3(c,v,tower(t,C0[0]+30,C0[1],ZG+92,ZG+top,92,.15+.55*u,190,3,1.+.6*u))
    label2(c,'UP HERE IT IS|FREEZING',130,W/2,250,t,12.6,14.0,CYN);label2(c,'VAPOUR TURNS|TO WATER',130,W/2,250,t,14.1,15.9,WH)
    if t>16.2:                                             # height ruler
        k=S(t,16.2,16.6);X=118;y0,y1=1500,430;c.set_line_width(9);path(c,[(X,y0),(X,mix(y0,y1,S(t,16.2,18.0)))]);rgb(c,YE,k);c.stroke()
        for i in range(0,16,5):
            y=mix(y0,y1,i/15)
            if S(t,16.2,18.0)>=i/15-.01:path(c,[(X-24,y),(X+24,y)]);c.set_line_width(8);rgb(c,YE,k);c.stroke();lay(c,f'{i} km' if i else '0',50,X+105,y,t,16.25+i*.11,19.5,0)
        hl(c,f'{int(round(mix(8,15,S(t,16.5,18.0))))} KM TALL',160,t,16.35,19.2,YE,y=250)
    return f,c
def skyin(t,dk):                                            # inside the cloud
    g=np.linspace(0,1,H,dtype=np.float32)[:,None,None];a=np.float32((206,190,178))*(1-dk)+np.float32((112,98,90))*dk;b=np.float32((168,146,130))*(1-dk)+np.float32((62,52,48))*dk;f=np.empty((H,W,4),np.uint8);f[...,:3]=np.broadcast_to(a*(1-g)+b*g,(H,W,3));f[...,3]=255;c=ctx(f)
    for i in range(46):
        q=RD[i+60];r=230+330*q[2];x=((q[0]*1.5+t*.018*(1+q[3]))%1.5-.25)*W;y=((q[1]*1.4-t*.07*(1+q[2]))%1.4-.2)*H;c.save();c.translate(x,y);c.scale(r/128,r/128);c.set_source_surface(TN[int(clip(round(.6+dk*2+q[3]*.6),0,3))][i%7],-128,-128);c.paint_with_alpha(.62);c.restore()
    return f,c
def INSIDE(t):
    dk=S(t,22,27.8);fall=t>28.95;f,c=skyin(t,dk);w=1-S(t,28.95,29.9)
    for i in range(9):                                      # upward wind
        a=RD[i+30];x=(i+.5)/9*W+20*math.sin(i*2);u=(t*(.55+.2*a[2])+a[3])%1;y=H*1.15-u*H*1.35;P_=[(x+16*math.sin(j*.5+t*3+i),y+j*22) for j in range(17)][::-1];k=S(t,20.9,21.5)*w
        if k>.02:gline(c,P_,(255,170,80),13,.85*k);c.save();c.set_line_width(1);q=P_[-1];path(c,[(q[0],q[1]-52),(q[0]-34,q[1]+6),(q[0]+34,q[1]+6)],True);rgb(c,(255,150,50),k);c.fill_preserve();c.set_line_width(5);rgb(c,WH,k);c.stroke();c.restore()
    n=int(mix(46,150,S(t,24.8,27.9)));gr_=mix(.55,1.25,S(t,22.5,28))
    for i in range(n):
        a=RD[i+110];x=a[0]*W*1.06-30;y=420+a[1]*1350;tq=t-19.3;d=60*S(t,19.4+a[2]*.4,20.8) if t<21.1 else 60*(1-S(t,21.1,22.0));y+=d+(16+10*a[2])*math.sin(t*(2.2+a[3])+i*1.7)
        if fall:u=max(0,t-29.0-.7*a[2]);y+=1500*u*u+200*u
        drop(c,x+8*math.sin(t*1.7+i),y,gr_*(.55+.75*a[3]))
    label2(c,'DROPS WANT|TO FALL...',140,W/2,260,t,19.5,20.95,CYN);label2(c,'BUT STRONG WIND|HOLDS THEM UP',122,W/2,260,t,21.2,24.5,HOT);label2(c,'FILLING UP...',140,W/2,250,t,24.95,26.25,WH);label2(c,'HEAVIER...',170,W/2,260,t,26.4,27.95,YE);hl(c,'THEN SUDDENLY...',120,t,28.3,29.35,WH,y=250);label2(c,'THE WIND|GETS WEAK',150,W/2,280,t,29.5,30.8,RE);return f,c
def POUR(t):
    v=lv(LG,t,(30.8,640,545,196,300,66,1150,1000),(33.4,640,545,190,250,58,1150,1000));f=v.draw(hz=(360,1050));c=ctx(f);u=S(t,30.95,31.5);cloud3(c,v,tower(t,C0[0]+20,C0[1],ZG+96,ZG+280,92,1.,170,3));rainc(c,v,C0[0]+10,C0[1],ZG+110,mix(ZG+100,ZG-12,u),74,t,.95*u,1500)
    if 31.95<t<32.03 or 32.2<t<32.26:c.set_source_rgba(1,1,1,.5);c.paint()
    label2(c,'ALL THE WATER|AT ONCE!',150,W/2,270,t,31.15,99,CYN);return f,c
def GAUGE(t):
    if t<37.2:
        v=lv(LG,33.4+(t-33.3)*.3,(33.4,640,545,190,250,58,1150,1000),(35,640,545,186,240,56,1150,1000));f=v.draw(hz=(360,1050));f[...,:3]=(cv2.GaussianBlur(f[...,:3],(0,0),9)*.8).astype(np.uint8);c=ctx(f);rain(c,t,-60,W+60,.8,n=330);u=S(t,34.6,36.7);x0,x1,y0,y1=W/2-150,W/2+150,620,1620;rr_(c,x0-14,y0-14,x1-x0+28,y1-y0+28,40);rgb(c,(235,245,252),.30);c.fill();h=u*.72*(y1-y0);c.rectangle(x0,y1-h,x1-x0,h);rgb(c,(40,140,245),.92);c.fill()
        path(c,[(x0+j*10,y1-h+7*math.sin(j*.5+t*6)) for j in range(31)]+[(x1,y1-h+20),(x0,y1-h+20)],True);rgb(c,(120,200,255),1);c.fill();rr_(c,x0-14,y0-14,x1-x0+28,y1-y0+28,40);c.set_line_width(12);rgb(c,WH,.95);c.stroke()
        for i in range(0,14):y=y1-i/14*(y1-y0);path(c,[(x1-(80 if i%5==0 else 42),y),(x1,y)]);c.set_line_width(7);rgb(c,WH,.95);c.stroke()
        k=int(round(mix(60,100,S(t,34.9,36.6))));hl(c,f'{k} MM OF RAIN',150,t,34.7,37.1,CYN,y=250);hl(c,'IN JUST 1 HOUR',130,t,33.9,37.1,YE,y=440);return f,c
    v=lv(LN,t,(37.1,600,545,186,300,210,1150,860),(42.8,600,545,176,280,200,1150,860));f=v.draw(hz=(520,1300));c=ctx(f);s=78*S(t,37.5,38.6)   # 5 km x 5 km = 25 sq km (1 pixel = 32 m)
    if s>3:
        Q=[(C0[0]-s-20,C0[1]-s),(C0[0]+s-20,C0[1]-s),(C0[0]+s-20,C0[1]+s),(C0[0]-s-20,C0[1]+s)];E=[(mix(a[0],b[0],i/40),mix(a[1],b[1],i/40)) for a,b in zip(Q,Q[1:]+Q[:1]) for i in range(40)]
        q=[v(*p,6) for p in E];q=[p[:2] for p in q if p];path(c,q,True);rgb(c,(60,170,255),.26);c.fill();[gline(c,z_,CYN,11,1.) for z_ in v.line(E+E[:1],6,slack=1.3)]
    label2(c,'IN ONE SMALL AREA:|20-30 SQ KM',118,W/2,255,t,37.6,40.4,CYN);label2(c,'THIS IS CALLED A|CLOUDBURST',134,W/2,260,t,40.6,42.75,YE);return f,c
def pools():
    m=Mesh();grid(m,-900,900,-300,2600,12,(196,186,164),5,0)
    for j in range(40):
        for i in range(-10,10):
            x,y=i*34+17,j*62;m.box(x,y,0,27.5,53,.5,(238,236,228));m.quad((x-12.5,y-25,.56),(x+12.5,y-25,.56),(x+12.5,y+25,.56),(x-12.5,y+25,.56),(40,164,220),6)
            for l in range(1,8):m.box(x-12.5+l*3.125,y,.57,.22,49,.10,(236,70,60) if l%2 else (250,250,250))
    return m.arr()
def POOL(t):
    u=S(t,43.1,46.3);v=V3((mix(4,30,u),mix(-52,-150,u),mix(17,430,u**1.5)),(mix(17,0,u),mix(8,620,u),0),1150,mix(1050,1030,u));f=v.draw(POOLS(),DAY,t,sb=(0,mix(60,900,u),mix(120,1300,u)));c=ctx(f);k=int(round(mix(620,800,S(t,43.6,45.9))/10)*10);hl(c,f'ABOUT {k}',170,t,43.4,47.4,YE,y=240);label2(c,'OLYMPIC POOLS|IN 1 HOUR',124,W/2,470,t,43.9,47.4,CYN);return f,c
_P=[None]
def POOLS():
    if _P[0] is None:_P[0]=pools()
    return _P[0]
def plain():
    m=Mesh();g=np.random.default_rng(4);
    for i in range(-9,10):
        for j in range(-2,16):m.quad((i*46,j*40-40,0),(i*46+45,j*40-40,0),(i*46+45,j*40-1,0),(i*46,j*40-1,0),[(112,152,70),(138,162,80),(92,136,62),(176,164,96)][g.integers(4)],7)
    grid(m,-2000,2000,-400,2400,10,(120,148,78),0,-.2)
    for i in range(80):tree(m,(g.random()-.5)*700,30+g.random()*520,1.1+g.random(),i)
    for i in range(18):m.box((g.random()-.5)*300,40+g.random()*200,0,9,8,5+3*g.random(),(226,206,176),top=(176,92,70))
    return m.arr()
PLN=plain()
def SPREAD(t):
    if t<49.5:
        v=V3((-10+(t-47.5)*5,-60,34),(6,60,0),1150,960);m=Mesh();h=.10+.35*S(t,47.6,49.2);grid(m,-900,900,-60,1200,10,(96,150,176),6,h);f=v.draw(join(PLN,m.arr()),dict(DAY,sunc=(.7,.68,.66),top=(.34,.42,.52),hor=(.66,.70,.74)),t,sb=(0,120,260));c=ctx(f);rain(c,t,-60,W+60,.5,n=170);label2(c,'ON FLAT LAND|IT SPREADS OUT',126,W/2,260,t,47.65,49.5,GR);return f,c
    v=lv(LN,t,(49.4,590,540,182,300,190,1150,860),(53.8,530,540,176,250,160,1150,860));f=v.draw(hz=(520,1300));c=ctx(f);u=(t-49.7)/3.2
    for i,P_ in enumerate(SD):                              # every slope sends its water to the same stream
        n=len(P_);a=int(clip(u*1.25-.25*RD[i][0])*n)
        if a<4:continue
        q=[tuple(p) for p in P_[:a]]
        for z_ in v.line(q[::2],5,slack=1.12):path(c,z_);c.set_line_width(5);rgb(c,(110,205,255),.75);c.stroke();path(c,z_);c.set_dash((10,46),-t*190);c.set_line_width(4);rgb(c,WH,.95);c.stroke();c.set_dash([])
    st=down(720,549,420)
    for z_ in v.line([tuple(p) for p in st[:int(len(st)*clip(u*1.05))]][::2],6,slack=1.12):gline(c,z_,(40,150,255),mix(6,17,S(t,51.4,53.4)),.95)
    label2(c,'BUT IN MOUNTAINS|EVERY SLOPE...',120,W/2,255,t,49.8,51.5,WH);label2(c,'...FEEDS|ONE STREAM!',150,W/2,280,t,51.7,53.75,CYN);return f,c
# ---------- a small mountain stream
def vy(x,y):return 9*np.sin(y*.021)+4*np.sin(y*.05+1)
def hf(x,y):
    d=np.abs(x-vy(x,y));s=np.clip(d-5.5,0,None);return y*.035-1.6*np.exp(-(d/5.0)**4)+np.where(x>vy(x,y),np.minimum(s*.10,2.4)+np.clip(s-26,0,None)*.62,np.minimum(s*.13,1.6)+np.clip(s-13,0,None)*.85)+.35*np.sin(x*.31)*np.cos(y*.27)+np.clip(s-20,0,60)*.10*np.sin(x*.07+y*.05)
def gorge():
    m=Mesh();g=np.random.default_rng(7);xs=np.linspace(-150,150,151);ys=np.linspace(-70,420,164);X,Y=np.meshgrid(xs,ys);Z=hf(X,Y);P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);ce=T.mean(1);dd=np.abs(ce[:,0]-vy(ce[:,0],ce[:,1]));col=np.where((dd<8)[:,None],np.float32((150,140,126)),np.where((dd>60)[:,None],np.float32((104,112,84)),np.float32((104,140,70))));m.add(T,col/255.,5)
    for i in range(150):y=-50+g.random()*400;s=1 if g.random()<.5 else -1;x=vy(0,y)+s*(4+3.5*g.random());r=.5+1.3*g.random()**2;m.ball(x,y,hf(x,y)+r*.25,r*1.2,r,r*.8,tuple([int(130+40*g.random())]*3),n=8,m=5,mat=5,j=.4,seed=i)
    n=0
    while n<230:
        y=-20+g.random()*430;s=1 if g.random()<.5 else -1;x=vy(0,y)+s*(20+110*g.random()**.8)
        if s>0 and 8<y<120 and x<48:continue
        z=float(hf(x,y));q=1.2+.9*g.random();m.cyl(x,y,z-.4,.25*q,1.8*q,(96,72,52),n=5);[m.cyl(x,y,z+(1.0+j*1.5)*q,(1.7-.42*j)*q,2.2*q,(int(34+18*g.random()),int(82+26*g.random()),int(50+12*g.random())),n=7,r2=.05,mat=0) for j in range(3)];n+=1
    for x,y,r in((20,34,8),(27,52,-6),(21,72,14),(34,38,4),(33,70,-10)):
        z=float(hf(x+vy(0,y)*.0,y));m.box(x,y,z-1,8,7,5,(224,196,150),rot=r,mat=0);a_=math.radians(r)
        for q in(-1,1):m.box(x+q*2*math.cos(a_)-3.6*math.sin(a_)*-1*0,y-3.55+q*2*math.sin(a_),z+1.6,1.3,.2,1.4,(64,84,104),rot=r)
        A=lambda u,w,h:(x+u*math.cos(a_)-w*math.sin(a_),y+u*math.sin(a_)+w*math.cos(a_),z+h)
        for s in(-1,1):m.quad(A(-4.8,s*4.4,3.7),A(4.8,s*4.4,3.7),A(4.8,0,6.6),A(-4.8,0,6.6),(62,110,150))
        for u in(-4,4):m.add([[A(u,-3.5,4),A(u,3.5,4),A(u,0,6.4)]],(214,186,140))
    return m.arr()
GOR=gorge();STM=dict(sun=(-.4,-.5,.75),sunc=(.46,.47,.50),amb=(.46,.50,.56),top=(.26,.31,.38),hor=(.55,.60,.65),fog=.0022)
def stream(lev,t,col):                                      # moving water; higher level reaches wider
    m=Mesh();ys=np.linspace(-70,420,124);xs=np.linspace(-1,1,9);w=5.5+np.clip(lev+1.5,0,None)*3.6;X=vy(0,ys)[:,None]+xs[None]*w;Y=np.repeat(ys[:,None],9,1);am=.05+.13*max(0,lev+.6);Z=Y*.035+lev+am*(np.sin(Y*.9-t*13+X*.7)+.8*np.sin(Y*.37-t*8.5-X*1.1)+.6*np.sin(X*2.1+t*7+Y*1.7));P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];m.add(np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]),col,6);return m.arr()
def foam(c,v,t,lev,n=150):
    n=int(n*2.2)
    for i in range(n):
        a=RD[(i*7)%520];y=(a[0]*330-t*17*(1+.4*a[1]))%330-40;x=vy(0,y)+(a[2]-.5)*2*(5+2.6*max(0,lev+1));z=y*.035+lev+.25;p=v.seen(x,y,z,3.)
        if p:r=clip((.5+.9*a[3])*v.f/p[2],1,60);c.save();c.translate(p[0],p[1]);c.scale(1,.30);g=C.RadialGradient(0,0,0,0,0,r*1.5);g.add_color_stop_rgba(0,.95,.96,.97,.62);g.add_color_stop_rgba(.5,.95,.96,.97,.32);g.add_color_stop_rgba(1,.95,.96,.97,0);c.set_source(g);c.new_path();c.arc(0,0,r*1.5,0,7);c.fill();c.restore()
def FLOOD(t):
    if t<57.9:
        u=S(t,54.9,57.2);lev=mix(-1.25,1.35,u);v=V3((-5+(t-53.7)*1.1,-34-(t-53.7)*.6,8.4+u*2.2),(7,40,3.6),1150,1010);col=tuple(int(mix(a,b,u)) for a,b in zip((96,160,176),(150,112,76)));f=v.draw(join(GOR,stream(lev,t,col)),STM,t,sb=(6,50,95),rock=3.);c=ctx(f);foam(c,v,t,lev,int(40+190*u));rain(c,t,-60,W+60,.65,n=240);hl(c,'A SMALL STREAM...',120,t,53.9,55.0,CYN,y=250);label2(c,'A RIVER IN|MINUTES!',160,W/2,290,t,55.4,57.8,RE);return f,c
    v=V3((0+(t-58)*.8,-22-(t-58)*.4,8.6),(11,34,3.4),1150,1010);lev=mix(-.4,1.35,S(t,59.4,62.2));m=Mesh();x,y=10.6,13.;z=float(hf(x,y));m.add([[(x-2.4,y-2,z),(x+2.4,y-2,z),(x,y-2,z+3.1)],[(x-2.4,y+3,z),(x+2.4,y+3,z),(x,y+3,z+3.1)]],(214,96,30));m.quad((x-2.4,y-2,z),(x-2.4,y+3,z),(x,y+3,z+3.1),(x,y-2,z+3.1),(255,150,40));m.quad((x+2.4,y-2,z),(x+2.4,y+3,z),(x,y+3,z+3.1),(x,y-2,z+3.1),(240,120,34))
    cr=(17.5,20.);f=v.draw(join(GOR,stream(lev,t,(150,112,76)),m.arr(),moved(CARS[0],*cr,float(hf(*cr))+.05,70)),STM,t,sb=(6,40,80),rock=3.);c=ctx(f);foam(c,v,t,lev,190);rain(c,t,-60,W+60,.6,n=220);p=v(x,y,z+1.4)
    label2(c,'REMEMBER THIS',120,W/2,250,t,58.1,59.4,WH);label2(c,'HEAVY RAIN IN|MOUNTAINS?',130,W/2,260,t,59.5,61.35,CYN);label2(c,'NEVER STOP BESIDE|A STREAM!',130,W/2,265,t,61.5,99,RE)
    if t>61.6 and p:k=pop(t,61.6);c.save();c.translate(*p[:2]);c.scale(k,k);c.set_line_width(34);[ (path(c,[(-s*105,-105),(s*105,105)]),rgb(c,WH,1),c.set_line_width(46),c.stroke(),path(c,[(-s*105,-105),(s*105,105)]),rgb(c,RE,1),c.set_line_width(30),c.stroke()) for s in(1,-1)];c.restore()
    return f,c
CUT=[5.5,8.95,12.35,19.3,30.9,33.35,37.2,43.0,47.45,49.5,53.8,57.95]
SCN=[HOOK,WIND,WIND,GROW,INSIDE,POUR,GAUGE,GAUGE,POOL,SPREAD,SPREAD,FLOOD,FLOOD]
