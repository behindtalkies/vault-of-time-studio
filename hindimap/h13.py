import size;size.tall(56.9)
from g3d import *
M=KIT+'data/b3maps/';QM={q['n']:q for q in json.load(open(M+'meta.json'))};CYN,PNK,HOT=(60,210,255),(255,120,170),(255,120,40)
def gr(a,g=.70,s=1.25):f=a.astype(np.float32);f=255*(f/255)**g;l=f.mean(2,keepdims=True);f=l+(f-l)*s;return ((f-128)*1.08+132).clip(0,255).astype(np.uint8)
def ll(n,x,y):m=QM[n];N=256*2**m['z'];return (m['x0']+x)/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*(m['y0']+y)/N))))
def L_(n,fe):return Lay(gr(cv2.imread(M+n+'.png')),*ll(n,0,0),256*2**QM[n]['z']/360,fe)
BA=Lay(KIT+'data/map_india.png',30,66,40,0);B10,B13=L_('mb10',150),L_('mb13',200);match(B10,BA,None,1.0,70);match(B13,B10,None,1.38,150);B=json.load(open(KIT+'data/india.json'))
ST=[('Mumbai',72.866,19.066),('Thane',73.045,19.135),('Virar',72.885,19.47),('Boisar',72.80,19.80),('Vapi',72.95,20.36),('Bilimora',73.01,20.77),('Surat',72.95,21.14),('Bharuch',73.02,21.66),('Vadodara',73.18,22.31),('Anand',72.92,22.62),('Ahmedabad',72.60,23.03)]
def sm(P,n=10):
    P=np.array([P[0]]+list(P)+[P[-1]],float);o=[]
    for a,b,c_,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(n):u=i/n;o.append(tuple(.5*((2*b)+(c_-a)*u+(2*a-5*b+4*c_-d)*u*u+(-a+3*b-3*c_+d)*u**3)))
    return o+[tuple(P[-1])]
RT=sm([q[1:] for q in ST]);TN=sm([(72.866,19.066),(72.895,19.083),(72.928,19.099),(72.965,19.112),(73.003,19.124),(73.045,19.135)],14);uw,ue=.40,.72   # tunnel; creek part
# ---------- train: long nose, white with a blue and saffron band
PRO=[(-1.35,.35),(-1.66,1.0),(-1.68,1.75),(-1.66,2.05),(-1.60,2.85),(-1.25,3.45),(-.6,3.68),(0,3.72),(.6,3.68),(1.25,3.45),(1.60,2.85),(1.66,2.05),(1.68,1.75),(1.66,1.0),(1.35,.35)]
def train(n=6,L=25.,lead=True):
    m=Mesh();WHI,BLU_,SAF,GL,DK=(240,243,248),(24,84,190),(255,140,30),(24,32,44),(54,58,68);col=[DK,WHI,SAF,GL,WHI,WHI,WHI,WHI,WHI,WHI,GL,SAF,WHI,DK]
    def ring(x,a,b,dz=0):return [(x,y*a,.35+(z-.35)*b+dz) for y,z in PRO]
    for k in range(n):
        x1=-k*(L+.6);S_=[]
        if k==0 and lead:
            for j in range(15):u=j/14;S_.append(ring(-13*(1-(1-u)**1.0)*1.0,.16+.84*math.sin(u*math.pi/2)**.75,.12+.88*(u**1.25)))
            S_.append(ring(x1-L,1,1))
        else:S_=[ring(x1,1,1),ring(x1-L,1,1)]
        for i in range(14):
            a=[[r[i],r[i+1]] for r in S_];m.loft(a,col[i],close=False)
            if col[i]==GL and not(k==0 and lead):
                for w in range(10):xx=x1-2.0-w*2.3;s=1 if PRO[i][0]>0 else -1;m.box(xx+.95,s*1.655,2.06,.5,.05,.8,WHI)
        m.add([[S_[-1][0],S_[-1][j],S_[-1][j+1]] for j in range(1,14)],DK)
        if k==0 and lead:
            for j in range(14):
                pass
            m.box(-9.5,0,3.02,3.6,1.7,.35,GL);[m.box(-1.2,s*.55,.95,.7,.42,.16,(255,250,225),mat=3) for s in(-1,1)]
    return m.arr()
