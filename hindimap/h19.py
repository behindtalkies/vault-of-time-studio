import size;size.tall(58.3)
from sea3d import *
from g3d import *
M=KIT+'data/s19maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,HOT=(60,210,255),(255,120,40);BA=Lay(KIT+'data/map_india.png',30,66,40,0);B=json.load(open(KIT+'data/india.json'));CH=(87.02,21.44)
HZ_=(240,222,204);SK=((196,124,52),HZ_)
def label2(c,s,q,x,y,t,a,b,col,rot=-3):j=s.split('|');[glow(c,s_,q,x,y+(i-(len(j)-1)/2)*q*1.13,t,a+.08*i,b,col,rot) for i,s_ in enumerate(j)]
def kk(t,*K):
    for (a,*p),(b,*q) in zip(K,K[1:]):
        if t<=b:u=S(t,a,b);return [mix(x,y,u) for x,y in zip(p,q)]
    return list(K[-1][1:])
def ll(n):q=QM[n];N=256*2**q['z'];return lambda lo,la:((lo+180)/360*N-q['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-q['y0'])
LC=ll('c13')
def coast():                                                     # real shoreline, sea floor that slopes very gently
    i=cv2.imread(M+'c13.png');h,w=i.shape[:2];b,g,r=[cv2.GaussianBlur(i[...,k].astype(np.float32),(0,0),2) for k in range(3)];gr=i.astype(np.float32).mean(2);sd=np.sqrt(np.maximum(0,cv2.GaussianBlur(gr*gr,(0,0),4)-cv2.GaussianBlur(gr,(0,0),4)**2));m=((sd<3.2)&(b>r*.86)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)));_,l=cv2.connectedComponents(m);m=(l==l[int(h*.9),int(w*.8)]).astype(np.uint8);_,l=cv2.connectedComponents(1-m);m=(l!=l[5,5]).astype(np.uint8);m=cv2.dilate(m,np.ones((9,9)))
    d=cv2.distanceTransform(m,cv2.DIST_L2,5);rg=np.random.default_rng(6);n=sum(cv2.GaussianBlur(rg.normal(size=(h//4+1,w//4+1)).astype(np.float32),(0,0),s)*s for s in(3,8,18));n=cv2.resize(n/np.abs(n).max(),(w,h),interpolation=cv2.INTER_CUBIC);Z=np.where(m>0,-d*1.07+n*np.minimum(d,60)*.42,6+8*np.clip(n,0,1))
    f=i.astype(np.float32);f=255*(f/255)**.58;L=f.mean(2,keepdims=True);f=(L+(f-L)*1.5).clip(0,255)
    n2=sum(cv2.resize(rg.normal(size=(h//q+2,w//q+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*a for q,a in((3,5),(9,6),(30,7)));y,x=np.mgrid[:h,:w].astype(np.float32);rip=5*np.sin(d*.9+n*9);sand=np.float32([158,194,214])[None,None]+(n2*.55+rip*.8+9*n)[...,None]-np.clip(d/300,0,1)[...,None]*14;q_=sum(cv2.resize(rg.normal(size=(h//a+2,w//a+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC) for a in(34,70));ang=np.arctan2(.62,.785);al=x*.785-y*.62;ch=np.abs(np.sin(al*.030+1.6*q_*.35+d*.006));pool=np.clip((.13-ch)/.10,0,1)*np.clip((d-14)/50,0,1)+np.clip((q_-1.5)/.5,0,1)*.8;pool=np.clip(pool,0,1)[...,None]*.72;sand=sand*(1-pool)+np.float32([212,186,150])*pool;k=np.clip(d/5,0,1)[...,None];f=f*(1-k)+sand*k
    gy,gx=np.gradient(cv2.GaussianBlur(Z,(0,0),1.5)*.10);sh=np.clip(1+gx*1.6+gy*1.2,.86,1.14)[...,None];return Z.astype(np.float32),(f*sh).clip(0,255).astype(np.uint8)
ZC,TC=coast();AC=P3(ZC,TC,.03,haze=HZ_,sky=SK)
def shot(cam,lev,t,hz=(1500,3600),fa=(1800,2600),k=80.):
    a=LC(cam[0],cam[1]);b=LC(cam[3],cam[4]);v=AC.view(a[0],a[1],cam[2],b[0],b[1],cam[5],cam[6]);f=v.draw(0,hz=hz);sea(f,v,lev,t,deep=(150,92,24),shal=(208,190,120),k=k,rs=1.1,ripple=.14);far(f,v,*fa);return f,v
def tg(c,v,lo,la,up,s,t,a,b,col=YE,q=60,h=130,dx=0):
    x,y=LC(lo,la);p=v(x,y,up)
    if p:tag3d(c,lambda *_:p,s,(0,0,0),t,a,b,col,q,h,dx)
def HOOK(t):
    lv=mix(mix(0,-300,S(t,.5,3.7)),0,S(t,4.3,6.5));cam=kk(t,(0,86.935,21.335,330,87.045,21.465,1150,420),(6.8,86.965,21.345,290,87.055,21.465,1180,440));f,v=shot(cam,lv,t);c=ctx(f);label2(c,'THE SEA|DISAPPEARS!',160,W/2,300,t,.05,3.75,YE);label2(c,'...AND COMES|BACK',150,W/2,300,t,4.3,6.75,CYN);return f,c
def tgm(c,cam,s,p,t,a,b,col=YE,q=62,h=130,dx=0):tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a,b,col,q,h,dx)
def MAPO(t):
    cam=zc(t,(6.75,81,22,40,10,0),(8.9,86.0,21.2,170,14,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.06,6,.9);u=S(t,7.0,7.7);area(c,cam,B['ODISHA'],HOT,.34*u,7,u);tgm(c,cam,'CHANDIPUR',CH,t,7.9,99,YE,66,170);label2(c,'ODISHA',190,W/2,290,t,7.15,8.85,HOT);return f,c
def FIVE(t):
    lv=mix(mix(0,-300,S(t,9.0,11.6)),0,S(t,99,100))
    if t>12.6:lv=-300*(.5+.5*math.cos((t-12.7)/2.0*4*math.pi)) if t<14.7 else -300
    cam=kk(t,(8.85,86.93,21.34,390,87.045,21.455,1150,420),(14.7,86.945,21.325,430,87.05,21.452,1150,420));f,v=shot(cam,lv,t);c=ctx(f);A=LC(87.030,21.447);d=np.float32((.62,.785));p0=v(*A,4);u=clip(-lv/300)
    if t<12.7 and u>.03:
        P=[v(A[0]+d[0]*q,A[1]+d[1]*q,6) for q in np.linspace(0,281*u,24)];gline(c,[p[:2] for p in P],YE,12);[(c.new_path(),c.arc(p[0],p[1],20,0,7),rgb(c,YE,1),c.fill_preserve(),c.set_line_width(6),rgb(c,WH,1),c.stroke()) for p in(P[0],P[-1])];hl(c,f'{max(.1,5*u):.1f} KM' if u<.995 else '5 KM BACK!',190,t,9.2,12.6,YE,y=290)
    label2(c,'TWICE|EVERY DAY',170,W/2,300,t,12.75,14.7,CYN);tg(c,v,CH[0],CH[1]+.006,5,'Chandipur beach',t,9.0,14.7,WH,50,110,-40);return f,c
# ---------- on the sea floor
def pman(m,x,y,col,leg=(50,52,66),h=1.,ph=0.,face=0):
    s=math.sin(ph)*.28;a=math.radians(face);fx,fy=math.cos(a),math.sin(a)
    for k in(-1,1):m.tube([(x-fy*.09*k,y+fx*.09*k,.86*h),(x-fy*.09*k+fx*s*k*.5,y+fx*.09*k+fy*s*k*.5,.45*h),(x-fy*.10*k+fx*s*k,y+fx*.10*k+fy*s*k,.03)],.085,leg,n=6)
    m.cyl(x,y,.80*h,.17,.62*h,col,n=9,r2=.21)
    for k in(-1,1):m.tube([(x-fy*.22*k,y+fx*.22*k,1.36*h),(x-fy*.30*k-fx*s*k*.5,y+fx*.30*k-fy*s*k*.5,1.06*h),(x-fy*.28*k-fx*s*k*.9+fx*.06,y+fx*.28*k-fy*s*k*.9+fy*.06,.82*h)],.055,(176,122,88),n=6)
    m.cyl(x,y,1.40*h,.07,.12,(176,122,88),n=6);m.ball(x,y,1.63*h,.135,.135,.165,(182,128,92),n=10,m=7);m.ball(x-fx*.02,y-fy*.02,1.69*h,.15,.15,.14,(30,24,22),n=10,m=6)
def bt(col=(200,60,44)):
    m=Mesh();X=np.linspace(-4.2,4.2,15);R_=[]
    for x in X:
        k=max(0,1-(abs(x)/4.25)**2.4);w=1.15*k**.6+.03;z0=.10+.9*(abs(x)/4.2)**3;R_.append([(x,-w,1.25+.55*(abs(x)/4.2)**2),(x,-w*.72,z0+.35),(x,0,z0),(x,w*.72,z0+.35),(x,w,1.25+.55*(abs(x)/4.2)**2)])
    m.loft(R_,col,close=False);m.loft([[(p[0],p[1]*.93,p[2]-.05) for p in r][::-1] for r in R_],(150,110,70),close=False)
    for x in(-2,0,2):m.box(x,0,.95,.35,2.0,.08,(176,136,92))
    return m.arr()
BT=[bt(),bt((40,104,180)),bt((240,180,50))]
def sandg():
    X,Y=np.meshgrid(np.linspace(-70,70,261),np.concatenate([np.linspace(-14,46,190),np.linspace(48,1500,60)]));Z=.05*np.sin(Y*3.4+1.2*np.sin(X*.5)+.6*np.sin(X*1.7))*np.clip(1-(Y-10)/70,0,1)+.10*np.sin(X*.16+1)*np.sin(Y*.13)*np.clip(1-Y/200,0,1);X=X*(1+np.clip(Y,0,None)/60)
    P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);n=len(T)//2;z=(T[:n].mean(1)[:,2]+T[n:].mean(1)[:,2])/2;cx=T[:n].mean(1);wet=np.clip(.5+.5*np.sin(cx[:,0]*.22+np.sin(cx[:,1]*.3)*1.4)*np.sin(cx[:,1]*.21+1)-z*2.5,0,1)[:,None];q=np.float32((.82,.70,.54))*(1-wet*.34)+np.float32((.60,.66,.70))*wet*.34;m=Mesh();m.add(T,np.concatenate([q,q]),0);return m.arr()
SG=sandg();SUNY=dict(DAY,sun=(-.5,.35,.55),sunc=(1.05,.94,.76),amb=(.50,.54,.62),top=(.22,.50,.84),hor=(.96,.90,.80),fog=.0012)
def WALK(t):
    u=t-14.65;v=V3((-1.5+u*.42,-9.5+u*.5,2.5+u*.05),(1.2+u*.25,16,1.55),1250,1010);m=Mesh();fr=mix(-7.3,330,S(t,15.85,18.1)**1.8)
    C_=[(220,60,60),(40,120,210),(250,190,40),(60,160,90),(230,110,160),(240,240,240),(150,90,200)]
    a_=S(t,16.8,17.6)
    for i,(x,y,f_,sp) in enumerate(((-1.35,-3.0,88,.75),(-.6,-2.6,89,.75),(1.5,-1.2,97,.62),(2.5,-.8,95,.62),(2.0,-1.0,96,.62),(.4,15,95,1.1),(-6,20,70,.9),(7,24,110,.9),(-3,33,90,1.),(5,42,90,1.),(-9,45,80,1.))):
        a=math.radians(f_);d=(t-16.)*sp;pman(m,x+math.cos(a)*d-math.cos(a)*(1-a_)*3,y+math.sin(a)*d-(1-a_)*22,C_[i%7],h=.66 if i==4 else 1,ph=t*6.4*sp+i*2,face=f_)
    A=[SG,moved(BT[0],6.6,13,.05,24),moved(BT[1],-7.5,16,.05,-32),moved(BT[2],11,31,.05,60)]
    if a_>0:A.append(m.arr())
    f=v.draw(join(*A),SUNY,t,sb=(0,18,46));c=ctx(f);x0,x1=-900,900                                  # edge of the sea going away
    y=fr;P=[v(x,y+1.6*math.sin(x*.05+t)+.5*math.sin(x*.4+t*2),.03) for x in np.linspace(-y*.75-16,y*.75+16,90)];Q=[v(x,1500,0) for x in np.linspace(1500,-1500,3)];P=[p for p in P if p]
    c.save();path(c,[p[:2] for p in P]+[q[:2] for q in Q if q]);c.close_path();g=C.LinearGradient(0,min(p[1] for p in Q if p),0,max(p[1] for p in P));g.add_color_stop_rgba(0,.52,.74,.88,1);g.add_color_stop_rgba(1,.24,.56,.74,.86);c.set_source(g);c.fill_preserve();c.clip();gg=np.random.default_rng(2)
    for i in range(70):q=y+(gg.random()**2)*260+1;p=v((gg.random()-.5)*q*1.6,q+math.sin(t*1.5+i),.03);l=900/max(p[2],1);path(c,[(p[0]-l*3,p[1]),(p[0]+l*3,p[1])]);c.set_line_width(max(1.2,l*.16));rgb(c,WH,.4);c.stroke()
    for j in range(7):                                       # wave crests rolling in
        q=y+2+60*((1-(t*.10+j/7)%1)**1.8);K=[v(x,q+.5*math.sin(x*.35+j*2+t),.03+.28*math.sin(math.pi*clip(1-(q-y)/62))) for x in np.linspace(-q*.9-14,q*.9+14,70)];K=[p[:2] for p in K if p];al=.75*math.sin(math.pi*clip(1-(q-y)/62))
        if len(K)>2:path(c,K);c.set_line_width(clip(150/(q+10),2,16));rgb(c,WH,al);c.stroke();path(c,[(a,b+clip(170/(q+10),3,20)) for a,b in K]);c.set_line_width(clip(150/(q+10),2,16));rgb(c,(30,110,160),al*.5);c.stroke()
    c.restore();gline(c,[p[:2] for p in P],WH,max(3,110/max(y,4)+2),.9)
    label2(c,'A MOMENT AGO:|WAVES',140,W/2,300,t,14.8,16.75,CYN);label2(c,'NOW: PEOPLE|WALKING',150,W/2,300,t,16.9,18.95,WH);label2(c,'ON THE|SEA FLOOR!',170,W/2,310,t,19.05,20.6,YE);return f,c
# ---------- moon and tides
def moonp(c,x,y,r):
    g=C.RadialGradient(x-r*.35,y-r*.3,r*.1,x,y,r);g.add_color_stop_rgb(0,1,.99,.95);g.add_color_stop_rgb(1,.62,.62,.64);c.set_source(g);c.new_path();c.arc(x,y,r,0,7);c.fill();rn=np.random.default_rng(8)
    for _ in range(16):a,d,q=rn.random()*6.3,rn.random()**.5*.8*r,(.05+.12*rn.random())*r;c.new_path();c.arc(x+d*math.cos(a),y+d*math.sin(a),q,0,7);rgb(c,(120,120,128),.35);c.fill()
def MOON(t):
    u=S(t,20.7,24.6);R0=mix(330,272,S(t,22,25));g=Globe(mix(84,84,u)+(-1)*max(0,t-26.9)*34,8,R0,yc=.56);f=g.draw();c=ctx(f);rn=np.random.default_rng(1)
    for _ in range(150):x,y=rn.random()*W,rn.random()*H;d=math.hypot(x-W/2,y-g.Y); d>R0+110 and (c.new_path(),c.arc(x,y,1+2*rn.random(),0,7),rgb(c,WH,.3+.6*rn.random()),c.fill())
    mx,my_=W-120,585;a=math.atan2(my_-g.Y,mx-W/2);k=S(t,24.6,26.2);b=.34*k+.03;c.save();c.translate(W/2,g.Y);c.rotate(a);c.scale(1+b,1+.03*(1-k)-.0*k);c.new_path();c.arc(0,0,R0,0,7);c.restore();c.new_sub_path();c.arc(W/2,g.Y,R0-1,0,7);c.set_fill_rule(1);rgb(c,(60,150,255),.72);c.fill_preserve();c.set_line_width(5);rgb(c,(190,226,255),.9);c.stroke();c.set_fill_rule(0)
    q=[g(*p) for p in B['INDIA'][int(np.argmax([len(r) for r in B['INDIA']]))]] if isinstance(B['INDIA'][0][0],(list,tuple)) else [];q=[p[:2] for p in q if p[2]>.02]
    if len(q)>20:path(c,q);c.close_path();rgb(c,YE,.45);c.fill_preserve();c.set_line_width(4);rgb(c,YE,1);c.stroke()
    m=S(t,23.0,24.0);moonp(c,mix(W+200,mx,m),my_,104*max(.02,m))
    for j in range(4):
        d=(t*.8+j/4)%1;x=mix(W/2+math.cos(a)*(R0+116),mx-math.cos(a)*130,d);y=mix(g.Y+math.sin(a)*(R0+116),my_-math.sin(a)*130,d);c.save();c.translate(x,y);c.rotate(a);path(c,[(-16,-24),(14,0),(-16,24)]);c.set_line_width(13);rgb(c,YE,S(t,24.5,25.2)*math.sin(d*math.pi));c.stroke();c.restore()
    label2(c,'WHERE DOES|IT GO?',160,W/2,270,t,20.85,22.35,WH);label2(c,'LOOK UP!',190,W/2,280,t,22.5,23.9,YE);label2(c,'THE MOON|PULLS THE SEA',136,W/2,270,t,24.1,27.1,CYN)
    if t>27.2:
        for s,an,rr,col in(('HIGH',a,R0*1.34+86,CYN),('HIGH',a+math.pi,R0*1.34-10,CYN),('LOW',a+math.pi/2,R0+120,HOT),('LOW',a-math.pi/2,R0+120,HOT)):
            x,y=W/2+math.cos(an)*rr,g.Y+math.sin(an)*rr;glow(c,s,72,clip(x,130,W-130),y+(170 if s=='HIGH' and an==a else 0)+(120 if an==a+math.pi else 0),t,27.35,31.2,col,0)
        label2(c,'EARTH TURNS:|TIDES CHANGE',124,W/2,270,t,27.3,31.15,WH)
    lay(c,'Simple drawing, not to scale',38,W-290,H-150,t,24,31.2,0,.85);return f,c
def EVERY(t):
    cam=zc(t,(31.2,80,20.5,52,10,0),(32.9,80.4,20.2,56,10,0),(34.6,86.8,21.3,230,12,0));f=paint(cam,[BA],fog=.3);c=ctx(f);area(c,cam,B['INDIA'],YL,.06,6,.9)
    for i,p in enumerate(((72.8,19.0),(73.8,15.5),(75.8,11.2),(77.5,8.1),(80.3,13.1),(83.3,17.7),(70.2,20.9),(88.0,21.6),(85.9,19.8))):
        x,y,_=cam(*p);k=S(t,31.3+.08*i,31.7+.08*i)*(1-S(t,33.0,33.4))
        for j in range(2):r=(t*.9+j*.5+i*.13)%1;c.new_path();c.arc(x,y,16+70*r,0,7);c.set_line_width(7);rgb(c,CYN,k*(1-r));c.stroke()
        c.new_path();c.arc(x,y,13*k,0,7);rgb(c,WH,k);c.fill()
    tgm(c,cam,'CHANDIPUR',CH,t,33.3,99,YE,66,170);label2(c,'EVERY COAST|HAS TIDES',140,W/2,280,t,31.4,33.0,WH);label2(c,'WHY 5 KM|HERE?',170,W/2,300,t,33.25,35.55,YE);return f,c
# ---------- two coasts, same drop
def prof(kind,x):
    x=np.asarray(x,np.float32)
    if kind==0:return np.where(x<-52,16+np.sin(x*.2),np.interp(x,[-52,-40,-26,0,40,200],[16,10,-30,-62,-84,-96]))
    return np.where(x<-52,14+np.sin(x*.2),np.interp(x,[-52,-44,-36,110,200],[14,4.5,.5,-15.5,-26]))
def coastm(kind):
    X,Y=np.meshgrid(np.linspace(-300,340,321),np.linspace(0,150,40));Z=prof(kind,X)+1.2*np.sin(Y*.09+X*.05)*np.clip((-X-40)/20,0,1)
    def col(T):n=len(T)//2;z=T[:n].mean(1);k=np.clip((z[:,2]-9)/4,0,1)[:,None];q=np.float32((.86,.72,.50))*(1-k)+np.float32((.34,.60,.28))*k;return np.concatenate([q,q])
    P_=np.stack([X,Y,Z],-1).astype(np.float32);a,b,c_,d=P_[:-1,:-1],P_[:-1,1:],P_[1:,1:],P_[1:,:-1];T=np.concatenate([np.stack([a,b,c_],2).reshape(-1,3,3),np.stack([a,c_,d],2).reshape(-1,3,3)]);m=Mesh();m.add(T,col(T),0);xs=X[0];zs=prof(kind,xs)
    for i in range(len(xs)-1):
        for d0,d1,cc in((0,10,(190,160,112)),(10,26,(160,130,98)),(26,90,(128,104,86)),(90,190,(112,92,82)),(190,1500,(98,82,78))):m.quad((xs[i],0,zs[i]-d1),(xs[i+1],0,zs[i+1]-d1),(xs[i+1],0,zs[i+1]-d0),(xs[i],0,zs[i]-d0),cc,5)
    for i in range(9):tree(m,-70-10*i%90-4,14+i*13,float(prof(kind,-80)) and 1.9,i)
    for q in m.v[-1:]:pass
    return m.arr()
CM=[coastm(0),coastm(1)]
def TWO(t):
    dr=13.5*S(t,38.7,40.6) if t<41.6 else 13.5;dr2=13.5*S(t,44.7,46.9);o=None;HF=1120
    for kind,cy,cc,lev in((0,760,0,-dr),(1,1560,1,-dr2)):
        v=V3((4,-330,52),(4,0,2),1180,cy);f=v.draw(CM[kind],dict(DAY,fog=.0002),t,sb=(0,40,240));c=ctx(f);xs=np.linspace(-300,340,641);z=prof(kind,xs)
        zl=lev+.35*np.sin(xs*.2+t*2.5);idx=np.where(z<lev)[0];i0=idx[0];P=[v(xs[k],0,zl[k])[:2] for k in range(i0,641)];Q=[v(xs[k],0,min(z[k],zl[k]))[:2] for k in range(640,i0-1,-1)];path(c,P+Q);c.close_path();rgb(c,(20,112,210),.62);c.fill()
        S0=[v(xs[i0]+math.sin(y*.1)*.6,y,lev)[:2] for y in range(0,150,10)];path(c,P[::-1]+S0+[v(340,150,lev)[:2]]);c.close_path();rgb(c,(70,160,226),.66);c.fill();gline(c,P,WH,5,.9)
        h0=np.where(z<0)[0][0];a,b=v(xs[h0],0,0),v(xs[i0],0,lev)
        if -lev>.3:
            c.save();c.set_dash([18,14],0);path(c,[a[:2],v(340,0,0)[:2]]);c.set_line_width(5);rgb(c,WH,.85);c.stroke();c.restore();Y=a[1]-52;gline(c,[(a[0],Y),(b[0],Y)],YE if kind else RE,14);[path(c,[(x,Y-24),(x,Y+24)]) or (c.set_line_width(10),rgb(c,YE if kind else RE,1),c.stroke()) for x in(a[0],b[0])]
        if kind==0:top=f.copy();tv=v
        c._s.flush();fr=f if kind else top
        if kind==0:o=fr.copy()
        else:k=S(t,41.5,42.0);y0=int(mix(H,HF,k));g=f.copy();o[y0:]=g[y0:] if y0<H else o[y0:]
    c=ctx(o)
    if y0<H:c.rectangle(0,y0-6,W,12);rgb(c,WH,1);c.fill();lay(c,'FLAT COAST: CHANDIPUR',62,W/2,y0+66,t,42.0,99,0,1)
    lay(c,'STEEP COAST',62,W/2,520,t,37.3,99,0,1);label2(c,"THE SECRET:|THE GROUND",140,W/2,250,t,35.7,37.2,WH);label2(c,'WATER DROPS...',112,W/2,230,t,38.5,39.9,CYN);label2(c,'JUST A FEW|STEPS BACK',124,W/2,240,t,40.0,41.75,RE);label2(c,'ALMOST FLAT!',140,W/2,240,t,43.2,44.65,WH);label2(c,'SAME DROP:|KILOMETRES!',130,W/2,240,t,45.6,48.3,YE)
    lay(c,'Simple drawing, not to scale',38,W-290,H-120,t,37.5,48.3,0,.85);return o,c
def BACK(t):
    lv=mix(-300,0,S(t,49.3,52.6)) if t<53.5 else mix(0,-300,S(t,53.9,56.6));cam=kk(t,(48.3,86.95,21.33,400,87.05,21.455,1150,420),(53.4,86.972,21.352,270,87.055,21.462,1180,440),(58.3,86.985,21.36,240,87.06,21.462,1180,440));f,v=shot(cam,lv,t);c=ctx(f);label2(c,'BUT THE SEA|COMES BACK!',140,W/2,290,t,48.9,51.1,RE);label2(c,'ASK THE TIDE|TIME FIRST',140,W/2,290,t,51.3,53.4,YE);label2(c,'WOULD YOU|WALK HERE?',160,W/2,300,t,53.65,99,CYN);return f,c
CUT=[6.75,8.85,14.65,20.65,31.15,35.55,48.28]
SCN=[HOOK,MAPO,FIVE,WALK,MOON,EVERY,TWO,BACK]
