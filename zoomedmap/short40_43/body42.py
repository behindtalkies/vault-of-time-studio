exec(open('/home/claude/lib36.py').read())
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150)
def pm(cam,fog=.35,dk=0):
    f=paint(cam,[WO,WD_,DAY],al=[1,lz(cam,12,18),lz(cam,16,26)],bg=(120,84,40),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
HOT,DRY,STM=(255,110,40),(255,205,90),(150,120,235)
def smooth(Q,n=14):
    o=[]
    for i in range(len(Q)-1):
        a,b,c_,d=Q[max(0,i-1)],Q[i],Q[i+1],Q[min(len(Q)-1,i+2)]
        for u in np.arange(n)/n:o.append(tuple(.5*(2*b[k]+(c_[k]-a[k])*u+(2*a[k]-5*b[k]+4*c_[k]-d[k])*u*u+(3*b[k]-a[k]-3*c_[k]+d[k])*u**3) for k in(0,1)))
    return o+[Q[-1]]
def stream(c,L,t,col,w,al=1.,u=1.,sp=230,hd=1):
    L=[p[:2] for p in part(L,u)]
    if len(L)<3 or al<=0:return
    gline(c,L,col,w,al,core=tuple(int(v*.6+90) for v in col));path(c,L);c.set_dash((26,70),-(t*sp)%96);c.set_line_width(w*.42);rgb(c,WH,.9*al);c.stroke();c.set_dash([])
    if hd and al>.6:head(c,L,w*2.2,col)
_rt=np.random.default_rng(12);TW=[(_rt.random(),_rt.random()*6.28,.6+.8*_rt.random(),_rt.random()) for _ in range(150)]
def funnel(c,x,y,h,q,t,k=1.,al=1.,top=.30,bot=.045,cl=1,ph=0,dust_=1):   # tornado: x,y = foot; h = height; k = how far down it reaches
    if q<=.02 or al<=0:return
    c.push_group();T=y-h
    ax=lambda u:x+h*(.10*math.sin(u*2.6+t*.9+ph)-.10*math.sin(t*.9+ph)*(1-u)*0+.035*math.sin(u*7+t*2.1+ph))*(.35+.65*(1-u))
    rr=lambda u:h*q*(bot+(top-bot)*u**2.1)*(1+.05*math.sin(u*16-t*7+ph))
    u0=1-k;Us=np.linspace(u0,1,54)
    Lf=[(ax(u)-rr(u),mix(y,T,u)) for u in Us];Rg=[(ax(u)+rr(u),mix(y,T,u)) for u in Us]
    path(c,Lf+Rg[::-1],True);xm=ax(.8);g=C.LinearGradient(xm-h*q*top,0,xm+h*q*top,0);[g.add_color_stop_rgba(o,*[v/255 for v in cc],1) for o,cc in((0,(74,80,94)),(.34,(176,184,196)),(.52,(142,150,164)),(1,(48,52,64)))];c.set_source(g);c.fill()
    c.save();path(c,Lf+Rg[::-1],True);c.clip();c.set_line_cap(C.LINE_CAP_ROUND)
    for a,b,s_,d in TW[:110]:                           # streaks that wind around it
        u=(a+t*.10*s_)%1
        if u<u0:continue
        an=(b+t*(5.5-2.5*u)*s_)%6.283;r=rr(u);X=ax(u);Y=mix(y,T,u);L=[(X+r*math.cos(an+e),Y-.20*r*math.sin(an+e)-e*r*.10) for e in np.linspace(0,1.25,9)];v=math.sin(an+.6)
        path(c,L);c.set_line_width(max(2,r*.075));rgb(c,(232,238,246) if v<0 else (40,44,56),.42);c.stroke()
    c.restore()
    if cl:
        for i,(dx,dy,r) in enumerate(((-.62,-.02,.20),(-.40,-.08,.26),(-.14,-.10,.29),(.14,-.10,.29),(.42,-.07,.26),(.64,-.01,.19),(-.52,.05,.17),(-.24,.06,.20),(.06,.05,.22),(.34,.06,.19),(.56,.05,.15))):c.new_path();c.arc(ax(1)+dx*h+6*math.sin(t+i),T+dy*h,r*h*(.72+.28*q),0,7);v=(66,78,58,84,62,74,96,88,102,90,84)[i];rgb(c,(v,v+7,v+20),1);c.fill()
    if dust_ and k>.93:
        for a,b,s_,d in TW[:60]:
            an=(b+t*6*s_)%6.283;r=h*(.05+.13*a)*q;c.new_path();c.arc(ax(0)+r*math.cos(an),y-.25*r*math.sin(an)-h*.05*d,h*(.018+.022*d),0,7);rgb(c,(((150,120,86),(184,152,112),(120,96,70)) if dust_==1 else ((214,236,250),(240,250,255),(170,212,238)))[int(a*3)],.75);c.fill()
    c.pop_group_to_source();c.paint_with_alpha(al)
def bolt(c,x,y,h,t,sd=0):
    k=(t*1.7+sd*.37)%1
    if k<.22:r=np.random.default_rng(int(t*1.7+sd*.37)+sd*7);L=[(x+(r.random()-.5)*h*.34*min(1,i*.5),y+h*i/6) for i in range(7)];gline(c,L,(255,226,90),7,1-k*2)
def storm(c,x,y,q,t,fl=1):                               # thunderstorm cloud with rain and lightning
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q)
    for i in range(18):k=(t*1.7+i*.137)%1;X=-110+i*13;path(c,[(X,60+120*k),(X-7,60+120*k+26)]);c.set_line_width(5);rgb(c,(190,222,255),.8*(1-k));c.stroke()
    if fl:bolt(c,0,60,170,t,int(abs(x))%9)
    cloud(c,0,0,1.25,.85);c.restore()
