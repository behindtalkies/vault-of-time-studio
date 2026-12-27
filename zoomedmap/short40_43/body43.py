exec(open('/home/claude/t3dw.py').read());exec(open('/home/claude/lib36.py').read());exec(open('/home/claude/v39/plane.py').read())
NZ=np.load('/home/claude/v43/Z.npy');NT=cv2.imread('/home/claude/v43/T.png');SK_=dict(haze=(206,176,140),sky=((150,92,40),(222,196,160)));NI=P3(NZ,NT,.15,np.ones_like(NZ),**SK_)
KW=Lay('/home/claude/v43/kw.png',-159.2-(1254/2+900)/364.0889,math.degrees(2*math.atan(math.exp(math.radians(my(21.9)+(627/2+900)/364.0889)))-math.pi/2),728.1778,260);TL=Lay('/home/claude/v43/T.png',-180+(115008-1250)/2097152*360,math.degrees(2*math.atan(math.exp(math.radians(180-(916834-900)/2097152*360)))-math.pi/2),2097152/360,300);WO=Lay('/home/claude/v38/wor.png',-179,83,11,0)
_mf=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2
n3=lambda lo,la:((lo+180)/360*2097152-115008+1250,_mf(la)*2097152-916834+900)
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[KW],al=[1],bg=(122,66,20),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
def isl(t,k,hz=(2000,3300),night=0):
    q=NI.view(*K(t,*k));f=q.draw(t,hz=hz,lev=0.)
    if night>0:a=f[...,:3].astype(np.float32);g=a.mean(2,keepdims=True);f[...,:3]=(a*(1-night)+(g*np.float32([.62,.36,.22])+np.float32([16,6,2]))*night).astype(np.uint8)
    return q,f,ctx(f)
def at3(q,lo,la,up=0):p=q(*n3(lo,la),up);return p
PUU,NAN,CRS=(-160.155,21.902),(-160.085,21.983),(-160.165,21.913)
def rr_(c,x,y,w,h,r):c.new_path();c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.arc(x+w-r,y+r,r,1.5*math.pi,0);c.arc(x+w-r,y+h-r,r,0,.5*math.pi);c.arc(x+r,y+h-r,r,.5*math.pi,math.pi);c.close_path()
def cross(c,x,y,r,q):
    if q<=.02:return
    c.set_line_cap(C.LINE_CAP_ROUND)
    for ww,cc in((r*.36,WH),(r*.24,RE)):
        for s_ in(1,-1):path(c,[(x-r*q,y-s_*r*q),(x+r*q,y+s_*r*q)]);c.set_line_width(ww*q);rgb(c,cc,1);c.stroke()
def SC(fn):                                             # small helper: draw fn at x,y with size q
    def g(c,x,y,q,*a):
        if q<=.02:return
        c.save();c.translate(x,y);c.scale(q,q);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);fn(c,*a);c.restore()
    return g
