# Shorts 52 to 55: map layers, new drawings
exec(open('/home/claude/lib44.py').read())
exec(take(49,'raft'));exec(take(45,'board'));exec(take(51,'court','pin','tree_','ln'));exec(take(42,'wind_'))
WO=Lay('/home/claude/v38/wor.png',-179,83,11,0);WD_=Lay('/home/claude/v39/wide.png',-150,72,16,120);DAY=Lay('/home/claude/v31/day.png',-136,56,70,150)
_mf='/home/claude/s52/m/meta.json';MT={h['n']:h for h in json.load(open(_mf))} if os.path.exists(_mf) else {}
LY=[(WO,0,0),(WD_,12,18),(DAY,16,26)]
def addm(n,fe=180,sig=None,land=None,gain=.95,lo=None,ref=None,g=1.,s=1.):   # add a close picture; it fades in when the map is nearly as sharp as it
    if n not in MT:return None
    h=MT[n];S_=256*2**h['z']/360;p=f'/home/claude/s52/m/{n}.fit.npy'
    a=cv2.imread(f'/home/claude/s52/m/{n}.jpg');l=Lay(a,h['x0']/S_-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*h['y0']/(2**h['z']*256))))),S_,fe)
    if os.path.exists(p):l.P=[np.load(p)];[l.P.append(cv2.resize(l.P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)) for _ in range(3)]
    else:
        match(l,ref or DAY,land,gain,sig or max(30,S_/20))
        if g!=1 or s!=1:f=l.P[0].astype(np.float32)*g;m=f.mean(2,keepdims=True);l.P[0]=(m+(f-m)*s).clip(0,255).astype(np.uint8)
        np.save(p,l.P[0]);l.P=[l.P[0]];[l.P.append(cv2.resize(l.P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)) for _ in range(3)]
    b=lo or S_*.22;LY.append((l,b,b*1.8));return l
def pm(cam,fog=.3,dk=0):
    f=paint(cam,[l for l,_,_ in LY],al=[1 if b==0 else lz(cam,a,b) for _,a,b in LY],bg=(96,104,84),fog=fog)
    if dk:f[...,:3]=cv2.convertScaleAbs(f[...,:3],alpha=1-dk)
    return f
def night(f,k):
    if k>0:f[...,:3]=(f[...,:3]*(1-k*np.float32([.42,.66,.74]))).astype(np.uint8)
    return f
def usl(c,cam,al=.6):states(c,cam,al,2.6)
def bgd(top,bot,y1=H):                                 # sky; colours are red, green, blue
    f=np.empty((H,W,4),np.uint8);y=np.linspace(0,1,H)[:,None];f[...,:3]=(np.float32(top[::-1])*(1-y)+np.float32(bot[::-1])*y)[:,None,:].reshape(H,1,3).astype(np.uint8);f[...,3]=255;return f
def tm_(c,x,y,q,f):                                    # draw f(c) at x, y with size q
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);f(c);c.restore()
def bar(c,x,y,s_,px,col,t,a,b,rot=-3):                  # coloured label
    if not a<t<b:return
    q=pop(t,a,.28)*(1-S(t,b-.15,b))
    if q>.02:su,w,h=text(s_,px,WH,XB)[:3];c.save();c.translate(x,y);c.rotate(math.radians(rot));c.scale(q,q);rr_(c,-w/2-36,-px*.72,w+72,px*1.44,26);rgb(c,col,1);c.fill_preserve();c.set_line_width(9);rgb(c,WH,1);c.stroke();c.set_source_surface(su,-w/2,-h/2);c.paint();c.restore()
def star(c,x,y,r,al):c.new_path();c.arc(x,y,r,0,7);rgb(c,(255,250,225),al);c.fill()
_SR=np.random.default_rng(3).random((150,4))
def stars_(c,t,y1=1100,al=1.):
    for x,y,z,w in _SR:star(c,x*W,y*y1,1.6+3.4*z*z,al*(.5+.5*math.sin(t*(1.5+3*w)+w*9)))