US=[k for k in ST if k not in('02','15','72','60','66','69','78')]
def usl(c,cam,al=.7,w=2.4):states(c,cam,al,w)
def A(t):
    if t<2.68:
        cam=zc(t,(0,-97.6,37.6,58,50,-10),(2.7,-97.4,37.0,74,46,2));f=pm(cam,.45,.10);c=ctx(f);usl(c,cam,.55);x,y,_=cam(-97.5,36.2);funnel(c,x+60*math.sin(t*.7),y+260,860,1.05,t+3);n=int(round(1200*S(t,.55,1.75)/10)*10);glow(c,f'{n:,} a year',165,W/2,300,t,.5,2.68,RE);return f,c
    g=G_(t,(2.68,-70,30,430),(4.62,-96,37,640),(5.86,-97,37,900));f=g.draw(1.16);c=ctx(f);u=S(t,2.9,3.6);gfill(c,g,[pl(k) for k in US],RE,.75*u,2);x,y,_=g(-98,36.5);funnel(c,x,y+20,300*pop(t,3.3,.4)+.1,1.0,t,cl=1)
    glow(c,'#1 on Earth',175,W/2,330,t,3.4,4.7,YL);glow(c,'Why here?',185,W/2,330,t,4.75,5.86,WH);return f,c