TR=train(10);TRb=moved(TR,rot=180)
# ---------- cut-open sea floor: x = along the track, camera looks from -y
def ground(x0=-260,x1=260,R_=6.8,zc=-18.,hw=3.0,YF=-7.4,back=210):
    m=Mesh();n=52;xs=np.linspace(x0,x1,n+1);sb=lambda x,y:-1.6+1.0*math.sin(x*.045)*math.cos(y*.06)+.5*math.sin(x*.13+y*.1);a1,a0=zc+6.8,zc-6.8;LAY=[(0,(176,146,100)),(-3.6,(150,112,76)),(-7.4,(172,112,66)),(a1,(116,88,70)),(a0,(120,92,74)),(-33,(100,80,70)),(-46,(80,68,64)),(-120,(66,58,58))]
    for i in range(n):
        a,b=xs[i],xs[i+1]
        for j in range(len(LAY)-1):
            z1,z0=LAY[j][0],LAY[j+1][0]
            if LAY[j][0]==a1:continue
            f=lambda x,z:z if z in(a1,a0,-120) else (sb(x,YF) if z==0 else z+.7*math.sin(x*.05+z)+.4*math.sin(x*.13+z*2))
            m.quad((a,YF,f(a,z0)),(b,YF,f(b,z0)),(b,YF,f(b,z1)),(a,YF,f(a,z1)),LAY[j][1],5)
    m.quad((x0,YF,a1),(x1,YF,a1),(x1,8,a1),(x0,8,a1),(80,74,72));m.quad((x0,YF,a0),(x1,YF,a0),(x1,8,a0),(x0,8,a0),(80,74,72))
    a=np.linspace(math.radians(-118),math.radians(118),26);ri=[[(x,R_*math.cos(q),zc+R_*math.sin(q)) for q in a] for x in np.linspace(x0,x1,27)];m.loft(ri,(176,180,186),8,close=False,us=2.0,vs=5.0)   # back wall of the tube
    ro=[[(x,(R_+.5)*math.cos(q),zc+(R_+.5)*math.sin(q)) for q in a] for x in(x0,x1)];
    for q in(a[0],a[-1]):m.quad((x0,R_*math.cos(q),zc+R_*math.sin(q)),(x1,R_*math.cos(q),zc+R_*math.sin(q)),(x1,(R_+.7)*math.cos(q),zc+(R_+.7)*math.sin(q)),(x0,(R_+.7)*math.cos(q),zc+(R_+.7)*math.sin(q)),(224,226,230))
    m.box((x0+x1)/2,0,zc-4.6,x1-x0,9.0,.5,(120,122,128),mat=8)
    for y in(-4.6+1.9,-1.1+1.0,1.3,4.4):m.box((x0+x1)/2,y,zc-4.1,x1-x0,.14,.18,(206,210,216))
    for x in np.arange(x0+5,x1,10):m.box(x,5.2,zc+2.7,1.6,.16,.16,(255,240,200),mat=3)
    m.quad((x0,YF+.12,-5.),(x1,YF+.12,-5.),(x1,YF+.12,hw),(x0,YF+.12,hw),(44,150,184),6)
    grid(m,x0*2.4,x1*2.4,YF,520,26,(36,116,140),6,hw);return m.arr()
