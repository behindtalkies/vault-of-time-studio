exec(open('/home/claude/lib57.py').read().split("FLD=M3()")[0])
CE,FL_=-26.,-31.2;PI_,HO_=19.6,6.1;LS=(222,214,196)               # ceiling, floor, pillar spacing, half street
CX=[i*PI_ for i in range(-6,7)]                                      # middle of each street that runs away from us
def und(m,rows=9,x0=-6,x1=6):                                        # the underground streets
    zb=-rows*PI_;m.quad((-130,FL_,0),(130,FL_,0),(130,FL_,zb),(-130,FL_,zb),(86,88,94),3);m.quad((-130,CE,0),(130,CE,0),(130,CE,zb),(-130,CE,zb),(206,200,186),4,1.6)
    for i in range(x0-1,x1+1):
        a,b=i*PI_+HO_,(i+1)*PI_-HO_
        for j in range(rows):zf=-j*PI_-(.05 if j==0 else 0);m.box(a,b,FL_,CE,zf-(PI_-2*HO_),zf,LS,4,1.3,skip='td');m.box(a-.05,b+.05,FL_,FL_+.9,zf-(PI_-2*HO_)-.05,zf+.02,(236,200,60),0,skip='td') if j%1==0 else 0
    for x in CX:
        for z in np.arange(-3,zb,-4.):m.box(x-.08,x+.08,FL_,FL_+.02,z-1.6,z,(240,214,90),0)
        for z in np.arange(-5,zb,-9.8):m.box(x-.25,x+.25,CE-.18,CE-.08,z-2.2,z,(255,250,232),2,1.5)
    for j in range(rows):
        z=-(PI_-HO_*2)-j*PI_-HO_
        for x in np.arange(-126,126,4.):m.box(x,x+1.6,FL_,FL_+.02,z-.08,z+.08,(240,214,90),0)
def truck3(col=(206,52,44),box_=(240,240,240),t=0,tr=1):             # lorry facing +x
    m=M3();m.box(4.4,6.4,.7,3.1,-1.2,1.2,col,0);m.box(6.4,7.5,.7,1.9,-1.15,1.15,col,0);m.box(6.38,6.46,2.0,2.9,-1.05,1.05,(60,84,110),0);m.box(4.9,6.1,2.0,2.9,1.19,1.23,(60,84,110),0);m.box(4.9,6.1,2.0,2.9,-1.23,-1.19,(60,84,110),0);m.box(7.5,7.55,1.,1.4,.6,1.05,(255,250,220),2,1.5);m.box(7.5,7.55,1.,1.4,-1.05,-.6,(255,250,220),2,1.5)
    if tr:m.box(-6.5,4.1,1.1,4.0,-1.28,1.28,box_,0);m.box(-6.5,6.2,.7,1.05,-.9,.9,(50,50,56),0);m.box(-6.56,-6.5,1.3,1.6,-1.2,-.8,(240,40,30),2,1.3);m.box(-6.56,-6.5,1.3,1.6,.8,1.2,(240,40,30),2,1.3)
    for x in((-5.4,-4.2,3.4,6.6) if tr else(5.,6.6)):[m.tube((x,.52,z-.2),(x,.52,z+.2),.52,.52,(26,26,28),n=14) for z in(-1.05,1.05)]
    return m
def lit(xs,zs,p=1.,r=17):return [((x,CE-1.,z),(1.5*p,1.4*p,1.2*p),r) for x in xs for z in zs]
UM=dict(sun=(0,1,.2),sunc=(0,0,0),amb=(.34,.34,.35),ambg=(.30,.29,.28),bg=((150,146,136),(150,146,136)))
def rail(m,F,n,u0=0,u1=1,r=.13,col=(230,70,60),gap=.55,sup=1,col2=(240,240,236)):    # coaster track from a curve F(u)
    P=np.array([F(u) for u in np.linspace(u0,u1,n+1)]);T=np.gradient(P,axis=0);S_=np.cross(T,(0,1,0));S_/=np.linalg.norm(S_,axis=1)[:,None]+1e-9
    for s_ in(1,-1):
        Q=P+S_*gap*s_
        for a,b in zip(Q,Q[1:]):m.tube(a,b+(b-a)*.06,r,r,col,0,n=6,cap=0)
    for i in range(0,n,2):m.tube(P[i]-S_[i]*gap,P[i]+S_[i]*gap,.06,.06,col,0,n=4,cap=0)
    if sup:
        for i in range(0,n,5):
            if P[i][1]>1.2:m.tube((P[i][0],0,P[i][2]),P[i],.14,.12,col2,0,n=6)