GF=[[(-93,22.5),(-95.5,27),(-97.5,31),(-98.5,35.5)],[(-89.5,23),(-92,27.5),(-94.5,31.5),(-96.5,35.8)],[(-96.6,22.5),(-98.6,27),(-100,31),(-100.3,35.2)]]
RK=[[(-114,41),(-109,40.5),(-104,39),(-100.6,37.4)],[(-113.5,37),(-109,37.2),(-105,36.8),(-101.6,36)],[(-113,33),(-109,33.6),(-105.5,34),(-101.8,34.4)]]
MT=((-113.8,46.5),(-111,44),(-110,41.6),(-107.5,39.6),(-106,37.4),(-105.6,35.2),(-108.3,33.6))
def two(t):
    cam=zc(t,(5.86,-99,36.0,21,20,-4),(8.0,-96.5,32.0,28,30,3),(10.3,-97.5,32.6,29,30,1),(10.9,-103.5,37.0,30,32,-3),(12.7,-103,37.0,31,32,-1),(15.0,-99,36.2,38,38,4));f=pm(cam,.35);c=ctx(f);usl(c,cam,.55)
    for lo,la in MT:x,y,w=cam(lo,la);mount(c,x,y,.34*w*pop(t,10.6,.4)) if t>10.6 else 0
    u=S(t,7.9,9.6);[stream(c,P(cam,smooth(L,9)),t+i*.3,HOT,19,1,clip(u*1.15-.05*i,0,1)*mix(.86,1,S(t,12.7,13.4)),240) for i,L in enumerate(GF)] if u>0 else 0
    u=S(t,10.8,12.0);[stream(c,P(cam,smooth(L,9)),t+i*.3,DRY,19,1,clip(u*1.15-.05*i,0,1)*mix(.86,1,S(t,12.7,13.4)),240) for i,L in enumerate(RK)] if u>0 else 0
    x,y,_=cam(-91.5,25.8);lay(c,'Gulf',120,clip(x,200,860),y+20,t,6.4,10.6,-4)
    q=pop(t,13.25,.4)
    if q>.02:
        x,y,_=cam(-98.8,36)
        for i in range(3):L=[(x+(40+r*150)*math.cos(r*7+i*2.094-t*3.5)*q,y+(40+r*150)*math.sin(r*7+i*2.094-t*3.5)*.62*q) for r in np.linspace(0,1,26)];gline(c,L,(HOT,DRY,WH)[i],12)
    glow(c,'Usual answer',160,W/2,330,t,6.2,7.9,WH);glow(c,'Warm + wet',165,W/2,330,t,8.15,10.35,HOT);glow(c,'Dry',210,W/2,330,t,10.5,12.6,DRY);glow(c,'They meet',175,W/2,330,t,12.9,15.0,RE);return f,c
