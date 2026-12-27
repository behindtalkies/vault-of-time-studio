exec(open('/home/claude/lib36.py').read())
DAY=Lay('/home/claude/v31/day.png',-136,56,70,120);WB=Lay('wide.png',-178,78,18,0);FL=zlay('fl.png',-82.67,30.24,8,110);DC=zlay('dc.png',-77.03,38.9,10,90);PA=zlay('pa8.png',-78.1,40.6,8,110)
RDS={k:[np.array(q) for q in v if len(q)>1 and not(k=='I75' and q[0][0]<-90)] for k,v in json.load(open('roads.json')).items()}
IC,OC=(60,170,255),(255,140,40)                        # even = blue, odd = orange
def pj(cam,A):
    y=-np.degrees(np.log(np.tan(np.pi/4+np.radians(A[:,1])/2)));Q=cam.H@np.stack([A[:,0],y,np.ones(len(A))]);return Q[0]/Q[2],Q[1]/Q[2]
def road(c,cam,ks,col,w=8,al=1.,u=1.,ax=0,lim=(-125,-67),rev=False,core=None,dec=1,keep=None):
    if al<=0 or u<=0:return
    c.new_path();n=0;e=mix(lim[0],lim[1],u)
    for k in ks:
        for q in RDS.get(k,()):
            if keep is not None and not keep(q):continue
            if u<1:
                m=(q[:,ax]>=e) if lim[0]>lim[1] else (q[:,ax]<=e);q=q[m]
                if len(q)<2:continue
            x,y=pj(cam,q[::dec] if len(q)>dec*3 else q)
            if x.max()<-50 or x.min()>W+50 or y.max()<-50 or y.min()>H+50:continue
            on=0
            for a,b in zip(x,y):
                if not(-6000<a<7000 and -6000<b<8000):on=0;continue
                (c.line_to if on else c.move_to)(a,b);on=1
            n+=1
    if not n:c.new_path();return
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,a in((w*4,.13),(w*2.5,.22),(w*1.5,.5)):c.set_line_width(ww);rgb(c,col,a*al);c.stroke_preserve()
    c.set_line_width(w);rgb(c,core or tuple(int(v*.35+165) for v in col),al);c.stroke()
ALLI=[k for k in RDS if k[0]=='I'];EV=[k for k in ALLI if k[1:].isdigit() and int(k[1:])<99 and int(k[1:])%2==0];OD=[k for k in ALLI if k[1:].isdigit() and int(k[1:])<99 and int(k[1:])%2]
def shield(c,x,y,q,n,us=0,hl=None,al=1.):              # road sign; hl = colours for each digit
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.push_group()
    def shp(k):
        c.new_path();c.move_to(-92*k,-86*k);c.curve_to(-60*k,-72*k,-34*k,-78*k,0,-96*k);c.curve_to(34*k,-78*k,60*k,-72*k,92*k,-86*k);c.curve_to(120*k,-40*k,118*k,10*k,92*k,46*k);c.curve_to(66*k,80*k,30*k,88*k,0,112*k);c.curve_to(-30*k,88*k,-66*k,80*k,-92*k,46*k);c.curve_to(-118*k,10*k,-120*k,-40*k,-92*k,-86*k);c.close_path()
    c.save();c.translate(6,12);shp(1.12);rgb(c,(0,0,0),.35);c.fill();c.restore();shp(1.12);rgb(c,(20,22,26) if us else WH,1);c.fill();shp(1.02);rgb(c,WH if us else (28,78,170),1);c.fill()
    if not us:c.save();shp(1.02);c.clip();c.rectangle(-140,-110,280,58);rgb(c,(206,38,46),1);c.fill();c.rectangle(-140,-54,280,9);rgb(c,WH,1);c.fill();c.restore()
    s_=str(n);z=108 if len(s_)<3 else 84;f=ImageFont.truetype(XB,z);X=-f.getlength(s_)/2
    for i,d in enumerate(s_):
        col=(20,22,26) if us else WH
        if hl:col=hl[i]
        su,w,h=text(d,z,col,XB)[:3] if not us else textp(d,z,col);l=f.getlength(d);c.set_source_surface(su,X+l/2-w/2,(4 if us else 16)-h/2);c.paint();X+=l
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def textp(d,z,col):                                     # plain digit without shadow
    f=ImageFont.truetype(XB,z);l=int(f.getlength(d))+20;im=Image.new('L',(l,z*2),0);ImageDraw.Draw(im).text((10,z*.4),d,font=f,fill=255);a=np.array(im);yy=np.where(a.max(1)>0)[0];a=a[yy[0]:yy[-1]+1];h,w=a.shape;b=np.zeros((h,w,4),np.uint8);k=a[...,None].astype(np.float32)/255;b[...,:3]=(np.float32(col[::-1])*k);b[...,3]=a;b=np.ascontiguousarray(b);return C.ImageSurface.create_for_data(memoryview(b.reshape(-1)),C.FORMAT_ARGB32,w,h),w,h
