exec(open('/home/claude/t3dw.py').read())
DAY=Lay('/home/claude/v31/day.png',-136,56,70,0);HIc=Lay('/home/claude/v28/map.png',-110.45,42.45,355,120);ST=json.load(open('/home/claude/states.json'))
SK=dict(haze=(206,184,160),sky=((150,96,44),(206,184,160)))
def dz(n,k):Z=np.load(n).astype(np.float32);d=cv2.distanceTransform((Z<1).astype(np.uint8),cv2.DIST_L2,5);return np.where(Z<1,-k*d,Z)
AMi=P3(dz('aZ.npy',2.2),cv2.imread('aT.png'),1/10.*1.4,np.load('aM.npy'),**SK);SPi=P3(dz('pZ.npy',2.2),cv2.imread('pT.png'),1/3.8*1.25,np.load('pM.npy'),**SK);KEi=P3(dz('kZ.npy',5.),cv2.imread('kT.png'),1/100.*3.6,np.load('kM.npy'),**SK)
US=[max(p,key=len) for k,p in ST.items() if k not in('02','15','72','60','66','69','78')];pl=lambda k:max(ST[k],key=len);W1=json.load(open('land.json'))
gp=lambda g,L:[p for p in (g(*p) for p in L) if p[2]>.02]
P=lambda cam,L:[p for p in (cam(*p) for p in L) if 0<p[2]<12]
anti=lambda p:(p[0]+180,-p[1])
def G_(t,*k):v=K(t,*[(q[0],q[1],q[2],math.log(q[3])) for q in k]);return Globe(v[0],v[1],math.exp(v[2]))
def gfill(c,g,Ls,col,al,w=5):
    for L in Ls:
        Q=gp(g,L)
        if len(Q)>3 and al>0:path(c,Q,True);rgb(c,col,.45*al);c.fill()
    if w:
        for L in Ls:
            Q=gp(g,L)
            if len(Q)>3 and al>0:path(c,Q,True);c.set_line_width(w);rgb(c,tuple(int(v*.35+165) for v in col),al);c.stroke()