_sk=[None,None]
def sky(dark=1):
    i=int(dark)
    if _sk[i] is None:
        y=np.linspace(0,1,H)[:,None,None];n=cv2.resize(np.random.default_rng(5).normal(0,1,(30,17)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)[...,None];a,b=((78,62,56),(186,196,190)) if dark else ((214,150,84),(240,222,196));o=np.float32(a)*(1-y)+np.float32(b)*y+(5 if dark else 2)*n+np.random.default_rng(6).normal(0,1.5,(H,W,1));_sk[i]=np.dstack([o.clip(0,255).astype(np.uint8),np.full((H,W),255,np.uint8)])
    return np.ascontiguousarray(_sk[i].copy())
def big(c,x,y,q,t,dk=.75):                               # big anvil storm cloud
    B_=((-330,-20,130),(-190,-80,170),(0,-120,200),(200,-80,170),(340,-15,125),(-250,60,130),(-90,60,150),(100,60,150),(250,60,130));c.save();c.translate(x,y);c.scale(q,q)
    for i,(dx,dy,r) in enumerate(B_):v=int(mix(210,74,dk))+(-10,6,0,10,-6,14,20,16,10)[i];c.new_path();c.arc(dx+7*math.sin(t*.9+i),dy,r,0,7);rgb(c,(v,v+6,min(255,v+18)),1);c.fill()
    c.restore()
def arrow(c,a,b,col,w,al=1.):
    if math.hypot(b[0]-a[0],b[1]-a[1])<20 or al<=0:return
    L=[(mix(a[0],b[0],k/8),mix(a[1],b[1],k/8)) for k in range(9)];gline(c,L,col,w,al);head(c,L,w*2.2,col) if al>.5 else 0
def plains(c):path(c,[(-200,1500),(W+200,1500),(W+200,H+300),(-200,H+300)],True);g=C.LinearGradient(0,1500,0,H);g.add_color_stop_rgb(0,.50,.56,.26);g.add_color_stop_rgb(1,.22,.32,.14);c.set_source(g);c.fill();path(c,[(500,1500),(560,1500),(900,H+200),(200,H+200)],True);rgb(c,(96,92,90),1);c.fill()
def spin(t):
    f=sky(1);c=ctx(f);z=1.0+.05*S(t,15,21.6);c.save();c.translate(W/2,1000);c.scale(z,z);c.translate(-W/2,-1000);plains(c);farm(c,250,1560,.42,.6,t)
    k=S(t,19.7,21.0);funnel(c,W/2,1530,880,1.0,t,k,cl=0,top=.33) if k>.02 else 0;big(c,W/2,620,1.22*(.55+.45*S(t,15.0,16.6)),t,mix(.35,.8,S(t,15.2,17)))
    for i,x in enumerate((300,540,780)):u=S(t,15.9+.12*i,16.7+.12*i);arrow(c,(x,1460),(x,mix(1460,900,u)),HOT,20,1-S(t,19.2,19.7)) if u>.03 else 0
    s_=S(t,18.4,19.4)
    for i,(y,d,L_) in enumerate(((820,1,460),(1040,1,340),(1260,-1,340))):
        u=S(t,17.0+.2*i,17.7+.2*i)
        if u>.02 and s_<.98:x0=W/2-d*L_;arrow(c,(x0,y),(x0+d*2*L_*u,y),(120,200,255),20,1-s_)
    if s_>.05 and t<20.9:
        for i,y in enumerate((820,1040,1260)):
            r=(330,250,170)[i]*s_;L=[(W/2+r*math.cos(a-t*6),y+r*.24*math.sin(a-t*6)) for a in np.linspace(0,4.7,34)][::-1];gline(c,L,(120,200,255),15,(1-S(t,20.3,20.9)));head(c,L,30,(120,200,255)) if t<20.4 else 0
    if t<18.5:bolt(c,240,820,560,t,2)
    c.restore();glow(c,'Up',220,W/2,300,t,16.0,16.95,HOT);glow(c,'Twist',210,W/2,300,t,17.5,19.3,(90,170,255));glow(c,'Spin',220,W/2,300,t,19.7,21.6,RE);return f,c
AN=((-78.6,-1.5),(-78,-7),(-75.5,-11.5),(-71.5,-15.5),(-68.2,-19.5),(-67.8,-24),(-69.4,-29),(-70,-33.5),(-71,-39))
AM=[[(-52,-1),(-60,-4),(-64.5,-11),(-62.5,-19),(-60.5,-25)],[(-50,-5),(-57,-8),(-60.5,-13.5),(-59,-20),(-57.5,-25.5)],[(-55,3),(-65,-2),(-69,-9),(-66,-16),(-63,-23.5)]]
SAc=[max(v,key=len) if isinstance(v[0][0],list) else v for k,v in [('x',[[(-60,-28)]*3])]]
def sa(t):
    if t<23.2:
        cam=zc(t,(21.6,-97,36,26,24,3),(23.2,-96,33,19,16,0));f=pm(cam,.3);c=ctx(f);usl(c,cam,.55)
        for lo,la in MT:x,y,w=cam(lo,la);mount(c,x,y,.30*w)
        [stream(c,P(cam,smooth(L,9)),t+i*.3,HOT,15,1,1,240) for i,L in enumerate(GF)];[stream(c,P(cam,smooth(L,9)),t+i*.3,DRY,15,1,1,240) for i,L in enumerate(RK)];glow(c,'One problem',160,W/2,330,t,22.2,23.2,RE);return f,c
    if t<30.55:
        g=G_(t,(23.2,-85,5,620),(24.6,-66,-14,880),(28.2,-64,-17,1020),(30.55,-61,-23,1180));f=g.draw(1.16);c=ctx(f);x,y,_=g(-55,-10);lay(c,'South America',92,W/2+70,y-170,t,23.3,24.5,-4)
        for i,(lo,la) in enumerate(AN):x,y,w=g(lo,la);mount(c,x,y,.36*pop(t,24.45+.06*i,.35)*g.R/900)
        u=S(t,26.2,27.8);[stream(c,gp(g,smooth(L,9)),t+i*.3,HOT,18,1,clip(u*1.15-.05*i,0,1),230) for i,L in enumerate(AM)] if u>0 else 0
        for i,(lo,la) in enumerate(((-60,-21.5),(-52.5,-27.5),(-62.5,-32.5))):x,y,_=g(lo,la);storm(c,x,y,(.60,.54,.54)[i]*pop(t,28.6+.18*i,.35),t+i*.4)
        glow(c,'Mountains',170,W/2,330,t,24.9,26.1,WH);glow(c,'Warm + wet',160,W/2,330,t,26.5,28.3,HOT);glow(c,'Huge storms',165,W/2,330,t,28.75,30.55,STM);return f,c
    f=sky(1);c=ctx(f);path(c,[(-20,830),(W+20,830),(W+20,H+20),(-20,H+20)],True);rgb(c,(86,104,58),1);c.fill();[funnel(c,x,y,h*pop(t,a,.35)+.1,1.0,t+i*1.7,ph=i*1.3) for i,(x,y,h,a) in enumerate([(X+(r%2)*30,850+r*290,265,30.45+.06*(r*3+k)) for r in range(3) for k,X in enumerate((105,300,490))])];funnel(c,850,1140,265*pop(t,31.1,.35)+.1,1.0,t,ph=2);path(c,[(690,560),(690,1600)]);c.set_line_width(5);rgb(c,WH,.5);c.stroke();lay(c,'North',84,285,1500,t,30.6,99,0);lay(c,'America',84,285,1590,t,30.6,99,0);lay(c,'South',84,870,1500,t,30.75,99,0);lay(c,'America',84,870,1590,t,30.75,99,0);glow(c,'Far fewer',185,W/2,300,t,31.05,32.6,YL);return f,c
def rr_(c,x,y,w,h,r):c.new_path();c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.arc(x+w-r,y+r,r,1.5*math.pi,0);c.arc(x+w-r,y+h-r,r,0,.5*math.pi);c.arc(x+r,y+h-r,r,.5*math.pi,math.pi);c.close_path()
def monitor(f,t,draw):                                  # show a picture inside a computer screen
    c=ctx(f);draw(c);c._s.flush();m=78;g=f[400:400+1040,m:W-m].copy();o=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None,None];o[...,:3]=(np.float32([60,42,28])*(1-y)+np.float32([26,17,10])*y);o[...,3]=255;f=np.ascontiguousarray(o);c=ctx(f);rr_(c,m-36,434,W-2*m+72,1112,44);rgb(c,(206,212,220),1);c.fill();rr_(c,m-16,454,W-2*m+32,1072,30);rgb(c,(14,16,22),1);c.fill();c.rectangle(W/2-90,1546,180,100);rgb(c,(170,176,186),1);c.fill();rr_(c,W/2-230,1636,460,34,16);rgb(c,(206,212,220),1);c.fill();c._s.flush();f[470:470+1040,m:W-m]=g;c=ctx(f);return f,c