SEA=ground()
def mangrove(m,x,y,q,seed,z=3.0):
    g=np.random.default_rng(seed)
    for i in range(7):a=i*6.28/7+g.random();m.tube([(x+1.7*q*math.cos(a),y+1.7*q*math.sin(a),z-.8),(x+1.0*q*math.cos(a),y+1.0*q*math.sin(a),z+.9*q),(x,y,z+1.6*q)],.07*q,(104,78,56),n=5)
    m.cyl(x,y,z+1.3*q,.16*q,1.5*q,(104,78,56),n=6)
    for i in range(4):m.ball(x+(g.random()-.5)*2.2*q,y+(g.random()-.5)*2.2*q,z+(3.1+.55*i)*q,(1.7-.2*i)*q,(1.7-.2*i)*q,(1.1-.1*i)*q,(int(48+26*g.random()),int(112+34*g.random()),int(52+14*g.random())),n=9,m=6,mat=7,j=.35,seed=seed+i)
def flamingo(feed=0.,ph=0,fly=False):
    m=Mesh();P_,DK,W_=(255,150,172),(236,84,112),(252,214,220);m.ball(0,0,1.25,.46,.24,.25,P_,n=12,m=8);m.ball(-.30,0,1.22,.30,.17,.15,DK,n=8,m=6)
    if fly:
        w=.55*math.sin(ph);
        for s in(-1,1):m.add([[(.25,s*.15,1.35),(-.3,s*.15,1.35),(.05,s*.95,1.35+w*.7)],[(-.3,s*.15,1.35),(-.35,s*.95,1.32+w*.7),(.05,s*.95,1.35+w*.7)]],P_);m.add([[(.05,s*.95,1.35+w*.7),(-.35,s*.95,1.32+w*.7),(-.25,s*1.6,1.35+w*1.2)]],(40,30,36))
        nk=[(.4,0,1.32),(.8,0,1.40),(1.2,0,1.42),(1.5,0,1.44)];m.tube([(-.4,0,1.2),(-1.4,0,1.22)],.03,DK,n=5)
    else:
        u=np.array([(.40,0,1.32),(.62,0,1.62),(.50,0,1.95),(.58,0,2.2),(.78,0,2.24)]);d=np.array([(.40,0,1.22),(.78,0,1.12),(.98,0,.75),(.92,0,.35),(.80,0,.18)]);nk=u*(1-feed)+d*feed
        for s in(-.09,.09):m.tube([(-.02,s,1.05),(.02+.08*math.sin(ph+s*20),s,.55),(-.02,s,-.1)],.026,DK,n=5)
    nk=np.array(sm(nk,5));m.tube(nk,np.linspace(.10,.055,len(nk)),P_,n=7);h=nk[-1];m.ball(*h,.11,.08,.085,W_,n=8,m=6);dz=-.10 if not fly else -.02;s=1 if not feed>.5 else -1;m.tube([(h[0]+.08*s,0,h[2]-.02),(h[0]+.20*s,0,h[2]+dz*.6),(h[0]+.23*s,0,h[2]+dz*1.6)],[.05,.04,.012],(50,34,40),n=6);return m.arr()
FL=[flamingo(0,0),flamingo(1,1),flamingo(.85,2),flamingo(0,3),flamingo(.45,4)]
def flock(t,n,x0,x1,y0,y1,seed=1,z=3.0,sc=1.):
    g=np.random.default_rng(seed);o=[]
    for i in range(n):
        x,y=x0+(x1-x0)*g.random(),y0+(y1-y0)*g.random();k=int(g.integers(5)+(int(t*1.3+g.random()*9)%3==0)*2)%5;o.append(moved(FL[k],x+.25*math.sin(t*.7+i),y,z+.02*math.sin(t*3+i),(0 if g.random()<.5 else 180)+(g.random()-.5)*80,sc*(.92+.2*g.random())))
    return join(*o)
def birds(t,n,x,y,z,seed=4,sp=9.,sc=1.):
    g=np.random.default_rng(seed);o=[]
    for i in range(n):o.append(moved(flamingo(0,t*9+i*1.3,True),x+(g.random()-.5)*46+t*sp,y+(g.random()-.5)*26,z+(g.random()-.5)*10+.4*math.sin(t*2+i),0,sc))
    return join(*o)
