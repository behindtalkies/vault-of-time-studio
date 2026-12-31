import size;size.tall(58.4)
from land3d import *
CYN,PK,WB=(50,200,255),(255,110,170),(60,160,255)
M=KIT+'data/s6maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));LN=(76.508,19.9765)
def gr(a,g=.60,s=1.5,k=(.92,1.03,1.02)):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);f=(l+(f-l)*s)*np.float32(k);return ((f-118)*1.18+112).clip(0,255).astype(np.uint8)
def tl(n,fe):m=QM[n];N=256*2**m['z'];la=math.degrees(math.atan(math.sinh(math.pi*(1-2*m['y0']/N))));return Lay(gr(cv2.imread(M+n+'.png')),m['x0']/N*360-180,la,N/360,fe)
L9,L11,L15=tl('l9',260),tl('l11',200),tl('l15',240)
Zc=cv2.GaussianBlur(np.load(M+'lh14.npz')['z'].astype(np.float32),(0,0),1.5);h_,w_=Zc.shape;X0,Y0=617.8,638.9;T=cv2.resize(gr(cv2.imread(M+'l15.png')),(w_*2,h_*2)).astype(np.float32)
yy,xx=np.mgrid[0:h_,0:w_].astype(np.float32);r_=np.hypot(xx-X0,yy-Y0);Zf=Zc.copy();msk=r_<165;Zf[msk]=np.median(Zc[(r_>165)&(r_<190)])
for s in(40,25,14,8,8):b=cv2.GaussianBlur(Zf,(0,0),s);k=np.clip((178-r_)/22,0,1);Zf=Zf*(1-k)+b*k
R2=cv2.resize(r_,(w_*2,h_*2));raw=cv2.resize(cv2.imread(M+'l15.png'),(w_*2,h_*2)).astype(np.float32);lk=((raw[...,1]>raw[...,2]*1.12)&(R2<76)).astype(np.float32);lk=cv2.morphologyEx(cv2.morphologyEx(lk,cv2.MORPH_OPEN,np.ones((9,9))),cv2.MORPH_CLOSE,np.ones((15,15)));lk=cv2.GaussianBlur(lk,(0,0),1.6)[...,None]
rn=np.random.default_rng(5);ns=cv2.GaussianBlur(rn.normal(size=(h_*2,w_*2)).astype(np.float32),(0,0),2.2);ns=ns/ns.std()+.7*(lambda q:q/q.std())(cv2.GaussianBlur(rn.normal(size=(h_*2,w_*2)).astype(np.float32),(0,0),9))
def tint(c,a=.05):return np.float32(c)*(1+a*ns[...,None])
GREEN=T*(1-lk)+(T*.28+tint((112,158,56),.010)*.72)*lk;_sh=cv2.GaussianBlur(lk,(0,0),26);_sh=(_sh if _sh.ndim==3 else _sh[...,None]);PINK=T*(1-lk)+(T*.22+tint((150,112,206),.035)*.80)*(.70+.38*np.clip(_sh,0,1))*lk
ej=np.clip((230-R2)/90,0,1)[...,None]*.8;ry=(.5+.5*np.sin(np.arctan2(*(np.mgrid[0:h_*2,0:w_*2].astype(np.float32)/2-np.float32([Y0,X0])[:,None,None]))*23+ns*1.1))[...,None];DRY=T*(1-ej)+tint((104,124,146),.05)*(.82+.25*ry)*ej;bw=np.clip((112-R2)/20,0,1)[...,None];DRY=DRY*(1-bw)+tint((112,126,146),.035)*bw
_gy,_gx=np.gradient(Zc/9.0*2.);_n=1/np.sqrt(_gx**2+_gy**2+1);_s=np.clip((_gx*.55+_gy*.35+.76)*_n,0,1.2);SH=cv2.resize(cv2.GaussianBlur(_s,(0,0),1.2),(w_*2,h_*2))[...,None];DRY=DRY*(.30+.98*SH)*1.12;src=np.roll(T,(-430,330),(0,1));k=np.clip((205-R2)/50,0,1)[...,None];FLAT=T*(1-k)+src*k;gn=np.float32([.80,1.12,.92]);FLAT=FLAT*gn
def P_(Z,t):return P3(Z,t.clip(0,255).astype(np.uint8),2.3/9.0)
G3,K3,D3,F3=P_(Zc,GREEN),P_(Zc,PINK),P_(Zc,DRY),P_(Zf,FLAT);BZ=480.
def cam3(p,t,*k):a,d,h,f,ho=K(t,*k);a=math.radians(a);return p.view(X0+d*math.cos(a),Y0+d*math.sin(a),560*p.zs+h,X0,Y0,f,ho)
HZ=(650,1500)
def dr(v):return v.draw(hz=HZ)
def two(p,q,u,t,*k):
    v=cam3(p,t,*k);f=dr(v) if u<1 else None
    if u>0:g=dr(cam3(q,t,*k));f=g if f is None else cv2.addWeighted(f,1-u,g,u,0)
    return np.ascontiguousarray(f),v
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def fire(c,x,y,q,an,t):                                 # burning space rock, an = direction it comes from
    dx,dy=math.cos(an),math.sin(an)
    for i in range(46):
        u=i/45;L=u*q*13;w=q*(1.25-u)*1.05;j=math.sin(t*37+i*2.1)*q*.13;X,Y=x+dx*L-dy*j*u*2,y+dy*L+dx*j*u*2;col=(255,250,215) if u<.10 else (255,214,90) if u<.32 else (255,130,30) if u<.62 else (150,70,50);g=C.RadialGradient(X,Y,0,X,Y,w*1.35);al=.55*(1-u)**1.2;g.add_color_stop_rgba(0,*[v/255 for v in col],al);g.add_color_stop_rgba(1,*[v/255 for v in col],0);c.set_source(g);c.new_path();c.arc(X,Y,w*1.35,0,7);c.fill()
    pts=[(x+q*(.78+.2*math.sin(k*2.7))*math.cos(k*math.pi/5+t*1.5),y+q*(.78+.2*math.sin(k*2.7))*math.sin(k*math.pi/5+t*1.5)) for k in range(10)];path(c,pts,True);rgb(c,(92,66,54),1);c.fill_preserve();c.set_line_width(q*.13);rgb(c,(255,196,90),1);c.stroke()
    for k in range(3):c.new_path();c.arc(x+q*.35*math.cos(k*2.1+t*1.5),y+q*.35*math.sin(k*2.1+t*1.5),q*.15,0,7);rgb(c,(60,42,36),1);c.fill()