def grid(c,cam,al=.35):
    for lo in range(-130,-59,5):path(c,[p[:2] for p in P(cam,[(lo,la) for la in range(15,56,4)])] or [(0,0),(0,0)]);c.set_line_width(3);rgb(c,(110,255,220),al);c.stroke()
    for la in range(15,56,5):path(c,[p[:2] for p in P(cam,[(lo,la) for lo in range(-130,-59,5)])] or [(0,0),(0,0)]);c.set_line_width(3);rgb(c,(110,255,220),al);c.stroke()
def meter(c,x,y,r,v,q=1.):                              # danger dial, v 0..1
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);rr_(c,-r*1.28,-r*1.22,r*2.56,r*1.78,40);rgb(c,(14,20,32),.86);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke()
    for i,cc in enumerate(((60,200,100),(170,214,70),(255,204,50),(255,136,40),(240,50,44))):c.new_path();c.arc(0,0,r*.86,math.pi*(1+i/5)+.02,math.pi*(1+(i+1)/5)-.02);c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(r*.28);rgb(c,cc,1);c.stroke()
    a=math.pi*(1+v);path(c,[(0,0),(r*.80*math.cos(a),r*.80*math.sin(a))]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(r*.09);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,0,r*.12,0,7);c.fill();su,w,h=text('TORNADO DANGER',46,WH,XB)[:3];k=r*2.2/w;c.scale(min(1,k),min(1,k));c.set_source_surface(su,-w/2,r*.36/min(1,k)-h/2);c.paint();c.restore()
