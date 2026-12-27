exec(open('/home/claude/t3dw.py').read());exec(open('/home/claude/lib36.py').read())
WO=Lay('wor.png',-179,83,11,0);AT=Lay('atl.png',-140,70,20,140);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150);NYC,ROM,LON,CAL=(-74.0,40.71),(12.5,41.9),(-.12,51.5),(-114.07,51.05)
Z3=np.load('Z.npy');Z3=np.ascontiguousarray((.35*Z3+.65*cv2.GaussianBlur(Z3,(0,0),3.2)).astype(np.float32));US3=P3(Z3,cv2.imread('T.png'),1/62.,np.zeros_like(Z3),haze=(220,200,178),sky=((180,118,54),(226,206,184)))
p3=lambda lo,la:((lo+180)/360*8192-475,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*8192-2161)
WA,CO=(255,120,30),(60,160,255)
def pm(cam,fog=.3,al=None):return paint(cam,[WO,AT,DAY],al=[1,1,lz(cam,18,30)],bg=(90,56,24),fog=fog)
def tint(f,a):                                          # a = (mask 0..1 HxW, colour bgr, strength)
    m,col,k=a;m=(m*k)[...,None];f[...,:3]=(f[...,:3]*(1-m)+np.float32(col)*m).astype(np.uint8);return f
def blob(cam,lo,la,rx,ry):                              # soft area on the map
    x,y,_=cam(lo,la);x1,_,_=cam(lo+rx,la);_,y1,_=cam(lo,la+ry);h,w=H//4,W//4;Y,X=np.mgrid[0:h,0:w].astype(np.float32);d=((X*4-x)/max(1,abs(x1-x)))**2+((Y*4-y)/max(1,abs(y1-y)))**2;return cv2.resize(np.exp(-d*1.2),(W,H))
def snowf(c,t,al,n=240):
    for x,y,z,w in RD[:n]:k=(t*(.16+.20*z)+y)%1;c.new_path();c.arc(((x+.05*math.sin(t*1.5+9*w))%1)*W,-40+k*(H+80),4+9*z,0,7);rgb(c,WH,al*(.45+.5*z));c.fill()
def palm(c,x,y,q,t,ph=0):
    if q<=.02:return
    sw=.05*math.sin(t*1.8+ph);c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.22);c.new_path();c.arc(0,0,90,0,7);c.restore();rgb(c,(0,0,0),.3);c.fill();T=(46+sw*300,-400)
    for w_,cc in((40,(96,64,38)),(26,(150,106,66))):c.new_path();c.move_to(0,0);c.curve_to(-20,-150,0,-290,*T);c.set_line_width(w_);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,cc,1);c.stroke()
    for i,a in enumerate((-2.95,-2.45,-1.95,-1.35,-.8,-.3,.12,3.0+.25)):
        L=230+20*(i%3);ex,ey=T[0]+L*math.cos(a+sw),T[1]+L*math.sin(a+sw)*.75+70;mx,my=T[0]+L*.55*math.cos(a+sw),T[1]+L*.62*math.sin(a+sw)-46;nx,ny=(ey-T[1]),-(ex-T[0]);d=math.hypot(nx,ny);nx,ny=nx/d*30,ny/d*30
        c.new_path();c.move_to(*T);c.curve_to(mx+nx,my+ny,mx+nx,my+ny,ex,ey);c.curve_to(mx-nx,my-ny,mx-nx,my-ny,*T);c.close_path();rgb(c,((34,118,52),(56,150,66),(28,98,46))[i%3],1);c.fill()
    for dx,dy in((-14,14),(12,18),(0,28)):c.new_path();c.arc(T[0]+dx,T[1]+dy,14,0,7);rgb(c,(112,70,36),1);c.fill()
    c.restore()