def shore():
    m=Mesh();g=np.random.default_rng(6)
    for i in range(120):mangrove(m,(g.random()-.5)*420,70+g.random()*60,2.2+1.2*g.random(),i)
    for i in range(46):x,h=(i-23)*17+g.random()*6,28+g.random()**2*120;m.box(x,190+g.random()*60,2.5,12+6*g.random(),14,h,(int(170+50*g.random()),int(176+44*g.random()),int(186+40*g.random())),mat=1)
    grid(m,-700,700,132,600,8,(92,124,74),0,3.2);return m.arr()
SHO=shore();DUSK=dict(sun=(-.5,-.55,.55),sunc=(1.05,.92,.74),amb=(.48,.53,.62),top=(.24,.50,.84),hor=(.80,.87,.93),fog=.0006)
WLD=join(SEA,SHO);FLK=lambda t:flock(t,46,-60,60,2,46,3,sc=2.1)
def under(v,t,x,x2=None,sb=(0,0,120)):
    A=[WLD,FLK(t),moved(TR,x,-2.7,-22.0)]
    if x2 is not None:A.append(moved(TRb,x2,2.7,-22.0))
    return v.draw(join(*A),DUSK,t,sb=sb,rock=3.)
def HOOK(t):
    u=S(t,.55,1.75);w=S(t,2.7,5.6)
    v=V3((mix(-9,-4,u)+w*22,mix(-24,-58,u)+w*13,mix(9.0,-7,u)+w*1.0),(mix(2,2,u)+w*12,mix(14,0,u),mix(4.2,-12.5,u)-w*1.0),mix(1180,1500,u),mix(1020,1000,u));f=under(v,t,-58+t*44);c=ctx(f)
    label2(c,'A BULLET TRAIN|UNDER THE SEA!',122,W/2,250,t,.05,2.7,CYN);hl(c,"INDIA'S FIRST",140,t,2.85,4.15,YE,y=250);hl(c,'IN MUMBAI',160,t,4.25,5.6,PNK,y=250);lay(c,'Not to scale',38,W-160,H-150,t,.3,5.6,0,.8);return f,c
def via():                                                 # raised line on pillars across fields
    m=Mesh();g=np.random.default_rng(9)
    for i in range(-14,15):
        for j in range(-3,16):m.quad((i*42,j*34-60,0),(i*42+41,j*34-60,0),(i*42+41,j*34-27,0),(i*42,j*34-27,0),[(112,152,70),(138,162,80),(92,136,62),(176,164,96),(120,146,74)][g.integers(5)],7)
    grid(m,-2400,2400,-600,2400,10,(120,148,78),0,-.2)
    for x in range(-600,601,40):m.cyl(x,0,0,1.5,11.2,(196,200,204),n=14);m.box(x,0,11.0,3.4,8.4,1.6,(204,208,212))
    m.box(0,0,12.6,1240,11.4,1.5,(212,214,216),mat=8);[m.box(0,y,14.1,1240,.25,1.2,(222,224,226)) for y in(-5.6,5.6)];[m.box(0,y,14.1,1240,.15,.2,(150,154,160)) for y in(-3.4,-2,2,3.4)]
    for x in range(-580,601,40):m.box(x,5.9,14.1,.3,.3,7,(150,156,164));m.box(x,3.6,20.4,.2,4.6,.2,(150,156,164))
    for i in range(150):
        x,y=(g.random()-.5)*1100,18+g.random()*420;tree(m,x,y,1.1+.9*g.random(),i,(70,120,52))
    for i in range(24):m.box((g.random()-.5)*700,40+g.random()*200,0,9,8,5+3*g.random(),(226,206,176),mat=0,top=(176,92,70))
    return m.arr()
