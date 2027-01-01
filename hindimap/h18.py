import size;size.tall(56.2)
from sea3d import *
from g3d import *
M=KIT+'data/s19maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,HOT=(60,210,255),(255,120,40)
RAMP=[(-5000,(70,58,66)),(-3600,(104,84,80)),(-3000,(122,104,92)),(-2200,(128,130,128)),(-1200,(120,164,176)),(-400,(136,196,214)),(-60,(150,214,232)),(0,(168,222,236))]
def load(n):return np.load(M+n+'.npz')['z'].astype(np.float32)
def tex(Z,img,k=2,g=.60,ex=.05):
    h,w=Z.shape;i=cv2.resize(img,(w*k,h*k),interpolation=cv2.INTER_CUBIC).astype(np.float32);i=255*(i.clip(0,255)/255)**g;l=i.mean(2,keepdims=True);i=(l+(i-l)*1.35).clip(0,255);Z2=cv2.resize(Z,(w*k,h*k),interpolation=cv2.INTER_CUBIC);x=[a for a,_ in RAMP];s=np.stack([np.interp(Z2,x,[c[j] for _,c in RAMP]) for j in range(3)],-1).astype(np.float32);m=np.clip((Z2+12)/14,0,1)[...,None];f=s*(1-m)+i*m
    gy,gx=np.gradient(Z2*ex/k);sh=np.clip((1+gx*1.0+gy*.8)/np.sqrt(1+(gx*1.3)**2+(gy*1.3)**2),.35,1.45)[...,None];return (f*(.35+.68*sh)).clip(0,255).astype(np.uint8)
HZ_=(236,218,200);SK=((190,120,50),HZ_)
Z7=cv2.GaussianBlur(load('bh7'),(0,0),1.1)
def big():
    a,b=QM['bh7'],QM['bh8'];z=load('bh7');z=cv2.resize(z,(z.shape[1]*2,z.shape[0]*2),interpolation=cv2.INTER_CUBIC);i=cv2.resize(cv2.imread(M+'be7.png'),(z.shape[1],z.shape[0]),interpolation=cv2.INTER_CUBIC);d=load('bh8');e=cv2.imread(M+'be8.png');ox,oy=b['x0']-2*a['x0'],b['y0']-2*a['y0'];h,w=d.shape;k=np.ones((h,w),np.float32);k=cv2.copyMakeBorder(k[30:-30,30:-30],30,30,30,30,cv2.BORDER_CONSTANT,value=0);k=cv2.GaussianBlur(k,(0,0),12);z[oy:oy+h,ox:ox+w]=z[oy:oy+h,ox:ox+w]*(1-k)+d*k;i[oy:oy+h,ox:ox+w]=(i[oy:oy+h,ox:ox+w]*(1-k[...,None])+e*k[...,None]).astype(np.uint8)
    x0=1420;y0=520;return cv2.GaussianBlur(z[y0:-180,x0:],(0,0),1.5),i[y0:-180,x0:],2*a['x0']+x0,2*a['y0']+y0