@SC
def finger(c,u=0):                                     # finger tip, nail grows by u
    c.new_path();c.move_to(-120,420);c.line_to(-120,-40);c.curve_to(-120,-220,120,-220,120,-40);c.line_to(120,420);c.close_path();rgb(c,(236,190,158),1);c.fill_preserve();c.set_line_width(12);rgb(c,WH,1);c.stroke()
    [(c.new_path(),c.move_to(-70,y),c.curve_to(-30,y+16,30,y+16,70,y),c.set_line_width(6),rgb(c,(204,150,120),1),c.stroke()) for y in(170,192,330,352)]
    h=60*u;c.new_path();c.move_to(-78,70);c.line_to(-78,-110-h);c.curve_to(-70,-196-h,70,-196-h,78,-110-h);c.line_to(78,70);c.curve_to(60,104,-60,104,-78,70);c.close_path();rgb(c,(252,226,216),1);c.fill_preserve();c.set_line_width(5);rgb(c,(214,160,140),1);c.stroke()
    c.new_path();c.move_to(-78,-90);c.line_to(-78,-110-h);c.curve_to(-70,-196-h,70,-196-h,78,-110-h);c.line_to(78,-90);c.curve_to(40,-130,-40,-130,-78,-90);c.close_path();rgb(c,(255,255,252),1);c.fill()
@SC
def rocks(c,k=0):                                      # spires of old volcanic rock
    for x,w,h,s_ in((-210,92,250,.86),(-96,104,390,1.),(20,96,330,.92),(128,104,430,1.04),(236,88,240,.84)):
        col=tuple(int(v*s_) for v in(196,120,84));c.new_path();c.move_to(x-w,0);c.curve_to(x-w*.8,-h*.6,x-w*.6,-h,x-6,-h);c.curve_to(x+w*.6,-h*1.02,x+w*.7,-h*.5,x+w,0);c.close_path();rgb(c,col,1);c.fill()
        c.new_path();c.move_to(x+8,-h);c.curve_to(x+w*.6,-h*1.02,x+w*.7,-h*.5,x+w,0);c.line_to(x+w*.25,0);c.close_path();rgb(c,tuple(int(v*.72) for v in col),1);c.fill();[(path(c,[(x-w*.45+i*22,-h*.2-i*30),(x-w*.4+i*22,-h*.62-i*14)]),c.set_line_width(6),rgb(c,tuple(int(v*.6) for v in col),.8),c.stroke()) for i in range(3)]
    path(c,[(-330,0),(-250,-46),(-120,-24),(40,-52),(200,-26),(320,-44),(360,0)],True);rgb(c,(112,128,72),1);c.fill()
@SC
def volc(c,side=0,t=0,smoke=1):                        # volcano; side -1 = left half, 1 = right half, 0 = whole
    c.save()
    if side:c.rectangle(-500 if side<0 else 0,-700,500,900);c.clip()
    path(c,[(-300,0),(-96,-290),(-50,-268),(0,-284),(52,-266),(96,-290),(300,0)],True);rgb(c,(122,84,70),1);c.fill();path(c,[(96,-290),(300,0),(60,0),(30,-270)],True);rgb(c,(88,58,52),1);c.fill()
    path(c,[(-96,-290),(-50,-268),(0,-284),(52,-266),(96,-290),(60,-306),(-60,-306)],True);rgb(c,(255,120,40),1);c.fill()
    for x in(-60,10,64):path(c,[(x,-276),(x-14+x*.3,-190),(x+x*.7,-110)]);c.set_line_width(18);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(255,110,36),1);c.stroke()
    c.restore()
    if smoke and side==0:[cloud(c,20*math.sin(t*2+i),-370-i*90,.55+.2*i,.55,.85) for i in range(3)]
