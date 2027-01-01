import size;size.tall(59.6)
from land3d import *
from g3d import *
M=KIT+'data/b3maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,HOT=(60,210,255),(255,120,40);SMK=(178,152,122)
# ---------- the land around Delhi in 3D (1 pixel = about 270 m, heights made stronger)
z0=np.load(M+'dlh9.npz')['z'].astype(np.float32);z0=cv2.GaussianBlur(cv2.medianBlur(np.clip(z0,120,7700),3),(0,0),1.9);Zs=6000*(np.clip(z0-150,0,None)/6000)**.74+90
def tex(img):
    f=cv2.imread(img).astype(np.float32);f=255*(f/255)**.72;l=f.mean(2,keepdims=True);f=l+(f-l)*1.22;f=cv2.resize((f*1.04+6).clip(0,255),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);gy,gx=np.gradient(cv2.resize(Zs,(f.shape[1],f.shape[0]))*.021*.5);sh=np.clip((1-gx*1.1-gy*.9)/np.sqrt(1+(gx*1.4)**2+(gy*1.4)**2),.45,1.4)[...,None];return (f*(.40+.60*sh)).clip(0,255).astype(np.uint8)
LD=P3(Zs,tex(M+'dl9.png'),.021,haze=(226,206,184),sky=((176,110,50),(232,214,194)))
def px(lo,la):m=QM['dl9'];N=256*2**m['z'];return (lo+180)/360*N-m['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-m['y0']
DEL=px(77.21,28.63);yy_,xx_=np.mgrid[0:LD.h,0:LD.w].astype(np.float32)
BW=np.exp(-(((xx_-DEL[0]-20)*.80+(yy_-DEL[1]+20)*.35)**2/230**2+((yy_-DEL[1]+20)*.86-(xx_-DEL[0]-20)*.42)**2/170**2)**1.5)*np.clip((420-z0)/140,0,1);BW=cv2.GaussianBlur(BW,(0,0),9)[::4,::4]
NS=np.random.default_rng(3).normal(size=(512,512)).astype(np.float32);NS=cv2.GaussianBlur(np.tile(NS,(3,3)),(0,0),9)[512:1024,512:1024].copy();NS=NS/NS.std()*.5
X_,Y_=np.meshgrid(np.arange(0,W,2,dtype=np.float32),np.arange(0,H,2,dtype=np.float32))
def smog(o,v,hl,de,t,al=1.,wind=0):                       # smoke lying in the bowl, thinner towards its edge
    D=v.D[::2,::2];s=(X_-W/2)/v.f;k=(v.hor-Y_)/v.f;d=np.minimum(D,1500);h0=(546)*v.zs+hl
    a0=np.where(k<0,(v.cz-h0)/np.maximum(-k,1e-5),1e9);L_=np.clip(d-a0,0,90);dm=np.clip(d-L_*.5,0,1500);x=v.cx+(v.fx-v.fy*s)*dm;y=v.cy+(v.fy+v.fx*s)*dm
    m=cv2.remap(BW*1.0,((x-wind)/4).astype(np.float32),((y-wind*.6)/4).astype(np.float32),cv2.INTER_LINEAR,borderValue=0);n=cv2.remap(NS,np.mod(x*.9+t*9,511).astype(np.float32),np.mod(y*.9+t*4,511).astype(np.float32),cv2.INTER_LINEAR)
    a=(1-np.exp(-L_*de*m*np.clip(1+n*.55,.6,1.7)))*al;a=cv2.resize(a,(W,H))[...,None];q=np.float32((178,188,196))*(1+.07*cv2.resize(n,(W,H))[...,None]);o[...,:3]=(o[...,:3]*(1-a)+q*a).clip(0,255);return o
def lv(t,*k):                                             # time, target lon, lat, angle, distance, height, focal, horizon
    lo,la,a,d,h,f,ho=K(t,*k);x,y=px(lo,la);a=math.radians(a);return LD.view(x+d*math.cos(a),y+d*math.sin(a),LD.H(x,y)*LD.zs+h,x,y,f,ho)
def tagl(c,v,s,p,t,a,b=99,col=YE,q=74,h=170,dx=0):
    P_=v(*px(*p),4)
    if P_:
        class o:pass
        tag3d(c,lambda *_:P_,s,(0,0,0),t,a,b,col,q,h,dx)
def crest(la0,la1,n=46):                                   # line along the snow peaks
    o=[]
    for u in np.linspace(0,1,n):
        lo=mix(76.6,81.0,u);x=px(lo,30)[0];r=slice(int(px(lo,33.0)[1]),int(px(lo,29.9)[1]));y=r.start+int(cv2.GaussianBlur(z0[r,int(x)-14:int(x)+15].max(1)[:,None],(0,0),3).argmax());o.append((x,y))
    o=np.array(o);k=np.ones(5)/5;return [tuple(p) for p in np.stack([o[:,0],np.convolve(np.pad(o[:,1],2,'edge'),k,'valid')],1)]
CR=crest(0,0);AR=[px(*p) for p in((75.35,26.55),(75.75,27.15),(76.05,27.55),(76.45,27.75),(76.75,28.0),(76.98,28.25),(77.12,28.48),(77.2,28.62))]
def ridge(c,v,P,col,u,w=14,up=40):
    P=part(P,u)
    for q in v.line(P,up,slack=1.25):gline(c,q,col,w,1.)
def skyline(c,v,col,u):
    m=v.D<1e8;y=np.where(m.any(0),m.argmax(0),H).astype(np.float32);y=cv2.GaussianBlur(y[None],(0,0),5)[0];P=[(x,float(y[x])-3) for x in range(0,int(W*u),9)]
    gline(c,P,col,13,1.)
def ring(c,v,u,col,al=1.):
    P=[(DEL[0]+20+math.cos(a)*250*math.cos(-.44)-math.sin(a)*165*math.sin(-.44),DEL[1]-20+math.cos(a)*250*math.sin(-.44)+math.sin(a)*165*math.cos(-.44)) for a in np.linspace(-2.2,-2.2+6.29*u,max(3,int(90*u)))]
    for q in v.line(P,60,slack=1.2):gline(c,q,col,11,al)
def BOWL(t):
    v=lv(t,(3.0,77.2,28.8,112,430,300,1300,560),(4.6,77.3,28.95,106,400,270,1300,560),(6.2,77.7,29.5,103,430,215,1400,560),(8.2,78.3,30.2,100,410,150,1500,620),(9.8,78.2,30.1,92,400,150,1500,620),(11.3,76.6,28.0,40,330,190,1400,560),(12.6,76.7,28.1,34,310,190,1400,560),(13.8,77.3,28.75,84,560,400,1300,620),(15.6,77.3,28.7,90,530,380,1300,620)) if t<17 else lv(t,(52.5,77.3,28.7,96,470,280,1400,560),(60,77.4,29.0,80,400,210,1400,560))
    f=v.draw(hz=(620,1500));late=t>17;de=.075 if not late else mix(.012,.075,S(t,56.0,58.0));f=smog(f,v,15,de*(1 if t<6 or late else mix(1,.42,S(t,6.1,7)) if t<12.8 else mix(.42,1.,S(t,12.8,14.4))),t);c=ctx(f)
    if 6.3<t<10.4:skyline(c,v,CYN,S(t,7.45,8.4));tagl(c,v,'HIMALAYA',(78.75,31.0),t,7.45,10.1,CYN,92,250);hl(c,'A WALL 6,000+ M HIGH',98,t,8.35,10.1,CYN,y=250)
    if 10.1<t<13.2:ridge(c,v,AR,OG,S(t,10.4,11.7),16,90);tagl(c,v,'ARAVALLI HILLS',(76.25,27.7),t,11.2,12.9,OG,80,250)
    if 12.7<t<15.7:ring(c,v,S(t,13.7,14.9),YE);tagl(c,v,'DELHI',(77.21,28.63),t,12.85,15.6,YE,96,260);label2(c,'LIKE A|GIANT BOWL',140,W/2,270,t,13.95,15.6,YE)
    if t<6.2:tagl(c,v,'DELHI',(77.21,28.63),t,3.2,4.75,YE,90,230);label2(c,'THE ANSWER IS|IN THE MAP',128,W/2,270,t,3.1,5.95,CYN)
    if late:
        for i in range(9):                                 # wind passes over the bowl
            u=((t-52.7)*.62+i*.111)%1;a=S(t,52.7,53.2)*(1-S(t,54.9,55.6));y=DEL[1]-190+i*48;x0=DEL[0]-420+900*u;P_=[(x0+j*9,y+x0*.12+j*1.1+7*math.sin(j*.35+i)) for j in range(16)]
            for q in v.line(P_,150,slack=1.5):gline(c,q,(200,240,255),7,.75*a*math.sin(math.pi*u))
        label2(c,'WIND CAN|SAVE DELHI',134,W/2,270,t,53.05,54.9,CYN);label2(c,'BUT WIND IS NOT|IN OUR HANDS',118,W/2,270,t,55.05,56.95,WH);hl(c,'SMOKE IS!',200,t,57.05,58.3,HOT,y=290);label2(c,"YOUR CITY'S|AQI TODAY?",140,W/2,280,t,58.4,99,YE);tagl(c,v,'DELHI',(77.21,28.63),t,52.7,58.3,YE,84,220)
    return f,c
# ---------- the city
TW=town(1);HAZY=dict(sun=(-.45,-.62,.62),sunc=(.80,.68,.50),amb=(.46,.45,.45),top=(.42,.50,.60),hor=(.74,.68,.60),fog=.0011);WIN=dict(HAZY,sunc=(.60,.56,.52),amb=(.44,.47,.53),top=(.36,.44,.56),hor=(.62,.64,.68));CLR=dict(DAY,fog=.00025)
def plant():                                              # factory with three chimneys
    m=Mesh();m.box(0,0,0,46,30,14,(150,156,166),mat=8);m.box(-6,0,14,30,18,7,(176,120,90),mat=8);[m.cyl(-26+i*13,24,0,3.2,52,(206,196,186),n=16,r2=2.2) or None for i in range(3)]
    for i in range(3):
        for z in(38,45):m.cyl(-26+i*13,24,z,2.62,3,(206,50,44),n=16,r2=2.5)
    m.box(26,-6,0,10,16,9,(196,176,150),mat=1);return m.arr()
PL=moved(plant(),90,150,0,0);TW2=join(town(1,skip=lambda x,y:60<x<120 and 120<y<180),PL)
CH=[(90-26+i*13,150+24,53) for i in range(3)]
def plume(t,z1,sp=7.,n=30,wx=.5,flat=None):               # chimney smoke; flat = height where it hits the lid and spreads
    o=[]
    for i,(x,y,z) in enumerate(CH):
        for j in range(n):
            u=((t*sp/60+j/n+i*.13)%1);h=z+u*(z1-z);r=3.2+u*17;X=x+wx*u*40+3*math.sin(j*2.1+t);Y=y+3*math.cos(j*1.7)
            if flat and h>flat-6:e=h-flat+6;h=flat-6-.05*r;X+=e*1.7*math.cos(j*2.4+i);Y+=e*1.7*math.sin(j*2.4+i);r+=e*.10
            o.append((X,Y,h,r,.40*(1-u)**.6*min(1,u*12)))
    return o
def exhaust(t,R0=240,n=90):
    g=np.random.default_rng(5);o=[]
    for i in range(n):
        a=g.random();r=int(g.integers(-3,4))*60;p=(g.random()-.5)*2*R0;u=(t*.45+g.random())%1;x,y=(p,r) if a<.5 else (r,p);o.append((x+3*u,y+2*u,1+u*13,1.6+u*6,.40*(1-u)))
    return o
JK=[(-2.3,-41,1),(-5.5,-38,3),(-2.3,-34.5,0),(-5.6,-30,5),(-2.3,-28,2),(-5.5,-20,0),(-2.3,-20.5,4),(-2.3,-13,1),(-5.5,-12,7),(-2.3,-6,0),(-5.5,-2,3),(-2.3,1,6),(-5.5,6,1),(-2.3,13,2),(-5.5,14,0)]
def JAM(t):return join(*[moved(CARS[k],x,y+(t-17.3)*1.1,0,90) for x,y,k in JK],*[moved(CARS[k],-x,-y-12-(t-17.3)*9,0,-90) for x,y,k in JK[::2]])
def TRK(t):u=t-18.55;return join(traffic(t,n=40),moved(CARS[7],-2.4,-30+u*21,0,90),moved(CARS[6],-5.6,-8+u*13,0,90),moved(CARS[0],2.6,60-u*20,0,-90))
def TDU(t):
    u=t-18.55;o=[]
    for i in range(80):
        y=-34+i*.62;a=u-(y+34)/21
        if a>0:o.append((-2.4+(RD[i][0]-.5)*(3+3*a),y,.4+a*1.7*RD[i][1]+.3,.7+a*2.6,.42*math.exp(-a*.75)*min(1,a*8)))
    return o
def JEX(t):
    o=[]
    for i,(x,y,k) in enumerate(JK):
        L=5.4 if k in(5,6) else 4.2 if k==7 else 2.2
        for j in range(7):u=(t*.8+j/7+i*.31)%1;o.append((x+.5+.5*math.sin(i+j),y+(t-17.3)*1.1-L-u*1.2,.4+u*2.6,.25+u*1.15,.55*(1-u)*min(1,u*8)))
    return o
def HOOK(t):
    v=V3((-40+t*9,-265+t*22,118-t*4),(18,60,40),1220,880);f=v.draw(join(TW2,traffic(t,n=140)),HAZY,t,(66,.0075,(184,166,144),.97),sb=(20,60,330));c=ctx(f);puffs(c,v,plume(t,140,9),(96,88,84),t,1.1);label2(c,"DELHI'S|SMOKE",190,W/2,300,t,.05,1.25,HOT);label2(c,"WHY CAN'T|IT ESCAPE?",160,W/2,290,t,1.3,3.0,YE);return f,c
def CITY(t):                                              # what fills the bowl
    if t<17.3:v=V3((-18+(t-15.6)*8,-190,92),(20,40,18),1300,930)
    elif t<18.55:v=V3((1.2,-50+(t-17.3)*3,3.4),(-3.2,-10,2.0),1150,930)
    elif t<19.75:v=V3((1.6,-36+(t-18.55)*7,2.2),(-2.6,8,2.4),1050,960)
    else:v=V3((20-(t-19.75)*10,40,58),(84,172,52),1250,980)
    f=v.draw(join(TW2,traffic(t,n=150) if not 17.3<=t<19.75 else JAM(t) if t<18.55 else TRK(t)),HAZY,t,(48,.0042,SMK,.95),sb=(20,60,330));c=ctx(f)
    if t<18.55:puffs(c,v,exhaust(t) if t<17.3 else JEX(t),(150,140,130) if t<17.3 else (92,88,86),t,1. if t<17.3 else 1.5)
    elif t<19.75:puffs(c,v,TDU(t),(206,176,132),t)
    else:puffs(c,v,plume(t,150),(120,112,108),t)
    label2(c,'EVERY DAY IT|FILLS WITH...',120,W/2,260,t,15.75,17.25,WH);hl(c,'CAR SMOKE',160,t,17.35,18.5,HOT,y=280);hl(c,'ROAD DUST',160,t,18.62,19.7,(255,190,90),y=280);hl(c,'FACTORY SMOKE',132,t,19.82,21.1,RE,y=280);return f,c
def half(t,win):                                           # one season, drawn full size then squeezed into half the picture
    v=V3((-30+(t-21.4)*3,-150,60),(26,60,46),1050,1000);L=WIN if win else CLR;f=v.draw(join(TW2,traffic(t,n=130)),L,t,(44,.012,SMK,.96) if win else None,sb=(20,60,330));c=ctx(f)
    puffs(c,v,plume(t,250,9) if not win else plume(t,120,6,flat=62),(128,118,112),t,.8 if win else .7);puffs(c,v,exhaust(t,n=60),(160,150,140),t,.6);c._s.flush();return f
def SPLIT(t):
    a=half(t,False);h=H//2;y0=520;f=np.empty((H,W,4),np.uint8);u=S(t,23.45,23.95);cut_=int(mix(H,h,u))
    if u>0:b=half(t,True)
    sy=int(mix(0,y0-60,u));f[:]=255;f[:cut_]=a[sy:sy+cut_] if sy+cut_<=H else a[H-cut_:]
    if u>0:f[cut_:]=b[y0-60:y0-60+H-cut_]
    c=ctx(f)
    if u>0:c.rectangle(0,cut_-7,W,14);rgb(c,WH,1);c.fill()
    hl(c,'SUMMER',150,t,21.55,25.95,YE,y=240);hl(c,'SAME CARS',110,t,22.2,23.5,WH,y=400)
    if u>.9:hl(c,'WINTER',150,t,23.9,25.95,CYN,y=h+150);label2(c,"CAN'T|BREATHE!",96,W*.74,h+330,t,24.6,25.95,HOT)
    return f,c
def plate(c,v,z,al,R1=330,col=(255,150,60),t=0):           # the warm lid: a see-through sheet at height z, glowing grid
    if al<=0:return
    n=12
    for i in range(n):
        for j in range(n):
            q=[v(-R1+2*R1*(i+a)/n+20,-215+2*R1*(j+b)/n,z+2.2*math.sin((i+a)*.9+(j+b)*.7+t*1.6)) for a,b in((0,0),(1,0),(1,1),(0,1))]
            if all(q):
                d=sum(p[2] for p in q)/4;k=al*clip(1.25-d/800,.25,1);path(c,q,True);rgb(c,col,.30*k+.06*k*math.sin(i*1.3+j*.8+t*3));c.fill_preserve();c.set_line_width(2.4);rgb(c,(255,214,150),.42*k);c.stroke()
def LID(t):
    z=62 if t>28.35 else mix(330,62,S(t,27.35,28.35)**1.4);sh=8*math.exp(-(t-28.35)*7)*math.sin((t-28.35)*60) if 28.35<t<29 else 0
    v=V3((-70+(t-26.2)*7,-255+(t-26.2)*5,124+sh*.3),(24,70,38+sh*.3),1150,900);dn=mix(.0018,.0105,S(t,28.3,33.0));f=v.draw(join(TW2,traffic(t,n=140)),WIN,t,(58,dn,SMK,.96),sb=(20,60,330));c=ctx(f)
    puffs(c,v,plume(t,150,8,flat=62 if t>27.9 else None),(120,112,108),t,.95);puffs(c,v,exhaust(t,n=70),(150,140,130),t,.6)
    if t>27.25:plate(c,v,z,S(t,27.25,27.6),t=t)
    label2(c,'IN WINTER...',150,W/2,270,t,26.35,27.3,CYN);label2(c,'A LID SHUTS|THE BOWL!',140,W/2,270,t,28.05,29.4,HOT)
    if 29.4<t<31.9:
        a=v(10,60,150);b=v(10,20,30);k=S(t,30.55,30.8);k2=S(t,29.55,29.8)
        glow(c,'COLD AIR',130,W/2,H*.66,t,29.6,31.8,CYN,-2);glow(c,'WARM AIR',130,W/2,H*.25,t,30.6,31.8,HOT,-2)
    if t>31.9:
        label2(c,"SMOKE CAN'T|GO UP",140,W/2,270,t,32.0,33.95,RE)
        for x,y,z_ in CH:
            for j in range(2):
                q=(t*1.1+j*.5)%1;p=v(x+6,y,56+q*8)
    return f,c
def tower():                                               # one ten-floor building, floors light up
    m=Mesh();grid(m,-300,300,-300,300,10,(150,142,120),2);m.box(30,34,0,22,18,32,(236,222,200),mat=1,top=(200,190,176));m.box(30,34,32,21,17,.9,(214,204,190));m.box(26,34,32.9,5,4,2.6,(214,204,190));m.cyl(35,36,32.9,1.3,2.2,(24,26,30),n=10)
    g=np.random.default_rng(4)
    for x,y,h in((-34,30,12.8),(92,30,12.8),(94,-30,16),(30,96,19.2),(-32,94,16),(90,94,12.8)):m.box(x,y,0,20,18,h,(int(200+30*g.random()),int(186+30*g.random()),170),mat=1,top=(180,172,160))
    for i in range(12):tree(m,(17 if i%2 else 45)+g.random()*2,14+i*3.6,.75+.2*g.random(),i)
    tree(m,-14,22,1.1,40);tree(m,-16,42,.9,41);return m.arr()
TOW=tower()
def TEN(t):
    v=V3((-8-(t-34)*.9,-46-(t-34)*.8,13),(29,30,mix(16,18,S(t,34,40))),1200,1010);f=v.draw(join(TOW,traffic(t,R0=180,n=46,seed=6)),WIN,t,(30,.017,SMK,.90),sb=(20,30,150));c=ctx(f);plate(c,v,30,S(t,37.0,37.6)*.9,R1=150,t=t)
    k=S(t,38.0,39.6)
    if k>0:                                                # measuring line beside the building
        a,b=v(17.6,23,0),v(17.6,23,30*k);gline(c,[a[:2],b[:2]],YE,10);[path(c,[(p[0]-26,p[1]),(p[0]+26,p[1])]) or (c.set_line_width(9),rgb(c,YE,1),c.stroke()) for p in(a,b)]
    n=int(clip((t-40.15)/1.05)*10+.01) if t>40.15 else 0;n=min(n,10)
    for i in range(n):                                     # count the floors
        q=[v(19,25,.35+i*3.2),v(41,25,.35+i*3.2),v(41,25,2.95+i*3.2),v(19,25,2.95+i*3.2)]
        if all(q):path(c,q,True);rgb(c,(255,210,70),.40);c.fill_preserve();c.set_line_width(5);rgb(c,YE,.95);c.stroke();X=(q[1][0]+q[2][0])/2+8;Y=(q[1][1]+q[2][1])/2;su,w,h=text(str(i+1),40,WH if i<9 else YE,XB)[:3];c.set_source_surface(su,X+16,Y-h/2);c.paint()
    label2(c,'SOME NIGHTS THIS|DECEMBER...',106,W/2,250,t,35.5,37.35,WH);hl(c,'THE LID: ONLY 30 M UP',98,t,38.35,40.1,HOT,y=250);hl(c,'= 10 FLOORS',150,t,40.25,42.2,YE,y=260);return f,c
def WINDY(t):
    u=S(t,43.0,46.4);L=mixL(WIN,CLR,u);v=V3((-60+(t-42.4)*7,-250+(t-42.4)*5,122),(26,70,44),1150,900);f=v.draw(join(TW2,traffic(t,n=140)),L,t,(mix(58,150,S(t,43.8,46)),.0105*(1-u)+.0002,SMK,.96),sb=(20,60,330));c=ctx(f)
    z=62+300*S(t,43.75,45.1);plate(c,v,z,1-S(t,44.4,45.2),t=t);w=42.9<t<49.5
    puffs(c,v,[(x+(z_-50)*2.2*S(t,42.7,43.4),y,z_,r*1.25,a) for x,y,z_,r,a in plume(t,130,9)],(128,118,112),t,.8)
    for i in range(26):                                    # fast wind lines and blown smoke
        a=RD[i+20];q=(t*(.85+.5*a[2])+a[3])%1;k=S(t,42.6,43.0)*(1-S(t,49.0,50.2))*math.sin(math.pi*q);P_=[]
        for j in range(14):
            p=v(-330+720*q+j*7,-120+a[0]*330,14+a[1]*120+3.5*math.sin(j*.5+i+t*3))
            if p:P_.append(p[:2])
        if len(P_)>3:gline(c,P_,(225,244,255),4.5+3*a[2],.62*k)
    if t<46:puffs(c,v,[(-260+((i*61+t*260)%720),-60+(i*37)%240,20+(i*23)%60,24+(i%5)*6,.34*(1-S(t,44.6,45.9))) for i in range(34)],SMK,t)
    hl(c,'THEN THE WIND CAME',108,t,42.6,43.75,CYN,y=260);label2(c,'THE LID|OPENED!',170,W/2,280,t,43.9,45.15,CYN)
    if t>45.25:
        k=pop(t,45.3)*(1-S(t,49.55,49.75));q=S(t,46.95,48.75);n=int(round(mix(344,130,q)));r=min(1,(344-n)/214);cc=tuple(int(mix(a,b,r)) for a,b in zip((235,50,50),(250,205,40)))
        if k>.02:c.save();c.translate(W/2,330);c.scale(k,k);rr_(c,-330,-190,660,380,60);rgb(c,(12,20,34),.80);c.fill_preserve();c.set_line_width(12);rgb(c,cc,1);c.stroke();su,w_,h_=text('DELHI AQI',70,WH,XB)[:3];c.set_source_surface(su,-w_/2,-165);c.paint();su,w_,h_=text(str(n),230,cc,BK)[:3];c.set_source_surface(su,-w_/2,-h_/2+50);c.paint();c.restore()
        K_=S(t,45.6,45.8)*(1-S(t,49.3,49.5))
        if K_>0:rr_(c,W/2-250,560,500,180,40);rgb(c,(12,20,34),.72*K_);c.fill()
        label2(c,'IN JUST|2 DAYS',78,W/2,650,t,45.6,49.5,WH,0);label2(c,'CLEANEST|DECEMBER DAY',134,W/2,280,t,49.85,52.75,GR);hl(c,'IN 11 YEARS',112,t,50.2,52.75,WH,y=530)
    return f,c
CUT=[3.02,15.6,17.3,18.55,19.75,21.4,26.2,34.1,42.4,52.8]
SCN=[HOOK,BOWL,CITY,CITY,CITY,CITY,SPLIT,LID,TEN,WINDY,BOWL]