_tr=np.random.default_rng(21);GT=[(-97+16*_tr.random(),18.6+11.5*_tr.random(),_tr.random()) for _ in range(330)]
from matplotlib.path import Path as MP
_lp=[MP(pl(k)) for k in('48','22','28','01','12','13')];_mx=MP([(-97.6,25.9),(-97.7,22),(-96,19),(-94,18),(-91.5,18.6),(-90.4,21),(-87,21.5),(-84.8,22),(-82,23.2),(-81.2,24.8),(-81.6,26),(-82.8,28),(-84,30),(-85.5,30),(-89,30),(-91,29.4),(-94,29.6),(-96,28.4)])
GT=sorted([p for p in GT if _mx.contains_point(p[:2]) and not any(m.contains_point(p[:2]) for m in _lp)],key=lambda p:-p[1])
def tree(c,x,y,q,v=0,al=1.):
    if q<=.03:return
    c.save();c.translate(x,y);c.scale(q,q);path(c,[(-6,0),(-5,-46),(5,-46),(6,0)],True);rgb(c,(92,62,40),al);c.fill()
    for dx,dy,r,k in((-17,-52,22,.75),(17,-54,22,.85),(0,-72,27,1.0)):c.new_path();c.arc(dx,dy,r,0,7);rgb(c,tuple(int(a*k*(.8+.35*v)) for a in(64,156,76)),al);c.fill()
    c.restore()
def comp(t):
    cam=zc(t,(32.6,-96,33,20,26,-4),(35.8,-95.5,32,23,28,0),(37.35,-92,28.5,34,32,2));f=pm(cam,.3)
    def d(c):
        usl(c,cam,.7);grid(c,cam);[stream(c,P(cam,smooth(L,9)),t+i*.3,HOT,14,1,1,240) for i,L in enumerate(GF)];x,y,_=cam(-98.5,36.4);funnel(c,x,y+30,330,1.0,t)
        k=.5+.5*math.sin(t*8);q=S(t,36.1,36.5);Q=P(cam,[tuple(p) for p in _mx.vertices]);path(c,Q,True);rgb(c,YL,q*(.25+.25*k));c.fill()
        yy=470-70+((t*.35)%1)*1040;gline(c,[(0,yy),(W,yy)],(90,255,190),4,.5)
    f,c=monitor(f,t,d);year(c,'2024',330,t,32.9,34.4);glow(c,'Computer test',155,W/2,330,t,34.5,36.05,(90,220,255));glow(c,'Missing piece',155,W/2,330,t,36.2,37.35,YL);return f,c
def wind_(c,t,x0,x1,ys,sp,al=1.,wob=0):                  # wind as moving dashes at several heights
    for i,(y,v) in enumerate(zip(ys,sp)):
        L=[(x,y+(wob[i] if wob else 0)*math.sin(x*.018-t*4+i)*24) for x in range(int(x0),int(x1),14)]
        path(c,L);n=90+150*v;c.set_dash((n,150),-(t*(160+620*v)+i*97)%(n+150));c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(13);rgb(c,(10,30,50),.30*al);c.stroke();path(c,[(a,b-4) for a,b in L]);c.set_dash((n,150),-(t*(160+620*v)+i*97)%(n+150));c.set_line_width(11);rgb(c,(236,248,255),al);c.stroke();c.set_dash([])
