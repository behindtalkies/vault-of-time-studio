import size;size.tall(59.7)
from land3d import *
CYN,WB=(60,210,255),(60,160,255);M=KIT+'data/s10maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'))
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def ll(n,x,y):m=QM[n];N=256*2**m['z'];return (m['x0']+x)/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*(m['y0']+y)/N))))
def gr(a,g=.74,s=1.22):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);f=l+(f-l)*s;return ((f-128)*1.12+132).clip(0,255)
def ref_(lay_,n,shape,sc):                                 # wide picture resampled to a close picture
    h,w=shape;m=QM[n];N=256*2**m['z'];xx,yy=np.meshgrid(np.arange(w,dtype=np.float32)*sc,np.arange(h,dtype=np.float32)*sc);lo=(xx+m['x0'])/N*360-180;ml=180*(1-2*(yy+m['y0'])/N);return cv2.remap(lay_.P[0],((lo-lay_.L0)*lay_.S).astype(np.float32),((lay_.m0-ml)*lay_.S).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
def deseam(a,L=420,th=3.2):                               # soften straight brightness steps where satellite tiles were joined
    a=a.astype(np.float32)
    for ax in(0,1):
        if ax:a=a.transpose(1,0,2).copy()
        h,w=a.shape[:2];sm_=cv2.blur(a,(41,1));up=cv2.blur(sm_,(1,9),anchor=(0,8));dn=cv2.blur(sm_,(1,9),anchor=(0,0));d=np.zeros((h,w,3),np.float32);d[1:]=dn[1:]-up[:-1]
        # how much of each row jumps in the same way
        q=np.abs(np.median(d.reshape(h,-1,3)[:, ::7],axis=1)).max(1);
        for part_ in(0,1,2):
            q=np.maximum(q,np.abs(np.median(d[:,part_*w//3:(part_+1)*w//3:7],axis=1)).max(1))
        q[:12]=0;q[-12:]=0;done=[]
        for i in np.argsort(-q)[:60]:
            if q[i]<th or any(abs(i-j)<40 for j in done) or len(done)>5:continue
            loc=np.median(q[max(0,i-60):i+60])
            if q[i]<2.6*loc:continue
            done.append(i);st=cv2.GaussianBlur(d[i:i+1],(0,0),sigmaX=60,sigmaY=.1)[0];yy=np.arange(h,dtype=np.float32);k=np.where(yy<i,.5*np.exp(-(i-yy)/L),-.5*np.exp(-(yy-i)/L))[:,None,None];a+=st[None]*k
        if ax:a=a.transpose(1,0,2).copy()
    return a.clip(0,255)
def close(n,wide,sig,mixa,fe,g=.74):
    a=deseam(gr(cv2.imread(M+n+'.png'),g),1100 if n!='g9' else 500);h,w=a.shape[:2];r=cv2.resize(ref_(wide,n,(h//4,w//4),4),(w,h));A_=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(w//4,h//4)),(0,0),sig/4),(w,h))+10;R_=cv2.resize(cv2.GaussianBlur(cv2.resize(r,(w//4,h//4)),(0,0),sig/4),(w,h))+10;a=a*(1-mixa+mixa*np.clip(R_/A_,.4,2.2));N=256*2**QM[n]['z'];return Lay(a.clip(0,255).astype(np.uint8),*ll(n,0,0),N/360,fe)
G9=close('g9',BA,30,1.,120);PN=['gomukh','dev','hari','kanpur','sangam','kashi','patna','farakka','kolkata','sagar'];PL={n:close('p_'+n,BA,190,.92,230,.70) for n in PN};MN=['hari','kanpur','sangam','kashi','patna','kolkata'];ML={n:close('m_'+n,BA,170,.92,260,.70) for n in MN};MC={n:ll('m_'+n,QM['m_'+n]['w']/2,QM['m_'+n]['h']/2) for n in MN};PC={n:ll('p_'+n,QM['p_'+n]['w']/2,QM['p_'+n]['h']/2) for n in PN}
TR=dict(gomukh=[(5.15,5.35),(4.6,4.85),(4.2,4.4),(3.95,4.1),(3.6,3.65),(3.3,3.35),(2.9,2.95),(2.3,2.75),(1.6,2.55),(1.0,2.4),(0,2.3)],
dev=[(2.0,0),(2.3,.75),(2.9,1.05),(3.5,1.4),(3.85,1.6),(4.0,2.1),(4.2,2.5),(4.8,3.0),(4.98,3.4),(5.15,4.0),(5.05,4.4),(4.9,4.6),(4.85,5.0),(4.75,5.5),(4.75,6.0),(5.05,6.35),(4.6,6.65),(4.1,6.8),(4.1,7.1),(4.2,7.5),(4.05,7.95),(3.65,8.1),(3.55,8.3),(3.8,8.8),(4.25,9.2),(4.4,9.6),(4.1,10)],
hari=[(9.9,.55),(9.4,.55),(9.0,.8),(8.6,1.2),(8.4,1.6),(8.05,2.0),(7.9,2.7),(7.5,3.3),(6.9,3.8),(6.5,4.2),(6.3,4.8),(5.8,5.2),(5.2,5.6),(4.7,5.8),(4.3,6.3),(4.0,6.8),(3.75,7.3),(3.6,7.9),(3.4,8.6),(3.3,9.3),(3.5,10)],
kanpur=[(1.9,0),(1.95,.7),(2.0,1.5),(2.35,2.0),(2.7,2.7),(2.85,3.3),(3.0,4.1),(3.6,4.6),(4.2,5.0),(4.8,5.6),(5.3,6.3),(6.1,6.8),(6.9,7.1),(7.3,7.8),(7.9,8.4),(8.4,9.0),(8.6,9.5),(8.7,10)],
sangam=[(0,2.9),(.7,2.7),(1.4,2.5),(1.65,1.9),(2.5,1.9),(3.6,2.0),(4.6,1.85),(5.3,1.9),(5.65,2.3),(5.75,3.0),(5.6,3.7),(5.55,4.5),(5.45,4.9),(5.75,5.7),(6.1,6.1),(6.5,6.6),(6.7,7.1),(6.75,7.5),(6.8,8.2),(7.0,8.9),(7.6,9.4),(8.5,9.8),(10,9.8)],
kashi=[(0,10),(1.0,9.7),(2,9.55),(3,9.55),(4,9.7),(4.8,9.8),(5.3,9.3),(5.7,8.7),(5.88,8.0),(5.8,7.3),(5.45,6.6),(5.0,5.9),(4.98,5.3),(5.4,4.8),(6.2,4.35),(7.2,4.1),(8.5,4.1),(10,4.2)],
patna=[(0,2.6),(.6,2.8),(1.4,2.65),(2.2,2.55),(2.7,2.9),(3.2,3.25),(3.9,3.1),(4.6,3.3),(5.0,3.8),(5.4,4.15),(6.1,4.4),(6.8,4.85),(7.2,5.4),(7.5,6.2),(7.8,7.0),(8.1,7.6),(8.8,7.8),(10,7.8)],
farakka=[(4.15,0),(4.0,1.0),(3.9,2.0),(4.1,2.9),(4.4,3.5),(4.45,4.1),(4.25,4.7),(4.6,5.2),(5.0,5.75),(5.7,6.0),(6.15,6.3),(6.7,7.0),(7.2,7.6),(7.4,8.3),(7.6,9.0),(8.2,9.7)],
kolkata=[(6.1,0),(5.95,.8),(5.8,1.6),(6.0,2.3),(6.35,3.0),(6.3,3.6),(5.7,4.1),(5.4,4.7),(4.9,5.4),(4.3,5.9),(3.5,6.0),(2.4,5.8),(1.4,5.5),(.8,5.6),(.6,6.1),(.95,6.7),(.6,7.2),(0,7.3)],
sagar=[(5.0,0),(5.7,.4),(6.1,1.1),(5.9,1.9),(5.4,2.6),(4.9,3.4),(4.6,4.3),(4.2,5.4),(3.95,6.6)])
def sm(P,n=6):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for a,b,c_,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(n):u=i/n;o.append(tuple(.5*((2*b)+(c_-a)*u+(2*a-5*b+4*c_-d)*u*u+(-a+3*b-3*c_+d)*u**3)))
    return o+[tuple(P[-1])]
def tr(n,P):m=QM['p_'+n];return [ll('p_'+n,x/10*m['w'],y/10*m['h']) for x,y in sm(P)]
T_={n:tr(n,TR[n]) for n in PN}
NE=[[tuple(p[:2]) for p in l] for l in json.load(open(KIT+'data/s10rivers.json'))]   # 0 main, 1 Bhagirathi-Hooghly, 2 lower Hooghly, 3 on to Padma
def cutout(L,a,b):                                         # part of a coarse line between two traced ends
    A=np.array(L);i=int(np.hypot(*(A-np.array(a)).T).argmin());j=int(np.hypot(*(A-np.array(b)).T).argmin());return [tuple(p) for p in A[i+1:j]]
R_=[]
R_+=T_['gomukh']+sm([(78.90,31.01),(78.80,31.03),(78.74,31.035),(78.68,30.97),(78.64,30.87),(78.61,30.80),(78.52,30.76),(78.44,30.73),(78.36,30.68),(78.31,30.61),(78.33,30.52),(78.40,30.44),(78.48,30.38),(78.52,30.31),(78.555,30.24)],4)
seq=['dev','hari','kanpur','sangam','kashi','patna','farakka']
for a,b in zip(seq,seq[1:]):R_+=T_[a]+cutout(NE[0],T_[a][-1],T_[b][0])
R_+=T_['farakka']+cutout(NE[1],T_['farakka'][-1],T_['kolkata'][0])+T_['kolkata']+cutout(NE[2],T_['kolkata'][-1],T_['sagar'][0])+T_['sagar']
PAD=tr('farakka',[(6.15,6.3),(6.6,6.3),(7.2,6.6),(7.8,7.0),(8.7,7.4),(9.0,8.0),(8.95,8.8),(9.3,9.7)])+cutout(NE[0],ll('p_farakka',9.3*QM['p_farakka']['w']/10,9.7*QM['p_farakka']['h']/10),(89.09,23.98))+NE[3]
ALK=tr('dev',[(9.8,0),(9.3,.3),(8.6,.2),(8.1,.4),(8.15,1.1),(7.6,1.6),(7.2,2.0),(6.6,2.3),(6.5,2.8),(6.35,3.5),(6.35,4.1),(6.2,4.5),(5.6,4.7),(5.4,5.05),(5.1,5.1),(4.85,5.0)])
YAM=tr('sangam',[(0,8.9),(.8,9.3),(1.7,9.8),(2.35,9.3),(2.4,8.8),(2.0,8.1),(1.8,7.4),(2.0,6.9),(2.4,6.3),(3.0,5.8),(3.8,5.45),(4.6,5.3),(5.3,5.4),(5.75,5.7)])
D=[0.]
for a,b in zip(R_,R_[1:]):D.append(D[-1]+math.hypot((b[0]-a[0])*.9,b[1]-a[1]))
D=np.array(D);D/=D[-1];RX,RY=np.array(R_)[:,0],np.array(R_)[:,1]
def at(u):return float(np.interp(u,D,RX)),float(np.interp(u,D,RY))
def uof(p):return float(D[np.hypot(RX-p[0],RY-p[1]).argmin()])
P_=lambda n,x,y:ll('p_'+n,x/10*QM['p_'+n]['w'],y/10*QM['p_'+n]['h'])
GOM,DEV,RIS,HAR,KAN,PRY,VAR,PAT,FAR,KOL,SAG=P_('gomukh',5.15,5.35),P_('dev',4.85,5),P_('hari',8.3,1.7),P_('hari',4.15,6.5),P_('kanpur',4.8,5.6),P_('sangam',5.75,5.7),P_('kashi',5.45,6.6),P_('patna',4.6,3.3),P_('farakka',6.15,6.3),P_('kolkata',5.95,3.9),P_('sagar',4.6,4.3)
def land(n,zs,g=.72,s=1.2):
    z=np.load(M+'h_'+n+'.npz')['z'].astype(np.float32);z=cv2.GaussianBlur(cv2.medianBlur(np.clip(z,150,7200),3),(0,0),.8);h,w=z.shape;t=cv2.resize(gr(cv2.imread(M+'m_'+n+'.png'),g,s),(w*2,h*2));gy,gx=np.gradient(cv2.resize(z,(w*2,h*2))*zs*.5);sh=np.clip((1-gx*1.0-gy*.8)/np.sqrt(1+(gx*1.4)**2+(gy*1.4)**2),.45,1.35)[...,None];return P3(z,(t*(.42+.58*sh)).clip(0,255).astype(np.uint8),zs,haze=(226,206,184))
L3=dict(gomukh=land('gomukh',.052,.95,1.1),dev=land('dev',.062),hari=land('hari',.040))
def h3(n,p):m=QM['h_'+n];N=256*2**m['z'];return (p[0]+180)/360*N-m['x0'],(1-math.asinh(math.tan(math.radians(p[1])))/math.pi)/2*N-m['y0']
def v3(n,t,*k):                                            # lon, lat, angle, distance, height above target, focal, horizon
    lo,la,a,d,h,f,ho=K(t,*k);p=L3[n];x,y=h3(n,(lo,la));a=math.radians(a);cx,cy=x+d*math.cos(a),y+d*math.sin(a);return p.view(cx,cy,max(p.H(x,y)*p.zs+h,p.H(cx,cy)*p.zs+14),x,y,f,ho)
def riv3(c,n,v,P,col,t,al=1.,w=20,up=8):
    m_=QM['h_'+n];P=[p for p in P if 4<h3(n,p)[0]<m_['w']-4 and 4<h3(n,p)[1]<m_['h']-4]
    if len(P)<2:return
    for q in v.line([h3(n,p) for p in P],up,slack=1.09):
        d=sum(a[2] for a in q)/len(q);ww=clip(w*260/d,6,30);q=[a[:2] for a in q];gline(c,q,col,ww,.55*al);c.set_dash((34,120),-t*260);c.set_line_cap(1);path(c,q);c.set_line_width(ww*.42);rgb(c,WH,.8*al);c.stroke();c.set_dash([])
def tag3(c,n,v,s,p,t,a,b=99,col=YE,q=74,h=170,dx=0):
    P=v(*h3(n,p),4)
    if P:tag(c,lambda *_:(P[0],P[1],1),s,p,t,a,b,col,q,h,dx)
def head3(c,n,v,p,t):
    P=v(*h3(n,p),8)
    if P:x,y=P[:2];r=15+4*math.sin(t*7);g=C.RadialGradient(x,y,2,x,y,r*4);g.add_color_stop_rgba(0,.8,.97,1,.9);g.add_color_stop_rgba(1,.3,.85,1,0);c.set_source(g);c.new_path();c.arc(x,y,r*4,0,7);c.fill();c.new_path();c.arc(x,y,r,0,7);rgb(c,WH,1);c.fill()
CLD=[3.62,7.2,14.05,15.98,22.78,27.45]
def clouds(c,t):                                          # flying through cloud between places
    for t0 in CLD:
        u=(t-t0)/.42
        if abs(u)<1:
            k=1-abs(u);c.set_source_rgba(.95,.97,1,min(1,k*1.9)**1.5);c.paint()
            for i in range(26):
                a=RD[i+40];z=1+1.6*(u+1);x=W/2+(a[0]-.5)*W*1.3*z;y=H/2+(a[1]-.5)*H*1.2*z;r=(210+260*a[2])*z*.7;g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,1,1,1,.75*k);g.add_color_stop_rgba(1,.9,.94,1,0);c.set_source(g);c.new_path();c.arc(x,y,r,0,7);c.fill()
def KM(t,*k):                                             # camera path that never overshoots
    T=[q[0] for q in k];P=np.array([q[1:] for q in k],float);n=len(k);i=int(np.clip(np.searchsorted(T,t,'right')-1,0,n-2));h=T[i+1]-T[i];w=clip((t-T[i])/h)
    def m(j):
        if j in(0,n-1):return P[0]*0
        a=(P[j]-P[j-1])/(T[j]-T[j-1]);b=(P[j+1]-P[j])/(T[j+1]-T[j]);return np.where(a*b>0,2*a*b/np.where(np.abs(a+b)<1e-9,1,a+b),0)
    return (2*w**3-3*w*w+1)*P[i]+(w**3-2*w*w+w)*h*m(i)+(3*w*w-2*w**3)*P[i+1]+(w**3-w*w)*h*m(i+1)
# one camera path, never cut: time, lon, lat, zoom, tilt, turn
CP=[(3.2,GOM[0]-.02,GOM[1],1500,34,0),(4.7,83.2,24.6,70,10,0),(6.3,83.3,24.6,76,10,0),(7.6,GOM[0],GOM[1],1500,34,0),(13.6,78.95,30.95,900,36,0),(14.7,78.50,30.62,420,34,4),(16.4,DEV[0],DEV[1],1500,36,-4),(27.1,78.1,29.7,900,34,0),(28.0,79.4,27.7,300,30,0),(29.0,KAN[0],KAN[1]-.02,1500,36,-6),(29.5,KAN[0]+.12,KAN[1]-.10,1250,36,-6),(30.5,PRY[0]-.01,PRY[1]-.01,2500,38,-6),(32.2,PRY[0]+.0,PRY[1]-.01,3300,40,2),(33.1,82.45,25.25,760,34,2),(34.3,VAR[0],VAR[1]-.01,2500,36,0),(36.3,VAR[0],VAR[1]-.01,2900,36,0),(37.3,84.2,23.6,190,18,0),(38.5,VAR[0]+.005,VAR[1]-.005,3300,38,0),(40.1,VAR[0]+.01,VAR[1]+.005,3500,38,-4),(41.2,PAT[0]+.03,PAT[1]-.04,1450,38,-6),(42.4,86.6,25.0,420,32,-3),(43.8,88.1,24.45,520,32,0),(47.3,88.55,24.1,400,30,2),(48.5,88.33,23.2,620,34,2),(49.8,KOL[0],KOL[1]-.01,2600,40,6),(51.1,KOL[0]-.02,KOL[1]-.03,2300,40,4),(52.5,SAG[0]+.05,SAG[1],640,34,0),(54.6,SAG[0]+.05,SAG[1]-.03,520,32,-3),(56.8,83.5,26.6,70,12,0),(63.7,83.4,26.9,76,11,0)]
HU=[(0,0),(3.7,.0),(5.8,1),(7.1,1),(7.25,0),(8.5,0),(13.2,uof(P_('gomukh',1.6,2.55))),(14.1,uof((78.80,31.03))),(16.2,uof(DEV)-.0008),(19.9,uof(DEV)),(22.3,uof(P_('dev',4.1,7.1))),(23.7,uof(RIS)),(25.2,uof(HAR)),(27.0,uof(P_('hari',3.4,8.6))),(29.0,uof(KAN)),(30.6,uof(PRY)-.0012),(32.2,uof(PRY)+.0012),(34.4,uof(P_('kashi',4.8,9.8))),(38.2,uof(VAR)-.001),(40.2,uof(P_('kashi',5.4,4.8))),(41.2,uof(PAT)),(43.8,uof(FAR)),(47.7,uof(FAR)+.002),(49.9,uof(KOL)),(51.0,uof(P_('kolkata',3.5,6.0))),(53.2,uof(SAG)),(54.4,1),(63.7,1)]
def hu(t):i=max(0,min(len(HU)-2,sum(q[0]<=t for q in HU)-1));a,b=HU[i],HU[i+1];return mix(a[1],b[1],S(t,a[0],b[0]) if b[0]-a[0]>1.5 else clip((t-a[0])/(b[0]-a[0])))
def river(c,cam,P,col,al=1.,t=0,head=False):
    Q=[];z=cam.z;k=clip((math.log(z)-math.log(500))/(math.log(3500)-math.log(500)));w=mix(8,24,k);a=al*mix(1,.42,k);seg=[]
    for p in P:
        x,y,s=cam(*p)
        if s>0 and -500<x<W+500 and -300<y<H+500:
            if not seg or math.hypot(x-seg[-1][0],y-seg[-1][1])>5:seg.append((x,y))
        else:
            if len(seg)>1:Q.append(seg)
            seg=[]
    if len(seg)>1:Q.append(seg)
    for q in Q:
        gline(c,q,col,w,a)
        if k>.1:c.set_dash((34,150),-t*260);c.set_line_cap(1);path(c,q);c.set_line_width(w*.42);rgb(c,WH,.75*al*k);c.stroke();c.set_dash([])
def tag(c,cam,s,p,t,a,b=99,col=YE,q=66,h=150,dx=0):       # name tag on a stick
    k=pop(t,a)*(1-S(t,b-.2,b))
    if k<.03:return
    x,y,s_=cam(*p)
    if s_<=0 or not(-60<x<W+60 and 0<y<H+80):return
    su,w,hh=text(s,int(q),WH,XB)[:3];Y=y-h*k;path(c,[(x,y),(x+dx*k,Y)]);c.set_line_width(6);rgb(c,WH,.95);c.stroke();c.new_path();c.arc(x,y,13*k,0,7);rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke();X=clip(x+dx*k,w*.5+30,W-w*.5-30);c.save();c.translate(X,Y-34);c.scale(k,k);rr_(c,-w/2-20,-46,w+40,92,24);rgb(c,(14,22,38),.82);c.fill_preserve();c.set_line_width(5);rgb(c,col,1);c.stroke();c.set_source_surface(su,-w/2,-hh/2);c.paint();c.restore()
def FLAT(t):
    v=KM(t,*[(q[0],q[1],q[2],math.log(q[3]),q[4],q[5]) for q in CP]);cam=Cam(v[0],v[1],math.exp(v[2]),v[3],v[4]);z=cam.z;Ls,al=[BA],[1]
    if z>70:Ls.append(G9);al.append(lz(cam,90,190))
    if z>300:
        for n in MN:
            if math.hypot(MC[n][0]-v[0],MC[n][1]-v[1])<900/z+1.0:Ls.append(ML[n]);al.append(lz(cam,330,640))
    if z>480:
        for n in PN:
            if math.hypot(PC[n][0]-v[0],PC[n][1]-v[1])<900/z+.55:Ls.append(PL[n]);al.append(lz(cam,520,1100) if n not in('sagar','farakka') else lz(cam,330,560))
    f=paint(cam,Ls,al=al,fog=.62);c=ctx(f)
    if z<400:area(c,cam,B['INDIA'],YL,.05*(1-lz(cam,200,380)),6,1-lz(cam,200,380))
    u=hu(t);i=int(np.searchsorted(D,u))
    if 14.5<t<24:river(c,cam,ALK[:max(2,int(len(ALK)*S(t,17.4,18.9)))] if t>17.4 else ALK[:2],(255,170,60),S(t,17.4,17.7)*(1-S(t,22.4,23.2)),t)
    if 29.6<t<33.6:river(c,cam,YAM[:max(2,int(len(YAM)*S(t,30.7,31.7)))],(110,240,150),S(t,30.6,30.9)*(1-S(t,32.8,33.4)),t)
    if t>44.2:river(c,cam,PAD[:max(2,int(len(PAD)*S(t,44.4,46.8)))],(255,170,60),S(t,44.3,44.6)*(1-S(t,55.0,56.0)),t)
    a_=1.;j0=0 if z<900 else max(0,int(np.searchsorted(D,u))-900)
    if u>0:river(c,cam,R_[j0:i]+[at(u)],CYN,a_,t)
    x,y,s=cam(*at(u))
    if (6.9<t<54) and s>0 and u>0:
        r=16+4*math.sin(t*7);g=C.RadialGradient(x,y,2,x,y,r*4);g.add_color_stop_rgba(0,.8,.97,1,.9);g.add_color_stop_rgba(1,.3,.85,1,0);c.set_source(g);c.new_path();c.arc(x,y,r*4,0,7);c.fill();c.new_path();c.arc(x,y,r,0,7);rgb(c,WH,1);c.fill()
    return f,c,cam
def D3(t):
    if t<3.62 or 7.2<=t<14.05:
        n='gomukh';v=v3(n,t,*([(0,79.085,30.915,236,330,150,1250,420),(3.7,79.083,30.92,214,250,105,1250,430)] if t<4 else [(7.2,79.08,30.93,208,340,150,1250,420),(10.5,79.075,30.935,226,250,95,1250,430),(14.1,79.03,30.96,250,300,130,1250,420)]));f=v.draw(hz=(420,1100));c=ctx(f)
        if t>7:
            u=hu(t);i=int(np.searchsorted(D,u));riv3(c,n,v,(R_[:i]+[at(u)]) if i>1 else R_[:2],CYN,t)
            if u>0:head3(c,n,v,at(u),t)
            tag3(c,n,v,'Gomukh',GOM,t,7.45,13.8,CYN)
        return f,c,n,v
    if t<22.78:
        n='dev';v=v3(n,t,(15.98,78.605,30.155,78,400,330,1300,250),(18.2,78.604,30.146,88,240,215,1350,180),(20.4,78.602,30.140,96,225,210,1350,170),(22.8,78.595,30.110,90,330,270,1300,230));f=v.draw(hz=(420,1100));c=ctx(f);u=hu(t);i=int(np.searchsorted(D,u));riv3(c,n,v,R_[max(0,i-260):i]+[at(u)],CYN,t)
        if t>17.4:riv3(c,n,v,ALK[:max(2,int(len(ALK)*S(t,17.4,18.9)))],(255,170,60),t)
        head3(c,n,v,at(u),t);tag3(c,n,v,'Devprayag',DEV,t,16.3,22.7,YE)
        for q,p,a in(('Bhagirathi',P_('dev',4.4,2.7),17.4),('Alaknanda',P_('dev',7.4,1.8),18.3)):
            P=v(*h3(n,p),30)
            if P:lay(c,q,64,P[0]+(-90 if a<18 else 60),P[1]-60,t,a,21.9,0)
        return f,c,n,v
    n='hari';v=v3(n,t,(22.78,78.27,30.08,126,250,95,1250,430),(24.6,78.20,30.00,134,260,100,1250,430),(27.5,78.15,29.93,142,340,140,1250,420));f=v.draw(hz=(420,1200));c=ctx(f);u=hu(t);i=int(np.searchsorted(D,u));riv3(c,n,v,R_[max(0,i-330):i]+[at(u)],CYN,t);head3(c,n,v,at(u),t);tag3(c,n,v,'Rishikesh',RIS,t,23.0,25.3,YE,66,130);tag3(c,n,v,'Haridwar',HAR,t,24.0,27.4,YE,74,170);return f,c,n,v
def SHOT(t):
    d3=t<3.62 or 7.2<=t<14.05 or 15.98<=t<27.45
    if d3:f,c,_,v=D3(t);cam=None
    else:f,c,cam=FLAT(t)
    clouds(c,t)
    # words
    label2(c,'THE GANGA STARTS|HERE...',118,W/2,270,t,.05,1.75,CYN);label2(c,'BUT IT IS NOT|CALLED GANGA!',126,W/2,280,t,1.85,3.6,YE);label2(c,'WHOLE RIVER|IN 60 SECONDS',134,W/2,270,t,4.0,6.75,CYN)
    hl(c,'HIMALAYA: 3,900 M HIGH',88,t,8.7,11.7,CYN,y=260);label2(c,'NAME HERE:|BHAGIRATHI',134,W/2,280,t,12.0,14.2,OG)
    hl(c,'CUTTING THE MOUNTAINS',92,t,14.35,15.9,CYN,y=260)
    label2(c,'2 RIVERS|MEET',150,W/2,290,t,17.45,19.65,CYN);label2(c,'NOW IT IS|GANGA!',170,W/2,300,t,20.2,22.75,YE)
    label2(c,'MOUNTAINS END|PLAINS BEGIN',118,W/2,280,t,25.1,27.4,GR)
    if d3:return f,c
    tag(c,cam,'Kanpur',KAN,t,28.4,29.7,YE,74,170);tag(c,cam,'Prayagraj',PRY,t,30.0,32.6,YE,74,190,60);label2(c,'YAMUNA|JOINS HERE',140,W/2,280,t,30.6,32.35,GR)
    if 30.6<t<32.6:lay(c,'Yamuna',62,*[q+d for q,d in zip(cam(*P_('sangam',3.4,5.6))[:2],(-20,70))],t,30.9,32.5,-6)
    tag(c,cam,'Varanasi',VAR,t,33.5,36.6,YE,78,190,-80);label2(c,'IT CHANGES|DIRECTION!',134,W/2,280,t,34.45,36.35,OG)
    if 36.5<t<38.3:
        k=S(t,36.6,37.2)*(1-S(t,37.9,38.2));x,y,_=cam(*VAR);X,Y,_=cam(86.9,21.0);d=math.hypot(X-x,Y-y);q=min(1,900/d);X,Y=x+(X-x)*q,y+(Y-y)*q;arrow(c,(mix(x,X,.07),mix(y,Y,.07)),(mix(x,X,max(.1,k)),mix(y,Y,max(.1,k))),WB,34,k) if k>.05 else None;hl(c,'SEA IS SOUTH',140,t,36.6,37.85,WB,y=270)
    if 38.3<t<40.6:
        q=[cam(*p)[:2] for p in tr('kashi',[(5.7,8.7),(5.88,8.0),(5.8,7.3),(5.45,6.6),(5.0,5.9),(4.98,5.3)])]
        k=S(t,38.4,39.1);n=max(3,int(len(q)*k));pp=q[:n];gline(c,pp,YE,20,.95);a,b=pp[-3],pp[-1];an=math.atan2(b[1]-a[1],b[0]-a[0]);path(c,[(b[0]+70*math.cos(an),b[1]+70*math.sin(an)),(b[0]+52*math.cos(an+2.2),b[1]+52*math.sin(an+2.2)),(b[0]+52*math.cos(an-2.2),b[1]+52*math.sin(an-2.2))],True);rgb(c,YE,1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke();label2(c,'BUT GANGA GOES|NORTH HERE!',124,W/2,280,t,38.35,40.45,YE)
    tag(c,cam,'Patna',PAT,t,40.7,42.1,YE,78,180);label2(c,'SPLITS|IN TWO!',160,W/2,290,t,42.9,45.0,CYN);tag(c,cam,'Farakka',FAR,t,43.0,47.6,YE,58,140,-60)
    hl(c,'PADMA TO BANGLADESH',98,t,45.15,47.75,OG,y=270)
    if 45<t<47.9:lay(c,'Padma',70,*[q+d for q,d in zip(cam(88.95,24.12)[:2],(0,-60))],t,45.2,47.8,-14)
    hl(c,'HOOGHLY',170,t,47.95,49.6,CYN,y=280);tag(c,cam,'Kolkata',KOL,t,49.2,51.5,YE,80,190);hl(c,'THROUGH KOLKATA',122,t,49.75,51.3,YE,y=280)
    tag(c,cam,'Gangasagar',P_('sagar',5.0,6.3),t,52.2,55.4,CYN,74,170,90);label2(c,'2,500+ KM|LATER...',150,W/2,290,t,53.6,56.2,YE);label2(c,'IT MEETS|THE SEA!',160,W/2,290,t,56.45,58.6,CYN)
    if t>58.6:
        for i,(n_,p,dx,h) in enumerate((('Haridwar',HAR,-120,70),('Kanpur',KAN,-170,80),('Prayagraj',PRY,-120,-150),('Varanasi',VAR,-10,200),('Patna',PAT,70,95),('Kolkata',KOL,60,120))):tag(c,cam,n_,p,t,58.95+.17*i,99,(YE,CYN,GR,OG)[i%4],46,h,dx)
        label2(c,'WHICH IS|YOUR CITY?',140,W/2,215,t,60.1,61.75,YE);label2(c,'TELL US IN|THE COMMENTS',118,W/2,215,t,61.85,99,CYN)
    return f,c
# final clock: one word (0.9 s) taken out near 22.9 s and everything 5 percent faster, so it ends under 60 s
SPD=62.7/59.7
def FINAL(t):return SHOT(float(np.interp(t*SPD,[0,22.3,23.2,62.7],[0,22.3,24.1,63.6])))
CUT=[]
SCN=[FINAL]
