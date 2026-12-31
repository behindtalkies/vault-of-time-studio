import size;size.tall(52.5)
from station import *
CYN,WB=(50,200,255),(60,160,255)
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def KM(t,*k):
    T=[q[0] for q in k];P=np.array([q[1:] for q in k],float);n=len(k);i=int(np.clip(np.searchsorted(T,t,'right')-1,0,n-2));h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):
        if j in(0,n-1):return P[0]*0
        a=(P[j]-P[j-1])/(T[j]-T[j-1]);b=(P[j+1]-P[j])/(T[j+1]-T[j]);return np.where(a*b>0,2*a*b/np.where(np.abs(a+b)<1e-9,1,a+b),0)
    return (2*w**3-3*w*w+1)*P[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*P[i+1]+(w**3-w*w)*h*m(i+1)
def cam(t,*k):                                                    # look at x,y from distance d with a down angle: time,x,y,d,down,yaw,f, screen height of the target
    x,y,d,dn,yw,f_,sy=KM(t,*k);a=math.radians(dn);b=math.radians(yw);gd=d*math.cos(a);cz=d*math.sin(a);return V3(x-gd*math.sin(b),y-gd*math.cos(b),cz,yw,f_,sy-cz*f_/gd)
yof=lambda i:(N_-1-i)*GAP                                         # slot 0 = front (far end)
E0=list(range(N_));_o=[i for i in range(N_) if KIND[i]!='G'];_g=[i for i in range(N_) if KIND[i]=='G'];E1=[0]*N_
for s,i in enumerate(_o[:9]+_g+_o[9:]):E1[i]=s
def place(i,t):                                                   # where coach i is: y, lift
    if t<11.6 or t>29.9:return yof(E0[i]),0.
    if t<29.0 and t>14.0 and t<27.5:return yof(E1[i]),0.
    a,b,t0=(E0,E1,11.75) if t<20 else (E1,E0,27.6);g=KIND[i]=='G';u=smooth((t-t0-(.05*(i%4) if g else .45))/(1.7 if g else 1.0));return mix(yof(a[i]),yof(b[i]),u),(26 if g else 0)*max(0,math.sin(math.pi*u))**.45
RP=np.random.default_rng(31).random((420,8));NP=np.random.default_rng(32).normal(size=(420,2));COLS=[(255,140,40),(250,250,250),(240,80,110),(120,210,90),(255,214,60),(170,110,230),(70,200,220)]
def doors(E):return [yof(E[i])+d for i in range(N_) if KIND[i]=='G' for d in(1.,11.)]
D1,D0=sorted(doors(E1)),sorted(doors(E0))
def pos(i,t):
    a=RP[i];n=NP[i];x0,y0=7+a[0]*17,8+a[1]*(GAP*N_-14)
    j=int(a[2]*8);x1,y1=4.9+abs(n[0])*4.2,D1[j]+n[1]*3.4;half=0 if y1<MID else 4;k=half+int(a[3]*4);x2,y2=4.9+abs(n[0])*3.6,D0[k]+n[1]*3.2
    if t<27.5:
        u=smooth((t-15.9-.6*a[4])/(1.1+1.2*a[5]));x,y=mix(x0,x1,u),mix(y0,y1,u);mv=1 if .02<u<.98 else .35*(u>.5)
    else:
        u=smooth((t-29.6-.8*a[4])/(1.6+1.5*a[5]));w=math.sin(math.pi*u)*(5+8*a[6]);x,y=mix(x1,x2,u)+w,mix(y1,y2,u);mv=1 if .02<u<.98 else .2
    return x+.12*math.sin(t*7+i)*mv,y+.12*math.cos(t*6+i*2)*mv,mv
def off(i,t):                                                     # people getting off, trying to reach the gate
    a=RP[-1-i];n=NP[-1-i];t0=20.0+3.*a[0];d=D1[int(a[1]*8)];x1,y1=11+abs(n[0])*4,MID+n[1]*7+(4 if i%2 else -4);u=smooth((t-t0)/1.8);x,y=mix(3.4,x1,u),mix(d,y1,u)
    if t>30.2:w=smooth((t-30.2-1.4*a[2])/1.8);x,y=mix(x,30,w),mix(y,MID+n[1]*1.5,w)
    return (x,y,u,1. if t<31.5+1.4*a[2] else 0.)
def scene(t,v,np_=0,nf=0,num=0,trees=1,extra=None,jam=0.):
    f=np.empty((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);ground(c,v,t);S_=[]
    if jam>0:                                                     # red warning light on the crowded spot
        p=v(12,MID,1.2)
        if p:r=26*v.f/p[2];g=C.RadialGradient(p[0],p[1],5,p[0],p[1],r);k=jam*(.75+.25*math.sin(t*9));g.add_color_stop_rgba(0,1,.1,.05,.75*k);g.add_color_stop_rgba(1,1,.1,.05,0);c.save();c.translate(0,p[1]*.4);c.scale(1,.6);c.set_source(g);c.new_path();c.arc(p[0],p[1],r,0,7);c.fill();c.restore()
    if trees:
        for s,a,b,q in TRE:
            x,y=(-24-a*70 if s<0 else 50+a*70),-30+b*400
            S_.append((v.dep(x,y),lambda x=x,y=y,q=q:tree(c,v,x,y,q)))
    for i in range(N_):
        y,l=place(i,t);S_.append((v.dep(0,y+6)-(40 if l>1 else 0),lambda i=i,y=y,l=l:coach(c,v,y,KIND[i],l,num=(i+1 if num and t>num+.095*i else None))))
    S_.append((v.dep(0,yof(0)+18),lambda:engine_(c,v,yof(0)+GAP)));S_.append((v.dep(34,MID),lambda:gate(c,v)));S_.append((v.dep(4,MID+20),lambda:bridge(c,v)))
    for i in range(np_):x,y,m=pos(i,t);S_.append((v.dep(x,y)-.5,lambda x=x,y=y,m=m,i=i:man(c,v,x,y,COLS[i%7],t,RP[i,7]*6,m,(1 if i%5==0 else 2 if i%3==0 else 0))))
    for i in range(nf):
        x,y,u,al=off(i,t)
        if u>0 and al>0:S_.append((v.dep(x,y)-.5,lambda x=x,y=y,i=i:man(c,v,x,y,(60,190,255),t,RP[i,7]*6,1,2)))
    for e in(extra or []):S_.append(e)
    S_.sort(key=lambda a:-a[0]);[g() for d,g in S_ if d>2];return f,c
def tree(c,v,x,y,q):
    p=v(x,y,0)
    if not p or not(-90<p[0]<W+90 and -50<p[1]<H+300):return
    k=v.f/p[2]*(.8+.7*q);X,Y=p[:2];path(c,[(X-.35*k,Y),(X+.35*k,Y),(X+.2*k,Y-3*k),(X-.2*k,Y-3*k)],True);rgb(c,(112,78,52),1);c.fill()
    for dx,dy,r,sh in((0,-5,2.6,.8),(-1.3,-4.2,1.9,.92),(1.2,-4.4,1.9,1.),(-.3,-5.8,1.8,1.15)):c.new_path();c.arc(X+dx*k,Y+dy*k,r*k,0,7);rgb(c,mulc((78,146,70),sh*(.9+.2*q)),1);c.fill()
def tagw(c,v,s,x,y,z,t,a,b=99,col=RE,q=70,h=150):
    P=v(x,y,z);k=pop(t,a)*(1-S(t,b-.2,b))
    if not P or k<.02:return
    X,Y=P[:2];w=text(s,q,WH,XB)[1];path(c,[(X,Y),(X,Y-h*k)]);c.set_line_width(6);rgb(c,WH,1);c.stroke();rr_(c,X-(w/2+30)*k,Y-h*k-q*.75*k,(w+60)*k,q*1.35*k,22*k);rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();lay(c,s,q,X,Y-h*k-q*.07,t,a,b,0)
Y0,Y9=yof(21),yof(0)
def ring(c,v,ya,yb,t,a,b=99,col=YE):                              # glowing frame on the ground around some coaches
    k=pop(t,a)*(1-S(t,b-.2,b))
    if k>.02:P=[v(x,y,1.3) for x,y in((-4,ya),(6,ya),(6,yb),(-4,yb))];P=[p[:2] for p in P if p];len(P)==4 and gline(c,P+[P[0]],col,9,k*(.8+.2*math.sin(t*8)))
def A(t):
    v=cam(t,(0,2,Y0+10,34,24,14,1250,1150),(1.35,2,Y0+20,52,28,14,1250,1150),(2.4,6,MID,922,40.6,9,3200,1170),(6.6,6,MID,900,40.6,3,3200,1170)) 
    f,c=scene(t,v,0,num=0);tagw(c,v,'GENERAL',0,Y0+18,6,t,.12,1.5,RE,84,170);ring(c,v,Y9-GAP-1,Y9+13,t,2.0,99,YE);ring(c,v,Y0-1,Y0+GAP*2,t,2.75,99,YE);tagw(c,v,'FRONT',0,Y9+3,6,t,2.0,6.4,RE,64,110);tagw(c,v,'BACK',0,Y0+12,6,t,2.75,6.4,RE,74,120)
    label2(c,'WHY ONLY|THE ENDS?',150,W/2,300,t,2.95,4.35,YE);hl(c,"LET'S TEST IT!",146,t,4.5,6.4,CYN,y=270);return f,c
def B_(t):
    v=cam(t,(6.55,4,Y0+30,95,30,18,1300,1130),(8.2,4,Y0+60,120,32,18,1300,1130),(9.5,6,MID,922,40.6,8,3200,1170),(11.5,6,MID,905,40.6,4,3200,1170));f,c=scene(t,v,0,num=8.0 if t<10.0 else 0);tagw(c,v,'AC',0,MID,6,t,9.0,9.25,(214,150,20),60,120) if 0 else None;[tagw(c,v,q,0,y,6,t,10.0+.15*k,99,cc,54,90) for k,(q,y,cc) in enumerate((('GENERAL',Y0+12,RE),('SLEEPER',yof(17),(44,96,196)),('AC',MID,(206,140,10))))];hl(c,'A LONG TRAIN',140,t,6.7,8.05,CYN,y=270);hl(c,'22 COACHES',160,t,8.3,9.15,YE,y=270)
    if t>9.2:a,b=v(-7,Y0,.5),v(-7,Y9+GAP,.5);dim(c,a,b,S(t,9.3,10.2),YE);label2(c,'ABOUT HALF A|KILOMETRE LONG!',128,W/2,300,t,9.3,11.4,YE)
    return f,c
def Cc(t):
    v=cam(t,(11.4,6,MID,880,40.6,4,3200,1170),(13.7,6,MID,640,40,5,3000,1100),(16.0,8,MID,560,39,4,2900,1090),(18.9,10,MID,160,36,-6,1800,1100));f,c=scene(t,v,int(300*S(t,14.0,14.6)) if t<14.7 else 300,jam=S(t,17.6,18.4));label2(c,'ALL GENERAL|TO THE MIDDLE',134,W/2,300,t,11.55,13.95,RE);hl(c,'TRAIN STOPS...',134,t,14.2,15.0,CYN,y=270);label2(c,'HUNDREDS RUSH|TO ONE SPOT!',130,W/2,300,t,16.3,18.95,RE);tagw(c,v,'GENERAL',0,MID,7,t,14.3,18.9,RE,64,120);return f,c
def Dd(t):
    v=cam(t,(18.95,16,MID+4,120,36,18,1500,1080),(21.8,18,MID+6,110,36,24,1500,1080),(24.1,14,MID+2,92,38,12,1500,1080),(27.3,11,MID,62,42,2,1500,1100));f,c=scene(t,v,300,130 if t>19.9 else 0,jam=S(t,23.6,24.6));tagw(c,v,'EXIT GATE',27.5,MID,8,t,20.0,24.0,(30,130,70),68,130);tagw(c,v,'BRIDGE',6,MID+21,11,t,20.9,24.0,(30,100,190),62,130)
    hl(c,'AND THE EXIT?',138,t,19.1,20.7,CYN,y=250);label2(c,'ALSO NEAR|THE MIDDLE!',138,W/2,290,t,20.9,24.0,YE);label2(c,'GETTING ON +|GETTING OFF',130,W/2,290,t,24.25,25.95,OG);hl(c,'TOTAL JAM!',190,t,26.05,27.4,RE,y=290);return f,c
def Ee(t):
    v=cam(t,(27.4,6,MID,700,40,5,3000,1120),(29.6,6,MID,900,40.6,6,3200,1170),(31.5,6,MID,900,40.6,6,3200,1170),(33.7,14,MID,150,38,10,1600,1100));f,c=scene(t,v,300,130);label2(c,'HALF IN FRONT|HALF AT THE BACK',122,W/2,290,t,27.55,30.0,YE);hl(c,'CROWD SPLITS IN 2',116,t,30.25,31.75,CYN,y=270)
    if 29.8<t<31.9:
        for y0,y1 in((MID+18,Y9-6),(MID-18,Y0+26)):a,b=v(13,y0,1.5),v(13,y1,1.5);u=S(t,30.0,30.7);arrow(c,a[:2],(mix(a[0],b[0],u),mix(a[1],b[1],u)),CYN,20,.95*(1-S(t,31.6,31.9)))
    if t>31.8:
        a=[v(9,MID-14,1.3),v(27,MID-14,1.3),v(27,MID+7,1.3),v(9,MID+7,1.3)]
        if all(a):path(c,[p[:2] for p in a],True);rgb(c,(70,220,110),.42*S(t,31.9,32.4));c.fill()
    label2(c,'THE MIDDLE|IS CLEAR!',150,W/2,300,t,31.9,33.7,GR);return f,c
def Ff(t):
    if t<37.0:                                                    # low ride along the platform to the crowd at the front
        v=cam(t,(33.7,12,MID-6,64,24,8,1400,1180),(35.2,12,MID+50,60,22,6,1400,1180),(37.1,12,Y9-24,56,24,4,1400,1180));f,c=scene_ex(t,v,[None],[]);label2(c,'A RAILWAY OFFICIAL|GAVE THE SAME REASON',100,W/2,300,t,33.95,37.0,YE);return f,c
    v=cam(t,(37.0,16,MID,92,34,12,1500,1120),(41.1,14,MID-1,58,33,18,1500,1150));ex=[];u=clip((t-38.0)/2.2)
    for j,(dx,dy) in enumerate(((0,-2),(0,2),(3.2,0),(-3.0,.5))):x,y=mix(27,9,u)+dx,MID+dy-1;ex.append((v.dep(x,y),lambda x=x,y=y,j=j:man(c0[0],v,x,y,(250,250,250) if j<2 else (240,70,60),t,j,1 if u<1 else .1,0,1.25)))
    c0=[None]
    def st():
        X=mix(27,9,u);c=c0[0];quad(c,v,[(X-1,MID-2.6,2.6),(X+1,MID-2.6,2.6),(X+1,MID+.8,2.6),(X-1,MID+.8,2.6)],(250,250,250));quad(c,v,[(X-.3,MID-2,2.65),(X+.3,MID-2,2.65),(X+.3,MID+.2,2.65),(X-.3,MID+.2,2.65)],(230,40,40));quad(c,v,[(X-.9,MID-1.2,2.66),(X+.9,MID-1.2,2.66),(X+.9,MID-.6,2.66),(X-.9,MID-.6,2.66)],(230,40,40))
    ex.append((v.dep(18,MID-3),st));f,c=scene_ex(t,v,c0,ex);a,b=v(27,MID-8,1.4),v(8,MID-8,1.4);q=S(t,37.6,38.4);arrow(c,a[:2],(mix(a[0],b[0],q),mix(a[1],b[1],q)),GR,24,.75);label2(c,'IN AN|EMERGENCY...',142,W/2,290,t,37.2,38.7,RE);label2(c,'HELP REACHES|FASTER!',146,W/2,290,t,38.8,41.1,GR);return f,c
def scene_ex(t,v,c0,ex,n=200):                                          # same platform, people already at both ends
    f=np.empty((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);c0[0]=c;ground(c,v,t);S_=list(ex)
    for i in range(N_):S_.append((v.dep(0,yof(i)+6),lambda i=i:coach(c,v,yof(i),KIND[i])))
    S_+=[(v.dep(34,MID),lambda:gate(c,v)),(v.dep(4,MID+20),lambda:bridge(c,v))]
    for s,a,b,q in TRE:x,y=(-24-a*70 if s<0 else 50+a*70),-30+b*400;S_.append((v.dep(x,y),lambda x=x,y=y,q=q:tree(c,v,x,y,q)))
    for i in range(n):x,y,m=pos(i,40);S_.append((v.dep(x,y)-.5,lambda x=x,y=y,i=i:man(c,v,x,y,COLS[i%7],t,RP[i,7]*6,.2,(1 if i%5==0 else 0))))
    S_.sort(key=lambda a:-a[0]);[g() for d,g in S_ if d>2];return f,c
def G(t):                                                         # a family with bags walks to the far end
    y=mix(MID-52,Y0+34,clip((t-41.1)/5.8));v=cam(t,(41.1,12,MID-50,34,22,200,1250,1330),(43.0,12,MID-66,32,22,196,1250,1330),(46.9,11,Y0+36,42,27,188,1250,1300));c0=[None];ex=[]
    for dx,dy,col,b,q in((0,0,(255,140,40),1,1.15),(2.4,1.4,(240,80,140),2,1.1),(-2.2,2.2,(255,214,60),0,.78),(1.2,4.2,(90,190,110),1,1.1)):ex.append((v.dep(13+dx,y+dy),lambda dx=dx,dy=dy,col=col,b=b,q=q:man(c0[0],v,13+dx,y+dy,col,t,dx+3,1,b,q)))
    f,c=scene_ex(t,v,c0,ex)
    label2(c,'BUT THERE IS|A PROBLEM',140,W/2,290,t,41.25,42.95,RE);label2(c,'WITH ALL THE BAGS',112,W/2,270,t,43.2,44.7,OG);label2(c,'THE LONGEST|WALK!',160,W/2,300,t,44.85,46.9,YE);return f,c
def Hh(t):                                                        # t = the new clock here
    v=cam(t,(46.5,6,MID,922,40.6,9,3200,1170),(51.3,6,MID,880,40.6,3,3200,1170),(51.9,3,Y0+50,150,32,10,1700,1150),(52.5,2,Y0+10,34,24,14,1250,1150));f,c=scene_ex(47.,v,[None],[],n=200 if t<51.7 else 0)
    hl(c,'YOU TELL US!',160,t,46.65,47.8,CYN,y=270);label2(c,'WHERE SHOULD|GENERAL GO?',136,W/2,290,t,48.0,51.75,YE)
    for s_,ya,yb,a in(('FRONT?',Y9-GAP-1,Y9+13,50.05),('BACK?',Y0-1,Y0+GAP*2,50.55),('MIDDLE?',MID-20,MID+20,51.1)):ring(c,v,ya,yb,t,a,52.0,YE);tagw(c,v,s_,0,(ya+yb)/2,6,t,a,52.1,RE,70,110)
    return f,c
_N=[0,6.12,6.52,11.36,11.79,14.19,14.47,16.42,16.75,18.97,19.37,23.88,24.16,26.28,26.72,29.08,29.37,32.47,32.91,35.88,36.16,39.88,40.27,46.22,46.61,52.5]
_O=[0,6.34,6.74,11.18,11.61,13.82,14.1,16.0,16.32,18.63,19.03,23.93,24.22,27.03,27.46,29.95,30.24,33.37,33.8,36.8,37.08,40.81,41.21,46.52,46.9,52.8]
old=lambda t:float(np.interp(t,_N,_O));new=lambda t:float(np.interp(t,_O,_N))
CUT=[new(q) for q in(6.55,11.45,18.95,27.4,33.72,41.1)]+[46.5]
SCN=[(lambda t,f=f:f(old(t))) for f in(A,B_,Cc,Dd,Ee,Ff,G)]+[Hh]