def dot(c,p,q,s_=None,dx=0,dy=-74,z=88,col=RE):
    if q>.02 and (len(p)<3 or p[2]>.02):
        x,y=p[:2];c.new_path();c.arc(x,y,24*q,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(x,y,15*q,0,7);rgb(c,col,1);c.fill()
        if s_:su,w,h=text(s_,z,WH,XB)[:3];c.set_source_surface(su,clip(x+dx-w/2,30,W-30-w),y+dy-h/2);c.paint_with_alpha(min(1,q))
def hole(c,x,y,r,t,a):                                 # a hole in the ground with earth flying out
    if r<=2:return
    c.save();c.translate(x,y);c.scale(1,.46);c.new_path();c.arc(0,0,r*1.22,0,7);rgb(c,(112,78,46),1);c.fill();c.new_path();c.arc(0,0,r*1.08,0,7);rgb(c,(78,50,28),1);c.fill();g=C.RadialGradient(0,r*.35,0,0,0,r);g.add_color_stop_rgba(0,.02,.01,.01,1);g.add_color_stop_rgba(1,.17,.10,.05,1);c.new_path();c.arc(0,0,r*.94,0,7);c.set_source(g);c.fill();c.restore();rn=np.random.default_rng(3)
    for i in range(46):
        u=((t-a)*1.5+rn.random())%1;an=rn.random()*6.283;d=r*(.5+1.5*rn.random())*u;h=r*(1.4+1.6*rn.random())*4*u*(1-u)*.8;s_=7+13*rn.random();c.save();c.translate(x+d*math.cos(an),y+d*math.sin(an)*.46-h);c.rotate(u*6+i);c.rectangle(-s_,-s_*.7,2*s_,1.4*s_);rgb(c,((126,88,52),(98,66,38),(148,108,66))[i%3],1-u**4);c.fill();c.restore()
def splash(c,x,y,t,a,q=1):
    if t<a or t>a+1.6:return
    u=t-a;[(c.save(),c.translate(x,y),c.scale(1,.42),c.new_path(),c.arc(0,0,(30+330*k)*q,0,7),c.restore(),c.set_line_width(13*(1-k)+1),rgb(c,WH,.95*(1-k)),c.stroke()) for k in [clip(u*1.05-j*.18,0,1) for j in range(3)] if 0<k<1];rn=np.random.default_rng(6)
    for i in range(34):
        an=rn.random()*6.283;v=.5+rn.random();w=clip(u*1.5/(.8+.4*rn.random()),0,1);d=210*v*w*q;h=430*v*4*w*(1-w)*.62*q;s_=(8+15*rn.random())*q*(1-w*.5)
        if w<1:c.new_path();c.arc(x+d*math.cos(an),y+d*math.sin(an)*.42-h,s_,0,7);rgb(c,((255,255,255),(170,222,255),(110,190,250))[i%3],.95);c.fill()
def A(t):
    cam=zc(t,(0,-98.6,39.0,46,34,-8),(3.3,-98.5,38.4,92,48,2));f=paint(cam,[DAY],fog=.45);c=ctx(f)
    for q in US:
        L=P(cam,q)
        if len(L)>2:path(c,L);c.set_line_width(2.4);rgb(c,WH,.4);c.stroke()
    x,y,_=cam(-98.5,38.4);hole(c,x,y,215*S(t,.1,1.5)*(1+.12*(t-1.5) if t>1.5 else 1),t,0);glow(c,'Dig down',180,W/2,340,t,-.3,2.2,OG);glow(c,'Where?',215,W/2,340,t,2.27,3.3,YL);return f,c
def china(t):
    g=G_(t,(3.3,150,34,500),(4.6,180,45,520),(6.8,183,42,530),(8.4,184,29,545),(9.95,184,27,550));f=g.draw(1.14);c=ctx(f);gfill(c,g,W1['CN'],RE,S(t,4.0,4.4));gfill(c,g,US,BL,S(t,6.2,6.6),0);u=S(t,8.2,8.8)
    if u>0:
        E_=[g(lo,0) for lo in range(int(g.lo*57.3)-90,int(g.lo*57.3)+91,3)];E_=[p for p in E_ if p[2]>0];c.save();c.new_path();c.arc(W/2,g.Y,g.R,0,7);c.clip();path(c,E_+[(W+300,g.Y-900),(-300,g.Y-900)],True);rgb(c,YL,.20*u);c.fill();c.restore();gline(c,part(E_,u),YL,11)
    x,y,_=g(100,37);lay(c,'China',110,clip(x,240,800),y+20,t,4.24,9.95,-4)
    if t>6.25:x,y,_=g(262,42);lay(c,'America',110,clip(x,260,800),y+20,t,6.3,9.95,4)
    p=g(104,35);cross(c,clip(p[0],210,800),p[1]+175,80,pop(t,5.5,.25)*(1-R(t,6.9,7.1)));glow(c,'China?',215,W/2,330,t,4.24,5.15,RE);glow(c,'Nope',215,W/2,330,t,5.5,6.9,RE);glow(c,'Same top half',150,W/2,330,t,8.42,9.95,YL);return f,c
def cutaway(t):                                        # the Earth sliced open, falling through its center
    u=S(t,12.35,17.75);k=1.0+.0*u;R_=430;cx,cy=W/2,1000;g=Globe(-98,-51.5+0,R_*1.0,yc=cy/H);f=g.draw(1.05);c=ctx(f)
    for r,a,b in((.965,(150,92,58),(120,70,44)),(.86,(214,96,40),(176,66,28)),(.55,(250,160,52),(236,120,34)),(.20,(255,236,150),(255,206,92))):
        gr=C.RadialGradient(cx-R_*r*.2,cy-R_*r*.2,0,cx,cy,R_*r);gr.add_color_stop_rgb(0,*[v/255 for v in a]);gr.add_color_stop_rgb(1,*[v/255 for v in b]);c.new_path();c.arc(cx,cy,R_*r,0,7);c.set_source(gr);c.fill()
    y0,y1=cy-R_,cy+R_;y=mix(y0,y1,u);c.set_line_cap(C.LINE_CAP_BUTT);path(c,[(cx,y0-4),(cx,y)]);c.set_line_width(58);rgb(c,(20,12,10),.95);c.stroke();[(path(c,[(cx+s_*30,y0),(cx+s_*30,y)]),c.set_line_width(5),rgb(c,(255,226,170),.8),c.stroke()) for s_ in(-1,1)]
    for i in range(7):yy=y-60-i*34;(c.new_path(),c.arc(cx+10*math.sin(i*2+t*20),yy,9-i,0,7),rgb(c,YL,.8-.1*i),c.fill()) if yy>y0 else 0
    c.new_path();c.arc(cx,y,25,0,7);rgb(c,WH,1);c.fill();c.new_path();c.arc(cx,y,17,0,7);rgb(c,BL,1);c.fill()
    dot(c,(cx,y0),1,'Kansas' if t<13.0 else None,250,-40,92)
    zz=1+.75*S(t,12.9,14.6)*(1-S(t,16.3,17.3));yy=mix(cy,y,min(1,(zz-1)/.75))
    if zz>1.001:c._s.flush();f=np.ascontiguousarray(cv2.warpAffine(f,np.float32([[zz,0,cx*(1-zz)],[0,zz,960-yy*zz+(yy-960)*(1-(zz-1)/.75)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE));f[...,3]=255;c=ctx(f)
    sy=y*zz+960-yy*zz+(yy-960)*(1-(zz-1)/.75);[lay(c,s_,100,cx+235,sy-10,t,a_,b_,0) for s_,a_,b_ in(('Mantle', 13.05, 14.0), ('Core', 14.01, 14.85), ('Center', 14.86, 15.24), ('Core', 15.25, 16.09), ('Mantle', 16.1, 16.99))];dot(c,(cx,sy),R(t,17.0,17.25)*(1 if t>17 else 0),'Other side',0,100,92,BL)
    m=int(round(7900*u/10)*10);glow(c,f'{m:,} miles',150,W/2,330,t,12.5,17.95,YL,0);return f,c
def kans(t):
    if t<12.3:
        cam=zc(t,(9.95,-98.5,38.6,70,40,5),(12.3,-98.4,38.4,190,52,-2));f=paint(cam,[DAY],fog=.45);c=ctx(f);[(path(c,P(cam,q)),c.set_line_width(2.6),rgb(c,WH,.45),c.stroke()) for q in US if len(P(cam,q))>2];Q=P(cam,pl('20'));path(c,Q,True);rgb(c,OG,.28);c.fill();gline(c,Q,OG,9,1,True);x,y,_=cam(-98.4,38.4);hole(c,x,y,240*S(t,11.2,12.1),t,11.2);glow(c,"Let's do it",185,W/2,340,t,10.3,11.55,YL);lay(c,'Kansas',130,W/2,540,t,11.6,12.3,-4);return f,c
    return cutaway(t)
def sea(t):
    g=G_(t,(17.95,82,-36,800),(20.3,80,-34,640));f=g.draw(1.16);c=ctx(f);x,y,_=g(82,-38.5);splash(c,x,y,t,18.05,1.25);dot(c,(x,y),R(t,18.8,19.0),None);glow(c,'Splash!',230,W/2,330,t,18.12,19.2,BL);glow(c,'Indian Ocean',160,W/2,330,t,19.3,20.3,BL)
    for s_,lo,la,a in(('Africa',25,-8,18.8),('Australia',128,-24,18.95)):p=g(lo,la);lay(c,s_,78,clip(p[0],170,900),p[1],t,a,20.3,-4) if p[2]>.1 else 0
    return f,c
TR=(('New York',-74,40.7,20.7,21.55),('Texas',-99.5,31.2,22.45,23.3),('California',-119.5,37,24.2,25.2))
def three(t):
    i=0 if t<22.4 else 1 if t<24.15 else 2;n,lo,la,a,b=TR[i]
    if t<b-.32:
        g=G_(t,(20.3,-90,36,900),(25.9,-104,36,980));f=g.draw(1.16);c=ctx(f);gfill(c,g,US,BL,.20,3);gfill(c,g,[pl(('36','48','06')[i])],OG,pop(t,a,.25),7);u=R(t,a+.1,b-.35);x,y,_=g(lo,la);dot(c,(x,y),pop(t,a,.22),n,0,-215,112);hole(c,x,y+4,70*u,t,a) if u>0 else 0;return f,c
    g=G_(t,(20.3,86,-34,700),(25.9,78,-35,760));f=g.draw(1.16);c=ctx(f);[dot(c,g(*anti(q[1:3])),1) for q in TR[:i]];x,y,_=g(*anti((lo,la)));splash(c,x,y,t,b-.02,1.05);dot(c,(x,y),R(t,b+.3,b+.5),n,0,84,76);glow(c,'Splash!',215,W/2,330,t,b,b+.80,BL);return f,c
def flip(t):
    if t<27.9:
        g=G_(t,(25.9,-98,40,700),(27.9,-98,44,640));f=g.draw(1.14);c=ctx(f);gfill(c,g,US,OG,1);u=S(t,27.3,27.9);glow(c,'Lower 48',185,W/2,330,t,27.3,27.9,OG);return f,c
    g=G_(t,(27.9,82,-30,560),(29.4,82,-39,860),(32.6,80,-41,940));f=g.draw(1.16);c=ctx(f);gfill(c,g,[[anti(p) for p in q] for q in US],OG,S(t,28.2,28.9));glow(c,'Other side',175,W/2,330,t,28.75,30.0,OG);glow(c,'Almost all water',130,W/2,330,t,30.05,31.75,BL);return f,c
IS=((69.5,-49.3,'Kerguelen'),(77.55,-37.83,'Amsterdam'),(77.52,-38.72,'Saint Paul'))
def spots(t):
    g=G_(t,(32.6,76,-42,1000),(35.1,75,-42,1500));f=g.draw(1.18);c=ctx(f);gfill(c,g,[[anti(p) for p in q] for q in US],OG,.45,4)
    for i,(lo,la,_) in enumerate(IS):
        x,y,_=g(lo,la);q=pop(t,33.05+.22*i,.28)
        if q>.02:
            for ww,cc in((24,RE),(11,WH)):c.new_path();c.arc(x,y+(-20 if i==1 else 20 if i==2 else 0),(78 if i==0 else 44)*q,0,7);c.set_line_width(ww*.7);rgb(c,cc,1);c.stroke()
    glow(c,'Only 3 spots',170,W/2,330,t,33.2,35.1,RE);return f,c
def colo(t):
    cam=zc(t,(35.1,-104.8,38.9,92,22,-3),(37.35,-104.9,38.7,122,22,2));f=paint(cam,[DAY,HIc],al=[1,lz(cam,95,130)],fog=.35);f0_[0]=f.copy();c=ctx(f);[(path(c,P(cam,q)),c.set_line_width(2.6),rgb(c,WH,.4),c.stroke()) for q in US if len(P(cam,q))>2];Q=P(cam,pl('08'));path(c,Q,True);rgb(c,YL,.22);c.fill();gline(c,Q,YL,9,1,True);x,y,_=cam(-105.6,39.5);lay(c,'Colorado',130,clip(x,340,740),y,t,35.4,37.4,-4)
    for lo,la,a in((-102.48,38.72,35.6),(-102.45,37.83,35.85)):x,y,_=cam(lo,la);hole(c,x,y,58*pop(t,a,.3),t,a)
    return f,c
def isl(g,t,k,hz):v=K(t,*k);q=g.view(*v);f=q.draw(t,hz=hz,lev=1.);return q,f,ctx(f)
def amst(t):
    if t<39.72:q,f,c=isl(AMi,t,((37.35,1330,1560,330,700,820,1050,560),(39.72,1130,1690,300,715,820,1150,540)),(1500,2600));lay(c,'Amsterdam',140,W/2,400,t,39.0,39.72,-3);glow(c,'Tiny islands',165,W/2,400,t,37.75,38.95,YL);lay(c,'Indian Ocean',86,W/2,560,t,37.95,39.72,-3);return f,c
    q,f,c=isl(SPi,t,((39.72,1600,1010,430,830,900,1050,560),(40.8,1540,1100,400,840,900,1100,550)),(1500,2700));lay(c,'Saint Paul',150,W/2,400,t,39.85,40.8,-3);return f,c
def mont(t):
    cam=zc(t,(40.8,-109.6,45.6,62,20,3),(42.6,-110.0,46.6,80,22,0));f=paint(cam,[DAY],fog=.35);c=ctx(f);[(path(c,P(cam,q)),c.set_line_width(2.6),rgb(c,WH,.4),c.stroke()) for q in US if len(P(cam,q))>2];Q=P(cam,pl('30'));path(c,Q,True);rgb(c,GR,.22);c.fill();gline(c,Q,GR,9,1,True);x,y,_=cam(-109.6,46.6);lay(c,'Montana',140,clip(x,330,740),y+40,t,41.0,42.6,-4);x,y,_=cam(-110.9,48.72);hole(c,x,y,64*pop(t,41.4,.3),t,41.4);return f,c
def kerg(t):
    q,f,c=isl(KEi,t,((42.6,1250,2120,560,1000,1000,1050,420),(45.98,1000,1700,330,900,1000,1150,480)),(1100,2300)) if t<45.98 else isl(KEi,t,((45.98,250,1500,420,1000,900,1050,440),(48.2,520,1330,290,1050,900,1150,470)),(1100,2300));rn=np.random.default_rng(2)
    for i in range(70):u=(rn.random()+t*(.5+.5*rn.random()))%1.2-.1;y=rn.random()*H;L_=60+90*rn.random();path(c,[(u*W,y),(u*W+L_,y-7)]);c.set_line_width(2.5);rgb(c,WH,.30*S(t,44.1,44.6));c.stroke()
    lay(c,'Kerguelen',165,W/2,400,t,43.0,44.1,-3);glow(c,'Cold + windy',165,W/2,400,t,44.2,45.7,BL);glow(c,'Scientists only',145,W/2,400,t,46.1,48.2,YL);return f,c
def haw(t):
    if t<49.75:g=G_(t,(48.2,-157,20,1000),(49.75,-157,20,1700));f=g.draw(1.18);c=ctx(f);x,y,_=g(-155.6,19.8);hole(c,x,y,70*S(t,48.9,49.5),t,48.9);lay(c,'Hawaii',170,W/2,400,t,48.6,49.75,-4);return f,c
    g=G_(t,(49.75,24,-14,620),(51.5,23,-10,700));f=g.draw(1.16);c=ctx(f);gfill(c,g,W1['BW'],OG,1);dot(c,g(22.5,-20.5),pop(t,50.0,.25));glow(c,'Africa',225,W/2,330,t,50.35,51.5,OG);return f,c
def fin(t):
    if t<53.45:g=G_(t,(51.5,112,26,640),(53.45,108,34,860));f=g.draw(1.16);c=ctx(f);gfill(c,g,W1['CN'],RE,1);x,y,_=g(103,35);lay(c,'China',165,x,y,t,51.55,53.45,-4);glow(c,'Really want it?',145,W/2,330,t,52.,53.45,RE);return f,c
    g=G_(t,(53.45,-76,-22,640),(54.95,-66,-33,820),(57.35,-63.8,-38,1500));f=g.draw(1.16);c=ctx(f);gfill(c,g,W1['AR'],YL,S(t,53.55,53.95));x,y,_=g(-63.6,-38.5);hole(c,x,y,95*S(t,54.05,54.75)*(1+.9*S(t,55.05,57.2)),t,54.05);glow(c,'Argentina',190,W/2,330,t,54.65,99,BL);return f,c
CUT=[3.3,9.95,12.3,17.95,20.3,25.9,32.6,35.1,37.35,40.8,42.6,48.2,51.5]+[45.98,21.23,22.4,22.98,24.15,24.88,27.9,39.72,49.75,53.45];CUT.sort()
_S=[(3.3,A),(9.95,china),(17.95,kans),(20.3,sea),(25.9,three),(32.6,flip),(35.1,spots),(37.35,colo),(40.8,amst),(42.6,mont),(48.2,kerg),(51.5,haw),(99,fin)]
SCN=[next(f for b,f in _S if (([0]+CUT)[i]+1e-3)<b) for i in range(len(CUT)+1)]
