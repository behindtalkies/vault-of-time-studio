exec(open('/home/claude/lib52.py').read())
_L=LAND() if MT else None
CA=addm('ca',160,40,_L,.95,60);LAz=addm('la',150,None,_L,.95,None,CA);SFz=addm('sf',150,None,_L,.95,None,CA);PIN=addm('pin',160,None,None,.95,None,CA);NEE=addm('nee',160,None,None,.95,None,CA);WAL=addm('wal',160,None,None,1.,None,CA);OLY=addm('oly',160,None,None,.95,None,CA)
FA=[(-114.75,31.6),(-115.2,32.5),(-115.72,33.35),(-116.25,33.78),(-116.75,34.02),(-117.25,34.17),(-117.55,34.32),(-118.1,34.55),(-118.75,34.77),(-119.2,34.87),(-119.45,34.95),(-119.86,35.3),(-120.3,35.75),(-120.57,36.02),(-121.05,36.52),(-121.55,36.86),(-122.0,37.2),(-122.25,37.47),(-122.50,37.68),(-122.72,37.93),(-122.87,38.1),(-123.25,38.5),(-123.7,38.93),(-123.95,39.5),(-124.4,40.25)]
FS=smooth(FA,8);LA_,SF_=(-118.25,34.05),(-122.42,37.77);PI_,NE_=(-121.19,36.49),(-118.55,34.80)
WEST=FS+[(-127.8,40.4),(-134,40),(-134,24),(-109.6,22.5),(-112.5,29)]
DX,DY=-4.62,3.58                                         # how far Los Angeles has to go to sit beside San Francisco
PC,NC=(70,150,255),(255,170,50)
class Sh:                                                # the same camera, map moved by dx, dy (in map units)
    def __init__(s,cam,dx,dy):s.__dict__.update(cam.__dict__);s.H=cam.H@np.array([[1,0,dx],[0,1,-dy],[0,0,1.]])
    __call__=Cam.__call__
def slide(cam,u,fog=.3,tint=0,cl=1.):                     # west side moved along the fault by share u
    f=pm(cam,fog);sc=Sh(cam,DX*u,(my(LA_[1]+DY)-my(LA_[1]))*u)
    if u>0 or tint>0:
        g=pm(sc,fog);m=np.zeros((H,W),np.uint8);Q=np.int32([[clip(x,-30000,30000)*16,clip(y,-30000,30000)*16] for x,y,z in [sc(*p) for p in WEST] if z>0]);cv2.fillPoly(m,[Q],255,cv2.LINE_AA,4);k=(m/255.).astype(np.float32)[...,None]
        if tint>0:g[...,:3]=(g[...,:3]*(1-tint*.20)+np.float32(PC[::-1])*tint*.20).astype(np.uint8)
        f[...,:3]=(f[...,:3]*(1-k)+g[...,:3]*k).astype(np.uint8)
    return f,sc
def flt(c,cam,u=1.,al=1.,w=13,col=RE):
    Q=[(clip(p[0],-9000,9000),clip(p[1],-9000,9000)) for p in P(cam,FS)];gline(c,part(Q,u),col,w,al)
def two(c,cam,sc,t,a=0,z=1.,names=1):
    for p,cm,s_,q,dy in((LA_,sc,'Los Angeles',pop(t,a+.25,.3),70),(SF_,cam,'San Francisco',pop(t,a+1.8,.3),70)):
        x,y,_=cm(*p);pin(c,x,y,1.0*q*z)
        if names and q>.5:lay(c,s_,86,clip(x,300,790),y+dy,t,a+.3,99,-3)