C1_=lambda u:(4+25*math.cos(6.283*u),7.5+5.6*math.sin(6.283*u*2+.6)+2.4*math.sin(6.283*u*3),-17+11.5*math.sin(6.283*u))
def ctrain(m,F,u,n=5,col=(40,110,210)):
    for k in range(n):
        v=u-k*.0165;p=np.array(F(v));d=np.array(F(v+.004))-np.array(F(v-.004));ry=math.atan2(-d[2],d[0]);rz=math.atan2(d[1],math.hypot(d[0],d[2]));q=M3();q.box(-1.05,1.05,.15,.75,-.62,.62,col if k else (246,190,40),0);q.box(-1.05,-.85,.75,1.35,-.62,.62,col if k else (246,190,40),0)
        for z in(-.32,.32):
            c=((210,70,60),(70,160,90),(240,180,60),(150,80,170))[(k*2+(z>0))%4];q.tube((-.35,.6,z),(-.35,1.25,z),.2,.2,c,n=8);q.ball((-.35,1.5,z),.19,(226,178,142),n=8);[q.tube((-.3,1.2,z+s_*.18),(-.05,2.0,z+s_*.24),.05,.05,(226,178,142),n=5) for s_ in(-1,1)]
        m.join(q,*p,ry=ry,rz=rz)
def wheel(m,t,x=-19,z=-26,R_=11,y=12.6):
    for zz in(-.9,.9):
        A_=np.linspace(0,6.2832,37);[m.tube((x+R_*math.cos(a),y+R_*math.sin(a),z+zz),(x+R_*math.cos(b),y+R_*math.sin(b),z+zz),.13,.13,(240,240,240),0,n=5,cap=0) for a,b in zip(A_,A_[1:])]
        for k in range(12):a=k*.5236+t*.25;m.tube((x,y,z+zz),(x+R_*math.cos(a),y+R_*math.sin(a),z+zz),.06,.06,(240,120,150),0,n=5,cap=0)
        m.tube((x-5,0,z+zz*1.8),(x,y,z+zz*1.3),.28,.2,(70,120,200),0,n=7);m.tube((x+5,0,z+zz*1.8),(x,y,z+zz*1.3),.28,.2,(70,120,200),0,n=7)
    for k in range(12):
        a=k*.5236+t*.25;X,Y=x+R_*math.cos(a),y+R_*math.sin(a);c=((230,70,60),(250,190,50),(70,170,220),(110,190,90))[k%4];m.box(X-.8,X+.8,Y-1.7,Y-.7,z-.75,z+.75,c,0);m.box(X-.9,X+.9,Y-.15,Y,z-.85,z+.85,c,0)
def parkm(m):
    r=np.random.default_rng(5);m.box(-130,130,-.12,0,-150,0,(122,164,82),4,1.8);m.box(-130,130,-.1,.02,-7.5,-3,(196,188,172),4,1.);m.box(-8,-4,-.1,.03,-60,-3,(196,188,172),4,1.)
    rail(m,C1_,150)
    for i in range(70):
        x,z=r.random()*230-115,-32-r.random()*90
        if i<16:x,z=r.random()*64-32,-9-r.random()*1.5 if i%2 else -31-r.random()*4
        tr3(m,x,z,3.5+3.5*r.random(),i)
    for i,(x,c) in enumerate(((-29,(230,80,70)),(-13,(70,150,220)),(11,(250,190,60)),(24,(120,190,100)),(33,(200,90,170)))):
        m.box(x-1.7,x+1.7,0,2.3,-10.5,-7.8,(246,240,228),0);n=8
        for k in range(n):a0,a1=k*6.283/n,(k+1)*6.283/n;m.add([(x+2.5*math.cos(a0),2.2,-9.1+2.2*math.sin(a0)),(x+2.5*math.cos(a1),2.2,-9.1+2.2*math.sin(a1)),(x,4.4,-9.1)],(0,.8,.6),c if k%2 else (250,250,250),0)
    for i in range(80):m.ball((r.random()*280-140,0,-150-20*r.random()),7+6*r.random(),(74,108,62),0,n=8,sy=.7)
def car3(col=(200,40,40),lit=0):                                 # nicer car: sloped glass, roof, bumpers, wheels that show
    m=M3();d_=tuple(int(v*.72) for v in col);m.box(-2.1,2.1,.38,.92,-.86,.86,col,0);m.box(-2.16,2.16,.36,.58,-.80,.80,(60,62,68),0);gl_=(44,60,80)
    P_=[(-1.45,.92),(1.15,.92),(.62,1.52),(-1.05,1.52)]
    for z,s_ in((.78,1),(-.78,-1)):zz=z*.88;m.quad((P_[0][0],.92,z),(P_[1][0],.92,z),(P_[2][0],1.52,zz),(P_[3][0],1.52,zz),gl_,0);m.box(-.28,-.18,.92,1.52,min(z,zz)-.01,max(z,zz)+.015,col,0)
    m.quad((1.15,.92,.78),(1.15,.92,-.78),(.62,1.52,-.69),(.62,1.52,.69),(70,96,124),0);m.quad((-1.45,.92,-.78),(-1.45,.92,.78),(-1.05,1.52,.69),(-1.05,1.52,-.69),(70,96,124),0);m.box(-1.08,.65,1.50,1.60,-.72,.72,col,0);m.box(1.15,2.08,.92,.97,-.80,.80,d_,0)
    for x in(-1.35,1.35):
        for z in(-.84,.84):m.tube((x,.38,z-.10),(x,.38,z+.10),.38,.38,(24,24,26),n=14);m.tube((x,.38,z-.11),(x,.38,z+.11),.19,.19,(190,192,198),n=10)
    for z in(-.62,.62):m.box(2.09,2.14,.62,.80,z-.17,z+.17,(255,250,220),2,1.4);m.box(-2.14,-2.09,.62,.82,z-.17,z+.17,(230,40,30),2,1.)
    return m