def sun(c,x,y,q,t):
    if q<=.02:return
    for i in range(12):a=i*math.pi/6+t*.3;path(c,[(x+q*96*math.cos(a),y+q*96*math.sin(a)),(x+q*142*math.cos(a),y+q*142*math.sin(a))]);c.set_line_width(17*q);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(255,214,70),1);c.stroke()
    c.new_path();c.arc(x,y,76*q,0,7);rgb(c,(255,204,50),1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke()
def same(t,cam,la,a,b):L=P(cam,[(lo,la) for lo in np.linspace(a,b,40)]);return L
def above(t,a,b_,Q,la,n,ln,z,col):                       # close look: the city sits above the other city's line
    cam=zc(t,(a,Q[0]-3.0*44/z,Q[1]-.3*44/z,z*.8,10,-2),(b_,Q[0]-1.8*44/z,Q[1]-.2*44/z,z*1.15,4,1));f=pm(cam);c=ctx(f);L=P(cam,[(lo,la) for lo in np.linspace(Q[0]-40,Q[0]+30,30)]);gline(c,L,YL,12);x,y,_=cam(*Q);_,y0,_=cam(Q[0],la);u=S(t,a+.35,a+.8);gline(c,[(x,y0),(x,mix(y0,y,u))],col,11);path(c,[(x-26,mix(y0,y,u)+34),(x,mix(y0,y,u)+4),(x+26,mix(y0,y,u)+34)]);c.set_line_width(12);rgb(c,WH,u);c.stroke();dot(c,(x,y),1,n,0,-96,124,col);lay(c,ln,84,300,y0+70,t,a+.1,b_,-1);glow(c,'Farther north',160,W/2,330,t,a+.15,b_,col);return f,c
def A(t):
    if 2.42<=t<4.25:return above(t,2.42,4.25,ROM,40.71,'Rome','New York line',44,WA)
    if t<4.25:
        cam=zc(t,(0,-31,42,10.6,16,-3),(2.2,-31,42,11.2,10,0),(4.25,-31,42,11.5,8,1));f=pm(cam);c=ctx(f);L=same(t,cam,40.71,-140,49);gline(c,part(L,S(t,-.3,1.7)),YL,10);dot(c,cam(*NYC),pop(t,.02,.3),'New York',40,-92,104,CO);dot(c,cam(*ROM),pop(t,.5,.3),'Rome',-20,-92,104,WA)
        glow(c,'Same line',185,W/2,330,t,1.0,2.35,YL);glow(c,'Rome: farther north',122,W/2,330,t,2.42,4.25,WA);return f,c
    if t<6.42:
        cam=zc(t,(4.25,-77,41.6,52,42,-4),(6.42,-75,41.2,64,38,3));f=pm(cam,.4);u=S(t,4.6,5.7);g=f[...,:3].mean(2,keepdims=True);hsv=f[...,:3].astype(np.float32);sea=(hsv[...,0]>hsv[...,1]*1.12)[...,None];w_=np.where(sea,hsv*.8,np.clip(g*.42*np.float32([1.06,1.0,.94])+np.float32([170,160,148]),0,255));f[...,:3]=(hsv*(1-u)+w_*u).astype(np.uint8);c=ctx(f);dot(c,cam(*NYC),1,'New York',-60,-100,124,CO);snowf(c,t,S(t,4.5,5.2));glow(c,'Freezing',200,W/2,330,t,5.15,6.42,CO);return f,c
    cam=zc(t,(6.42,12.6,41.4,72,46,-4),(8.0,12.4,41.7,84,42,3));f=pm(cam,.4);c=ctx(f);x,y,_=cam(*ROM);sun(c,850,620,pop(t,6.5,.35),t)
    for dx,dy,q,a in((-300,330,.95,6.95),(260,400,1.15,7.05),(-20,560,1.45,7.18)):palm(c,W/2+dx,y+dy,q*pop(t,a,.4),t,dx)
    dot(c,(x,y),1,'Rome',0,-92,130,WA);glow(c,'Palm trees',185,W/2,330,t,7.0,8.0,GR);return f,c
def lond(t):
    if t>10.45:return above(t,10.45,12.35,LON,51.05,'London','Calgary line',100,WA)
    cam=zc(t,(8.0,-57,42,8.5,12,2),(12.35,-57,43,8.6,8,-2));f=pm(cam);c=ctx(f);x,y,_=cam(*CAL);L=same(t,cam,51.05,-122,8);gline(c,part(L[::-1],S(t,9.2,9.9)),YL,9);dot(c,cam(*LON),pop(t,9.2,.3),'London',-20,-92,104,WA);dot(c,(x,y),pop(t,9.75,.3),'Calgary',60,-92,104,CO);glow(c,'Even stranger',150,W/2,330,t,8.3,10.3,YL);return f,c
GS=[(-88,25.5),(-83.5,24),(-80,25.5),(-79.2,29),(-76,34),(-68,38),(-55,41),(-40,46),(-26,51),(-14,55),(-5,59),(3,62)]
def smooth(Q,n=14):
    o=[]
    for i in range(len(Q)-1):
        a,b,c_,d=Q[max(0,i-1)],Q[i],Q[i+1],Q[min(len(Q)-1,i+2)]
        for u in np.arange(n)/n:o.append(tuple(.5*(2*b[k]+(c_[k]-a[k])*u+(2*a[k]-5*b[k]+4*c_[k]-d[k])*u*u+(3*b[k]-a[k]-3*c_[k]+d[k])*u**3) for k in(0,1)))
    return o+[Q[-1]]
def stream(c,L,t,col,w,al=1.,u=1.,sp=230,hd=1):          # glowing current with light moving along it
    L=[p[:2] for p in part(L,u)]
    if len(L)<3 or al<=0:return
    gline(c,L,col,w,al,core=tuple(int(v*.6+90) for v in col));path(c,L);c.set_dash((26,70),-(t*sp)%96);c.set_line_width(w*.42);rgb(c,WH,.9*al);c.stroke();c.set_dash([])
    if hd and al>.6:head(c,L,w*2.2,col)
GSs=smooth(GS)
def gulf(t):
    cam=zc(t,(12.35,-60,37,13.5,18,-3),(16.3,-38,45,12.3,12,2),(19.85,-30,48,16.5,10,-1));f=pm(cam);c=ctx(f);k=S(t,18.3,18.9);L=P(cam,GSs)
    for d in(-1,1):stream(c,[(p[0],p[1]+d*17) for p in L],t+d,(255,96,40),11,.55*(1-.6*k),S(t,13.1,16.1),210,0)
    stream(c,L,t,(255,84,34),24,1-.55*k,S(t,13.1,16.0));glow(c,'Gulf Stream',175,W/2,330,t,13.3,16.4,WA);glow(c,'It helps',185,W/2,330,t,16.6,17.45,GR);cross(c,W/2,960,170,pop(t,18.62,.26));glow(c,'Not the main reason',118,W/2,330,t,18.4,19.85,RE);return f,c
def cross(c,x,y,r,q):
    if q<=.02:return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc in((58,WH),(38,RE)):
        for s_ in(1,-1):path(c,[(x-r*q,y-s_*r*q),(x+r*q,y+s_*r*q)]);c.set_line_width(ww*q);rgb(c,cc,1);c.stroke()
def one(t):
    g=G_(t,(19.85,-75,34,560),(24.45,-38,42,640));f=g.draw(1.16);c=ctx(f);al=S(t,20.6,21.4)
    for i,(x,y,z,w) in enumerate(RD[:120]):
        la=33+27*y;lo=-180+(x*360+t*(26+14*z))%360;L=[g(lo+k*(5+7*w)/7,la+1.4*math.sin((lo+k)*.09),.02) for k in range(8)];L=[p for p in L if p[2]>.05]
        if len(L)>3:path(c,L);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(5+5*z);rgb(c,(236,248,255),al*(.4+.5*z));c.stroke()
    glow(c,'1. The wind',185,W/2,330,t,20.2,22.5,YL);glow(c,'West to east',165,W/2,330,t,23.05,24.45,WH);return f,c
def flowto(c,cam,t,Ls,col,a,b,w=17):
    for i,Q in enumerate(Ls):stream(c,P(cam,smooth(Q,9)),t+i*.4,col,w,1,clip(S(t,a,b)*1.15-.05*i,0,1),260)
def sea_(t):
    if t<29.1:
        cam=zc(t,(24.45,-27,49,15,22,-4),(29.1,-17,49,17.5,18,2));f=pm(cam);u=S(t,26.8,28.4);tint(f,(blob(cam,-26,47,20,11),(30,110,255),.68*u));c=ctx(f);flowto(c,cam,t,[[(-46,44),(-30,47),(-12,46),(0,47)],[(-46,50),(-30,53),(-14,52),(1,52)],[(-44,56),(-28,59),(-10,58),(7,59)]],WA,24.6,26.2,20)
        glow(c,'Over the ocean',150,W/2,330,t,25.7,27.2,WA);glow(c,'Stored heat',175,W/2,330,t,27.35,29.1,(255,90,30));x,y,_=cam(4,48.5);lay(c,'Europe',110,min(850,x+60),y+230,t,24.8,29.1,-3);return f,c
    cam=zc(t,(29.1,-97,46.5,17,24,3),(31.8,-88,43.5,21,20,-2));f=pm(cam);a=f[...,:3].astype(np.float32);g=a.mean(2,keepdims=True);lat=np.zeros((H,W,1),np.float32);land=(a[...,0:1]<a[...,1:2]*1.12);y0=cam(-90,37)[1];yy=np.arange(H,dtype=np.float32)[:,None,None];k=np.clip((y0-yy)/160+.5,0,1)*S(t,29.2,30.5);f[...,:3]=np.where(land,a*(1-k)+np.clip(g*.42*np.float32([1.06,1.0,.94])+np.float32([170,160,148]),0,255)*k,a*(1-.35*k)).astype(np.uint8);c=ctx(f)
    flowto(c,cam,t,[[(-121,48),(-106,49),(-91,45),(-77.5,41.2)],[(-119,55),(-104,55),(-88,50),(-76,45)],[(-119,42.5),(-105,43),(-90,40.5),(-78.5,38.2)]],CO,29.3,30.7,19);dot(c,cam(*NYC),1,'New York',10,96,96,RE);glow(c,'Frozen continent',145,W/2,330,t,30.4,31.8,CO);return f,c
def rock3(t,k,hz=(1500,2700),sc=1.):
    q=US3.view(*K(t,*k));q.zs=US3.zs*sc;f=q.draw(t,hz=hz);return q,f,ctx(f)
WV=smooth([(-139,46),(-126,48.5),(-114,52),(-104,48.5),(-94,41.5),(-84,36.5),(-75,37),(-62,43)])
WV2=smooth([(-139,46),(-126,48.5),(-114,52),(-104,48.5),(-94,41.5),(-84,36.5),(-74,37),(-60,43),(-42,51),(-24,56),(-8,56.5),(6,53)])
_rb=[None]
def river(t):
    if _rb[0] is None:
        n=cv2.resize(np.random.default_rng(3).normal(0,1,(60,34)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)[...,None];_rb[0]=np.clip(np.float32([196,124,34])*(1+.06*n)+np.random.default_rng(4).normal(0,3,(H,W,1)),0,255).astype(np.uint8)
    f=np.ascontiguousarray(np.dstack([_rb[0],np.full((H,W),255,np.uint8)]));c=ctx(f);cx,cy,Rr=470,1010,215;u=S(t,34.6,35.3)
    for i,y0 in enumerate(np.linspace(-900,900,37)):
        if abs(y0)<8:continue
        L=[]
        for x in range(-560,680,20):
            y=y0
            for _ in range(14):
                rr=x*x+y*y;y=y0/(1-Rr*Rr/max(rr,Rr*Rr*1.0008)) if rr>Rr*Rr*1.02 else math.copysign(math.sqrt(max(0,Rr*Rr*1.08-x*x))+abs(y0)*.25,y0)
                y=.5*y+.5*math.copysign(max(abs(y),abs(y0)),y0)
            y=y0*.5+math.copysign(math.sqrt(y0*y0*.25+Rr*Rr*(1 if abs(x)<Rr*1.5 else (Rr*1.5/abs(x))**2)*math.exp(-abs(y0)/420)*max(0,1-abs(x)/(Rr*2.6))),y0);L.append((cx+x,cy+y+5*math.sin(x*.02+t*3+i)))
        L=part(L,clip(u*1.2,0,1));path(c,L);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(7);rgb(c,(130,205,250),.38);c.stroke();path(c,L);c.set_dash((90,110),-(t*430+i*67)%200);c.set_line_width(9);rgb(c,WH,.85);c.stroke();c.set_dash([])
    k=pop(t,34.62,.35);c.save();c.translate(cx,cy);c.scale(k+.001,k+.001);c.save();c.scale(1,.9);c.new_path();c.arc(14,26,Rr*.93,0,7);c.restore();rgb(c,(6,30,60),.40);c.fill();P_=[(Rr*.90*(1+.07*math.sin(a*3+1)+.05*math.sin(a*7))*math.cos(a),Rr*.86*(1+.06*math.sin(a*4)+.04*math.sin(a*9))*math.sin(a)) for a in np.linspace(0,6.283,60)[:-1]]
    path(c,P_,True);g=C.LinearGradient(-Rr,-Rr,Rr,Rr);g.add_color_stop_rgb(0,.66,.62,.58);g.add_color_stop_rgb(1,.30,.28,.28);c.set_source(g);c.fill_preserve();c.set_line_width(9);rgb(c,WH,.75);c.stroke();path(c,[(x*.62-26,y*.58-34) for x,y in P_],True);rgb(c,(196,188,180),.55);c.fill();path(c,[(-40,-120),(-10,-30),(50,10),(40,90)]);c.set_line_width(7);rgb(c,(70,66,66),.6);c.stroke();c.restore()
    glow(c,'Like a rock in a river',118,W/2,330,t,35.3,36.95,WH);return f,c
def rocky(t):
    if t>34.55:return river(t)
    a,b_=p3(-109,41.5);x0,y0=p3(-94.5,37.5);q,f,c=rock3(t,((31.8,x0-60,y0-8,78,a,b_,1300,640),(34.6,x0-150,y0-36,62,a-20,b_+10,1300,700)),(420,1300),sc=mix(.25,1.25,S(t,32.7,34.0)));glow(c,'2. The Rockies',160,W/2,330,t,33.45,34.55,YL);return f,c
def bend(t):
    if t<41.7:
        cam=zc(t,(36.95,-106,47,18,24,-4),(41.7,-95,43,20,20,2));f=pm(cam);c0=S(t,38.8,40.6);tint(f,(blob(cam,-84,43,14,12),(255,170,70),.46*c0));c=ctx(f)
        for lo,la in((-120,52),(-117.5,49.5),(-115.5,47),(-113.5,44.5),(-110.5,42),(-107.5,39.5),(-106,37)):x,y,w=cam(lo,la);mount(c,x,y,.36*w)
        L=P(cam,WV);u=S(t,37.1,39.9)
        for d in(-46,0,46):stream(c,[(p[0],p[1]+d) for p in L],t+d*.01,CO if d==0 else (120,190,255),24 if d==0 else 12,1 if d==0 else .55,u*.9,260,d==0)
        glow(c,'Swings south',165,W/2,330,t,37.9,39.35,WH);glow(c,'Arctic cold',185,W/2,330,t,39.45,41.7,CO);return f,c
    cam=zc(t,(41.7,-60,45,11.4,18,-3),(45.0,-46,47,10.8,12,1));f=pm(cam);tint(f,(blob(cam,-84,43,14,12),(255,170,70),.42));tint(f,(blob(cam,2,50,16,11),(40,120,255),.46*S(t,43.8,44.7)));c=ctx(f)
    for lo,la in((-120,52),(-115.5,47),(-110.5,42),(-106,37)):x,y,w=cam(lo,la);mount(c,x,y,.24*w)
    L=P(cam,WV2);u=mix(.52,1,S(t,41.8,44.0));stream(c,L,t,(235,245,255),22,1,u);i=int(len(L)*.60);M=[p for p in part(L,u)];M=M[i:] if len(M)>i+4 else [];stream(c,M,t,WA,22,1) if M else 0
    glow(c,'Back north',175,W/2,330,t,42.1,43.6,WH);glow(c,'Warm air',190,W/2,330,t,43.7,45.0,WA);return f,c
def comp(t):
    a,b=p3(-109,41.5);x0,y0=p3(-94.5,37.5);sc=1.35*(1-S(t,47.5,48.7));q,f,c=rock3(t,((45.0,x0-90,y0-14,72,a,b,1100,800),(48.95,x0-130,y0-24,66,a-10,b,1100,810)),(500,1500),sc=max(.02,sc));c._s.flush();m=90
    g=cv2.resize(f,(W-2*m-0,int((W-2*m)*1.0)),interpolation=cv2.INTER_AREA) if 0 else f[330:330+920,m:W-m].copy();f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None,None];f[...,:3]=(np.float32([54,38,24])*(1-y)+np.float32([26,17,10])*y);f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f)
    def rr(x,y,w,h,r):c.new_path();c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.arc(x+w-r,y+r,r,1.5*math.pi,0);c.arc(x+w-r,y+h-r,r,0,.5*math.pi);c.arc(x+r,y+h-r,r,.5*math.pi,math.pi);c.close_path()
    rr(m-34,470,W-2*m+68,990,44);rgb(c,(206,212,220),1);c.fill();rr(m-16,488,W-2*m+32,954,30);rgb(c,(14,16,22),1);c.fill();c.rectangle(W/2-90,1460,180,110);rgb(c,(170,176,186),1);c.fill();rr(W/2-230,1560,460,34,16);rgb(c,(206,212,220),1);c.fill();c._s.flush();f[505:505+920,m:W-m]=g;c=ctx(f)
    k=(t*.35)%1;yy=505+920*k;gline(c,[(m,yy),(W-m,yy)],(90,255,190),4,.55);glow(c,'Computer test',160,W/2,330,t,45.9,47.35,(90,220,255));glow(c,'No mountains',160,W/2,330,t,47.65,48.95,RE);return f,c