def A(t):
    cam=zc(t,(0,-118.6,34.2,330,14,-4),(1.35,-118.9,34.5,240,12,-3),(2.4,-120.6,36.2,128,8,-2),(5.2,-120.45,36.05,118,7,0),(8.39,-120.4,36.0,126,10,2));f=pm(cam,.25);c=ctx(f);two(c,cam,cam,t)
    a,b=cam(*LA_),cam(*SF_);u=S(t,3.3,4.3)*(1-S(t,5.5,5.8));dim(c,a,b,u,YL) if u>.02 else 0;lay(c,'350 miles',122,330,(a[1]+b[1])/2+170,t,3.7,5.6,-3)
    if t>5.5:
        for i in range(3):k=((t-5.5)*.8+i/3)%1;x,y=mix(a[0],b[0],.10+.62*k),mix(a[1],b[1],.10+.62*k);an=math.atan2(b[1]-a[1],b[0]-a[0]);c.save();c.translate(x,y);c.rotate(an);path(c,[(-34,-40),(26,0),(-34,40)]);c.set_line_width(24);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,YL,math.sin(math.pi*k));c.stroke();c.restore()
    glow(c,'Getting closer',150,W/2,330,t,5.75,7.55,YL);glow(c,'Why?',240,W/2,330,t,7.7,8.39,WH);return f,c
def B(t):
    cam=zc(t,(8.39,-116.6,33.9,260,20,-6),(10.8,-119.6,35.4,210,22,-14),(13.2,-120.2,36.2,104,14,-4),(15.24,-120.0,36.1,112,12,0));f=pm(cam,.3);c=ctx(f);flt(c,cam,.35*S(t,8.0,8.6)+.65*S(t,8.6,10.8),1,15);glow(c,'San Andreas Fault',122,W/2,330,t,9.55,11.5,RE);glow(c,'800 miles',185,W/2,330,t,13.85,15.24,YL)
    [lay(c,s_,84,clip(cam(*p)[0],330,790),cam(*p)[1],t,12.9,99,-3) for s_,p in(('Los Angeles',LA_),('San Francisco',(-122.2,38.35)))];return f,c
def Cc(t):
    cam=zc(t,(15.24,-119.9,35.9,112,10,0),(20.0,-119.7,35.9,106,12,-3),(24.6,-119.5,35.8,112,14,0),(26.99,-119.5,35.9,116,14,1));mv=.10*S(t,19.9,24.4);f,sc=slide(cam,mv,.25,S(t,16.4,17.2));c=ctx(f);flt(c,cam,1,.95,11)
    x,y,_=sc(*LA_);pin(c,x,y,.95);lay(c,'Los Angeles',80,x+20,y+62,t,17.0,99,-3);x,y,_=cam(*SF_);dot(c,(x,y),1)
    if t>16.3:
        for (lo,la),d,cm,col in(((-121.6,34.6),1,sc,PC),((-117.6,36.9),-1,cam,NC)):
            for i in range(2):
                a=cm(lo+i*1.7*d*.0,la-i*1.9);an=math.atan2(-3.16*1.24,-3.62)+(0 if d>0 else math.pi);u=S(t,16.4 if d>0 else 20.9,17.2 if d>0 else 21.6)
                if u>0:k=30*math.sin(t*3.2+i);x0,y0=a[0]+k*math.cos(an),a[1]+k*math.sin(an);arrow(c,(x0-110*math.cos(an),y0-110*math.sin(an)),(x0+110*math.cos(an),y0+110*math.sin(an)),col,34,u)
    lay(c,'Pacific Plate',104,370,1610,t,18.25,24.9,-3);glow(c,'Moving',215,W/2,330,t,16.3,18.0,YL);lay(c,'Rest of the US',92,700,620,t,21.4,24.4,-3);glow(c,'2 inches a year',155,W/2,330,t,23.05,24.95,YL)
    q=pop(t,25.0,.35)
    if q>.02:finger(c,300,1330,1.0*q,.1+1.3*S(t,25.6,26.9));bar(c,700,1330,'As fast as',70,(200,90,40),t,25.05,99,-3);bar(c,700,1450,'your nails grow',70,(200,90,40),t,25.75,99,-3)
    return f,c