# ---------- moon ----------
def _moon(n=760):
    y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x-n/2)/(n/2-4);y=(y-n/2)/(n/2-4);r=np.hypot(x,y);z=np.sqrt(np.clip(1-r*r,0,1));hgt=np.zeros((n,n),np.float32);rg=np.random.default_rng(12)
    for i in range(170):
        a=rg.random()*6.28;d=math.sqrt(rg.random())*.95;R_=.012+.10*rg.random()**3.2;cx,cy=d*math.cos(a),d*math.sin(a);q=np.hypot((x-cx)/max(.3,math.sqrt(1-cx*cx)),(y-cy)/max(.3,math.sqrt(max(.05,1-cy*cy))))/R_;hgt+=R_*(np.where(q<1,(q*q-1)*.9,0)+.35*np.exp(-((q-1.03)/.16)**2))
    gy,gx=np.gradient(hgt*n/2.6);nn=cv2.GaussianBlur(rg.normal(size=(n,n)).astype(np.float32),(0,0),46);nn/=nn.std();lit=np.clip(x*-.42+y*-.38+z*.82-(gx*-.55+gy*-.5)*.62,0,1.2);alb=np.float32([196,202,206])*(1-.28*np.clip(nn+.2,0,1))[...,None];im=(alb*(.10+1.05*lit)[...,None]).clip(0,255);al=np.clip((1-r)*(n/2)/1.5,0,1)*255;return surf(np.dstack([im,al]).astype(np.uint8))