VIA=via()
def MAPR(t):
    if t<8.8:
        cam=zc(t,(5.65,72.95,19.4,330,18,0),(8.9,72.95,22.0,196,10,0));f=paint(cam,[BA,B10],al=[1,1],fog=.4);c=ctx(f);area(c,cam,B['INDIA'],YL,.0,5,.55);u=S(t,5.85,8.35);P_=[cam(*p)[:2] for p in RT];gline(c,part(P_,u),CYN,13,1.);x,y=part(P_,u)[-1];c.new_path();c.arc(x,y,20,0,7);rgb(c,WH,1);c.fill()
        for i,(n,lo,la) in enumerate(ST):
            if n in('Mumbai','Ahmedabad','Surat','Vadodara'):
                tag3d(c,lambda *_:(*cam(lo,la)[:2],1),n,(0,0,0),t,5.75 if n=='Mumbai' else 5.85+2.5*(i/10)**.9,8.85,YE if n in('Mumbai','Ahmedabad') else CYN,62,110,(170 if n!='Mumbai' else -190))
        k=int(round(mix(440,508,S(t,7.0,8.2))/2)*2);hl(c,f'{k} KM' if t>7.2 else 'MUMBAI TO AHMEDABAD',170 if t>7.2 else 100,t,5.85 if t<7.2 else 7.2,8.8,WH if t<7.2 else YE,y=240);return f,c
    u=t-8.8
    if u<1.9:v=V3((-40+u*26,-62+u*8,30-u*6),(10+u*32,4,13),1250,1000)
    else:z=u-1.9;v=V3((96+z*5,-15+z*1.5,21-z*.8),(40+z*18,-1.5,15.2),1150,1120)
    f=v.draw(join(VIA,moved(TR,-20+u*46,-2.7,14.3)),DAY,t,sb=(10+u*30,20,170));c=ctx(f);label2(c,'MOST OF IT RUNS|ON PILLARS',118,W/2,250,t,9.2,12.6,CYN);return f,c
def CREEK(t):
    if t<20:cam=zc(t,(12.6,72.90,19.075,2500,30,0),(14.6,72.955,19.10,3700,36,3),(18.7,72.97,19.105,4300,40,8))
    f=paint(cam,[BA,B10,B13],al=[1,1,1],fog=.5);c=ctx(f);P_=[cam(*p)[:2] for p in TN];n=len(P_);i0=int(n*uw);u=S(t,12.9,14.4)
    gline(c,part(P_[:i0+1],u),CYN,15,1.);tag3d(c,lambda *_:(*cam(*TN[0])[:2],1),'Mumbai BKC',(0,0,0),t,12.95,15.6,YE,62,150)
    a=P_[i0];b=P_[int(n*ue)];r=16+6*math.sin(t*8)
    if t>14.3:c.new_path();c.arc(*a,r*1.6,0,7);rgb(c,RE,.45);c.fill();c.new_path();c.arc(*a,16,0,7);rgb(c,WH,1);c.fill()
    X,Y=cam(72.973,19.085)[:2];lay(c,'Thane Creek',84,X,Y+60,t,15.0,18.6,-16);hl(c,'THANE CREEK',150,t,15.0,16.6,CYN,y=250)
    if t>16.75:                                            # an imagined bridge that is not going to be built
        k=S(t,16.8,17.5);q=part(P_[i0:int(n*ue)+1],k)
        if len(q)>1:
            q2=[(x,y-70) for x,y in q];[path(c,[p1,p2]) or (c.set_line_width(9),rgb(c,(236,240,246),.9),c.stroke()) for p1,p2 in list(zip(q,q2))[::3]];path(c,q2);c.set_line_width(24);rgb(c,(236,240,246),1);c.stroke();path(c,q2);c.set_dash((20,14));c.set_line_width(5);rgb(c,(90,96,108),1);c.stroke();c.set_dash([])
        label2(c,'WHY NOT|A BRIDGE?',160,W/2,270,t,16.8,18.65,YE)
    return f,c
def mudflat():
    m=Mesh();g=np.random.default_rng(12);grid(m,-500,500,-120,260,20,(58,124,140),6,3.0)
    for i in range(110):mangrove(m,(g.random()-.5)*260,64+g.random()*50,1.8+1.3*g.random(),i)
    for i in range(16):s=-1 if i%2 else 1;mangrove(m,s*(15+g.random()*14),-10+g.random()*46,1.3+.6*g.random(),200+i)
    for i in range(34):x,h=(i-17)*22+g.random()*6,26+g.random()**2*110;m.box(x,250+g.random()*60,2.5,13+6*g.random(),14,h,(int(180+50*g.random()),int(186+44*g.random()),int(196+40*g.random())),mat=1)
    grid(m,-700,700,112,700,8,(92,124,74),0,3.1);return m.arr()