def ground_(c,off,t,y0=960):                              # field, road and fences from above; upper half moved by off
    for s_ in(1,-1):
        c.save();c.rectangle(-20,-20 if s_>0 else y0,W+40,y0+20 if s_>0 else H);c.clip();c.translate(off if s_>0 else 0,0);c.rectangle(-900,-20,W+1800,H+40);rgb(c,(122,156,78),1);c.fill();r=np.random.default_rng(4)
        for i in range(260):x,y=r.random()*(W+1500)-750,r.random()*H;c.save();c.translate(x,y);c.scale(1,.55);c.new_path();c.arc(0,0,16+60*r.random(),0,7);c.restore();v=.86+.28*r.random();rgb(c,(122*v,156*v,78*v),.35);c.fill()
        c.rectangle(400,-20,280,H+40);rgb(c,(176,140,96),1);c.fill();[(c.rectangle(x,-20,26,H+40),rgb(c,(146,112,74),1),c.fill()) for x in(450,604)]
        for x in(340,740):
            path(c,[(x,-20),(x,H+20)]);c.set_line_width(7);rgb(c,(236,226,204),1);c.stroke();[(c.rectangle(x-11,y,22,22),rgb(c,(120,86,56),1),c.fill()) for y in range(10,H,120)]
        for x,y,k in((110,360,1.1),(980,560,1.2),(150,1500,1.2),(960,1380,1.)):c.new_path();c.arc(x+8,y+12,70*k,0,7);rgb(c,(0,0,0),.25);c.fill();[(c.new_path(),c.arc(x+dx,y+dy,rr*k,0,7),rgb(c,cc,1),c.fill()) for dx,dy,rr,cc in((0,0,68,(56,104,52)),(-16,-14,44,(76,130,64)))]
        c.restore()
    if abs(off)>1:
        r=np.random.default_rng(8);Q=[(x,y0+14*math.sin(x*.03)+r.normal(0,7)) for x in range(-20,W+40,26)];path(c,Q);c.set_line_width(30);rgb(c,(70,48,34),1);c.stroke();path(c,Q);c.set_line_width(12);rgb(c,(30,20,16),1);c.stroke()
def D(t):
    if t<34.55:
        cam=zc(t,(26.99,-119.8272,35.2713,39000,6,-5),(29.4,-119.8272,35.2713,42000,8,-3),(33.9,-119.8272,35.2713,46000,10,0),(34.55,-119.8272,35.2713,47000,10,0)) if MT else zc(t,(26.99,-119.8,35.3,160,8,-8),(34.55,-119.8,35.3,230,18,0));f=pm(cam,.15);g=S(t,34.0,34.12)
        an=math.radians(-41);p0=cam(-119.8272,35.2713);d=(math.cos(an+math.pi/2*0),math.sin(an));dv=(math.cos(math.radians(139))*1.,math.sin(math.radians(139))) ;a_=math.radians(43);ux,uy=-math.cos(a_),-math.sin(a_)
        if g>0:
            M=np.float32([[1,0,ux*150*g],[0,1,uy*150*g]]);h=cv2.warpAffine(f,M,(W,H),borderMode=cv2.BORDER_REFLECT_101);m=np.zeros((H,W),np.uint8);far=4000;q=[(p0[0]+ux*far,p0[1]+uy*far),(p0[0]-ux*far,p0[1]-uy*far),(p0[0]-ux*far+uy*far*1.,p0[1]-uy*far-ux*far),(p0[0]+ux*far+uy*far,p0[1]+uy*far-ux*far)];cv2.fillPoly(m,[np.int32(q)],255);k=(m>0)[...,None];f=np.where(k,h,f).copy();f[...,3]=255
        f=shk_(f,t,34.0,.6,26);c=ctx(f);L=[(p0[0]-ux*2000,p0[1]-uy*2000),(p0[0]+ux*2000,p0[1]+uy*2000)];gline(c,L,RE,12,.9*S(t,27.2,27.9))
        glow(c,'Stuck',240,W/2,330,t,30.6,32.1,RE);lock(c,p0[0],p0[1]+60,1.6*pop(t,30.7,.3)*(1-S(t,33.7,33.85)));glow(c,'100+ years',170,W/2,330,t,32.15,33.75,WH);glow(c,'JUMP!',260,W/2,330,t,34.0,34.55,YL)
        if t<30.4:lay(c,'The fault',110,W/2,1330,t,27.4,30.4,-3)
        return f,c
    f=np.zeros((H,W,4),np.uint8);f[...,3]=255;c=ctx(f);z=1.05+.05*S(t,34.6,41.3);c.save();c.translate(W/2,960);c.scale(z,z);c.translate(-W/2,-960);o=330*S(t,37.45,37.62);ground_(c,o,t);c.restore();c._s.flush();f=shk_(f,t,37.4,.9,30);c=ctx(f)
    year(c,'1906',420,t,34.65,36.4);glow(c,'Cut in two',180,W/2,330,t,37.6,39.0,RE)
    if t>39.0:dim(c,(W/2,960+190),(W/2+o*z,960+190),S(t,39.1,39.7),YL);path(c,[(W/2+o*z,960+190),(W/2+o*z,960-60)]);c.set_dash((18,14));c.set_line_width(7);rgb(c,WH,S(t,39.5,39.8));c.stroke();c.set_dash([]);glow(c,'20 feet',230,W/2,330,t,39.5,41.27,YL)
    return f,c