MO=_moon()
def moon(c,x,y,R_,al=1.):
    g=C.RadialGradient(x,y,R_*.9,x,y,R_*1.7);g.add_color_stop_rgba(0,.8,.88,1,.34*al);g.add_color_stop_rgba(1,.8,.88,1,0);c.set_source(g);c.new_path();c.arc(x,y,R_*1.7,0,7);c.fill();c.save();c.translate(x,y);c.scale(R_/380,R_/380);c.set_source_surface(MO,-380,-380);c.paint_with_alpha(al);c.restore()
def rock(c,x,y,q,seed,cols,t):
    if q<=.02:return
    rg=np.random.default_rng(seed);n=11;P0=[(150*(.82+.3*rg.random())*math.cos(k*6.283/n),118*(.82+.3*rg.random())*math.sin(k*6.283/n)) for k in range(n)];c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.22);c.new_path();c.arc(0,560,150,0,7);c.restore();rgb(c,(0,0,0),.35);c.fill();path(c,P0,True);rgb(c,WH,1);c.set_line_width(16);c.set_line_join(1);c.stroke()
    for k in range(n):a,b=P0[k],P0[(k+1)%n];m=(-18,-14);sh=.55+.45*max(0,math.cos(k*6.283/n+2.3));path(c,[a,b,m],True);rgb(c,tuple(int(v*sh) for v in cols[0]),1);c.fill_preserve();c.set_line_width(1.5);c.stroke()
    for i in range(26):
        a=rg.random()*6.28;d=100*math.sqrt(rg.random());X,Y=d*math.cos(a)*1.1,d*math.sin(a)*.85;tw=.5+.5*math.sin(t*5+i*1.7);cc=cols[1+i%3];s=5+7*rg.random();path(c,[(X-s,Y),(X,Y-s*.8),(X+s,Y),(X,Y+s*.8)],True);rgb(c,cc,.55+.45*tw);c.fill()
    c.restore()
# ---------- A ----------
def boom(c,x,y,u,q=1.):                                 # fireball that swells, then a rising column of hot dust
    if not 0<=u<2.6:return
    k=1-math.exp(-u*5);al=max(0,1-u/1.25)
    if al>0:
        R_=(120+430*k)*q
        for r_,cc,a_ in((1.5,(255,120,30),.55),(1.05,(255,190,70),.85),(.62,(255,250,220),1.)):
            g=C.RadialGradient(x,y-R_*.25,0,x,y-R_*.25,R_*r_);g.add_color_stop_rgba(0,*[v/255 for v in cc],a_*al);g.add_color_stop_rgba(.6,*[v/255 for v in cc],a_*al*.7);g.add_color_stop_rgba(1,*[v/255 for v in cc],0);c.save();c.translate(0,y);c.scale(1,.92);c.translate(0,-y);c.set_source(g);c.paint();c.restore()
        for i in range(26):
            an=math.pi*(1+(i+.5)/26)+.05*math.sin(i*9);L=(300+900*RD[i][1])*k*q;path(c,[(x+60*math.cos(an),y+40*math.sin(an)),(x+L*math.cos(an),y+L*math.sin(an)*.95)]);c.set_line_width(5+9*RD[i][2]);rgb(c,(255,214,120),.75*al);c.stroke()
    al=clip((u-.12)*2.2)*max(0,1-(u-.9)/1.7) if u>.9 else clip((u-.12)*2.2)
    for i in range(70):
        a=RD[80+i];h=a[0]*(260+620*k)*q*min(1,.3+u*.9);cap=clip((h/q-520)/200);X=x+(a[1]-.5)*(150+430*cap+60*u)*q;Y=y-h;r_=(70+90*a[2])*q*(1+.5*cap);hot=max(0,1-u*.9)*(1-a[0]*.4);b=.46-.2*a[3];g=C.RadialGradient(X,Y,0,X,Y,r_);g.add_color_stop_rgba(0,min(1,b+.55*hot),min(1,b*.85+.22*hot),b*.72,.42*al);g.add_color_stop_rgba(1,b,b*.85,b*.7,0);c.set_source(g);c.new_path();c.arc(X,Y,r_,0,7);c.fill()