MUD=mudflat()
def BIRD(t):
    if t<21.95:v=V3((-4+(t-18.7)*.9,-9.5+(t-18.7)*.5,4.9),(1.2,6,4.7),1350,1170);A=join(MUD,flock(t,13,-3.4,4.4,-1,8,5),flock(t,60,-34,34,12,52,7),birds(t-18.7,9,-20,40,17,sp=6))
    elif t<24.55:v=V3((-30+(t-22)*5,-26,17),(6,30,4),1200,1060);A=join(MUD,flock(t,330,-60,70,-6,56,7),birds(t-22,26,-26,26,17,sp=9))
    else:v=V3((8-(t-24.6)*2.2,-5+(t-24.6)*1.6,5.2),(17,16,5.6),1250,1150);A=join(MUD,flock(t,24,-6,10,4,24,15))
    f=v.draw(A,DUSK,t,sb=(0,18,70));c=ctx(f);hl(c,'FLAMINGOS!',180,t,19.75,21.85,PNK,y=260)
    k=int(round(mix(72000,100000,S(t,22.3,23.4))/1000)*1000);hl(c,f'{k:,}+ BIRDS',130,t,22.2,24.5,PNK,y=260);label2(c,'MANGROVE|FORESTS',150,W/2,270,t,25.6,27.2,GR);return f,c
def DIVE(t):
    u=S(t,28.3,30.3);v=V3((mix(-8,0,u),mix(-26,-46,u),mix(7.5,-14,u)),(mix(0,4,u),mix(12,0,u),mix(4.2,-17.5,u)),mix(1250,1500,u),960);f=under(v,t,-100+max(0,t-28.6)*62);c=ctx(f);hl(c,'NOT OVER...',160,t,28.5,29.75,WH,y=250);hl(c,'UNDER!',230,t,29.95,31.0,CYN,y=290);return f,c
def TUNN(t):
    cam=zc(t,(30.95,72.955,19.085,2350,38,0),(35.5,72.96,19.092,2750,42,6));f=paint(cam,[BA,B10,B13],al=[1,1,1],fog=.5);f[...,:3]=(f[...,:3]*.88).astype(np.uint8);c=ctx(f);P_=[cam(*p)[:2] for p in TN];n=len(P_);u=S(t,31.2,32.5);gline(c,part(P_,u),YE,17,1.);a,b=int(n*uw),int(n*ue)
    label2(c,'21 KM|TUNNEL',190,W/2,300,t,31.25,33.0,YE)
    if t>33.05:gline(c,part(P_[a:b+1],S(t,33.1,33.9)),CYN,30,1.);label2(c,'7 KM UNDER|THE CREEK',150,W/2,290,t,33.15,35.3,CYN)
    for s,p,a_,dx in(('Mumbai BKC',TN[0],31.1,0),('Shilphata',TN[-1],32.3,-60)):tag3d(c,lambda *_:(*cam(*p)[:2],1),s,(0,0,0),t,a_,35.4,YE,58,150,dx)
    return f,c