def E_(t):
    cam=zc(t,(41.27,PI_[0]+.03,PI_[1]+.02,2200 if MT else 300,16,-4),(45.8,PI_[0],PI_[1]+.02,1500 if MT else 260,20,0),(48.6,-119.9,35.65,190,12,-2),(53.28,-119.9,35.75,176,12,1));f=pm(cam,.25);c=ctx(f);flt(c,cam,1,S(t,45.6,46.6)*.95,11)
    u=S(t,51.5,52.9);a,b=cam(*PI_),cam(*NE_);nw=t>50.55
    if t<46.4:rocks(c,W/2,1230,1.05*pop(t,43.9,.35),0);lay(c,'Pinnacles',130,W/2,1330,t,44.3,46.4,-3);glow(c,'Old volcano',170,W/2,330,t,45.2,46.4,OG);glow(c,'The proof',185,W/2,330,t,41.5,43.6,YL)
    elif not nw:
        k=1-S(t,50.4,50.55);rocks(c,max(a[0],185),a[1]+30,.55*k);rocks(c,b[0],b[1]+30,.55*pop(t,48.3,.3)*k);lay(c,'Same rocks',92,clip(b[0],300,780),b[1]+110,t,48.6,50.5,-3);dim(c,(a[0],a[1]),(b[0],b[1]),S(t,48.9,49.6),YL);lay(c,'195 miles',112,(a[0]+b[0])/2-190,(a[1]+b[1])/2+150,t,49.5,50.55,-3);glow(c,'The rest is here',135,W/2,330,t,48.0,50.4,OG)
    else:
        q=pop(t,50.6,.3);x,y=mix(b[0],a[0],u),mix(b[1],a[1],u);volc(c,b[0]+30*S(t,51.1,51.3),b[1]+60,.62*q,1 if t>51.15 else 0,t);volc(c,x-30*S(t,51.1,51.3),y+60,.62*q,-1,t) if t>51.15 else 0;glow(c,'Cut by the fault',135,W/2,330,t,51.0,52.4,RE);glow(c,'Carried north',150,W/2,330,t,52.4,53.28,YL)
    return f,c