def res(t):
    cam=zc(t,(48.95,-42,44,9.4,12,-2),(52.65,-33,45,9.7,8,1));f=pm(cam);tint(f,(blob(cam,-82,41,13,10),(30,120,255),.62*S(t,49.1,49.9)));tint(f,(blob(cam,6,50,17,12),(255,232,208),.86*S(t,50.9,51.7)));c=ctx(f);x,y,_=cam(-82,39);lay(c,'Eastern US',80,clip(x+30,240,800),y-150,t,49.1,52.65,-3);x,y,_=cam(3,48);lay(c,'Europe',92,clip(x,200,840),y-190,t,50.9,52.65,-3)
    glow(c,'Warmer',215,W/2,330,t,49.9,51.55,WA);glow(c,'Colder',215,W/2,330,t,51.6,52.65,CO);return f,c
def fin(t):
    if t<56.1:
        cam=zc(t,(52.65,-76.5,41.8,44,40,3),(56.1,-75.5,41.2,54,36,-3));f=pm(cam,.4);a=f[...,:3].astype(np.float32);g=a.mean(2,keepdims=True);land=a[...,0:1]<a[...,1:2]*1.12;f[...,:3]=np.where(land,np.clip(g*.42*np.float32([1.06,1.0,.94])+np.float32([170,160,148]),0,255),a*.8).astype(np.uint8);c=ctx(f);dot(c,cam(*NYC),1,'New York',-60,-100,124,CO);snowf(c,t,1);glow(c,'Next freeze',175,W/2,330,t,53.1,54.9,CO);return f,c
    cam=zc(t,(56.1,-93,42,20,34,4),(58.0,-91,41.5,22,30,0),(61.0,-90.5,41.2,22.5,28,-2));f=pm(cam,.35);c=ctx(f)
    for i,(lo,la) in enumerate(((-120,52),(-117.5,49.5),(-115.5,47),(-113.5,44.5),(-110.5,42),(-107.5,39.5),(-106,37))):x,y,w=cam(lo,la);mount(c,x,y,.46*w*pop(t,56.45+.05*i,.35))
    a,b=cam(*NYC),cam(-105.5,39.7);u=S(t,57.7,58.7);L=[(mix(a[0],b[0],k/30),mix(a[1],b[1],k/30)-150*math.sin(k/30*math.pi)) for k in range(31)];gline(c,part(L,u),YL,12) if u>0 else 0;dot(c,a,1,'New York',-50,92,96,CO);glow(c,'Blame the Rockies',135,W/2,330,t,56.4,58.2,YL);glow(c,'1,500+ miles',165,W/2,330,t,58.3,99,YL);return f,c
CUT=[2.42,4.25,6.42,8.0,10.45,12.35,19.85,24.45,29.1,31.8,34.55,36.95,41.7,45.0,48.95,52.65,56.1]
SCN=[A,A,A,A,lond,lond,gulf,one,sea_,sea_,rocky,rocky,bend,bend,comp,res,fin,fin]
