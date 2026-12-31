import size;size.tall(74.6)
from land3d import *
CY,OG2=(50,200,255),(255,140,35)                       # one colour for each drop, all the way through
BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));J=json.load(open(KIT+'data/h02_lines.json'))
M=KIT+'data/s2maps/';Q={q['n']:q for q in json.load(open(M+'meta.json'))}
SH=(77.1735,31.1046);MB=(73.66,17.92)
def tl(n,fe):m=Q[n];N=256*2**m['z'];la=math.degrees(math.atan(math.sinh(math.pi*(1-2*m['y0']/N))));return Lay(M+n+'.png',m['x0']/N*360-180,la,N/360,fe)
def pxy(n):m=Q[n];N=256*2**m['z'];return lambda lo,la:((lo+180)/360*N-m['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-m['y0'])
E9=tl('e9',300);match(E9,BA,None,1.0,60);E11=tl('e11',260);match(E11,E9,None,.95,120);G9=tl('g9',70);match(G9,BA,None,1.0,60)
def grade(a,g=.60,s=1.25,k=(.86,1.02,1.0)):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);return ((l+(f-l)*s)*np.float32(k)).clip(0,255).astype(np.uint8)
# ---------- real 3D land ----------
z_=cv2.GaussianBlur(np.load(M+'h13.npz')['z'].astype(np.float32),(0,0),1.6);S3=P3(z_,grade(cv2.imread(M+'e14.png')),.095);RX,RY=pxy('h13')(*SH);RZ=float(z_[int(RY),int(RX)])
g_=np.maximum(0,cv2.GaussianBlur(np.load(M+'gh11.npz')['z'].astype(np.float32),(0,0),1.1));GT=P3(g_,cv2.resize(grade(cv2.imread(M+'ge12.png'),.46,1.15,(.9,1.02,1.04)),(g_.shape[1]*2,g_.shape[0]*2)),.052);MX,MY=pxy('gh11')(*MB)
CR=J['crest'];i0=min(range(len(CR)),key=lambda i:math.hypot(CR[i][0]-RX,CR[i][1]-RY))
def smo(P,s=3):P=np.array(P);k=np.exp(-.5*(np.arange(-3*s,3*s+1)/s)**2);k/=k.sum();E=np.pad(P,((3*s,3*s),(0,0)),'edge');return [tuple(q) for q in np.stack([np.convolve(E[:,i],k,'valid') for i in(0,1)],1)]
CR=smo(CR[max(0,i0-95):i0+95]);N3,S3L=[tuple(q) for q in J['n3']],[tuple(q) for q in J['s3']];ca,cb=CR[len(CR)//2-14],CR[len(CR)//2+14]
a_=math.atan2(cb[1]-ca[1],cb[0]-ca[0]);DR=(math.cos(a_),math.sin(a_));C0=CR[len(CR)//2];NN=(N3[0][0]-S3L[0][0],N3[0][1]-S3L[0][1]);n_=(-DR[1],DR[0]);NN=n_ if n_[0]*NN[0]+n_[1]*NN[1]>0 else (-n_[0],-n_[1])   # points to the north side
def ln3(c,v,P,col,w=9,up=4,al=1.):
    for q in v.line([p for p in P],up):gline(c,q,col,w,al)
def orbit(t,*k):                                       # camera round the ridge: time, angle, distance, height, focal, horizon
    a,d,h,f,ho=K(t,*k);a=math.radians(a);return S3.view(C0[0]+d*math.cos(a),C0[1]+d*math.sin(a),RZ*S3.zs+h,C0[0],C0[1],f,ho)
def tear(c,x,y,q,col,al=1.):                           # a raindrop with glow and shine
    if q<=.02:return
    r=30*q
    for k,a in((3.4,.10),(2.5,.16),(1.8,.26)):c.new_path();c.arc(x,y,r*k,0,7);rgb(c,col,a*al);c.fill()
    def sh(e):c.new_path();c.move_to(x,y-r*2.5-e);c.curve_to(x+r*.35,y-r*1.45,x+r+e,y-r*.75,x+r+e,y);c.arc(x,y,r+e,0,math.pi);c.curve_to(x-r-e,y-r*.75,x-r*.35,y-r*1.45,x,y-r*2.5-e);c.close_path()
    sh(5*q);rgb(c,WH,al);c.fill();sh(0);rgb(c,col,al);c.fill();c.new_path();c.arc(x-r*.35,y+r*.02,r*.26,0,7);rgb(c,WH,.85*al);c.fill()
def ripple(c,x,y,t,a,col,q=1.):
    for j in range(3):
        u=(t-a-.12*j)/1.0
        if 0<u<1:c.save();c.translate(x,y);c.scale(1,.42);c.new_path();c.arc(0,0,(18+170*u)*q,0,7);c.restore();c.set_line_width(9*(1-u)+1);rgb(c,col if j else WH,.95*(1-u));c.stroke()
def grey(f,a):                                         # rainy light
    if a>0:g=f[...,:3].astype(np.float32);l=g.mean(2,keepdims=True);f[...,:3]=(g*(1-.45*a)+l*.45*a)*(1-.16*a)+np.float32([10,4,0])*a
    return f
n3p,s3p=N3[2],S3L[2]
def fall(c,v,t,p,ta,tb,col,q):                         # a drop falls from the sky and lands on the ridge
    X,Y,_=v(*p,3)
    if ta<t<tb:u=((t-ta)/(tb-ta))**1.7;tear(c,X,mix(-120,Y-20,u),q,col)
    elif t>=tb:ripple(c,X,Y,t,tb,col,q)
    return X,Y
# ---------- A: hook ----------
def A1(t):
    v=orbit(t,(0,200,360,190,1500,520),(3.8,184,235,135,1500,560));f=grey(v.draw(),1);c=ctx(f);rain(c,t,-60,W+60,.75,n=300)
    a=fall(c,v,t,n3p,-1.1,1.35,CY,1.45);b=fall(c,v,t,s3p,-.9,1.65,OG2,1.45)
    if t>1.35:u=S(t,2.5,3.7);ln3(c,v,part(N3,max(.004,u*.42)),CY,10);tear(c,*v(*part(N3,max(.004,u*.42))[-1],6)[:2],1.0,CY,1) if u<.35 else 0
    if t>1.65:u=S(t,2.5,3.7);ln3(c,v,part(S3L,max(.004,u*.42)),OG2,10);tear(c,*v(*part(S3L,max(.004,u*.42))[-1],6)[:2],1.0,OG2,1) if u<.35 else 0
    hl(c,'SHIMLA',150,t,.75,2.25,CY,y=300);hl(c,'SIDE BY SIDE',112,t,2.35,3.75,YE,y=300);return f,c
def cum(L):
    P=np.array(L);d=np.r_[0,np.cumsum(np.hypot(np.diff(P[:,0])*np.cos(np.radians(P[1:,1])),np.diff(P[:,1])))];return P,d/d[-1]
RT={k:cum(J[k]) for k in 'ABKD'}
def at(k,u):P,d=RT[k];return float(np.interp(u,d,P[:,0])),float(np.interp(u,d,P[:,1]))
def fr(k,p):P,d=RT[k];return float(d[np.argmin(np.hypot(P[:,0]-p[0],P[:,1]-p[1]))])
def river(c,cam,k,u,col,w=10,al=1.,t=0,head_=True,u0=0.):
    P,d=RT[k]
    if u<=u0 or al<=0:return
    i=(d>u0)&(d<u);L=[at(k,u0)]+[tuple(p) for p in P[i]]+[at(k,u)];S_=[];l=None
    for p in L:
        x,y,s=cam(*p)
        if s<=0 or s>12:continue
        x,y=clip(x,-4000,5000),clip(y,-5000,7000)
        if l is None or math.hypot(x-l[0],y-l[1])>5:S_.append((x,y));l=(x,y)
    S_.append(cam(*L[-1])[:2]);gline(c,S_,col,w,al);path(c,S_);c.set_dash((18,70),-(t*190)%88);c.set_line_width(w*.55);rgb(c,WH,.8*al);c.stroke();c.set_dash([])
    if head_:tear(c,*S_[-1],.95,col,al)
def painter(cam):return paint(cam,[BA,E9,G9,E11],al=[1,lz(cam,75,150),lz(cam,75,150),lz(cam,330,520)],fog=.15)
def india(c,cam,a,fi=.05,w=5):area(c,cam,B['INDIA'],YL,fi*a,w,a) if a>0 else None
def sea(c,cam,s,lo,la,t,a,b=99,col=CY,q=92):x,y,_=cam(lo,la);j=s.rfind(' ');[glow(c,s_,q,clip(x,250,W-250),y+(i-.5)*q*1.12,t,a+.08*i,b,col,-3) for i,s_ in enumerate((s[:j],s[j+1:]))]
def A2(t):
    cam=zc(t,(3.74,77.1,30.9,230,0,0),(4.6,75.4,29.2,95,8,-2),(6.2,72.6,27.0,58,8,-3),(7.3,77.3,26.6,45,6,0),(8.95,78.2,26.0,42,4,1));f=painter(cam);c=ctx(f);india(c,cam,R(t,4.0,4.5))
    river(c,cam,'A',S(t,3.7,6.2),CY,11,1,t,t<6.4);river(c,cam,'B',S(t,6.25,8.55),OG2,11,1,t)
    dot(c,cam(*SH),1,'Shimla',0,-74,72,RE);x,y,_=cam(67.5,24.0);splash(c,x,y,t,6.1,.55);x,y,_=cam(88.1,21.55);splash(c,x,y,t,8.45,.55)
    sea(c,cam,'ARABIAN SEA',68.8,21.0,t,4.7,8.95);sea(c,cam,'BAY OF BENGAL',86.0,18.4,t,7.4,8.95,OG2);return f,c
# ---------- B: the ridge is a roof ----------
def rp(a,b,h):return (C0[0]+DR[0]*a+NN[0]*b,C0[1]+DR[1]*a+NN[1]*b,h)
def roof(c,v,u,al):
    if al<=0:return
    top,ev,L,wd=RZ+mix(700,95,u),RZ+mix(610,-55,u),62,46;s=1 if DR[0]*math.cos(v.yaw)+DR[1]*math.sin(v.yaw)>0 else -1
    pt=lambda a,b,h:(lambda p:v(p[0],p[1],0,p[2])[:2])(rp(a*s,b,h));A,A_=pt(-L,0,top),pt(L,0,top)
    for sg,col in((1,CY),(-1,OG2)):
        e,e_=pt(-L,wd*sg,ev),pt(L,wd*sg,ev);path(c,[A,A_,e_,e],True);rgb(c,col,.55*al);c.fill();gline(c,[A,A_,e_,e],WH,6,al,True)
        for k in(.25,.5,.75):q=[pt(-L,wd*sg*k,mix(top,ev,k)),pt(L,wd*sg*k,mix(top,ev,k))];path(c,q);c.set_line_width(3);rgb(c,WH,.5*al);c.stroke()
        for j in range(3):                               # water sliding off the roof
            k=((mixt[0]-.0)*.9+j/3)%1;aa=(-L*.7,0,L*.7)[j];x,y=pt(aa,wd*sg*k,mix(top,ev,k)+6);tear(c,x,y,.62,col,al*min(1,(1-k)*5,k*8)) if u>.9 else 0
    path(c,[A,pt(-L,wd,ev),pt(-L,-wd,ev)],True);rgb(c,WH,.10*al);c.fill()
mixt=[0]
def B_(t):
    mixt[0]=t;v=orbit(t,(8.95,186,300,150,1500,540),(13.9,176,262,150,1420,560),(18.5,166,330,215,1350,520));f=v.draw();c=ctx(f)
    hl(c,'WHY?',190,t,9.15,10.0,OG,y=320);u=S(t,10.0,11.4);n=len(CR);m=n//2;q=CR[int(m-m*u):int(m+m*u)+1]
    if len(q)>2:ln3(c,v,q,YE,9,5,1-.55*S(t,14,15))
    hl(c,'THE RIDGE',130,t,10.3,12.25,YE,y=300);hl(c,'LIKE A ROOF',124,t,12.6,14.2,CY,y=300);roof(c,v,S(t,12.2,12.85),R(t,12.2,12.4)*(1-S(t,14.1,14.6)))
    w=S(t,14.4,17.9)
    if w>0:ln3(c,v,part(N3,w),CY,11);ln3(c,v,part(S3L,w),OG2,11)
    X,Y,_=v(*rp(-10,64,RZ-90)[:2]);x2,y2,_=v(*rp(-10,-64,RZ-90)[:2]);l=X<x2
    glow(c,'NORTH',92,clip(X,230,W-230),1330,t,15.0,18.6,CY,-3);glow(c,'SOUTH',92,clip(x2,230,W-230),1330,t,16.1,18.6,OG2,3);return f,c
# ---------- C, D: follow the drops ----------
def fol(k,K_):                                          # K_: time, place on the route, zoom, look-ahead lon, lat, tilt
    F=[(a,fr(k,p)) for a,p,*_ in K_];ts,us=zip(*F)
    def u(t):return float(K(t,*[(a,b) for a,b in F])[0]) if t<ts[-1] else us[-1]
    def cam(t):return zc(t,*[(a,p[0]+dx,p[1]+dy,z,ti,0) for a,p,z,dx,dy,ti in K_])
    return u,cam
def side(t,t0,t1,L,col,ang,nm_):
    v=orbit(t,(t0,ang[0],250,150,1500,560),(t1,ang[1],330,190,1450,520));f=v.draw();c=ctx(f);ln3(c,v,CR,YE,6,4,.5);ln3(c,v,part(L,.05+.95*S(t,t0-.2,t1+.1)),col,12)
    p=v(*part(L,.05+.95*S(t,t0-.2,t1+.1))[-1],8);tear(c,p[0],p[1],1.15,col) if p else 0;hl(c,nm_,130,t,t0+.1,t1,col,y=300);return f,c
uC,cC=fol('A',[(20.0,(76.98,31.24),620,-.04,0,0),(21.5,(76.62,31.40),470,-.03,0,8),(22.3,(76.36,31.35),330,-.05,-.05,10),(23.6,(74.9,31.05),125,-.2,0,12),(24.9,(70.6,28.7),74,.4,.2,8),(26.0,(68.4,26.6),76,.3,-.3,6),(26.9,(67.53,24.06),82,.9,-.3,2)])
def C_(t):
    if t<20.0:return side(t,18.45,20.0,N3,CY,(-62,-50),'NORTH DROP')
    cam=cC(t);f=painter(cam);c=ctx(f);india(c,cam,S(t,22.4,23.2));river(c,cam,'A',uC(t),CY,12,1,t)
    nm(c,cam,'Sutlej',84,76.93,31.17,t,20.1,21.8,-14);x,y,_=cam(76.433,31.41)
    if 21.3<t<23.4:pin(c,x,y,pop(t,21.4)*(1-R(t,23.2,23.4)));lay(c,'Bhakra Dam',88,x+40,y-190,t,21.5,23.3,-3)
    nm(c,cam,'Punjab',92,75.2,30.2,t,22.8,24.2,-4);nm(c,cam,'Indus',92,70.7,27.1,t,24.3,26.4,-50)
    x,y,_=cam(67.5,24.0);splash(c,x,y,t,26.75,.7);sea(c,cam,'ARABIAN SEA',66.6,21.6,t,25.6,27.36);return f,c
uD,cD=fol('B',[(28.95,(77.32,30.85),560,.03,0,0),(30.3,(77.55,30.46),400,.03,-.02,6),(31.5,(77.24,28.75),150,.1,-.2,8),(32.6,(78.02,27.2),125,.2,-.1,10),(34.2,(81.88,25.43),112,.1,.1,10),(35.4,(85.6,25.3),70,.2,-.4,8),(36.85,(88.1,21.55),78,-.6,-.3,3)])
def D_(t):
    if t<28.95:return side(t,27.36,28.95,S3L,OG2,(118,106),'SOUTH DROP')
    cam=cD(t);f=painter(cam);c=ctx(f);india(c,cam,S(t,30.9,31.6));river(c,cam,'B',uD(t),OG2,12,1,t);nm(c,cam,'Yamuna',84,77.72,30.42,t,29.3,30.9,-4,150,30)
    for s,p,a,b,dx in(('Delhi',(77.21,28.61),31.15,33.0,-150),('Agra',(78.01,27.18),32.05,33.7,-150),('Prayagraj',(81.85,25.44),33.2,35.2,-40),('Kolkata',(88.36,22.57),35.9,37.3,-190)):
        if a<t<b:dot(c,cam(*p),pop(t,a)*(1-R(t,b-.15,b)),s,dx,-76 if s!='Kolkata' else 0,76,RE)
    nm(c,cam,'Ganga',88,84.6,26.9,t,34.5,36.0,-3);x,y,_=cam(88.1,21.5);splash(c,x,y,t,36.6,.7);sea(c,cam,'BAY OF BENGAL',87.0,19.6,t,35.7,37.35,OG2);return f,c
# ---------- E: a few steps, 2,000 km ----------
def Ea(t):
    v=orbit(t,(37.35,140,150,85,1500,600),(40.15,152,120,75,1500,640));f=v.draw();c=ctx(f);ln3(c,v,CR,YE,7,3,.7);a,b=v(*N3[2],3),v(*S3L[2],3);ln3(c,v,part(N3,.3),CY,11);ln3(c,v,part(S3L,.3),OG2,11)
    dim(c,(a[0],a[1]-70),(b[0],b[1]-70),S(t,38.2,38.8),WH);tear(c,a[0],a[1]-8,1.35*pop(t,37.5),CY);tear(c,b[0],b[1]-8,1.35*pop(t,37.7),OG2);hl(c,'A FEW STEPS APART',112,t,38.2,40.1,YE,y=300);return f,c
def Eb(t):
    cam=zc(t,(40.15,77.2,30.6,150,0,0),(41.4,77.4,27.4,52,6,0),(44.65,77.8,25.4,43.5,3,0));f=painter(cam);c=ctx(f);india(c,cam,1);river(c,cam,'A',S(t,40.0,41.7),CY,11,1,t);river(c,cam,'B',S(t,40.0,41.7),OG2,11,1,t);dot(c,cam(*SH),1,'Shimla',0,-74,72,RE)
    a,b=cam(67.5,24.0)[:2],cam(88.1,21.55)[:2];u=S(t,41.9,43.0)
    if u>0:dim(c,(a[0],a[1]+70),(b[0],b[1]+70),u,YE)
    glow(c,'OVER 2,000 KM',124,W/2,(a[1]+b[1])/2+230,t,42.2,44.65,YE,0);return f,c
# ---------- F: the line that splits the country ----------
d0=fr('D',SH);uw=[(47.55,d0),(50.4,fr('D',(77.12,28.62))),(51.6,fr('D',(74.65,26.45))),(52.4,fr('D',(81.7,22.8))),(53.2,fr('D',(73.55,20.05))),(54.55,1.)]
def F(t):
    cam=zc(t,(44.65,78.2,27.6,56,2,0),(47.5,77.6,29.6,86,5,-1),(50.2,77.0,28.4,88,8,-1),(51.7,76.2,25.6,66,8,1),(53.1,76.4,22.4,50,5,0),(54.85,78.6,21.8,37.5,1,0));f=painter(cam);c=ctx(f);india(c,cam,1)
    u=float(np.interp(t,*zip(*uw))) if t>47.55 else d0;w=S(t,52.9,54.4)
    if w>0:                                             # two sides: which sea each side's rain goes to
        c.push_group();area(c,cam,B['INDIA'],OG2,.42,0,0);D=[at('D',k) for k in np.linspace(0,1,150)];P_=[cam(*p)[:2] for p in [(60,4),(60,45),(82,45),(82,32.2)]+D+[(77.5,4)]];c.set_operator(C.OPERATOR_ATOP);path(c,P_,True);rgb(c,CY,1);c.fill();c.set_operator(C.OPERATOR_OVER);c.pop_group_to_source();c.paint_with_alpha(w)
        [gline(c,[cam(*p)[:2] for p in L],YL,4,w,True) for L in B['INDIA'] if len(L)>60]
    dot(c,cam(*SH),1,'Shimla',150,-20,72,RE);hl(c,'NOT JUST SHIMLA',118,t,45.0,47.3,CY,y=1330)
    if t>47.55:
        river(c,cam,'D',u,WH,11,1,t,False,d0);p=cam(*at('D',u));c.new_path();c.arc(p[0],p[1],19,0,7);rgb(c,YE,1);c.fill()
        if w>0:river(c,cam,'D',d0,WH,8,w,t,False,0.)
    hl(c,'THE DIVIDE',124,t,47.9,49.9,YE,y=260);nm(c,cam,'Delhi Ridge',76,80.3,28.75,t,50.0,52.0,-3);nm(c,cam,'Aravalli',84,72.9,26.9,t,50.9,52.6,-48);nm(c,cam,'Western Ghats',70,71.3,16.2,t,52.4,99,72);return f,c
# ---------- G: Mahabaleshwar and the Krishna ----------
def Ga(t):
    a,d,h,f_,ho=K(t,(54.85,200,620,235,1500,470),(57.0,186,430,190,1500,470));a=math.radians(a);v=GT.view(MX+d*math.cos(a),MY+d*math.sin(a),h,MX,MY,f_,ho);f=v.draw();c=ctx(f);x,y,_=v(MX,MY,0);hl(c,'WESTERN GHATS',118,t,55.0,56.95,GR,y=290)
    q=pop(t,55.5);pin(c,x,y,q) if q>0 else 0;return f,c
uK,cK=fol('K',[(60.95,(73.8,17.99),330,.25,0,0),(62.9,(74.6,17.0),190,.3,0,6),(65.0,(77.4,16.4),105,.3,0,8),(67.5,(80.92,15.74),84,-.9,.1,3)])
def Gb(t):
    if t<60.95:
        cam=dive(t,56.99,58.6,(74.6,18.2),(73.42,17.92),130,430,(3,6),(0,-1),1.05);f=painter(cam);c=ctx(f);a=cam(*MB);b=cam(73.05,17.9);pin(c,a[0],a[1],1);lay(c,'Mahabaleshwar',84,clip(a[0],330,W-330),a[1]+110,t,57.1,99,-3);u=S(t,58.3,59.5);dim(c,a[:2],b[:2],u,CY)
        lay(c,'Arabian Sea',74,250,b[1]+300,t,58.0,99,-3);glow(c,'ONLY 65 KM',124,W/2,360,t,58.9,60.9,CY,-2);return f,c
    cam=cK(t);f=painter(cam);c=ctx(f);india(c,cam,S(t,62.4,63.4));river(c,cam,'K',uK(t),OG2,12,1,t);dot(c,cam(*MB),1,None,col=RE);hl(c,'OPPOSITE WAY',124,t,62.9,64.4,YE,y=260);nm(c,cam,'Krishna',88,75.3,17.5,t,61.2,64.6,-6)
    if t>64.4:glow(c,f"{int(1400*S(t,64.4,67.2)/10)*10:,} KM",150,W/2,300,t,64.45,68.2,YE,-2)
    x,y,_=cam(80.95,15.7);splash(c,x,y,t,67.2,.7);sea(c,cam,'BAY OF BENGAL',82.3,13.6,t,65.9,68.25,OG2);return f,c
# ---------- H: end, runs back into the first picture ----------
def H_(t):
    v=orbit(t,(68.2,176,230,130,1500,560),(71.4,188,290,150,1500,540),(74.6,200,360,190,1500,520));f=grey(v.draw(),1);c=ctx(f);rain(c,t,-60,W+60,.75,n=300);ln3(c,v,CR,YE,7,3,.8*(1-S(t,73.2,74.4)))
    k=1-S(t,73.6,74.5);ln3(c,v,part(N3,.03+.6*S(t,70.3,72.6)),CY,11,4,k) if t>69.9 else 0;ln3(c,v,part(S3L,.03+.6*S(t,70.3,72.6)),OG2,11,4,k) if t>70.2 else 0
    fall(c,v,t,n3p,68.7,69.9,CY,1.45);fall(c,v,t,s3p,69.0,70.2,OG2,1.45);hl(c,'ONE DROP',130,t,68.4,70.3,CY,y=300);hl(c,'WHICH SEA?',140,t,70.5,72.3,OG,y=300);hl(c,'A FEW STEPS DECIDE',106,t,72.4,74.5,YE,y=300);return f,c
CUT=[3.74,8.95,18.45,20.0,27.36,28.95,37.35,40.15,44.65,54.85,56.99,60.95,68.2]
SCN=[A1,A2,B_,C_,C_,D_,D_,Ea,Eb,F,Ga,Gb,Gb,H_]