def pm(cam,fog=.35,dk=1.):
    f=paint(cam,[WB,DAY,FL,PA,DC],al=[1,1,lz(cam,120,200) if cam.la_<33.5 else 0,lz(cam,95,160) if 37<cam.la_ and cam.z<330 else 0,lz(cam,160,320) if cam.la_>37 and cam.dc else 0],fog=fog)
    if dk<1:f=np.ascontiguousarray(cv2.convertScaleAbs(f,alpha=dk));f[...,3]=255
    return f
def Z_(t,*k,dc=0):cam=zc(t,*k);v=K(t,*[(q[0],q[2]) for q in k]);cam.la_=float(v[0]);cam.dc=dc;return cam
def at(k,ax,v,near=None):                               # point of a road nearest to a longitude (ax 0) or latitude (ax 1)
    A=np.concatenate(RDS[k]);i=np.abs(A[:,ax]-v).argmin();return A[i]
def A(t):
    cam=Z_(t,(0,-96,37.4,24,26,-6),(6.0,-94,38.2,28,20,3));f=pm(cam,.4,.84);c=ctx(f);states(c,cam,.22);road(c,cam,ALLI,(110,200,255),4.2,1,.10+.90*S(t,-.3,1.9),0,(-125,-67),dec=3)
    glow(c,'A secret map',160,W/2,330,t,1.75,3.75,YL);p=at('I75',1,39.6);x,y,w=cam(*p);q=pop(t,3.95,.35);k=S(t,4.75,5.35)
    if t>3.95:road(c,cam,['I75'],OC,10,R(t,4.7,5.0));shield(c,mix(W/2,x,k),mix(900,y-96,k),mix(2.6,.95,k)*q,75);r=pop(t,5.3,.25)
    if t>5.3:c.new_path();c.arc(x,y,20*r,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(x,y,13*r,0,7);rgb(c,RE,1);c.fill()
    glow(c,'You are here',160,W/2,330,t,4.95,6.0,OC);return f,c
def evod(t):
    cam=Z_(t,(6.0,-96,38.2,22,22,-3),(9.78,-96,38.2,24,16,3));f=pm(cam,.3,.82);c=ctx(f);states(c,cam,.22);a=1-.72*R(t,7.8,8.0)
    road(c,cam,EV,IC,8,a,S(t,6.0,7.3),0,(-125,-67),dec=2);road(c,cam,OD,OC,8,1,S(t,7.9,9.2),1,(25,49.2),dec=2) if t>7.88 else 0
    glow(c,'Even',230,W/2,330,t,6.05,7.8,IC);lay(c,'east and west',96,W/2,1440,t,6.9,7.8,0);glow(c,'Odd',230,W/2,330,t,7.92,9.78,OC);lay(c,'north and south',96,W/2,1440,t,8.65,9.78,0);return f,c
TE=[(10,12.05,-103),(20,12.25,-93),(40,12.42,-101),(70,12.58,-93),(80,12.74,-104),(90,12.92,-95)];TO=[(5,15.55,36.6),(15,16.0,39.5),(25,16.13,42.5),(35,16.26,36.4),(55,16.39,32.6),(65,16.5,38.6),(75,16.6,43.6),(85,16.68,33.2),(95,16.76,38.2)]
def order(t):
    ev=t<13.5;cam=Z_(t,(9.78,-97,35.5,26,26,-4),(13.5,-97,38.4,24,20,1),(17.2,-97.5,38.3,20.5,14,2));f=pm(cam,.35,.82);c=ctx(f);states(c,cam,.22)
    if ev:
        road(c,cam,EV,IC,4,.35,dec=3)
        for n,a,lo in TE:
            if t>a-.05:road(c,cam,[f'I{n}'],IC,11,R(t,a-.05,a+.1))
        for n,a,lo in TE:x,y,_=cam(*at(f'I{n}',0,lo));shield(c,x,y,(.74 if n!=10 else .92)*pop(t,a,.28),n)
        glow(c,'Low = south',165,W/2,330,t,10.6,12.0,IC);glow(c,'High = north',165,W/2,330,t,12.55,13.5,IC)
    else:
        road(c,cam,OD,OC,4,.35,dec=3)
        for n,a,la in TO:
            if t>a-.05:road(c,cam,[f'I{n}'],OC,11,R(t,a-.05,a+.1))
        for n,a,la in TO:x,y,_=cam(*at(f'I{n}',1,la));shield(c,x,y,(.55 if n not in(5,95) else .8)*pop(t,a,.28),n)
        glow(c,'Low = west',165,W/2,330,t,14.4,15.65,OC);glow(c,'High = east',165,W/2,330,t,16.1,17.2,OC)
    return f,c
def xp(a,b):
    A,B=np.concatenate(RDS[a]),np.concatenate(RDS[b]);d=np.hypot(A[:,None,0]-B[None,:,0],A[:,None,1]-B[None,:,1]);i,j=np.unravel_index(d.argmin(),d.shape);return A[i]
X0=xp('I75','I10')
def side(c,cam,a,b,la0,la1,col,al):
    L=[(a,y) for y in np.linspace(la0,la1,12)]+[(x,la1) for x in np.linspace(a,b,12)]+[(b,y) for y in np.linspace(la1,la0,12)]+[(x,la0) for x in np.linspace(b,a,12)];path(c,P(cam,L),True);rgb(c,col,al);c.fill()
def test(t):
    if t<20.4:
        cam=Z_(t,(17.2,-96,38,26,20,0),(20.4,-96,38,29,14,-2));f=pm(cam,.2,.45);c=ctx(f);states(c,cam,.3);glow(c,'Test yourself',165,W/2,330,t,17.6,20.4,YL)
        shield(c,300,900,1.75*pop(t,18.8,.3),75);shield(c,780,900,1.75*pop(t,19.6,.3),10);glow(c,'?',330,W/2,1230,t,19.9,20.4,YL,0);return f,c
    if t<25.35:
        cam=Z_(t,(20.4,-94,37.6,24,20,-3),(25.35,-90,35.4,29,24,3));f=pm(cam,.3,.76);c=ctx(f);states(c,cam,.3);side(c,cam,-89,-62,20,52,OC,.26*S(t,21.1,21.6));side(c,cam,-128,-62,20,33.2,IC,.30*S(t,23.4,23.9));road(c,cam,['I75'],OC,14,R(t,20.5,20.8));x,y,_=cam(*at('I75',1,38.6));shield(c,x,y,.95*pop(t,20.55,.28),75)
        if t>23.05:road(c,cam,['I10'],IC,14,R(t,23.05,23.3));x,y,_=cam(*at('I10',0,-97.5));shield(c,x,y,.95*pop(t,23.1,.28),10)
        glow(c,'High = east',165,W/2,330,t,21.1,23.0,OC);glow(c,'Low = south',165,W/2,330,t,23.5,25.35,IC);return f,c
    cam=dive(t,25.35,26.25,(-90,35.4),(X0[0],X0[1]-.25),34,205,(24,30),(3,-3),1.02);cam.la_=30;cam.dc=0;f=pm(cam,.35,.86);c=ctx(f);states(c,cam,.5,4);road(c,cam,['I75'],OC,15);road(c,cam,['I10'],IC,15);x,y,_=cam(*X0);r=pop(t,25.95,.3)
    for ww,cc in((22,RE),(10,WH)):c.new_path();c.arc(x,y,72*r+.01,0,7);c.set_line_width(ww);rgb(c,cc,1);c.stroke()
    a,b,_=cam(X0[0]-.2,X0[1]+1.9);p=at('I75',1,X0[1]+1.7);a,b,_=cam(*p);shield(c,a,b,.95,75);p=at('I10',0,X0[0]-1.75);a,b,_=cam(*p);shield(c,a,b,.95*pop(t,25.95,.25),10);glow(c,'Florida',220,W/2,330,t,26.0,26.75,YL);return f,c
ndc=lambda q:-78<q[0][0]<-76.4 and 38.3<q[0][1]<39.6
LOOP=[]
def _loop():
    L=[np.array(q) for q in RDS['I495'] if ndc(q)];o=list(map(tuple,L.pop(0)));
    while L:
        d=[(min(np.hypot(*(np.array(o[-1])-q[0])),np.hypot(*(np.array(o[-1])-q[-1]))),i) for i,q in enumerate(L)];m,i=min(d);q=L.pop(i)
        if np.hypot(*(np.array(o[-1])-q[0]))>np.hypot(*(np.array(o[-1])-q[-1])):q=q[::-1]
        o+=list(map(tuple,q))
    return o
LOOP=_loop()
def _east():
    A=np.concatenate(RDS['I95']);k=(A[:,0]>-77.2)&(A[:,0]<-76.75)&(A[:,1]>38.76)&(A[:,1]<39.05);A=A[k];A=A[np.argsort(A[:,1])];return [tuple(q) for q in A]
_e=_east();LOOP=LOOP if LOOP[0][1]>LOOP[-1][1] else LOOP[::-1];LOOP=LOOP+_e+[LOOP[0]];pass
SP=[np.array(q) for q in RDS['I395'] if ndc(q)][0][::-1]
def three(t):
    cam=Z_(t,(26.75,-77.05,38.93,930,8,-5),(32.6,-77.05,38.92,1250,20,3),(36.05,-77.06,38.9,1420,30,-2),dc=1);f=pm(cam,.3,.86);c=ctx(f);road(c,cam,['I95'],OC,13,1);a=S(t,31.2,32.4)
    if a>0:gline(c,part([p for p in (cam(*q)[:2] for q in LOOP)],a),GR,20 if t<32.6 else 10,1 if t<32.6 else .5)
    x,y,_=cam(-77.036,38.9);lay(c,'Washington, D.C.',76,x,y+10,t,31.0,33.6,-3);p=at('I95',1,38.6);
    if t>33.9:u=S(t,34.1,35.6);L=[cam(*q)[:2] for q in SP];gline(c,part(L,u),YL,22);q=pop(t,35.6,.25);x,y=L[-1];(c.new_path(),c.arc(x,y,30*q+.01,0,7),rgb(c,WH,1),c.fill(),c.new_path(),c.arc(x,y,21*q+.01,0,7),rgb(c,RE,1),c.fill())
    n=495 if t<32.65 else 395;k=S(t,29.7,30.2)if t<32.65 else 1;hl=[WH]*3
    if 28.3<t<29.95:hl=[(120,150,200),YL,YL]
    elif t<32.65 and t>30.0:hl=[(90,255,150),(120,150,200),(120,150,200)]
    elif t>32.75:hl=[(255,214,60),(120,150,200),(120,150,200)]
    z=2.3*pop(t,27.1,.3) if t<32.65 else 2.3*pop(t,32.7,.25);shield(c,W/2,610,z*(1-.30*S(t,30.9,31.4)*(t<32.65)-.30*S(t,33.8,34.2)),n,0,hl)
    glow(c,'Parent: 95',150,W/2,270,t,28.95,30.1,YL);glow(c,'Even: around',150,W/2,270,t,30.7,32.6,GR);glow(c,'Odd: goes in',150,W/2,270,t,33.0,35.55,YL);return f,c
def cross(c,x,y,r,q):
    if q<=.02:return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc in((46,WH),(30,RE)):
        for s_ in(1,-1):path(c,[(x-r*q,y-s_*r*q),(x+r*q,y+s_*r*q)]);c.set_line_width(ww*q);rgb(c,cc,1);c.stroke()
def miss(t):
    cam=Z_(t,(36.05,-96.5,38.0,24,20,-3),(40.98,-96.5,38.0,27,18,2));f=pm(cam,.3,.80);c=ctx(f);states(c,cam,.22);road(c,cam,[f'I{n}' for n in(10,20,40,70,80,90)],IC,9)
    for n,a,lo in TE:x,y,_=cam(*at(f'I{n}',0,lo));shield(c,x,y,.66*pop(t,36.1+n/400,.25),n,0,None,1-.80*R(t,38.4,38.7))
    y4,y7=cam(-96.5,35.4)[1],cam(-96.5,38.9)[1];al=S(t,36.9,37.3)*(.24+.10*math.sin(t*9));side(c,cam,-124,-75,35.6,38.8,RE,al);glow(c,'Missing',215,W/2,330,t,37.05,38.6,RE);ym=(y4+y7)/2
    for n,x,a in((50,390,38.6),(60,760,39.75)):shield(c,x,ym,1.35*pop(t,a,.28),n);cross(c,x,ym,120,pop(t,a+.5,.22))
    glow(c,'No 50. No 60.',160,W/2,330,t,39.0,40.98,RE);return f,c
UO=[(2,42.0,-105),(10,42.5,-95),(20,43.2,-105),(30,43.55,-93),(40,43.95,-104),(50,44.25,-94),(60,44.55,-103),(70,44.8,-92),(80,45.0,-98)];UC=(255,214,90)
def older(t):
    cam=Z_(t,(40.98,-96.5,40.6,24,24,3),(45.1,-96.5,37.4,26,20,-2),(49.0,-97.5,37.9,41,24,2));f=pm(cam,.3,.80);c=ctx(f);states(c,cam,.22);a=1 if t<45.3 else mix(1,.28,R(t,45.3,45.8))
    for n,s_,lo in UO:
        if t>s_:road(c,cam,[f'U{n}'],UC,9,(1 if n in(50,60) else a)*R(t,s_,s_+.15))
    for n,s_,lo in UO:
        if n in(50,60) and t>46.0:continue
        x,y,_=cam(*at(f'U{n}',0,lo));shield(c,x,y,.60*pop(t,s_,.25),n,1,None,a)
    if t>46.0:
        for n,s_ in((50,46.75),(60,47.35)):road(c,cam,[f'U{n}'],(255,170,40),16,R(t,s_,s_+.15));x,y,_=cam(*at(f'U{n}',0,-104 if n==50 else -93));shield(c,x,y,mix(.6,1.25,pop(t,s_,.28)),n,1)
    glow(c,'Older highways',150,W/2,330,t,41.45,42.9,UC);glow(c,'North to south',150,W/2,330,t,43.3,45.1,UC);glow(c,'Already taken',160,W/2,330,t,47.85,49.0,OG);return f,c
def brk(t):
    if t<51.15:
        cam=Z_(t,(49.0,-95,38,25,20,0),(51.15,-93,38,28,16,-2));f=pm(cam,.2,.55);c=ctx(f);states(c,cam,.25);road(c,cam,ALLI,(110,200,255),4,.8,dec=3);shield(c,W/2,900,(2.7+.05*math.sin(t*22)*R(t,50.1,50.3))*pop(t,49.35,.3),99);glow(c,'Breaks the code',150,W/2,330,t,49.8,51.15,RE);return f,c
    cam=Z_(t,(51.15,-79,36.8,54,26,-3),(55.45,-76.5,35.8,62,22,2));f=pm(cam,.3,.86);c=ctx(f);states(c,cam,.35);road(c,cam,['I95'],OC,14);x,y,_=cam(*at('I95',1,37.0));shield(c,x,y,.95,95);X1=cam(-72.2,34.3)[:2];u=S(t,52.35,53.7);xx,yy=mix(210,X1[0],u),mix(620,X1[1],u)-230*4*u*(1-u)
    splash(c,X1[0],X1[1]+30,t,53.7,.95);b=0 if t<53.7 else 9*math.sin((t-53.7)*4);shield(c,xx,yy+b,1.35*pop(t,51.75,.3),99)
    if t>53.7:path(c,[(X1[0]-190,yy+b+94),(X1[0]-95,yy+b+80),(X1[0],yy+b+96),(X1[0]+95,yy+b+80),(X1[0]+190,yy+b+94)]);c.set_line_width(13);rgb(c,WH,.85);c.stroke()
    glow(c,'East of 95',165,W/2,330,t,52.6,54.15,OC);glow(c,'In the ocean?',160,W/2,330,t,54.2,55.45,(20,90,230));return f,c
def penn(t):
    cam=dive(t,55.45,56.6,(-76.5,37.5),(-78.1,40.62),62,225,(22,30),(2,-3),1.012);cam.la_=40;cam.dc=0;f=pm(cam,.3,.95);c=ctx(f);Q=pl('42');L=P(cam,Q);gline(c,L,WH,5,.7,True);road(c,cam,['I99'],RE,20,R(t,55.7,56.0),core=(255,235,225));k=S(t,57.9,58.4);x,y,_=cam(-78.2,40.62);lay(c,'Pennsylvania',112,W/2,cam(-78,41.65)[1],t,56.75,58.0,-3);shield(c,mix(x+165,W/2,k),mix(y-40,770,k),mix(1.35,1.15,k)*pop(t,55.75,.3),99) if t<58.4 else 0
    q=pop(t,58.0,.35)
    if q>.02:
        c.save();c.translate(W/2,960);c.rotate(-.045);c.scale(q,q);c.rectangle(-300,-390,620,800);rgb(c,(0,0,0),.40);c.fill();c.rectangle(-310,-405,620,800);rgb(c,(250,242,222),1);c.fill();su,w,h=textp('LAW',120,(70,44,30));c.set_source_surface(su,-w/2,-350);c.paint()
        for i in range(4):c.rectangle(-230,140+i*52,(460,460,460,280)[i],16);rgb(c,(150,128,106),.9);c.fill()
        c.restore();shield(c,W/2-4,895,1.45*pop(t,58.98,.3),99)
        z=pop(t,60.35,.18)
        if z>.02:c.save();c.translate(700,1290);c.rotate(-.2);c.scale(2-z,2-z);c.new_path();c.arc(0,0,100,0,7);c.set_line_width(13);rgb(c,(196,30,36),.9*min(1,z));c.stroke();path(c,[(-46,2),(-12,38),(52,-40)]);c.set_line_width(22);c.stroke();c.restore()
    glow(c,'Wanted 99',180,W/2,330,t,58.65,60.25,YL);glow(c,'So he got it',175,W/2,330,t,60.35,99,GR);return f,c
CUT=[6.0,9.78,13.5,17.2,20.4,25.35,26.75,36.05,40.98,49.0,51.15,55.45]
SCN=[A,evod,order,order,test,test,test,three,miss,older,brk,brk,penn]