def flat(t):
    if t<38.6:
        cam=zc(t,(37.35,-91,25.6,42,50,-6),(38.6,-91,26.2,48,56,2));f=pm(cam,.5);c=ctx(f);Q=P(cam,[tuple(p) for p in _mx.vertices]);u=S(t,37.8,38.3);path(c,Q,True);rgb(c,(60,170,255),.30*u);c.fill();gline(c,Q,(90,200,255),9,u,True);x,y,_=cam(-91,25);lay(c,'The Gulf',130,W/2,y,t,37.4,99,-2);glow(c,'Flat',230,W/2,330,t,37.95,38.6,BL);return f,c
    f=sky(1);c=ctx(f);z=1+.04*S(t,38.6,43.9);c.save();c.translate(W/2,1200);c.scale(z,z);c.translate(-W/2,-1200);P_=[(x,1400+5*math.sin(x*.012+t*2)) for x in range(-300,W+301,20)];path(c,P_+[(W+300,H+200),(-300,H+200)],True);g=C.LinearGradient(0,1400,0,H);g.add_color_stop_rgb(0,.16,.48,.72);g.add_color_stop_rgb(1,.03,.18,.36);c.set_source(g);c.fill();path(c,P_);c.set_line_width(7);rgb(c,(210,240,255),.9);c.stroke()
    for i in range(9):y=1450+i*52;path(c,[((i*217+t*30)%1300-100,y),((i*217+t*30)%1300+60+i*12,y)]);c.set_line_width(4);rgb(c,(180,220,250),.35);c.stroke()
    a=1-S(t,41.9,42.5);wind_(c,t,-300,W+300,(760,890,1020,1150,1270,1350),(1.,1.,.98,.96,.94,.92),mix(.35,1,a))
    k=S(t,42.1,43.2);LG=[(470,1412),(560,1390),(700,1376),(900,1368),(W+300,1366),(W+300,H+200),(640,H+200),(560,1700),(500,1520)];path(c,LG,True);g=C.LinearGradient(0,1366,0,H);g.add_color_stop_rgb(0,.46,.58,.28);g.add_color_stop_rgb(1,.20,.34,.14);c.set_source(g);c.fill();path(c,[(640,H+200),(560,1700),(500,1520),(470,1412)]);c.set_line_width(12);rgb(c,(236,220,176),1);c.stroke();farm(c,960,1500,.34,.7,t);funnel(c,720,1470,880,1.05,t,k,cl=0) if k>.02 else 0;big(c,680,mix(80,600,S(t,41.4,42.2)),1.1,t,.8) if t>41.4 else 0
    c.restore();glow(c,'Smooth water',155,W/2,300,t,38.75,40.1,BL);glow(c,'Strong wind',165,W/2,300,t,40.45,42.0,WH);return f,c
_hl=[(x,1430-150*math.exp(-((x-180)/210)**2)-230*math.exp(-((x-620)/230)**2)-120*math.exp(-((x-980)/170)**2)) for x in range(-300,W+301,14)]
def ground(x):return float(np.interp(x,[p[0] for p in _hl],[p[1] for p in _hl]))
def rough(t):
    f=sky(0);c=ctx(f);z=1+.04*S(t,43.9,47.5);c.save();c.translate(W/2,1200);c.scale(z,z);c.translate(-W/2,-1200);path(c,_hl+[(W+300,H+200),(-300,H+200)],True);g=C.LinearGradient(0,1180,0,H);g.add_color_stop_rgb(0,.20,.44,.20);g.add_color_stop_rgb(1,.06,.20,.10);c.set_source(g);c.fill();r=np.random.default_rng(9)
    for row in range(4):
        for i in range(24):x=-120+i*56+r.random()*30;tree(c,x+3*math.sin(t*3+i),ground(x)+14+row*76,1.35+.28*row,r.random())
    wind_(c,t,-300,W+300,(620,740,860,980,1090,1180),(1.,.9,.72,.5,.28,.12),1,(0,.1,.3,.6,.9,1.1));[(c.set_line_width(9),c.new_path(),[c.line_to(150+i*260+(12+30*a)*math.cos(a*7+t*5),1130-90*math.exp(-((i-1.7)/1)**2)+(12+30*a)*math.sin(a*7+t*5)) for a in np.linspace(0,1,24)],rgb(c,WH,.85),c.stroke()) for i in range(4)]
    c.restore();glow(c,'The Amazon',160,W/2,300,t,44.15,45.4,GR);glow(c,'Slowed down',160,W/2,300,t,45.65,47.5,RE);return f,c