Z8,_e8,_bx,_by=big();QM['big']=dict(QM['bh8'],x0=_bx,y0=_by)
A7=P3(Z7,tex(Z7,cv2.imread(M+'be7.png')),.028,haze=HZ_,sky=SK);A8=P3(Z8,tex(Z8,_e8,ex=.03),.048,haze=HZ_,sky=SK)
def ll(n):
    q=QM[n];N=256*2**q['z'];return lambda lo,la:((lo+180)/360*N-q['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-q['y0'])
L7,L8=ll('bh7'),ll('big')
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def shot(P,L,cam,lev,t,hz=(1900,4200),fa=(2300,3300),k=330.):       # cam: lon,lat,height, look lon,lat, focal, horizon
    a=L(cam[0],cam[1]);b=L(cam[3],cam[4]);v=P.view(a[0],a[1],cam[2],b[0],b[1],cam[5],cam[6]);f=v.draw(0,hz=hz);sea(f,v,lev,t,deep=(128,62,8),shal=(214,178,64),k=k);far(f,v,*fa);return f,v
def kk(t,*K):                                                     # smooth camera between keys
    for (a,*p),(b,*q) in zip(K,K[1:]):
        if t<=b:u=S(t,a,b);return [mix(x,y,u) for x,y in zip(p,q)]
    return list(K[-1][1:])
def tg(c,v,L,lo,la,up,s,t,a,b,col=YE,q=60,h=130,dx=0):
    x,y=L(lo,la);p=v(x,y,up)
    if p:tag3d(c,lambda *_:p,s,(0,0,0),t,a,b,col,q,h,dx)
def gauge(c,lev,t,a,b,mx=3600):                                   # depth gauge on the left
    k=S(t,a,a+.3)*(1-S(t,b-.25,b))
    if k<=0:return
    x,y0,y1=92,640,1500;c.save();c.translate(-160*(1-k),0);rr_(c,x-26,y0-26,52,y1-y0+52,26);rgb(c,(10,26,50),.72);c.fill();d=clip(-lev/mx);yy=mix(y0,y1,d);rr_(c,x-15,yy,30,max(1,y1-yy),15);rgb(c,(40,150,255),1);c.fill()
    for m in(0,1000,2000,3000):y=mix(y0,y1,m/mx);path(c,[(x-15,y),(x+15,y)]);c.set_line_width(4);rgb(c,WH,.8);c.stroke()
    c.new_path();c.arc(x,yy,24,0,7);rgb(c,YE,1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke();c.restore()
def num(c,lev,t,a,b,q=150,y=300):
    hl(c,f'-{max(10,int(round(-lev/10)*10)):,} M',q,t,a,b,CYN,y=y)
lay2=lambda c,t,a,b:lay(c,'Heights exaggerated',38,W-220,H-150,t,a,b,0,.85)
def lev_(t):
    for a,b,p,q in((.35,3.9,0,-3500),):return mix(p,q,S(t,a,b))
def HOOK(t):
    lv=mix(0,-3700,S(t,.15,4.3)**1.15);cam=kk(t,(0,89.0,2.4,980,89.3,12.6,1240,330),(5.75,91.0,4.4,620,92.3,11.4,1240,360));f,v=shot(A7,L7,cam,lv,t);c=ctx(f)
    label2(c,'IF THIS SEA|WERE EMPTY...',146,W/2,300,t,.05,2.9,WH);label2(c,'A HIDDEN|MOUNTAIN RANGE!',132,W/2,300,t,4.05,5.72,YE);tg(c,v,L7,82.0,17.6,0,'INDIA',t,.3,3.6,YE,62,120);lay(c,'BAY OF BENGAL',70,W*.40,1180,t,.35,2.2,0,.9);lay2(c,t,.3,5.7);return f,c
def TOPS(t):
    lv=mix(-3700,0,S(t,5.75,8.6));cam=kk(t,(5.7,91.0,4.4,620,92.3,11.4,1240,360),(11.0,91.8,7.6,360,92.75,12.0,1240,380));f,v=shot(A7,L7,cam,lv,t);c=ctx(f);label2(c,'THE ANDAMANS',150,W/2,290,t,6.1,7.7,WH);label2(c,'= MOUNTAIN|TOPS!',170,W/2,310,t,8.3,10.95,YE);tg(c,v,L7,92.85,12.6,500,'Andaman',t,6.3,10.9,YE,60,150);lay2(c,t,5.8,10.9);return f,c
def D100(t):
    lv=mix(0,-100,S(t,12.6,14.0));cam=kk(t,(10.95,92.1,9.6,330,92.75,12.0,1250,360),(16.3,92.3,10.0,265,92.85,12.2,1250,400));f,v=shot(A8,L8,cam,lv,t,(1600,3600),(2000,3000),k=150);c=ctx(f);label2(c,'LOWER THE|WATER...',150,W/2,300,t,11.15,12.75,WH);num(c,-100,t,12.85,14.15,200);label2(c,'ISLANDS JOIN|TOGETHER',140,W/2,300,t,14.25,16.2,GR);tg(c,v,L8,92.5,10.7,130,'Little Andaman',t,11.5,16.2,WH,50,110,-60);tg(c,v,L8,92.8,12.3,500,'Andaman',t,11.3,16.2,YE,58,150,60);lay2(c,t,11,16.2);return f,c
def D1000(t):
    lv=mix(-100,-1000,S(t,16.25,17.9));cam=kk(t,(16.25,90.9,4.7,620,93.0,9.6,1180,440),(21.75,91.3,5.3,480,93.2,9.6,1150,470));f,v=shot(A8,L8,cam,lv,t,(1900,4200),(2200,3200),k=260);c=ctx(f);num(c,-1000,t,16.3,19.1,200);label2(c,'ONE LONG|WALL!',180,W/2,310,t,19.3,21.7,YE);gauge(c,lv,t,16.5,21.7);tg(c,v,L8,92.8,12.2,500,'Andaman',t,18.3,21.7,YE,56,150);tg(c,v,L8,93.8,7.0,500,'Nicobar',t,18.6,21.7,YE,56,150);lay2(c,t,16.3,21.7);return f,c
def D3000(t):
    lv=mix(-1000,-3000,S(t,21.7,23.1));cam=kk(t,(21.7,90.75,6.2,420,93.0,11.0,1180,440),(25.45,91.15,7.2,270,93.0,11.2,1150,470));f,v=shot(A8,L8,cam,lv,t,(1700,3800),(2000,3000),k=420);c=ctx(f);num(c,-3000,t,21.75,23.4,200);label2(c,'THE WHOLE|MOUNTAIN',160,W/2,310,t,23.5,25.35,YE);gauge(c,lv,t,21.8,25.35);lay2(c,t,21.8,25.35);return f,c
# ---------- a slice cut at Saddle Peak (13.16 N). x in km from the west edge, heights x ZK
LA0=13.16;ZK=.040;X0=90.62;_q=L8
def zat(lo,la):x,y=L8(lo,la);return cv2.remap(Z8,np.float32(x),np.float32(y),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def _grid(nx=230,ny=90,km=108.3):
    X,Y=np.meshgrid(np.linspace(0,430,nx),np.linspace(0,190,ny));lo=X0+X/km;la=LA0+Y/110.6;N=256*2**QM['bh8']['z'];px=(lo+180)/360*N-QM['bh8']['x0'];py=(1-np.arcsinh(np.tan(np.radians(la)))/math.pi)/2*N-QM['bh8']['y0'];Z=cv2.remap(load('bh8'),px.astype(np.float32),py.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);Z=cv2.GaussianBlur(Z,(0,0),.9);return X,Y,Z
SX,SY,SZ=_grid()
PKX=(93.006-X0)*108.3;_w=np.exp(-np.abs((SX-PKX)/10.)**1.5-(SY/12.)**2);SZ=SZ*(1-_w)+732*_w             # the peak at its real height
_pd=lambda A,l,r:np.concatenate([np.full_like(A[:,:1],l) if l is not None else A[:,:1],A,np.full_like(A[:,:1],r) if r is not None else A[:,-1:]],1)
SX,SY,SZ=_pd(SX,-330,760),_pd(SY,None,None),_pd(SZ,None,None)
def scol(T,zk=ZK):
    n=len(T)//2;z=(T[:n].mean(1)[:,2]+T[n:].mean(1)[:,2])/2/zk;x=[a for a,_ in RAMP];s=np.stack([np.interp(z,x,[c_[j] for _,c_ in RAMP]) for j in(2,1,0)],-1)/255;g=np.float32((.25,.50,.26));m=np.clip((z+10)/40,0,1)[:,None];s=s*(1-m)+g*m;return np.concatenate([s,s]).astype(np.float32)
LY=[(0,(168,146,118)),(700,(146,124,104)),(1700,(126,106,96)),(3200,(108,92,90)),(5200,(92,80,84)),(9000,(78,70,78))]
_MC={}
def block(u=1.):                                                # u = how far the ridge has risen
    key=round(u,3)
    if key in _MC:return _MC[key]
    base=-3100.;Z=base+(SZ-base)*mix(.10,1.,u) if u<1 else SZ;G_=surf_(SX,SY,Z*ZK);m=Mesh();xs=SX[0];zs=Z[0]
    for i in range(len(xs)-1):
        a,b=xs[i],xs[i+1];za,zb=zs[i],zs[i+1];w=lambda x,d:d+160*math.sin(x*.03+d)*(d>0)
        for (d0,col),(d1,_) in zip(LY,LY[1:]):m.quad((a,0,(za-w(a,d1))*ZK),(b,0,(zb-w(b,d1))*ZK),(b,0,(zb-w(b,d0))*ZK),(a,0,(za-w(a,d0))*ZK),col,5)
        m.quad((a,.4,-700),(b,.4,-700),(b,.4,(zb-8400)*ZK),(a,.4,(za-8400)*ZK),(64,54,62),5)
    r=join(m.arr(),G_);_MC.clear();_MC[key]=r;return r
def surf_(X,Y,Z):
    P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);m=Mesh();m.add(T,scol(T),0);return m.arr()
LIT=dict(DAY,sun=(-.55,-.45,.62),sunc=(1.0,.94,.84),amb=(.50,.55,.64),top=(.20,.46,.80),hor=(.80,.88,.95),fog=.0003)
def water2(c,v,t,Z0,al=.50,lev=0.):                                # water in front of the cut face and its surface
    xs=np.linspace(-330,760,545);zf=np.interp(xs,SX[0],Z0)*ZK;zl=lev*ZK+.5*np.sin(xs*.14+t*2.4);i=0
    while i<len(xs)-1:
        if zf[i]>=zl[i]:i+=1;continue
        j=i
        while j<len(xs)-1 and zf[j]<zl[j]:j+=1
        P=[v(xs[k],0,zl[k])[:2] for k in range(i,j+1)];Q=[v(xs[k],0,min(zf[k],zl[k]))[:2] for k in range(j,i-1,-1)];path(c,P+Q);c.close_path();rgb(c,(24,112,214),al);c.fill();gline(c,P,(210,240,255),5,.9);i=j+1
def PEAK(t):
    u=S(t,31.9,34.3);v=V3((mix(PKX-60,PKX-118,u),mix(-178,-360,u),mix(70,-10,u)),(mix(PKX+2,PKX-28,u),0,mix(6,-46,u)),1180,mix(1020,1120,u));f=v.draw(block(),LIT,t,sb=(PKX,40,300),rock=2.);c=ctx(f);water2(c,v,t,SZ[0],mix(.55,.42,u))
    p0,p1=v(PKX,0,0),v(PKX,0,732*ZK);tag3d(c,lambda *_:p1,'SADDLE PEAK',(0,0,0),t,27.3,37.6,YE,64,150)
    k=S(t,29.4,30.6);X=p0[0]+mix(150,86,u)
    if k>0:gline(c,[(X,p0[1]),(X,mix(p0[1],p1[1],k))],YE,13);[path(c,[(X-24,y),(X+24,y)]) or (c.set_line_width(9),rgb(c,YE,1),c.stroke()) for y in(p0[1],mix(p0[1],p1[1],k))]
    label2(c,'HIGHEST POINT|OF THE ANDAMANS',112,W/2,290,t,25.6,28.4,WH);hl(c,'ONLY 732 M',186,t,29.4,32.1,YE,y=300);g=S(t,34.3,36.2);FX=(91.80-X0)*108.3;zb=float(np.interp(FX,SX[0],SZ[0]));
    if u>.02:
        a,b=v(FX,0,732*ZK),v(FX,0,zb*ZK);q=S(t,32.6,34.2);y=mix(b[1],a[1],q);gline(c,[(a[0],b[1]),(a[0],y)],RE,17);[path(c,[(a[0]-30,y_),(a[0]+30,y_)]) or (c.set_line_width(11),rgb(c,RE,1),c.stroke()) for y_ in(b[1],y)]
        if q>.96:c.save();c.set_dash([20,14],0);path(c,[(a[0],a[1]),p1[:2]]);c.set_line_width(5);rgb(c,WH,.9);c.stroke();c.restore()
    label2(c,'FROM THE|SEA FLOOR:',140,W/2,290,t,32.35,34.25,WH);hl(c,'OVER 3.5 KM!',186,t,34.5,37.6,RE,y=300);lay2(c,t,25.5,37.6);return f,c
# ---------- the plates
def PLATE(t):
    u=S(t,42.7,46.5);sl=10*((t-39.3)*.9 if t>39.3 else 0)
    v=V3((PKX-58,-560,-40),(PKX-50,0,-118),1180,1060);zz=mix(.10,1.,u);f=v.draw(block(u),LIT,t,sb=(PKX,40,420),rock=2.);c=ctx(f);base=-3100.;Z0=base+(SZ[0]-base)*zz;water2(c,v,t,Z0,.42)
    xs=np.linspace(-330,430,170);top=np.array([(-3900-300*min(1,max(0,(x-60)/80)))*ZK-7-(max(0,x-92)**1.62)*.040 for x in xs]);th=52
    P=[v(x,0,z)[:2] for x,z in zip(xs,top)];dx=np.gradient(xs);dz=np.gradient(top);L_=np.hypot(dx,dz);Q=[v(x+dz_/l*th,0,z-dx_/l*th)[:2] for x,z,dx_,dz_,l in zip(xs,top,dx,dz,L_)]
    a=S(t,37.9,38.7);path(c,P+Q[::-1]);c.close_path();rgb(c,(52,120,214),.94*a);c.fill_preserve();c.set_line_width(6);rgb(c,(190,224,255),a);c.stroke()
    c.save();path(c,P+Q[::-1]);c.close_path();c.clip()                       # moving stripes show the slide
    for i in range(-12,26):
        d=(i*24+ (t*13)%24)-60;k=np.interp(d,xs,np.arange(len(xs)));k0=int(clip(k,0,len(xs)-2));p,q=P[k0],Q[k0];path(c,[p,q]);c.set_line_width(5);rgb(c,(150,200,255),.55*a);c.stroke()
    c.restore();m=S(t,38.3,39.0)
    for j in range(3):
        d=((t*.5+j/3)%1);x=mix(-10,120,d);i=int(np.interp(x,xs,np.arange(len(xs))));i2=min(len(xs)-1,i+2);px,py=(P[i][0]+Q[i][0])/2,(P[i][1]+Q[i][1])/2;an=math.atan2(P[i2][1]-P[i][1],P[i2][0]-P[i][0]);c.save();c.translate(px,py);c.rotate(an);path(c,[(-30,-34),(18,0),(-30,34)]);c.set_line_width(17);rgb(c,YE,m*math.sin(d*math.pi));c.stroke();c.restore()
    p=v(52,0,-215);glow(c,'INDIAN PLATE',62,p[0]+30,p[1]+96,t,39.7,47.2,(120,190,255),0);p=v(330,0,-170);glow(c,'BURMA PLATE',62,p[0]-40,p[1],t,40.7,47.2,HOT,0)
    if u>0:
        for j in(-1,0,1):
            d=(t*.9+j*.3)%1;p=v(PKX-8+j*26,0,mix(-132,-84,d));c.save();c.translate(*p[:2]);path(c,[(-22,16),(0,-14),(22,16)]);c.set_line_width(12);rgb(c,WH,math.sin(d*math.pi)*(1-S(t,46.4,47)));c.stroke();c.restore()
    label2(c,'HOW DID|IT FORM?',170,W/2,310,t,37.85,39.2,WH);label2(c,'ONE PLATE SLIDES|UNDER ANOTHER',116,W/2,290,t,39.5,42.6,CYN);label2(c,'THE SEA FLOOR|RISES!',150,W/2,300,t,43.9,47.15,YE);lay(c,'Simple drawing, not to scale',38,W-290,H-150,t,37.8,47.2,0,.85);return f,c
def END(t):
    lv=mix(-3600,0,S(t,47.9,51.2));cam=kk(t,(47.2,91.1,7.2,400,92.9,12.2,1180,440),(52.0,92.0,10.6,200,92.95,12.75,1250,470),(56.3,92.25,11.2,150,92.95,12.9,1250,500));f,v=shot(A8,L8,cam,lv,t,(1700,3800),(2000,3000),k=mix(420,170,S(t,48,51)));c=ctx(f);label2(c,'NOT JUST|AN ISLAND...',146,W/2,300,t,47.5,49.5,WH);label2(c,'A MOUNTAIN|IN THE SEA!',150,W/2,310,t,49.7,52.6,YE);tg(c,v,L8,92.9,12.75,520,'YOU ARE HERE',t,50.4,99,RE,66,190);label2(c,'HAVE YOU BEEN|TO ANDAMAN?',132,W/2,300,t,52.85,99,CYN);return f,c
CUT=[5.72,10.97,16.25,21.72,25.42,37.72,47.2]
SCN=[HOOK,TOPS,D100,D1000,D3000,PEAK,PLATE,END]