@SC
def city(c,k=1.,col=(70,96,140)):                      # little skyline, k = how many buildings stand
    B_=((-190,70,120),(-120,64,210),(-60,56,150),(-6,70,300),(66,58,220),(126,70,170),(196,60,110))
    for i,(x,w,h) in enumerate(B_):
        u=clip(k*len(B_)-abs(i-3)*1.6+.6,0,1)
        if u<=0:continue
        h*=u;s_=.8+.12*(i%3);c.rectangle(x-w/2,-h,w,h);rgb(c,tuple(int(v*s_) for v in col),1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke();[(c.rectangle(x-w/2+10+16*a,-h+16+26*b,9,14),rgb(c,(255,232,150),1),c.fill()) for a in range(int((w-14)//16)) for b in range(int((h-26)//26))]
@SC
def pivot(c,t=0,run=1):                                # sprinkler arm from the side: centre tower on the left
    c.save();c.scale(1,.12);c.new_path();c.arc(40,0,560,0,7);c.restore();rgb(c,(0,0,0),.25);c.fill();G_=(112,126,142);X=[-420,-140,150,440]
    def bars(P,w,col=G_):path(c,P);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,col,1);c.stroke()
    [bars([(-420+d,0),(-420,-330)],12) for d in(-54,54)];bars([(-460,-110),(-380,-110)],8);bars([(-420,0),(-420,-340)],20,(70,130,200))
    for a,b in zip(X,X[1:]):
        n=20;A_=[(mix(a,b,i/n),-300-52*math.sin(math.pi*i/n)) for i in range(n+1)];bars(A_,22);m=[(mix(a,b,i/4),-300-(-26 if 0<i<4 else 0)) for i in range(5)];bars([(p[0],p[1]) for p in m],5);[bars([A_[i*5],m[i]],5) for i in range(1,4)]
        for i in range(1,8):
            x=mix(a,b,i/8);y=-300-52*math.sin(math.pi*i/8);bars([(x,y),(x,-190)],4)
            if run:
                for j in range(9):
                    v=((t*1.9+j/9+i*.37)%1);dx=(j-4)*17;c.new_path();c.arc(x+dx*v,-186+170*v*v,5.5,0,7);rgb(c,(150,214,255),.95*(1-v*.5));c.fill()
    for x in X[1:]:
        bars([(x,-300),(x-46,-40)],11);bars([(x,-300),(x+46,-40)],11);bars([(x-46,-60),(x+46,-60)],8)
        for d in(-52,52):
            c.new_path();c.arc(x+d,-38,38,0,7);rgb(c,(44,44,50),1);c.fill();[bars([(x+d,-38),(x+d+30*math.cos(k*1.047+t*1.5*run),-38+30*math.sin(k*1.047+t*1.5*run))],5,(120,120,126)) for k in range(6)];c.new_path();c.arc(x+d,-38,11,0,7);rgb(c,(214,180,60),1);c.fill()
@SC
def mammoth(c,t=0):
    B_=(112,72,46);D_=(84,52,34);c.save();c.scale(1,.12);c.new_path();c.arc(0,0,270,0,7);c.restore();rgb(c,(0,0,0),.3);c.fill()
    for i,x in enumerate((-130,-66,84,140)):a=10*math.sin(t*3+i*1.7);path(c,[(x,-150),(x+a,-6)]);c.set_line_width(56);c.set_line_cap(C.LINE_CAP_BUTT);rgb(c,D_ if i%2 else B_,1);c.stroke()
    c.new_path();c.move_to(-210,-110);c.curve_to(-250,-330,-90,-340,-20,-310);c.curve_to(60,-420,170,-410,196,-300);c.curve_to(230,-240,210,-150,170,-120);c.curve_to(100,-70,-120,-70,-210,-110);c.close_path();rgb(c,B_,1);c.fill()
    [(path(c,[(-190+i*30,-112+8*math.sin(i)),(-196+i*30,-64+10*math.sin(i*2))]),c.set_line_width(20),c.set_line_cap(C.LINE_CAP_ROUND),rgb(c,D_,1),c.stroke()) for i in range(13)]
    c.new_path();c.move_to(196,-310);c.curve_to(280,-250,250,-120,262,-60);c.curve_to(266,-30,300,-30,304,-54);c.set_line_width(40);rgb(c,B_,1);c.stroke()
    for d in(0,26):c.new_path();c.move_to(196+d*.6,-200);c.curve_to(230+d,-90,360+d,-80,366+d,-190);c.set_line_width(18);rgb(c,(250,240,214),1);c.stroke()
    c.new_path();c.arc(118,-290,46,0,7);rgb(c,D_,1);c.fill();c.new_path();c.arc(190,-302,8,0,7);rgb(c,(20,16,14),1);c.fill();path(c,[(-214,-230),(-244,-150)]);c.set_line_width(14);rgb(c,D_,1);c.stroke()
@SC
def scope(c,big=0):                                    # brass telescope on three legs
    for d in(-60,0,60):path(c,[(0,-190),(d,0)]);c.set_line_width(12);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(134,86,46),1);c.stroke()
    c.save();c.translate(0,-200);c.rotate(-.75);L=130 if big else 84
    for a,b,w in((-L*.8,L*.2,34),(L*.1,L,44)):path(c,[(a,0),(b,0)]);c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(w);rgb(c,(206,160,60),1);c.stroke();path(c,[(a,-w*.24),(b,-w*.24)]);c.set_line_width(w*.2);rgb(c,(246,214,130),1);c.stroke()
    c.restore();c.new_path();c.arc(0,-196,18,0,7);rgb(c,(160,116,44),1);c.fill()
@SC
def tables(c,k=0):                                     # open book of star tables, k = red mistakes marked
    for s_ in(-1,1):
        path(c,[(0,-180),(s_*300,-200),(s_*300,170),(0,190)],True);rgb(c,(246,238,214),1);c.fill_preserve();c.set_line_width(6);rgb(c,(140,112,74),1);c.stroke()
        for r in range(7):
            for q_ in range(3):
                x,y=s_*(60+q_*80)-24,-140+r*44;bad=(r,q_,s_) in((2,1,-1),(4,0,1),(1,2,1));path(c,[(x,y),(x+50,y)]);c.set_line_width(12);rgb(c,(214,40,34) if bad and k>.3 else (120,110,100),1);c.stroke()
                if bad and k>.3:c.new_path();c.arc(x+25,y,40*min(1,k),0,7);c.set_line_width(8);rgb(c,(214,40,34),1);c.stroke()
    path(c,[(0,-180),(0,190)]);c.set_line_width(8);rgb(c,(150,122,84),1);c.stroke()
def votes(c,q,t,a):                                    # the yes and no board
    if q<=.02:return
    c.save();c.translate(W/2,900);c.scale(q,q);rr_(c,-400,-330,800,660,44);rgb(c,(24,32,48),1);c.fill_preserve();c.set_line_width(14);rgb(c,WH,1);c.stroke();u=S(t,a,a+.75)
    for y,lab,n,col in((-160,'YES',int(round(mix(120,171,u))),(40,190,90)),(150,'NO',2,(226,60,50))):
        su,w,h=text(lab,96,WH,XB)[:3];c.set_source_surface(su,-350,y-h/2);c.paint();su,w,h=text(str(n),210,col,XB)[:3];c.set_source_surface(su,340-w,y-h/2);c.paint()
    c.restore()
@SC
def boat(c,t=0):                                       # flatboat with a man and a steering oar
    path(c,[(-190,-50),(190,-50),(160,10),(-160,10)],True);rgb(c,(128,82,48),1);c.fill_preserve();c.set_line_width(7);rgb(c,(76,46,26),1);c.stroke();c.rectangle(-120,-150,150,100);rgb(c,(172,120,72),1);c.fill();path(c,[(-136,-148),(-46,-196),(46,-148)],True);rgb(c,(104,66,40),1);c.fill();c.rectangle(-66,-120,40,66);rgb(c,(70,44,28),1);c.fill()
    c.restore if 0 else None;path(c,[(110,-50),(110,-120)]);c.set_line_width(30);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(60,86,130),1);c.stroke();c.new_path();c.arc(110,-152,19,0,7);rgb(c,(230,184,148),1);c.fill();path(c,[(84,-166),(136,-166)]);c.set_line_width(9);rgb(c,(70,48,30),1);c.stroke();path(c,[(98,-114),(150,-160),(236,-6)]);c.set_line_width(9);rgb(c,(110,72,40),1);c.stroke();[(path(c,[(110,-112),(x,-160)]),c.set_line_width(12),rgb(c,(60,86,130),1),c.stroke()) for x in(80,142)]
@SC
def cyp(c,h=1.,lf=1):                                  # tall swamp tree
    c.new_path();c.move_to(-34,0);c.curve_to(-14,-60,-12,-200,-8,-430*h);c.line_to(8,-430*h);c.curve_to(12,-200,14,-60,34,0);c.close_path();rgb(c,(116,92,72),1);c.fill();rgb(c,(82,64,50),1);path(c,[(6,0),(4,-420*h)]);c.set_line_width(8);c.stroke()
    if lf:[(c.new_path(),c.save(),c.translate(x,-y*h),c.scale(1,.42),c.arc(0,0,r,0,7),c.restore(),rgb(c,col,1),c.fill()) for x,y,r,col in((-44,300,74,(56,104,58)),(50,340,80,(66,120,66)),(-20,390,92,(76,134,72)),(20,440,70,(90,150,84)))]
    else:[(path(c,[(0,-y*h),(d,-y*h-46)]),c.set_line_width(8),rgb(c,(104,84,66),1),c.stroke()) for y,d in((240,-60),(300,58),(360,-44))]
def water(c,y,t,col=(30,96,160),al=.92,amp=8,y1=H,x0=0,x1=W):
    P_=[(x,y+amp*math.sin(x*.011+t*2.2)+amp*.5*math.sin(x*.027-t*3)) for x in range(int(x0),int(x1)+20,20)];g=C.LinearGradient(0,y,0,y1);r,q,b=[v/255 for v in col];g.add_color_stop_rgba(0,min(1,r*1.5),min(1,q*1.4),min(1,b*1.25),al);g.add_color_stop_rgba(1,r*.45,q*.45,b*.6,al);path(c,P_+[(x1,y1),(x0,y1)],True);c.set_source(g);c.fill();path(c,P_);c.set_line_width(7);rgb(c,(210,236,255),.9);c.stroke()
@SC
def well(c,t=0,run=1):                                 # pump house over a pipe
    c.rectangle(-70,-110,140,110);rgb(c,(196,206,214),1);c.fill();path(c,[(-86,-108),(0,-168),(86,-108)],True);rgb(c,(176,60,46),1);c.fill();c.rectangle(-24,-66,48,66);rgb(c,(90,100,110),1);c.fill()
@SC
def tower20(c):                                        # twenty storey building, 1 unit = 1 storey of 30
    c.rectangle(-80,0,160,600);rgb(c,(112,134,168),1);c.fill_preserve();c.set_line_width(8);rgb(c,WH,1);c.stroke();[(c.rectangle(-62+a*33,10+b*30,22,16),rgb(c,(255,234,160),.95),c.fill()) for a in range(4) for b in range(20)]
def quake(t,a,d=.8,m=16):                              # shake offset
    if not a<t<a+d:return 0,0
    k=(1-(t-a)/d)**1.5*m;return k*math.sin(t*83),k*math.sin(t*97+1)
def shk_(f,t,a,d=.8,m=16):
    x,y=quake(t,a,d,m)
    if not x and not y:return f
    return np.ascontiguousarray(cv2.warpAffine(f,np.float32([[1.03,0,x-W*.015],[0,1.03,y-H*.015]]),(W,H),borderMode=cv2.BORDER_REPLICATE))

@SC
def sector(c):                                         # the better instrument: a tall tube that points straight up, with a big scale
    for d in(-150,150):path(c,[(d,0),(d*.35,-430)]);c.set_line_width(16);c.set_line_cap(C.LINE_CAP_ROUND);rgb(c,(134,86,46),1);c.stroke()
    path(c,[(-105,-170),(105,-170)]);c.set_line_width(14);c.stroke();c.new_path();c.arc(0,-430,390,math.pi*.40,math.pi*.60);c.set_line_width(30);rgb(c,(246,236,206),1);c.stroke()
    for i in range(13):
        a=math.pi*(.40+.2*i/12);path(c,[(384*math.cos(a),-430+384*math.sin(a)),(402*math.cos(a),-430+402*math.sin(a))]);c.set_line_width(4);rgb(c,(60,50,40),1);c.stroke()
    path(c,[(0,-60),(0,-520)]);c.set_line_cap(C.LINE_CAP_BUTT);c.set_line_width(48);rgb(c,(206,160,60),1);c.stroke();path(c,[(-10,-60),(-10,-520)]);c.set_line_width(9);rgb(c,(246,214,130),1);c.stroke();c.new_path();c.arc(0,-430,24,0,7);rgb(c,(120,84,36),1);c.fill()