def sh(c,w):c.save();c.scale(1,.2);c.new_path();c.arc(0,20,w,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill()
@SC
def lock(c,op=0):
    sh(c,150);c.save();c.translate(0,-150);c.new_path();c.arc(0,-60*op-20,74,math.pi,0);c.line_to(74,40);c.move_to(-74,-60*op-20);c.line_to(-74,40-70*op)
    for w,cc in((52,WH),(36,(150,160,176))):c.set_line_width(w);rgb(c,cc,1);c.stroke_preserve()
    c.new_path();c.restore();rr_(c,-128,-130,256,190,30);rgb(c,(255,186,40),1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,-52,24,0,7);rgb(c,(70,44,10),1);c.fill();path(c,[(0,-44),(0,6)]);c.set_line_width(20);rgb(c,(70,44,10),1);c.stroke()
@SC
def crown(c):
    path(c,[(-130,40),(-150,-90),(-74,-20),(0,-130),(74,-20),(150,-90),(130,40)],True);rgb(c,(255,200,50),1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();c.rectangle(-130,40,260,44);rgb(c,(236,160,30),1);c.fill_preserve();rgb(c,WH,1);c.stroke()
    for x,y,cc in((-150,-96,RE),(0,-138,BL),(150,-96,RE),(-66,62,WH),(0,62,RE),(66,62,WH)):c.new_path();c.arc(x,y,17,0,7);rgb(c,cc,1);c.fill()
def coin(c,x,y,q):
    if q<=.02:return
    for dy,cc in((14*q,(176,116,20)),(0,(255,204,60))):c.save();c.translate(x,y+dy);c.scale(1,.42);c.new_path();c.arc(0,0,74*q,0,7);c.restore();rgb(c,cc,1);c.fill_preserve();c.set_line_width(4);rgb(c,(120,76,10),1);c.stroke()
    c.save();c.translate(x,y);c.scale(1,.42);c.new_path();c.arc(0,0,48*q,0,7);c.restore();c.set_line_width(5);rgb(c,(214,150,30),1);c.stroke()
def coins(c,x,y,t,a):
    i=0
    for col,(dx,dy,n) in enumerate(((-170,-40,6),(170,-40,7),(0,-70,10),(-90,40,5),(95,46,4))):
        for k in range(n):
            u=R(t,a+.04*i,a+.04*i+.16);i+=1
            if u>0:coin(c,x+dx,y+dy-k*24-260*(1-u)**2,1.0*u**.3)
@SC
def hotel(c,h=1.,col=(236,238,244)):
    sh(c,130);n=7;H_=n*62*h;c.rectangle(-104,-H_,208,H_);rgb(c,col,1);c.fill_preserve();c.set_line_width(7);rgb(c,(80,96,124),1);c.stroke()
    for r_ in range(int(H_//62)):
        for k in range(4):c.rectangle(-88+k*47,-H_+16+r_*62,32,34);rgb(c,((90,170,220),(255,220,120))[(r_*3+k)%4==0],1);c.fill()
    c.rectangle(-28,-44,56,44);rgb(c,(60,76,104),1);c.fill()
@SC
def store(c):
    sh(c,170);c.rectangle(-150,-190,300,190);rgb(c,(240,226,200),1);c.fill_preserve();c.set_line_width(7);rgb(c,(96,72,52),1);c.stroke()
    for k in range(6):path(c,[(-166+k*55.4,-190),(-166+(k+1)*55.4,-190),(-166+(k+1)*55.4,-120),(-166+k*55.4,-120)],True);rgb(c,(230,60,54) if k%2 else WH,1);c.fill()
    c.rectangle(-120,-104,110,74);rgb(c,(120,196,226),1);c.fill();c.rectangle(34,-104,70,104);rgb(c,(110,70,44),1);c.fill();rr_(c,-90,-256,180,56,12);rgb(c,(40,84,150),1);c.fill();su,w,h=text('STORE',40,WH,XB)[:3];c.set_source_surface(su,-w/2,-228-h/2);c.paint()
@SC
def roadi(c):
    path(c,[(-60,-250),(60,-250),(190,20),(-190,20)],True);rgb(c,(70,74,84),1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();[(path(c,[(-6-3*k,-226+k*62),(6+3*k,-226+k*62),(9+3*k,-190+k*62),(-9-3*k,-190+k*62)],True),rgb(c,(255,214,70),1),c.fill()) for k in range(4)]
@SC
def hut(c,lit=0):
    sh(c,120);c.rectangle(-90,-80,180,80);rgb(c,(214,186,140),1);c.fill_preserve();c.set_line_width(6);rgb(c,(90,62,40),1);c.stroke();path(c,[(-122,-72),(0,-160),(122,-72)],True);rgb(c,(150,104,60),1);c.fill_preserve();c.stroke();c.rectangle(-20,-58,40,58);rgb(c,(255,214,110) if lit else (90,62,40),1);c.fill();[(c.rectangle(x,-56,32,26),rgb(c,(255,214,110) if lit else (110,140,150),1),c.fill()) for x in(-70,40)]
@SC
def palm(c,t=0):
    sh(c,70);T=(36,-300)
    for w_,cc in((32,(96,64,38)),(20,(150,106,66))):c.new_path();c.move_to(0,0);c.curve_to(-16,-110,0,-220,*T);c.set_line_width(w_);rgb(c,cc,1);c.stroke()
    for i,a in enumerate((-2.95,-2.4,-1.9,-1.3,-.8,-.25,.12,3.2)):
        L=170;ex,ey=T[0]+L*math.cos(a),T[1]+L*math.sin(a)*.75+56+5*math.sin(t*2+i);mx,my_=T[0]+L*.55*math.cos(a),T[1]+L*.62*math.sin(a)-34;nx,ny=(ey-T[1]),-(ex-T[0]);d=math.hypot(nx,ny);nx,ny=nx/d*24,ny/d*24;c.new_path();c.move_to(*T);c.curve_to(mx+nx,my_+ny,mx+nx,my_+ny,ex,ey);c.curve_to(mx-nx,my_-ny,mx-nx,my_-ny,*T);c.close_path();rgb(c,((34,118,52),(56,150,66),(28,98,46))[i%3],1);c.fill()
@SC
def person(c,col=(60,130,220),hair=(40,28,24),arms=0,skirt=0):
    sh(c,60);c.set_line_width(26);rgb(c,(52,48,62) if not skirt else (176,120,84),1);[(path(c,[(x,-86),(x*1.1,-6)]),c.stroke()) for x in(-18,18)]
    if skirt:path(c,[(-30,-150),(30,-150),(56,-52),(-56,-52)],True);rgb(c,col,1);c.fill()
    rr_(c,-42,-204,84,124,26);rgb(c,col,1);c.fill()
    for s_ in(-1,1):path(c,[(s_*38,-184),(s_*(62 if not arms else 74),-140 if not arms else -196),(s_*(58 if not arms else 62),-96 if not arms else -262)]);c.set_line_width(20);rgb(c,(176,120,84),1);c.stroke()
    c.new_path();c.arc(0,-244,36,0,7);rgb(c,(188,130,92),1);c.fill();c.new_path();c.arc(0,-252,38,math.pi*.98,math.pi*2.02);c.close_path();rgb(c,hair,1);c.fill()
@SC
def radio(c,t=0,on=1):
    sh(c,190);rr_(c,-170,-220,340,220,34);rgb(c,(142,88,48),1);c.fill_preserve();c.set_line_width(9);rgb(c,(236,206,160),1);c.stroke();c.new_path();c.arc(-74,-112,66,0,7);rgb(c,(70,42,24),1);c.fill()
    for r in(20,38,54):c.new_path();c.arc(-74,-112,r,0,7);c.set_line_width(5);rgb(c,(206,160,104),1);c.stroke()
    rr_(c,20,-186,126,66,10);rgb(c,(255,232,160),1);c.fill();x=40+40*(1+math.sin(t*2))*.9;path(c,[(x,-180),(x,-126)]);c.set_line_width(6);rgb(c,RE,1);c.stroke();[(c.new_path(),c.arc(a,-62,23,0,7),rgb(c,(240,206,150),1),c.fill()) for a in(52,114)];path(c,[(130,-220),(176,-360)]);c.set_line_width(9);rgb(c,(200,206,216),1);c.stroke()
    for k in range(3):u=(t*.9+k/3)%1;c.new_path();c.arc(176,-360,30+150*u,-1.1,.5);c.set_line_width(11);rgb(c,(255,214,90),on*(1-u));c.stroke();c.new_path();c.arc(176,-360,30+150*u,math.pi-.5,math.pi+1.1);c.stroke()
@SC
def heli(c,t=0):
    c.save();c.translate(0,170);sh(c,130);c.restore();path(c,[(60,-6),(230,-40),(232,-20),(60,30)],True);rgb(c,(220,60,48),1);c.fill();path(c,[(214,-70),(240,-70),(236,-10),(222,-10)],True);c.fill();a=t*30;path(c,[(228-34*math.cos(a),-30-34*math.sin(a)),(228+34*math.cos(a),-30+34*math.sin(a))]);c.set_line_width(7);rgb(c,(60,64,76),1);c.stroke()
    c.save();c.scale(1,.72);c.new_path();c.arc(0,0,104,0,7);c.restore();rgb(c,(236,70,54),1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke();c.new_path();c.move_to(-98,0);c.curve_to(-90,-60,-40,-74,-4,-72);c.line_to(-4,4);c.close_path();rgb(c,(110,190,224),1);c.fill();c.rectangle(14,-46,46,44);c.fill()
    path(c,[(0,-74),(0,-104)]);c.set_line_width(12);rgb(c,(60,64,76),1);c.stroke();w=230*abs(math.cos(t*22))+30;path(c,[(-w,-106),(w,-106)]);c.set_line_width(10);rgb(c,(60,64,76),.85);c.stroke();path(c,[(-90,96),(90,96)]);c.set_line_width(10);c.stroke();[(path(c,[(x,66),(x*1.2,96)]),c.stroke()) for x in(-46,46)]
@SC
def robe(c):
    sh(c,96);path(c,[(-46,-206),(46,-206),(92,0),(-92,0)],True);rgb(c,(150,28,44),1);c.fill_preserve();c.set_line_width(6);rgb(c,(255,206,80),1);c.stroke();path(c,[(-16,-206),(16,-206),(26,0),(-26,0)],True);rgb(c,(246,240,226),1);c.fill();path(c,[(-26,-120),(26,-120)]);c.set_line_width(14);rgb(c,(255,206,80),1);c.stroke()
    for s_ in(-1,1):path(c,[(s_*44,-186),(s_*78,-120),(s_*66,-70)]);c.set_line_width(34);rgb(c,(126,20,36),1);c.stroke();c.new_path();c.arc(s_*64,-58,13,0,7);rgb(c,(176,120,84),1);c.fill()
    path(c,[(-52,-204),(0,-184),(52,-204)]);c.set_line_width(20);rgb(c,(250,246,238),1);c.stroke();c.new_path();c.arc(0,-244,36,0,7);rgb(c,(188,130,92),1);c.fill();c.new_path();c.arc(0,-252,38,math.pi*.98,math.pi*2.02);c.close_path();rgb(c,(40,28,24),1);c.fill()
@SC
def zero(c,t=0,fly=1):                                  # 1940s propeller plane from above, nose to the right
    def body(dx=0,dy=0):path(c,[(70+dx,-10+dy),(74+dx,0+dy),(70+dx,10+dy),(34+dx,15+dy),(20+dx,96+dy),(-6+dx,96+dy),(-10+dx,15+dy),(-72+dx,6+dy),(-80+dx,34+dy),(-96+dx,34+dy),(-94+dx,0+dy),(-96+dx,-34+dy),(-80+dx,-34+dy),(-72+dx,-6+dy),(-10+dx,-15+dy),(-6+dx,-96+dy),(20+dx,-96+dy),(34+dx,-15+dy)],True)
    body(14,20);rgb(c,(0,0,0),.35);c.fill();body();rgb(c,(200,206,196),1);c.fill_preserve();c.set_line_width(5);rgb(c,(44,54,50),1);c.stroke();rr_(c,-14,-8,40,16,8);rgb(c,(60,96,116),1);c.fill();c.rectangle(52,-11,18,22);rgb(c,(50,54,60),1);c.fill();a=t*40;w=44*(abs(math.cos(a)) if fly else .9)+8;path(c,[(80,-w),(80,w)]);c.set_line_width(6);rgb(c,(70,74,80),.9);c.stroke()
def king(c,x,y,q):robe(c,x,y,q);crown(c,x,y-306*q,.30*q)
@SC
def sign(c):
    sh(c,150);c.rectangle(-14,-200,28,206);rgb(c,(110,74,44),1);c.fill();rr_(c,-250,-330,500,190,18);rgb(c,(150,102,60),1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke()
    for s_,yy in(('PRIVATE',-262),('ISLAND',-190)):su,w,h=text(s_,74,WH,XB)[:3];c.set_source_surface(su,-w/2,yy-h/2-8);c.paint()
def bubble(c,x,y,q,s1,s2):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);rr_(c,-330,-150,660,230,50);rgb(c,(24,66,130),1);c.fill();path(c,[(-40,70),(60,70),(-10,170)],True);c.fill()
    for s_,z,yy,cc in((s1,82,-66,WH),(s2,54,24,(255,220,110))):su,w,h=text(s_,z,cc,XB)[:3];k=min(1,600/w);c.save();c.translate(0,yy);c.scale(k,k);c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore()
    c.restore()
def smoke(c,x,y,t,al,q=1.):
    r=np.random.default_rng(7)
    for i in range(18):u=(t*.45+r.random())%1;d=(r.random()-.5)*70*u;c.new_path();c.arc(x+(d+50*u)*q,y-260*u*q,(16+46*u)*q,0,7);v=70+90*u;rgb(c,(v,v,v+6),.55*al*(1-u)*min(1,u*8));c.fill()
def A(t):
    if t<2.2 or 5.55<=t<7.62:
        if t<2.2:q,f,c=isl(t,((0,900,3150,520,1820,1830,1500,270),(2.2,1180,3420,900,1860,1860,1500,250)))
        else:q,f,c=isl(t,((5.55,3150,2900,820,1880,1840,1500,250),(7.62,2900,3150,900,1880,1850,1500,230)))
        x,y,_=at3(q,-160.15,21.90,0);lay(c,'Niihau',170,clip(x,320,760),y-250 if t<3 else 1480,t,.35 if t<3 else 5.6,2.2 if t<3 else 7.7,-4)
        if t>5:
            sign(c,W/2,1130,1.35*pop(t,5.75,.35))
            glow(c,'One family',180,W/2,300,t,5.9,7.62,YL)
        return f,c
    cam=zc(t,(2.2,-159.0,21.75,285,22,-3),(4.2,-159.05,21.75,300,18,0),(5.55,-159.75,21.85,520,20,2));f=pm(cam);c=ctx(f)
    for n_,lo,la,a,dy in(('Oahu',-157.95,21.45,2.45,-100),('Kauai',-159.5,22.05,2.6,-110),('Niihau',-160.15,21.9,2.75,140)):x,y,_=cam(lo,la);lay(c,n_,92 if n_!='Niihau' else 112,clip(x,230,860),y+dy,t,a,99,-3)
    x,y,_=cam(-160.15,21.9);nosign(c,x,y-6,96*pop(t,4.55,.3));glow(c,"Can't just visit",150,W/2,330,t,4.4,5.55,RE);return f,c
MAN=[(-74.019,40.702),(-74.016,40.712),(-74.012,40.727),(-74.010,40.742),(-74.008,40.752),(-74.000,40.764),(-73.990,40.777),(-73.978,40.793),(-73.965,40.812),(-73.955,40.828),(-73.946,40.846),(-73.935,40.862),(-73.927,40.877),(-73.915,40.876),(-73.911,40.870),(-73.922,40.856),(-73.932,40.842),(-73.935,40.830),(-73.934,40.812),(-73.929,40.800),(-73.938,40.788),(-73.944,40.778),(-73.952,40.764),(-73.962,40.752),(-73.972,40.742),(-73.974,40.728),(-73.977,40.711),(-73.996,40.707),(-74.007,40.701)]
def manh(q,cx,cy,rot,h=0):
    k=math.cos(math.radians(40.79))/math.cos(math.radians(21.9));o=[];r=math.radians(rot)
    for lo,la in MAN:
        X=(lo+73.968)/360*2097152*k;Y=(_mf(la)-_mf(40.79))*2097152*k;o.append(q(cx+X*math.cos(r)-Y*math.sin(r),cy+X*math.sin(r)+Y*math.cos(r),h,40))
    return [p for p in o if p]
def deal(t):
    q,f,c=isl(t,((7.62,1500,3500,1150,1870,1840,1500,230),(13.2,1650,3420,1250,1880,1850,1500,220),(16.84,1700,3380,1300,1880,1850,1500,215)))
    if t<13.3:
        king(c,W/2-(0 if t<11.2 else 250*S(t,11.0,11.3)),1240 if t<11.2 else 1240,2.2*pop(t,9.15,.35));coins(c,W/2+150,1330,t,11.3);year(c,'1864',330,t,7.75,9.35);glow(c,'Sold for gold',160,W/2,300,t,10.1,11.25,YL);glow(c,'$10,000',210,W/2,300,t,11.35,13.2,YL)
    else:
        cam=zc(t,(13.25,-160.148,21.893,5200,20,-4),(16.84,-160.148,21.893,5700,8,2));f=paint(cam,[TL],bg=(112,62,14),fog=.2);c=ctx(f)
        for i,(dx,dy,a) in enumerate(((-.030,-.004,14.7),(.004,.000,15.0),(.038,.004,15.3))):
            k=pop(t,a,.3);kk=math.cos(math.radians(40.79))/math.cos(math.radians(21.9));cy_=my(40.79)
            if k>.02:Q=[cam(-160.148+dx+(lo+73.968)*kk*k,math.degrees(2*math.atan(math.exp(math.radians(my(21.893+dy)+(my(la)-cy_)*kk*k)))-math.pi/2)) for lo,la in MAN];path(c,Q,True);rgb(c,((255,190,40),(255,110,60),(60,170,255))[i],.62*min(1,k));c.fill_preserve();c.set_line_width(7);rgb(c,WH,min(1,k));c.stroke()
        lay(c,'Niihau',130,W/2,1560,t,13.4,99,-3);glow(c,'3 Manhattans',165,W/2,300,t,14.75,16.84,YL)
    return f,c
def prom(t):
    q,f,c=isl(t,((16.84,2900,3000,900,1870,1840,1500,230),(20,2500,3300,950,1880,1850,1500,220),(23.93,2150,3480,1050,1880,1850,1500,220)))
    king(c,W/2,1130,1.7*pop(t,17.0,.35)*(1-S(t,20.05,20.3)));glow(c,'A promise',185,W/2,300,t,17.7,20.1,YL)
    if t<20.4:
        for i,x in enumerate((300,450,630,780)):person(c,x,1500-(i%2)*30,.95*pop(t,18.6+.12*i,.3)*(1-S(t,20.05,20.3)),((230,90,70),(60,130,220),(240,170,50),(70,160,100))[i],(40,28,24),0,i%2)
    year(c,'1915',430,t,20.35,21.75);k=pop(t,21.5,.3);op=1-S(t,21.85,22.1);lock(c,W/2,1080,1.75*k,op);glow(c,'Closed',210,W/2,330,t,21.8,23.93,RE);return f,c
def hot(t):
    if t<26.85:
        cam=zc(t,(23.93,-157.95,21.40,1500,48,-6),(26.85,-157.93,21.40,1750,52,4));f=pm(cam,.5);c=ctx(f);r=np.random.default_rng(6);B_=[]
        for i in range(30):u=i/29;lo,la=mix(-158.08,-157.74,u)+(r.random()-.5)*.03,21.33-.02*math.sin(u*3)+ (r.random())*.10-.03*u;B_.append((la,lo,r.random(),i))
        for la,lo,z,i in sorted(B_,reverse=True):x,y,w=cam(lo,la);hotel(c,x,y,(.36+.24*z)*w*pop(t,24.3+.06*i,.3),.7+.6*z,((236,238,244),(250,222,196),(206,226,240))[i%3])
        glow(c,'Hotels',210,W/2,300,t,25.6,26.85,YL);x,y,_=cam(-157.95,21.27);lay(c,'Oahu',130,x,min(1620,y+110),t,24.1,99,-3);return f,c
    if t<28.75:
        q,f,c=isl(t,((26.85,1150,3250,620,1840,1850,1500,250),(28.75,1000,3000,600,1830,1840,1500,250)));glow(c,'Same as before',145,W/2,300,t,27.1,28.75,GR);x,y,_=at3(q,-160.15,21.90);lay(c,'Niihau',150,clip(x,320,760),y-220,t,26.9,99,-3);return f,c
    q,f,c=isl(t,((28.75,1300,3050,420,1700,2000,1500,270),(32.65,1480,3080,430,1760,2000,1500,270)),(1500,2600));a=28.85 if t<30.35 else 30.4 if t<31.55 else 31.6;k=pop(t,a,.3);fn=(roadi,hotel,store)[(t>=30.35)+(t>=31.55)];fn(c,W/2,1230,(1.75,1.35,1.75)[(t>=30.35)+(t>=31.55)]*k);cross(c,W/2,1010,200,pop(t,a+(.38,.38,.38)[(t>=30.35)+(t>=31.55)],.25))
    glow(c,('No paved roads','No hotels','No stores')[(t>=30.35)+(t>=31.55)],150,W/2,330,t,a,(30.35,31.55,32.65)[(t>=30.35)+(t>=31.55)],RE);return f,c
def scene(q,c,t,lit=0,y=1500):
    palm(c,120,y-10,1.05,t);palm(c,980,y+10,1.15,t+1);hut(c,250,y,1.25,lit);hut(c,850,y+20,1.3,lit);hut(c,560,y-60,1.0,lit)
def talk(t):
    q,f,c=isl(t,((32.65,1150,2250,170,1700,1800,1500,600),(35.1,1180,2270,180,1700,1800,1500,590)),(1400,2400));path(c,[(-20,1420),(W+20,1400),(W+20,H+20),(-20,H+20)],True);rgb(c,(120,150,72),1);c.fill();scene(q,c,t,0,1520);person(c,430,1760,1.35*pop(t,32.8,.3),(230,90,70),(40,28,24),0,1);person(c,660,1770,1.4*pop(t,32.9,.3),(60,130,220));bubble(c,560,1180,pop(t,33.3,.35),'Aloha kakahiaka','"Good morning"');glow(c,'Hawaiian at home',135,W/2,330,t,33.5,35.1,YL);return f,c
def war(t):
    if t<39.85:
        cam=zc(t,(35.1,-159.6,22.0,215,24,-3),(37.5,-159.9,21.95,420,22,0),(39.85,-160.1,21.95,1500,26,2));f=pm(cam,.3,.12);c=ctx(f);year(c,'1941',430,t,36.5,38.3);x,y,w=cam(-160.15,21.9);k=pop(t,37.0,.3)*(1-S(t,38.9,39.3))
        if k>.02:c.new_path();c.arc(x,y,(74+8*math.sin(t*6))*k,0,7);c.set_line_width(12);rgb(c,RE,1);c.stroke()
        lay(c,'Niihau',110,clip(x,260,820),y+(150 if t<39 else 330),t,35.4,99,-3);glow(c,'Nobody here?',155,W/2,330,t,38.6,39.85,RE);return f,c
    if t<43.55:
        A_,B_=(-157.95,21.36),(-160.12,21.93);u=S(t,41.7,43.3)*.98;cam=zc(t,(39.85,-158.0,21.45,900,30,4),(41.3,-158.15,21.46,720,28,2),(42.1,-159.0,21.5,440,24,0),(43.55,-159.12,21.6,455,24,-1));f=pm(cam,.35,.18);c=ctx(f);x,y,_=cam(*A_)
        for i,(dx,dy) in enumerate(((-30,10),(34,-14),(4,26))):smoke(c,x+dx,y+dy,t+i,S(t,40.5,40.9),.8)
        for i in range(3):
            v=(t-40.55-.35*i)/.7
            if 0<v<1:c.new_path();c.arc(x+(-40,44,0)[i],y+(6,-10,26)[i],20+110*v,0,7);c.set_line_width(16*(1-v)+1);rgb(c,(255,170,60),1-v);c.stroke()
        dot(c,(x,y),pop(t,40.1,.3),'Pearl Harbor',-20,120,96);L=[(mix(A_[0],B_[0],k/40),mix(A_[1],B_[1],k/40)+.10*math.sin(k/40*math.pi)) for k in range(41)];Q=[p[:2] for p in P(cam,L)]
        if t>41.6:
            Pp=part(Q,u);dash(c,Pp,7,.9);
            if len(Pp)>1:a,b=Pp[-2],Pp[-1];an=math.atan2(Q[-1][1]-b[1],Q[-1][0]-b[0]) if u<.95 else math.atan2(b[1]-Q[-4][1],b[0]-Q[-4][0]);smoke(c,b[0],b[1],t,S(t,41.8,42.2),.7);(c.save(),c.translate(b[0],b[1]),c.rotate(an+.06*math.sin(t*20)),zero(c,0,0,1.1,t),c.restore())
        x,y,_=cam(-160.16,21.9);lay(c,'Niihau',110,clip(x,190,800),y+130,t,42.0,99,-3);glow(c,'Attack',200,W/2,330,t,40.35,41.75,RE);glow(c,'One pilot',170,W/2,330,t,41.9,43.55,WH);return f,c
    n=S(t,47.7,48.4);q,f,c=isl(t,((43.55,1150,2250,170,1700,1800,1500,600),(47.9,1200,2290,185,1700,1800,1500,590),(55.52,1240,2310,190,1700,1800,1500,590)),(1400,2400),n)
    m=lambda col:tuple(int(mix(v,v*w+u,n)) for v,w,u in zip(col,(.20,.28,.42),(6,10,26)));path(c,[(-20,1420),(W+20,1400),(W+20,H+20),(-20,H+20)],True);rgb(c,m((120,150,72)),1);c.fill()
    if n>0:
        for x,y,z,w in RD[:60]:c.new_path();c.arc(x*W,y*560,1.5+2.5*z,0,7);rgb(c,WH,n*(.4+.6*w));c.fill()
    scene(q,c,t,n>.5,1520)
    if n>0:g=C.LinearGradient(0,700,0,1500);g.add_color_stop_rgba(0,.02,.05,.16,0);g.add_color_stop_rgba(1,.02,.05,.16,.42*n);c.set_source(g);c.rectangle(-9,700,W+18,H);c.fill()
    if t<50.8:
        al=1-S(t,48.3,48.6)
        if al>0:
            c.push_group();c.save();c.translate(250,1700);c.rotate(.32);c.rotate(.2);zero(c,0,0,1.5,0,0);c.restore();smoke(c,250,1660,t,1,1.1);k=pop(t,43.9,.3);person(c,560,1790,1.45*k,(110,104,84),(66,56,40));person(c,740,1790,1.45*pop(t,44.4,.3),(230,90,70),(40,28,24),0,1);person(c,890,1780,1.40*pop(t,44.5,.3),(60,130,220))
            b=pop(t,45.0,.3)
            if b>.02:c.save();c.translate(650,1560);c.scale(b,b);c.new_path();c.arc(0,0,58,0,math.pi);c.close_path();rgb(c,(150,96,52),1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke();[(c.new_path(),c.arc(x,-8,22,0,7),rgb(c,cc,1),c.fill()) for x,cc in((-30,(250,200,60)),(4,(240,120,50)),(34,(120,190,70)))];c.restore()
            c.pop_group_to_source();c.paint_with_alpha(al)
        radio(c,W/2,1730,1.45*pop(t,49.1,.35),t);glow(c,'Crash landing',155,W/2,330,t,43.55,44.6,RE);glow(c,'They fed him',165,W/2,330,t,44.7,45.8,GR);glow(c,"They didn't know",145,W/2,330,t,45.95,47.8,YL);glow(c,'That night',175,W/2,330,t,48.0,49.1,(120,160,255));glow(c,'The news',185,W/2,330,t,49.45,50.8,YL);return f,c
    k=S(t,53.6,54.5);x0=mix(560,600,k);[person(c,x,1720-(i%2)*24,1.2*pop(t,51.4+.1*i,.3),cc,(40,28,24),1 if t<53.9 else 0,i%2) for i,(x,cc) in enumerate(((160,(240,170,50)),(300,(70,160,100))))];person(c,mix(500,440,k),1800,1.5*pop(t,51.0,.3)*(1-S(t,54.55,54.9)),(110,104,84),(66,56,40),1 if t>54 else 0);a=pop(t,52.85,.3);person(c,mix(850,720,k),1810,1.55*a,(60,130,220));person(c,mix(985,885,k),1800,1.5*pop(t,53.2,.3),(230,90,70),(40,28,24),0,1)
    glow(c,'Hostages',185,W/2,330,t,51.5,52.75,RE);glow(c,'Two fought back',145,W/2,330,t,53.3,54.6,YL);glow(c,'Stopped',195,W/2,330,t,54.65,55.52,GR);return f,c
def now(t):
    if t<58.5:
        q,f,c=isl(t,((55.52,2950,3050,900,1880,1840,1500,230),(58.5,2650,3300,950,1880,1850,1500,220)));glow(c,'Today',190,W/2,300,t,55.6,56.7,WH);n=int(84*S(t,56.75,58.0))
        for i in range(n):person(c,W/2+(i%14-6.5)*70,820+(i//14)*128,.40,((230,90,70),(60,130,220),(240,170,50),(70,160,100))[(i*7+i//14)%4],(40,28,24),0,(i//3)%2)
        glow(c,'Under 100 people',128,W/2,300,t,56.95,58.5,YL);return f,c
    if t<61.05:
        q,f,c=isl(t,((58.5,1500,820,420,2080,1500,1500,300),(61.05,1620,900,380,2090,1480,1500,300)),(1700,2900));a,b=q(*n3(*NAN),60),q(*n3(-159.99,21.99),700)
        p=q(*n3(-160.075,21.985),30);u=S(t,58.6,60.6);x1,y1=(clip(p[0],250,830),clip(p[1],760,1350)) if p else (W/2,1100);heli(c,mix(1150,x1,u),mix(560,y1-150,u),1.45,t);glow(c,'Paid helicopter trip',118,W/2,300,t,58.75,60.1,WH);glow(c,'Empty beach',160,W/2,300,t,60.2,61.05,YL);return f,c
    q,f,c=isl(t,((61.05,900,2600,420,1830,1830,1500,270),(63.6,820,3150,820,1840,1840,1500,250),(66.2,860,3260,880,1850,1845,1500,250)));p=at3(q,*PUU);k=pop(t,61.7,.35)
    if p:
        for i,(dx,dy) in enumerate(((-46,-10),(40,-16),(-4,16))):hut(c,p[0]+dx*1.5,p[1]+dy*1.5,.62*k)
        lay(c,'The village',88,clip(p[0],260,800),p[1]+120,t,61.75,99,-3)
    lock(c,W/2+300,900,.75*pop(t,62.4,.3),1-S(t,62.6,62.9));glow(c,'Invite only',175,W/2,300,t,62.75,99,YL);return f,c
CUT=[2.2,5.55,7.62,13.25,16.84,23.93,26.85,28.75,30.35,31.55,32.65,35.1,39.85,43.55,50.8,55.52,58.5,61.05]
SCN=[A,A,A,deal,deal,prom,hot,hot,hot,hot,hot,talk,war,war,war,war,now,now,now]