def test(t):
    if t<52.45:
        cam=zc(t,(47.5,-93,30.5,25,34,-3),(52.45,-93.5,31.3,28,36,2));f=pm(cam,.3);k=S(t,48.8,50.2);v=mix(.92,.32,S(t,50.5,51.9))
        def d(c):
            usl(c,cam,.7);grid(c,cam,.25);Q=P(cam,[tuple(p) for p in _mx.vertices]);path(c,Q,True);rgb(c,(34,84,44),.80*k);c.fill();q=mix(1,.42,S(t,50.6,51.9));x,y,_=cam(-98.5,36.2);funnel(c,x,y+20,390*q,1.0,t)
            for i,(lo,la,s_) in enumerate(GT):x,y,w=cam(lo,la);tree(c,x,y,.95*w*clip(k*1.8-.8*i/len(GT),0,1),s_)
        f,c=monitor(f,t,d);meter(c,W/2,1500,175,v,pop(t,50.3,.35));glow(c,'Rough Gulf',170,W/2,300,t,48.8,50.35,GR);glow(c,'Danger drops',150,W/2,300,t,50.95,52.45,GR);return f,c
    g=G_(t,(52.45,-64,-15,960),(57.05,-63.5,-16,1020));f=g.draw(1.16);k=S(t,53.4,54.6);v=mix(.28,.85,S(t,55.1,56.6))
    def d(c):
        Q=gp(g,[(-51,0),(-50,-6),(-53,-12),(-57,-16),(-63,-17.5),(-68,-14),(-73,-9),(-76,-3),(-73,3),(-66,5),(-58,4.5),(-52,3)]);path(c,Q,True);gr=C.LinearGradient(0,500,0,1100);gr.add_color_stop_rgba(0,.36,.74,.96,.92*k);gr.add_color_stop_rgba(1,.14,.46,.78,.92*k);c.set_source(gr);c.fill();gline(c,Q,(120,215,255),8,k,True)
        for i in range(7):y=560+i*62;path(c,[(420+((t*50+i*90)%180),y),(520+((t*50+i*90)%180),y)]);c.set_line_width(5);rgb(c,WH,.5*k);c.stroke()
        for i,(lo,la) in enumerate(AN):x,y,w=g(lo,la);mount(c,x,y,.36)
        q=mix(.36,1,S(t,55.3,56.6));x,y,_=g(-60,-28);funnel(c,x,y+60,360*q,1.0,t)
    f,c=monitor(f,t,d);meter(c,W/2,1500,175,v,pop(t,54.7,.35));glow(c,'Smooth Amazon',145,W/2,300,t,52.95,54.85,BL);glow(c,'Danger jumps',150,W/2,300,t,55.35,57.05,RE);return f,c
OK=(-97.5,35.45)
def fin(t):
    cam=zc(t,(57.05,-97.6,35.9,64,50,-6),(59.6,-97.4,35.2,70,48,0),(61.5,-94,31.0,33,34,3),(63.6,-92,28.6,38,40,1),(66.3,-91.6,28.0,41,42,-1));f=pm(cam,.45,.06);c=ctx(f);usl(c,cam,.6);fill(c,cam,pl('40'),RE,.30*S(t,58.2,58.7),7);u=S(t,60.8,62.1);Q=P(cam,[tuple(p) for p in _mx.vertices]);k=S(t,61.7,62.4)
    if k>0:path(c,Q,True);rgb(c,(60,170,255),.26*k);c.fill();gline(c,Q,(90,200,255),9,k,True)
    if u>0:
        L=[(-91.5,25.3),(-94,28.6),(-96.4,32),(-97.4,35.0)];stream(c,P(cam,smooth(L,12))[::-1][:0] or P(cam,smooth(L[::-1],12)),t,HOT,17,1,u,0,0) if u<1 else stream(c,P(cam,smooth(L,12)),t,HOT,18,1,1,260)
    x,y,w=cam(*OK);z=cam.z;funnel(c,x,y+20,mix(800,330,S(t,59.7,61.4)),1.0,t+1);lay(c,'Oklahoma',104,clip(x,260,820),y+190,t,58.55,60.0,-3);x,y,_=cam(-91.2,25.6);lay(c,'The Gulf',124,clip(x,280,760),y+40,t,62.0,99,-3)
    glow(c,'Remember',175,W/2,300,t,59.3,60.5,WH);glow(c,'Hundreds of miles',130,W/2,300,t,61.0,62.4,YL);glow(c,'Flat and smooth',145,W/2,300,t,62.5,99,BL);return f,c
CUT=[2.68,5.86,15.0,21.6,23.2,30.55,32.6,37.35,38.6,43.9,47.5,52.45,57.05]
SCN=[A,A,two,spin,sa,sa,sa,comp,flat,flat,rough,test,test,fin]