def A(t):
    if t<3.3:
        f=dr(cam3(G3,t,(0,96,300,150,1300,470),(1.55,112,235,130,1300,500))) if t<1.6 else dr(cam3(G3,t,(1.6,215,260,300,1150,-180),(3.3,262,215,250,1150,-190)));c=ctx(f);label2(c,'NO RIVER|MADE THIS',150,W/2,310,t,.0,3.25,CYN);return f,c
    if t<6.45:                                            # rock flying towards the Earth, white flash when it arrives
        g=Globe(78,mix(14,17,S(t,3.3,6.3)),mix(520,1150,S(t,3.3,6.3)),.56);f=g.draw();c=ctx(f);area(c,g,B['INDIA'],YL,.10,5,1);x,y,_=g(*LN);w=clip((t-3.3)/2.75);fire(c,mix(1040,x+4,w),mix(420,y-4,w),mix(80,20,w),-.80,t);label2(c,'A SPACE ROCK|DID!',150,W/2,270,t,3.75,6.1,OG)
        if t>6.02:
            u=(t-6.02)/.43;R_=60+1500*u*u;gg=C.RadialGradient(x,y,0,x,y,R_);gg.add_color_stop_rgba(0,1,1,.95,1);gg.add_color_stop_rgba(.5,1,.92,.7,.95);gg.add_color_stop_rgba(1,1,.7,.3,0);c.set_source(gg);c.paint()
        return f,c
    if t<7.75:f=dr(cam3(K3,t,(6.45,96,250,150,1300,480),(7.75,106,190,120,1300,500)));c=ctx(f)
    else:f,c=night_moon(t)
    hl(c,'AND THERE IS MORE',112,t,6.6,9.2,YE,y=290);return f,c
def night_moon(t):
    v=cam3(G3,t,(7.75,60,420,190,1300,700),(9.35,70,380,190,1300,640));f=night(dr(v),1.);c=ctx(f)
    for x,y,z in ST_[:90]:
        if y*760<v.hor-70:c.new_path();c.arc(x*W,y*760,1.2+2.4*z,0,7);rgb(c,WH,.3+.6*abs(math.sin(t*1.5+x*20)));c.fill()
    moon(c,W*.62,mix(740,640,S(t,7.75,9.3)),190);return f,c
# ---------- B ----------
def B_(t):
    if t<11.35:
        cam=dive(t,9.35,11.2,(78,20.5),LN,42,5200,(0,10),(0,-8),1.05);f=paint(cam,[BA,L9,L11,L15],al=[1,lz(cam,70,150),lz(cam,330,650),lz(cam,1500,3000)],fog=.1);c=ctx(f);a=1-S(t,10.2,10.7);area(c,cam,B['INDIA'],YL,.05*a,5,a);area(c,cam,B['MAHARASHTRA'],CYN,.25*a,6,a);x,y,_=cam(*LN);pin(c,x,y,pop(t,9.5)*(1-S(t,10.7,11.1)));hl(c,'LONAR LAKE',150,t,9.5,11.35,CYN,y=300);return f,c
    v=cam3(F3,t,(11.35,120,420,150,1300,760),(17.1,128,400,165,1300,800));f=dr(v);c=ctx(f);x,y,_=v(X0,Y0);w=clip((t-11.9)/(17.08-11.9))**1.7;hl(c,'LONG AGO...',130,t,11.5,12.9,WB,y=1640)
    if t>11.8:
        sx,sy=1010,-160;X,Y=mix(sx,x,w),mix(sy,y-20,w);fire(c,X,Y,mix(16,74,w),math.atan2(sy-y,sx-x),t)
        if w>.55:c.set_source_rgba(1,.72,.34,.34*(w-.55)/.45);c.paint()
    label2(c,'20 KM|EVERY SECOND',124,W/2,1560,t,14.95,17.08,OG);return f,c
# ---------- C ----------
HIT=17.08
def shake(f,t,a,q=30,d=1.1):
    if not a<=t<a+d:return f
    k=(1-(t-a)/d)**2*q;M_=np.float32([[1.06,0,-W*.03+k*math.sin(t*71)],[0,1.06,-H*.03+k*math.cos(t*63)]]);g=cv2.warpAffine(f,M_,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);g[...,3]=255;return np.ascontiguousarray(g)