PK=M3();PK.quad((-130,-70,0),(130,-70,0),(130,-.12,0),(-130,-.12,0),(176,150,112),1,2.6);parkm(PK);G3.keep('park',PK);U_=M3();und(U_);G3.keep('und',U_)
UH=[((x,(CE+FL_)/2,HO_,(CE-FL_)/2),.5,1) for x in CX]
# hill with doors
HL=M3();HL.box(-120,120,-.12,0,-12,80,(118,156,80),4,1.8);HL.box(-5,5,-.1,.03,-12,80,(84,86,92),3);[HL.box(-.1,.1,.03,.05,z,z+2,(240,214,90),0) for z in range(-10,78,5)]
for a,b in((-120,-26),(-15,-5.5),(5.5,15),(26,120)):HL.box(a,b,-.1,15,-40,-12,(206,192,164),1,2.2,skip='bd')
for a,b in((-26,-15),(-5.5,5.5),(15,26)):HL.box(a,b,6,15,-40,-12,(206,192,164),1,2.2,skip='b');[HL.box(q-.5,q+.5,0,6.3,-12.3,-11.6,(240,240,236),4,1.) for q in(a,b)];HL.box(a-.5,b+.5,5.9,7.,-12.4,-11.6,(240,240,236),4,1.);HL.quad((a,0,-40),(b,0,-40),(b,6,-40),(a,6,-40),(60,58,54),0);HL.quad((a,0,-12),(b,0,-12),(b,0,-40),(a,0,-40),(84,86,92),3)
_r=np.random.default_rng(3);HL.box(-120,120,15,15.5,-60,-11.9,(98,140,70),4,1.8)
for i in range(5):HL.box(-120,120,15+i*3.4,18.4+i*3.4,-160,-17-i*7,(92-i*2,132-i*3,66),4,2.)
for i in range(170):x,k=_r.random()*150-75,int(_r.integers(6));y=15.4+max(0,k-1)*3.4;q=M3();tr3(q,0,0,4+3*_r.random(),i);HL.join(q,x,y,-13.5-k*6.5-2*_r.random())
G3.keep('hill',HL)
def grid3(m,u,seed=2,cars=0,t=0,nx=9,nz=13,hi=0):                     # the mine from above; u = how much stone has gone
    q=PI_;x0,z0=-nx*q/2,0;r=np.random.default_rng(seed);w=2*HO_;m.box(x0-14,-x0+14+0*w,-6.2,-5.2,-nz*q-14,14,(150,142,128),4,2.)
    m.box(x0-14,-x0+14,-5.2,-5.15,-nz*q-14,14,(92,94,100),3);S1=(214,202,176)
    for a,b,c,d in((x0-14,-x0+14,8,14),(x0-14,-x0+14,-nz*q-14,-nz*q-8+0*w),(x0-14,x0-8,-nz*q-14,14),(-x0+8,-x0+14,-nz*q-14,14)):m.box(a,b,-5.2,0,c,d,S1,4,2.)
    for i in range(nx+1):
        for j in range(nz+1):
            X,Z=x0+i*q,8-w-j*q if 0 else -j*q+0;k=(i*.6+j)/(nx*.6+nz)
            if i<nx and j<nz:m.box(X+HO_-0,X+q-HO_,-5.2,0,Z-q+HO_,Z-HO_,(250,214,90) if hi>0 and (i+j)*.05<hi else (226,214,188),4,1.6)
            for typ in(0,1):
                g=clip((u*1.25-k-.12*r.random())/.12,0,1)
                if g>=1:continue
                top_=-5.2+5.2*(1-g)
                if typ==0 and j<nz:m.box(X-HO_,X+HO_,-5.2,top_,Z-q+HO_,Z-HO_,S1,4,2.)          # street running away
                if typ==1:m.box(X-HO_,min(X+q-HO_,-x0+HO_),-5.2,top_,Z-HO_,Z+HO_,S1,4,2.)
    if cars:
        for i in range(26):
            c=((206,52,44),(50,110,200),(240,190,60),(240,240,240),(80,160,90))[i%5];s_=(t*9+i*23)%(nz*q)
            if i%2:X=x0+(i*5%(nx+1))*q+(2.4 if i%4==1 else -2.4);m.join(truck3(c),X,-5.1,-s_ if i%4==1 else -nz*q+s_,ry=math.pi/2 if i%4==1 else -math.pi/2)
            else:s_=(t*9+i*17)%(nx*q);m.join(truck3(c),x0+s_ if i%4==0 else -x0-s_,-5.1,-(i*3%nz)*q+(2.4 if i%4==0 else -2.4),ry=0 if i%4==0 else math.pi)