# ---------- the digging machine
def tbm(ang):
    m=Mesh();R_=6.8;a=np.arange(40)*2*math.pi/40;ring=lambda x,r:np.stack([np.full(40,x),r*np.cos(a),r*np.sin(a)],1)
    m.loft([ring(0,R_),ring(-1.2,R_)],(214,60,48));m.loft([ring(0,.01),ring(0,R_)],(70,78,92))
    for i in range(8):
        q=math.radians(ang+i*45);C_,S__=math.cos(q),math.sin(q);w=.62
        P=[(.35,r*C_-s*w*S__,r*S__+s*w*C_) for r,s in((.6,-1),(R_*.985,-1),(R_*.985,1),(.6,1))];Q=[(0,*p[1:]) for p in P];m.quad(*P,(236,74,52))
        for j in range(4):m.quad(P[j],P[(j+1)%4],Q[(j+1)%4],Q[j],(170,44,36))
        for r in(1.7,2.8,3.9,5.0,6.1):m.ball(.42,r*C_,r*S__,.26,.34,.34,(228,232,238),n=8,m=5)
    m.ball(.2,0,0,.8,1.2,1.2,(250,190,40),n=14,m=8)
    m.loft([ring(-1.2,R_*.985),ring(-13,R_*.985)],(232,236,242),8,us=1.07,vs=11.8);m.loft([ring(-13,R_*.985),ring(-13,R_*.7)],(60,66,78))
    for i in range(18):q=i*2*math.pi/18;m.tube([(-13,R_*.82*math.cos(q),R_*.82*math.sin(q)),(-17,R_*.82*math.cos(q),R_*.82*math.sin(q))],.22,(250,190,40),n=6)
    for k in range(4):
        x=-19-k*19.5;m.box(x-8.5,0,-4.6,17,7.2,.5,(60,66,78));m.box(x-8.5,2.3,-4.1,16,2.4,3.4,(48,116,200),mat=8);m.box(x-8.5,-2.4,-4.1,15,2.2,2.6,(250,190,40),mat=8);m.box(x-8.5,0,1.3,17,6.4,.3,(120,126,138));[m.box(x-1-j*5,s*3.2,-4.1,.3,.3,5.4,(214,60,48)) for j in range(4) for s in(-1,1)];m.tube([(x,-1.4,2.6),(x-17,-1.4,2.6)],.5,(206,210,216),n=10)
    m.tube([(-10,1.2,.6),(-95,1.2,.6)],.35,(150,156,166),n=8);return m
def yard():
    m=Mesh();grid(m,-500,500,-300,500,16,(186,156,116),5,0);[m.box(-47+i*24,0,0,3,9,1.6,(120,124,132)) for i in range(-1,3)]
    m.box(16,16,0,16,12,13.0,(236,214,184),mat=4,top=(190,180,166));m.box(16,16,13.0,15.4,11.4,.8,(220,200,172));g=np.random.default_rng(2);[tree(m,-90+i*13+g.random()*4,30+g.random()*10,1.1+.5*g.random(),i) for i in range(16)]
    for i in range(7):m.box(-80+i*22,70+g.random()*8,0,16,12,9+6*g.random(),(212,206,196),mat=1)
    return m.arr()
YRD=yard()
def TBM(t):
    ang=t*26;A=join(moved(tbm(ang).arr(),0,0,8.6),YRD)
    if t<37.6:v=V3((27-(t-35.4)*5,-19-(t-35.4)*2,6.5),(-4,1,9.6),1250,1010)
    elif t<40.1:u=S(t,37.6,38.9);v=V3((mix(4,-44,u),mix(-52,-104,u),mix(14,30,u)),(mix(-14,-46,u),0,mix(9,3,u)),mix(1150,1330,u),1040)
    else:v=V3((34-(t-40.1)*3,-31,8.5),(6+(t-40.1)*1.0,4,8.6),1330,1020)
    f=v.draw(A,DAY,t,sb=(-35,10,80));c=ctx(f);label2(c,'2 GIANT|MACHINES DIG IT',124,W/2,260,t,35.6,37.55,HOT)
    if 37.6<t<40.1:
        a,b=v(1,-8.4,1.0),v(-94.3,-8.4,1.0);k=S(t,38.6,39.5)
        if a and b and k>0:gline(c,[a[:2],(mix(a[0],b[0],k),mix(a[1],b[1],k))],YE,11);[(path(c,[(p[0],p[1]-34),(p[0],p[1]+34)]),c.set_line_width(10),rgb(c,YE,1),c.stroke()) for p in((a,b) if k>.98 else (a,))]
        hl(c,'95 METRES LONG',130,t,38.5,40.05,YE,y=250)
    if t>40.1:
        n=int(clip((t-41.35)/1.0)*4+.01) if t>41.35 else 0
        for i in range(n):
            q=[v(8.2,9.6,.2+i*3.2),v(23.8,9.6,.2+i*3.2),v(23.8,9.6,3.1+i*3.2),v(8.2,9.6,3.1+i*3.2)]
            if all(q):path(c,q,True);rgb(c,(255,210,70),.34);c.fill_preserve();c.set_line_width(6);rgb(c,YE,.95);c.stroke();su,w,h=text(str(i+1),76,WH,XB)[:3];c.set_source_surface(su,sum(p[0] for p in q)/4-w/2,sum(p[1] for p in q)/4-h/2);c.paint()
        label2(c,'ITS WHEEL: AS TALL|AS 4 FLOORS',112,W/2,255,t,41.4,43.4,YE)
    return f,c