def Cc(t):
    u=t-HIT;v=cam3(D3,t,(HIT,128,400,165,1300,800),(19.2,134,430,215,1300,560),(21.6,150,400,200,1300,560),(25.6,176,350,165,1250,640));k=S(t,HIT,HIT+.8)
    if k<1:v.Z=np.ascontiguousarray((Zf+(Zc-Zf)*k).astype(np.float32))
    f=shake(dr(v),t,HIT);c=ctx(f);x,y,s=v(X0,Y0,0,BZ+60);sc=v.f/s
    if u<3.2:                                             # dust, thrown rocks, shock ring
        q=1-math.exp(-u*3.2);c.save();c.translate(x,y);c.scale(1,.40);c.new_path();c.arc(0,0,60+1500*q,0,7);c.restore();c.set_line_width(34*max(0,1-u/1.3)+1);rgb(c,(255,236,200),.8*max(0,1-u/1.3));c.stroke();al=max(0,1-u/2.6)
        for i in range(120):
            a=RD[i%520];an=a[0]*6.283;d=(70+520*a[1])*q;hh=(260+620*a[2])*math.sin(min(math.pi,u*(1.05+.5*a[3])))*q;X,Y=x+d*math.cos(an),y+d*math.sin(an)*.4-hh*.8;R_=(50+120*a[3])*(.5+q);g=C.RadialGradient(X,Y,0,X,Y,R_);b=.62-.25*a[2];hot=max(0,1-u*1.7);g.add_color_stop_rgba(0,min(1,b+.45*hot),b*.86+.10*hot,b*.70,.34*al);g.add_color_stop_rgba(1,b,b*.86,b*.70,0);c.set_source(g);c.new_path();c.arc(X,Y,R_,0,7);c.fill()
        for i in range(70):
            a=RD[200+i];an=a[0]*6.283;d=(120+900*a[1])*u*.8;Y=y+d*math.sin(an)*.4-(900+900*a[2])*u*.75+1150*u*u*.62;X=x+d*math.cos(an);
            if Y<H:c.new_path();c.arc(X,Y,5+15*a[3],0,7);rgb(c,((70,56,48),(255,150,50),(110,88,70))[i%3],min(1,al*1.5));c.fill()
    boom(c,x,y,u,1.35)
    if u<.22:c.set_source_rgba(1,.96,.85,1-u/.22);c.paint()
    n=102;a_=v(X0+n*v.fy,Y0-n*v.fx,0,612);b_=v(X0-n*v.fy,Y0+n*v.fx,0,612)
    if 18.6<t<21.0:w=S(t,18.7,19.5)*(1-R(t,20.7,21));dim(c,a_[:2],b_[:2],w,YE)
    hl(c,'ALMOST 2 KM WIDE',122,t,18.9,20.7,YE,y=300);hl(c,'HOW DEEP?',150,t,20.85,21.8,CYN,y=300)
    g=S(t,21.9,23.2)
    if g>0:                                               # 50-storey building standing in the pit
        bx,by,_=v(X0,Y0,0,BZ+4);tx,ty,_=v(X0,Y0,0,BZ+4+138*g);wd=50;c.save();c.new_path();c.save();c.translate(bx,by);c.scale(1,.3);c.arc(0,0,110,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill();path(c,[(bx-wd,by),(bx-wd,ty),(bx+wd*.45,ty),(bx+wd*.45,by)],True);rgb(c,(120,186,232),1);c.fill();path(c,[(bx+wd*.45,by),(bx+wd*.45,ty),(bx+wd,ty-14),(bx+wd,by-14)],True);rgb(c,(58,104,150),1);c.fill();path(c,[(bx-wd,by),(bx-wd,ty),(bx-wd*.45,ty-14),(bx+wd,ty-14),(bx+wd,by-14),(bx+wd*.45,by)],True);c.set_line_width(6);rgb(c,WH,1);c.stroke()
        nf=25;fh=(by-ty)/nf
        for i in range(nf):
            for j in range(4):c.rectangle(bx-wd+7+j*17,ty+fh*i+fh*.22,11,fh*.5);rgb(c,(255,236,150) if (i*7+j*3)%5<2 else (34,70,110),1);c.fill()
        c.restore();dim(c,(bx+150,by),(bx+150,ty),S(t,22.6,23.3),YE)
    hl(c,'150 METRES',150,t,22.0,23.4,YE,y=300);hl(c,'50 FLOORS!',160,t,23.5,25.6,OG,y=300);return f,c
# ---------- D ----------
def Da(t):
    k=S(t,25.8,27.6);v=cam3(D3,t,(25.6,190,350,185,1250,560),(28.5,204,330,170,1250,560));f=dr(v)
    if k>0:
        g=dr(cam3(G3,t,(25.6,190,350,185,1250,560),(28.5,204,330,170,1250,560)));x,y,_=v(X0,Y0,0,BZ);m=np.zeros((H,W),np.float32);cv2.ellipse(m,(int(x),int(y)),(int(20+620*k),int(10+330*k)),0,0,360,1.,-1);m=cv2.GaussianBlur(m,(0,0),26)[...,None];f[...,:3]=(f[...,:3]*(1-m)+g[...,:3]*m).astype(np.uint8)
    c=ctx(f);rain(c,t,-60,W+60,.8*(1-S(t,27.6,28.3)),n=340);hl(c,'FILLED WITH WATER',114,t,25.85,28.5,CYN,y=300);return f,c
def Db(t):
    cam=zc(t,(28.5,75.6,19.8,170,0,0),(31.6,74.8,19.4,150,5,1),(33.55,75.6,19.8,210,6,-1));f=paint(cam,[BA,L9],al=[1,lz(cam,70,150)],fog=.12);c=ctx(f);area(c,cam,B['MAHARASHTRA'],YL,.06,5,1);a,b=cam(*LN),cam(72.82,19.3);dot(c,a,1.2,'Lonar',0,-78,84,GR);dim(c,a[:2],b[:2],S(t,28.8,30.2),CYN);lay(c,'Arabian Sea',66,235,cam(72,18.2)[1],t,28.7,99,-3);label2(c,'HUNDREDS OF KM|FROM THE SEA',112,W/2,310,t,28.9,31.6,CYN);hl(c,'YET SALTY!',170,t,31.85,33.55,YE,y=310);return f,c
# ---------- E ----------
def E_(t):
    k=S(t,35.7,37.5);f,v=two(G3,K3,k,t,(33.55,300,360,180,1250,560),(38.0,320,300,150,1250,600),(41.65,334,290,150,1250,640));c=ctx(f);hl(c,'2020',210,t,33.75,35.3,WB,y=320);hl(c,'TURNED PINK!',150,t,36.1,38.6,PK,y=300)
    p=pop(t,39.0)
    if p>.02:                                             # view through a microscope
        X,Y,R_=W/2,1330,300*p;x,y,_=v(X0,Y0,0,BZ);path(c,[(x,y),(X,Y-R_)]);c.set_dash((16,14));c.set_line_width(6);rgb(c,WH,.9);c.stroke();c.set_dash([]);c.save();c.new_path();c.arc(X,Y,R_,0,7);rgb(c,(255,206,224),1);c.fill_preserve();c.clip()
        for i in range(34):a=RD[300+i];xx_=X+((a[0]*720+t*(16+26*a[2]))%720-360);yy_=Y+(a[1]-.5)*620+14*math.sin(t*2+i);c.save();c.translate(xx_,yy_);c.rotate(a[3]*6+t*.4*(a[2]-.5));rr_(c,-34,-13,68,26,13);rgb(c,((226,54,116),(240,96,150),(200,40,98))[i%3],.95);c.fill_preserve();c.set_line_width(4);rgb(c,(255,240,246),.9);c.stroke();c.restore()
        c.restore();c.new_path();c.arc(X,Y,R_,0,7);c.set_line_width(20);rgb(c,(30,40,60),1);c.stroke();c.new_path();c.arc(X,Y,R_+12,0,7);c.set_line_width(7);rgb(c,WH,1);c.stroke()
    hl(c,'TINY SALT LOVERS',116,t,39.1,41.65,PK,y=300);return f,c
# ---------- F ----------
def Fa(t):
    v=cam3(G3,t,(41.65,20,300,120,1250,640),(45.0,40,215,72,1250,690));f=dr(v);c=ctx(f);hl(c,'THE REAL SURPRISE',114,t,41.85,43.2,YE,y=300);hl(c,'IS IN THE ROCKS',122,t,43.3,45.0,YE,y=300)
    if t>43.2:rock(c,W/2,1330+12*math.sin(t*2),1.55*pop(t,43.25),3,((112,108,112),(120,200,150),(220,206,170),(60,66,84)),t)
    return f,c
def night(f,a):
    g=f[...,:3].astype(np.float32);l=g.mean(2,keepdims=True);f[...,:3]=(g*(1-a)+(l*.35+g*.65)*np.float32([.98,.74,.60])*a+np.float32([16,6,2])*a).clip(0,255);return f
ST_=np.random.default_rng(2).random((150,3))
def Fb(t):                                                # Moon and rocks
    f=np.empty((H,W,4),np.uint8);k=np.linspace(0,1,H)[:,None,None];f[...,:3]=np.float32([44,20,10])*(1-k)+np.float32([20,8,5])*k;f[...,3]=255;c=ctx(f)
    for x,y,z in ST_:c.new_path();c.arc(x*W,y*H,1.2+2.6*z,0,7);rgb(c,WH,.35+.6*abs(math.sin(t*1.5+x*20)));c.fill()
    m=S(t,49.0,50.0);moon(c,mix(W+420,W/2,m),930,mix(300,390,m))
    rock(c,mix(W/2,265,S(t,48.9,49.8)),mix(980,1420,S(t,48.9,49.8))+8*math.sin(t*2),mix(2.3,1.12,S(t,48.9,49.8)),3,((112,108,112),(120,200,150),(220,206,170),(60,66,84)),t);rock(c,W-265,1420+8*math.sin(t*2+1),1.12*pop(t,49.9),8,((150,150,152),(120,200,150),(220,206,170),(70,76,92)),t)
    lay(c,'LONAR',78,mix(W/2,265,S(t,48.9,49.8)),mix(1400,1650,S(t,48.9,49.8)),t,45.3,99,0);lay(c,'MOON',78,W-265,1650,t,50.0,99,0);hl(c,'IIT BOMBAY STUDY',116,t,45.15,47.45,CYN,y=290);hl(c,'SAME KIND OF MINERALS',94,t,47.65,49.3,YE,y=290);label2(c,'LIKE APOLLO|MOON ROCKS!',138,W/2,300,t,49.45,52.5,YE);return f,c
def G(t):
    a=1-S(t,57.2,58.35)*.0;v=cam3(G3,t,(52.5,60,420,190,1300,640),(57.4,90,330,165,1300,470),(58.4,96,300,150,1300,470));dy=S(t,57.5,58.3);f=night(dr(v),1-dy);c=ctx(f)
    for x,y,z in ST_[:90]:
        if y*760<v.hor-70:c.new_path();c.arc(x*W,y*760,1.2+2.4*z,0,7);rgb(c,WH,(1-dy)*(.3+.6*abs(math.sin(t*1.5+x*20))));c.fill()
    moon(c,W*.72,mix(420,290,S(t,52.5,57.5)),150,1-dy);x,y,_=v(X0,Y0,0,BZ+2);g=C.RadialGradient(x+40,y,0,x+40,y,190);g.add_color_stop_rgba(0,.85,.93,1,.38*(1-dy));g.add_color_stop_rgba(1,.85,.93,1,0);c.save();c.translate(0,y*.62);c.scale(1,.38);c.set_source(g);c.new_path();c.arc(x+40,y,190,0,7);c.fill();c.restore()
    label2(c,'A TASTE OF|THE MOON',140,W/2,1610,t,52.75,55.4,CYN);label2(c,'RIGHT HERE|IN INDIA',140,W/2,1610,t,55.6,57.9,YE);return f,c
CUT=[9.35,11.35,17.08,25.6,28.5,33.55,41.65,45.0,52.5]
SCN=[A,B_,B_,Cc,Da,Db,E_,Fa,Fb,G]