def F(t):
    u=S(t,54.0,58.7)**1.15;cam=zc(t,(53.28,-119.9,35.9,118,8,0),(56.4,-120.6,36.5,124,10,1),(59.4,-122.0,37.4,205,14,0),(60.27,-122.1,37.45,230,15,0));f,sc=slide(cam,u,.25,.55);c=ctx(f);flt(c,cam,1,.9,11);x,y,_=sc(*LA_);X,Y,_=cam(*SF_);pin(c,X,Y,1.05);pin(c,x,y,1.05,BL);lay(c,'Los Angeles',86,clip(x-40,300,760),y+70,t,53.3,99,-3);[lay(c,'San Francisco',86,clip(X+90,340,760),Y-170,t,a_,b_,-3) for a_,b_ in((53.3,55.1),(57.4,99))]
    glow(c,'Keep going',170,W/2,330,t,53.5,54.9,WH);v=mix(0,15,S(t,55.0,56.6));glow(c,'12 to 15',210,W/2,300,t,55.25,57.3,YL);lay(c,'million years',112,W/2,468,t,55.3,57.3,-3);glow(c,'Side by side',165,W/2,330,t,58.45,60.27,YL);return f,c
def G(t):
    if t<65.25:
        cam=zc(t,(60.27,-120.2,36.0,104,10,3),(63.0,-119.9,35.9,112,12,0),(65.25,-119.9,35.9,118,12,-2));f,sc=slide(cam,.22*S(t,62.9,65.0),.25,S(t,62.4,62.9)*.8);c=ctx(f)
        if t<62.5:
            cc=cam(-119.6,36.4);path(c,[(cc[0]+120,cc[1]-60),(cc[0]-60,cc[1]+30)]);q=pop(t,60.45,.3)*(1-S(t,62.35,62.5));an=math.atan2(cam(-124,35.6)[1]-cc[1],cam(-124,35.6)[0]-cc[0]);e=cam(-123.6,35.7);arrow(c,cc[:2],e[:2],OG,40,min(1,q));splash(c,e[0]-30,e[1]+30,t,61.0,1.);cross(c,(cc[0]+e[0])/2,(cc[1]+e[1])/2,130,pop(t,60.95,.28)*(1-S(t,62.35,62.5)))
        glow(c,"Won't fall in",160,W/2,330,t,60.9,62.6,RE)
        if t>62.6:
            flt(c,cam,1,.95,12)
            for (lo,la),d,cm,col in(((-121.3,34.7),1,sc,PC),((-117.6,36.9),-1,cam,NC)):a=cm(lo,la);an=math.atan2(-3.16*1.24,-3.62)+(0 if d>0 else math.pi);k=26*math.sin(t*4);x0,y0=a[0]+k*math.cos(an),a[1]+k*math.sin(an);arrow(c,(x0-150*math.cos(an),y0-150*math.sin(an)),(x0+150*math.cos(an),y0+150*math.sin(an)),col,42,S(t,62.9,63.3))
            glow(c,'Just sliding past',130,W/2,330,t,63.3,65.25,YL)
        return f,c
    cam=zc(t,(65.25,-122.0,37.35,430,20,2),(68.4,-122.05,37.42,520,24,-1));f,sc=slide(cam,1.,.25,.5);c=ctx(f);flt(c,cam,1,.9,12);x,y,_=sc(*LA_);X,Y,_=cam(*SF_);yy=clip(Y+230,900,1250);city(c,275,yy,.88*pop(t,65.45,.3),1.,(60,110,190));city(c,800,yy,.88*pop(t,65.65,.3),1.,(190,96,50));lay(c,'Los Angeles',72,275,yy+60,t,65.5,99,-2);lay(c,'San Francisco',72,800,yy+60,t,65.7,99,-2);glow(c,'Neighbors',200,W/2,330,t,66.95,99,YL);glow(c,'Two rivals',180,W/2,330,t,65.95,66.9,WH);return f,c
CUT=[8.39,15.24,26.99,41.27,53.28,60.27]
SCN=[A,B,Cc,D,E_,F,G]