def tube_in():
    m=Mesh();R_=6.8;a=np.linspace(0,2*math.pi,37)[:36];m.loft([[(x,R_*math.cos(q),R_*math.sin(q)) for q in a] for x in np.arange(-60,421,8)],(178,182,190),8,us=2.,vs=4.);m.box(180,0,-5.0,480,9.6,.9,(116,118,126),mat=8);[m.box(180,y,-4.1,480,.14,.18,(214,218,224)) for y in(-3.4,-2,2,3.4)]
    for x in np.arange(-55,420,12):[m.box(x,s*5.75,2.6,3.0,.16,.3,(255,244,214),mat=3) for s in(-1,1)]
    m.box(180,0,-4.1,480,.9,.5,(140,142,150));return m.arr()
TIN=tube_in();TLI=dict(sun=(-.25,-.1,.95),sunc=(.02,.02,.02),amb=(.86,.88,.94),top=(.02,.03,.05),hor=(.05,.07,.11),fog=.0042)
def INS(t):
    u=t-43.35;v=V3((0,.0+.5*math.sin(u),1.0),(60,0,-.9),950,980);f=v.draw(join(TIN,moved(TR,-62+u*62 if u>.0 else -80,-2.7,-4.0),moved(TRb,330-u*92,2.7,-4.0)),TLI,t,sb=(60,0,200));c=ctx(f);label2(c,'BOTH WAYS,|ONE TUNNEL',150,W/2,290,t,45.4,48.3,YE)
    if t<45.4:hl(c,'COMING...',130,t,43.5,44.45,CYN,y=250);hl(c,'GOING...',130,t,44.5,45.3,PNK,y=250)
    return f,c
def LAST(t):
    u=t-48.35
    if t<51.95:v=V3((-6+u*1.3,-24-u*.6,6.6),(2,12,4.4),1250,1010)
    else:k=S(t,51.95,53.0);v=V3((-1.5+(t-52)*.8,mix(-26,-64,k),mix(6.6,2,k)),(2,mix(12,0,k),mix(4.4,-9.5,k)),mix(1250,1480,k),mix(1010,1000,k))
    f=under(v,t,-150+max(0,t-51.8)*88,260-(t-53.8)*100 if t>53.8 else None);c=ctx(f);label2(c,'UP HERE:|LUNCH TIME',140,W/2,270,t,49.3,51.85,PNK);label2(c,'DOWN THERE:|BULLET TRAIN!',134,W/2,250,t,52.3,54.95,CYN);label2(c,'WOULD YOU|RIDE IT?',160,W/2,260,t,55.1,99,YE);lay(c,'Not to scale',38,W-160,H-150,t,53.1,99,0,.8);return f,c
CUT=[5.65,8.8,12.6,18.7,21.95,24.55,27.3,30.95,35.4,37.6,40.1,43.35,48.35]
SCN=[HOOK,MAPR,MAPR,CREEK,BIRD,BIRD,BIRD,DIVE,TUNN,TBM,TBM,TBM,INS,LAST]
