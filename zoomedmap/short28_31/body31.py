D=1
NI=Lay('night.png',-126,51.9,48,0);DAY=Lay('day.png',-136,56,70,0);OLD=Lay('old.png',-136,56,70,0);ST=json.load(open('/home/claude/states.json'));LN=-100.
STL=[max(p,key=len) for k,p in ST.items() if k not in('02','15','72','60','66','69','78')]
P=lambda cam,L:[p for p in (cam(*p) for p in L) if 0<p[2]<12]
ML=lambda lo,a=24.,b=50.:[(lo,y) for y in np.linspace(b,a,30)]
def states(c,cam,al,w=2.2,col=WH):
    for q in STL:
        L=P(cam,q[::3]+[q[-1]])
        if len(L)>2:path(c,L);c.set_line_width(w);rgb(c,col,al);c.stroke()
def side(c,cam,a,b,col,al,la=(20,55)):path(c,P(cam,[(a,y) for y in np.linspace(la[0],la[1],12)]+[(b,y) for y in np.linspace(la[1],la[0],12)]),True);rgb(c,col,al);c.fill()
def us(c,cam):
    c.new_path()
    for q in STL:
        L=P(cam,q[::3])
        if len(L)>2:c.move_to(*L[0][:2]);[c.line_to(*p[:2]) for p in L[1:]];c.close_path()
    c.set_fill_rule(C.FILL_RULE_WINDING);c.clip()
def nside(c,cam,a,b,col,al):c.save();us(c,cam);side(c,cam,a,b,col,al);c.restore()
def night(t,cam):f=paint(cam,[NI],bg=(12,6,4),fog=0);k=np.clip((H*.30-np.arange(H))/(H*.42),0,1)[:,None,None];f[...,:3]=(f[...,:3]*(1-k*.85)).astype(np.uint8);return f
def A(t):
    cam=zc(t,(0,-81.5,38.6,40,44,-16),(1.4,-89,38.6,41,36,-8),(3.5,-98.2,38.6,42,26,-3));f=night(t,cam);u=S(t,1.6,2.5);c=ctx(f);states(c,cam,.16)
    gline(c,part(P(cam,ML(LN,24,47)),u),RE,10);glow(c,'Lights out',180,W/2,320,t,2.42,3.42,RE);return f,c
def most(t):
    cam=zc(t,(3.42,-94.5,38.4,40,22,0),(5.68,-91.5,38.4,40,16,2));f=night(t,cam);c=ctx(f);states(c,cam,.16);nside(c,cam,LN,-60,YL,.24*S(t,4.2,4.7));gline(c,P(cam,ML(LN,24,47)),RE,10);glow(c,'Most Americans',150,W/2,320,t,3.7,5.68,YL);return f,c
def here(t):
    cam=zc(t,(5.68,-98.5,38.6,42,16,2),(6.97,-105.8,39.4,48,28,-6));f=night(t,cam);c=ctx(f);states(c,cam,.2);nside(c,cam,-125.5,LN,BL,.26*S(t,5.9,6.4));gline(c,P(cam,ML(LN,24,47)),RE,11);glow(c,'?',560,W/2-40,820,t,6.1,6.97,BL,-5);return f,c
def mount(c,x,y,q,al=1):
    for dx,h,w in((-150,210,190),(140,240,210),(0,330,260)):
        X=x+dx*q;a,b,p=(X-w*q,y),(X+w*q,y),(X,y-h*q);path(c,[a,b,p],True);rgb(c,(112,100,96),al);c.fill();path(c,[p,b,(X-10*q,y)],True);rgb(c,(70,64,68),al);c.fill();path(c,[p,(X-w*.30*q,y-h*.70*q),(X-w*.12*q,y-h*.76*q),(X,y-h*.66*q),(X+w*.13*q,y-h*.77*q),(X+w*.30*q,y-h*.70*q)],True);rgb(c,WH,al);c.fill()
def cross(c,x,y,r,q):
    if q<=.02:return
    for ww,cc in((58,WH),(38,RE)):path(c,[(x-r*q,y-r*q),(x+r*q,y+r*q)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(ww*q);rgb(c,cc,1);c.stroke();path(c,[(x+r*q,y-r*q),(x-r*q,y+r*q)]);c.stroke()
def no3(t):
    cam=zc(t,(6.97,-100,41.0,118,54,-10),(9.6,-100,39.2,128,56,8));f=paint(cam,[DAY]);c=ctx(f);L=ML(LN,30,48)
    if t<7.88:
        u=pop(t,7.0,.35);h=170*u
        for la in np.linspace(46,34,49):box(c,cam,[(LN-.05,la+.125),(LN+.05,la+.125),(LN+.05,la-.125),(LN-.05,la-.125)],0,h*cam(LN,la)[2]*(1 if int(round(la*4))%2 else .88),(196,188,176))
        cross(c,W/2,930,170,pop(t,7.42,.25));glow(c,'No wall',190,W/2,390,t,7.15,7.88,RE)
    elif t<8.6:
        R_=[(LN+.35*math.sin(la*1.9)+.15*math.sin(la*4.3),la) for la in np.linspace(48,31,90)];flow(c,P(cam,R_),t,26,1,200,S(t,7.88,8.15));cross(c,W/2,930,170,pop(t,8.14,.25));glow(c,'No river',190,W/2,390,t,7.96,8.6,RE)
    else:
        for i,(X,Y,k) in enumerate(((210,960,.95),(880,980,1.0),(545,1120,1.45))):q=pop(t,8.6+.07*i,.3);mount(c,X,Y,k*max(.01,q)) if q>.02 else 0
        cross(c,W/2,930,170,pop(t,9.0,.25));glow(c,'No mountains',150,W/2,390,t,8.68,9.6,RE)
    return f,c
RD=np.random.default_rng(8).random((520,4))
def rain(c,t,x0,x1,al=1.,y0=-60,y1=H+60,n=420,sl=.10):
    for x,y,z,w in RD[:n]:
        k=(t*(1.5+.9*z)+y)%1;X=x0+(x1-x0)*x-k*(y1-y0)*sl*0;Y=y0+(y1-y0)*k;L_=46+50*z;path(c,[(X,Y),(X-L_*sl,Y+L_)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(3+3*z);rgb(c,(196,226,255),al*(.45+.45*z));c.stroke()
def rainy(t):
    cam=zc(t,(9.6,-99.6,38.8,52,18,0),(11.3,-99.4,38.8,58,14,0));f=paint(cam,[DAY],fog=.2);c=ctx(f);states(c,cam,.35);side(c,cam,LN,-60,BL,.20);side(c,cam,-136,LN,OG,.10);gline(c,P(cam,ML(LN,18,56)),RE,10);x=cam(LN,38)[0];rain(c,t,x+40,W+60,R(t,9.7,10.0),n=230);glow(c,'The rain',200,W/2,390,t,10.35,11.3,BL);return f,c
def bez(P_,n=40):
    a,b,c_,d=P_;return [((1-u)**3*a[0]+3*(1-u)**2*u*b[0]+3*(1-u)*u*u*c_[0]+u**3*d[0],(1-u)**3*a[1]+3*(1-u)**2*u*b[1]+3*(1-u)*u*u*c_[1]+u**3*d[1]) for u in np.linspace(0,1,n)]
def head(c,L,s,col):
    if len(L)<4:return
    (x0,y0),(x1,y1)=L[-4][:2],L[-1][:2];a=math.atan2(y1-y0,x1-x0);path(c,[(x1+s*math.cos(a),y1+s*math.sin(a)),(x1+s*.8*math.cos(a+2.3),y1+s*.8*math.sin(a+2.3)),(x1+s*.8*math.cos(a-2.3),y1+s*.8*math.sin(a-2.3))],True);rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke()
def gulf(t):
    cam=zc(t,(11.3,-91.5,27.5,44,30,4),(13.0,-92.0,32.5,42,28,0),(15.0,-90.5,35.5,40,24,-4));f=paint(cam,[DAY],fog=.3);c=ctx(f);states(c,cam,.35);gline(c,P(cam,ML(LN,18,56)),RE,9);u=S(t,11.6,14.4)
    side(c,cam,LN,-70,BL,.16*R(t,13.8,14.5),(28,50))
    for k,(a,b,c_,d) in enumerate((((-95.5,25.5),(-98.2,33),(-97.6,39),(-88.5,43)),((-92,25.3),(-95.6,32),(-94,37),(-84.5,40.5)),((-88.5,25.6),(-91.2,31),(-89.5,35),(-80.5,37.6)))):
        L=P(cam,bez((a,b,c_,d)));q=clip(u*1.12-.05*k,0,1);Q=part(L,q);flow(c,Q,t,24,1,190);head(c,Q,46,(70,170,255)) if q>.06 else 0
    x,y,_=cam(-90.8,26.6);lay(c,'Gulf of Mexico',104,W/2+20,min(1480,y+120),t,12.0,14.2,-4);glow(c,'Wet air',180,W/2,330,t,11.4,13.2,BL);glow(c,'Bends east',165,W/2,330,t,14.0,15.0,BL);return f,c
def cloud(c,x,y,q,dark=0,al=1):
    B_=((-95,12,52),(-45,-26,66),(22,-42,78),(82,-8,58),(118,22,38),(-6,18,66),(56,22,52),(-60,24,46));a,b=mix(255,120,dark),mix(206,78,dark)
    for dx,dy,r in B_:c.new_path();c.arc(x+dx*q,y+(dy+14)*q,r*q,0,7);rgb(c,(b,b+6,b+14),al);c.fill()
    for dx,dy,r in B_:c.new_path();c.arc(x+(dx-4)*q,y+(dy-4)*q,r*q*.93,0,7);rgb(c,(a,a,a),al);c.fill()
def pacif(t):
    cam=zc(t,(15.0,-117.5,40.2,58,46,-6),(18.4,-112.5,40.0,60,48,2));f=paint(cam,[DAY],fog=.45);c=ctx(f);states(c,cam,.30)
    for rng in(((-120.9,46.5),(-120.6,44),(-120.4,41.5),(-119.3,38.8),(-118.4,36.9)),((-111.8,46.5),(-110.4,44),(-107.8,41.2),(-106.3,39.2),(-105.8,37))):
        for i,(lo,la) in enumerate(rng):x,y,w=cam(lo,la);mount(c,x,y,.36*w*max(.01,pop(t,15.05+.05*i,.3)))
    for i,la in enumerate((45.6,42.6,39.6,36.8)):
        u=clip((t-15.35-.12*i)/2.9,0,1);lo=mix(-130,-104.5,u);x,y,w=cam(lo,la);y-=190*w;wet=(1-.55*R(lo,-121.5,-118.5))*(1-.7*R(lo,-112,-106));q=(.30+.72*wet)*w;r=max(math.exp(-((lo+120)/1.9)**2),math.exp(-((lo+108.8)/2.2)**2))
        if r>.12:rain(c,t+i,x-110*q,x+110*q,r,y+20,y+200*w,60,.06)
        cloud(c,x,y,q,.75*wet)
    lay(c,'Pacific',120,220,1430,t,15.7,16.7,-4);glow(c,'Mountains block it',130,W/2,350,t,16.3,18.4,BL);return f,c
def stays(t):
    cam=zc(t,(18.4,-103.0,39.6,66,26,2),(20.7,-102.6,39.2,74,18,-2));f=paint(cam,[DAY],fog=.2);c=ctx(f);states(c,cam,.35);a=S(t,18.9,19.6);side(c,cam,-105.2,LN,OG,.42*a,(26,49));gline(c,P(cam,ML(LN,18,56)),RE,10);gline(c,P(cam,ML(-105.2,18,56)),OG,6,a);glow(c,'Stays dry',185,W/2,360,t,19.3,20.7,OG);return f,c
def old(t):
    cam=zc(t,(20.7,-101.5,39.4,46,24,-4),(25.15,-100.4,39.2,58,20,2));f=paint(cam,[OLD],bg=(150,196,226),fog=.1);c=ctx(f);states(c,cam,.55,2.4,(92,58,30));u=S(t,23.6,25.0);L=part(P(cam,ML(LN,25.8,49)),u);path(c,L);c.set_line_width(11);rgb(c,(170,28,18),.95);c.stroke()
    if u>.01:x,y=L[-1][:2];c.new_path();c.arc(x,y,13,0,7);rgb(c,(120,10,8),1);c.fill()
    year(c,'1878',470,t,20.8,23.0);q=pop(t,21.95,.32);man(c,mix(300,430,S(t,21.9,24.9)),1420,3.0*max(.01,q),t if t<24.2 else 24.2,0,1,(120,74,44)) if q>.02 else 0
    glow(c,'A warning',180,W/2,360,t,24.05,25.15,RE,-4);return f,c
def farm(c,x,y,q,g,t):                                 # house, barn and a field; g = how green
    c.save();c.translate(x,y);c.scale(q,q);gc=tuple(int(mix(a,b,g)) for a,b in zip((176,138,82),(84,158,58)));path(c,[(-420,60),(430,60),(560,250),(-560,250)],True);rgb(c,tuple(int(v*.62) for v in gc),1);c.fill()
    for r in range(5):
        yy=78+r*36;s_=1+r*.09
        for k in range(26):
            X=(-410+k*33)*s_;h=(30+8*math.sin(k*2.1+r))*(.45+.55*g)*s_;b=(1-g)*14*(1 if k%2 else -1)+4*math.sin(t*2+k*.7);path(c,[(X,yy+16),(X+b,yy+16-h)]);c.set_line_width(8*s_);rgb(c,gc,1);c.stroke()
    path(c,[(-150,60),(-150,-60),(60,-60),(60,60)],True);rgb(c,(214,196,168),1);c.fill();path(c,[(60,60),(60,-60),(130,-84),(130,36)],True);rgb(c,(164,144,118),1);c.fill();path(c,[(-172,-54),(-110,-146),(92,-168),(76,-58)],True);rgb(c,(128,70,48),1);c.fill();path(c,[(76,-58),(92,-168),(146,-80)],True);rgb(c,(96,52,38),1);c.fill()
    [(c.rectangle(a,-30,40,44),rgb(c,(70,86,104),1),c.fill()) for a in(-126,12)];c.rectangle(-62,-34,46,94);rgb(c,(96,60,40),1);c.fill();c.restore()
def count(t):
    cam=zc(t,(25.15,-102.6,39.5,140,54,-3),(28.78,-102.3,39.0,160,56,2));f=paint(cam,[DAY],fog=.6);f=np.ascontiguousarray(cv2.GaussianBlur(f,(0,0),1.2));c=ctx(f);gline(c,P(cam,ML(LN,30,48)),RE,12);q=pop(t,25.4,.35);g=1-S(t,26.6,28.2)
    if q>.02:farm(c,425,1080,.80*q,g,t)
    rain(c,t,20,820,.8*(1-S(t,26.9,27.7)),380,1150,120,.08) if t<27.7 else 0;glow(c,'Not enough rain',150,W/2,350,t,27.36,28.78,OG);return f,c
def poster(t):
    cam=zc(t,(28.78,-98.6,39.2,70,30,0),(31.95,-98.2,39.0,82,26,0));f=paint(cam,[OLD],bg=(150,196,226));f=cv2.convertScaleAbs(f,alpha=.62);f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);q=pop(t,28.85,.35);k=1+.02*(t-29)
    if q>.02:
        c.save();c.translate(W/2,900);c.rotate(-.045);c.scale(q*k,q*k);c.rectangle(-374,-520,760,1056);rgb(c,(0,0,0),.4);c.fill();c.rectangle(-385,-535,770,1070);rgb(c,(240,220,178),1);c.fill();[(c.rectangle(-385+m,-535+m,770-2*m,1070-2*m),c.set_line_width(w_),rgb(c,(96,42,26),1),c.stroke()) for m,w_ in((24,9),(40,3))]
        def tx(s_,y,z,a,col=(96,42,26)):
            al=R(t,a,a+.12)
            if al>0:
                c.select_font_face('DejaVu Serif',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(z);e=c.text_extents(s_);w_=min(1,660/e[2]);c.save();c.translate(0,y);c.scale(w_,1);c.move_to(-e[2]/2-e[0],0);rgb(c,col,al);c.show_text(s_);c.restore()
        tx('LAND FOR SALE',-390,84,28.9);tx('RAIN',-150,240,30.1,(178,34,22));tx('FOLLOWS',20,150,30.7,(178,34,22));tx('THE PLOW',190,150,31.2,(178,34,22));
        c.save();c.translate(-40,350);c.set_line_cap(C.LINE_CAP_ROUND);path(c,[(-250,-110),(-120,-10),(60,20),(200,10)]);c.set_line_width(16);rgb(c,(96,42,26),1);c.stroke();path(c,[(-20,16),(40,110),(130,96),(96,18)],True);c.fill();path(c,[(-260,120),(300,120)]);c.set_line_width(8);c.stroke();c.new_path();c.arc(200,66,48,0,7);c.set_line_width(12);c.stroke();[(path(c,[(200,66),(200+44*math.cos(i),66+44*math.sin(i))]),c.set_line_width(6),c.stroke()) for i in np.arange(6)*math.pi/3];c.restore();c.restore()
    return f,c
def wagon(c,x,y,q,t,d=-1):                             # covered wagon pulled by two oxen; d = -1 rolls left
    c.save();c.translate(x,y+3*math.sin(t*9+x*.01));c.scale(q*d,q);c.save();c.scale(1,.16);c.new_path();c.arc(40,0,240,0,7);c.restore();rgb(c,(0,0,0),.36);c.fill()
    for ox,cc in((232,(120,78,50)),(204,(150,100,64))):
        a=math.sin(t*7+ox)*10
        for lx,s_ in((-34,1),(34,-1)):path(c,[(ox+lx,-50),(ox+lx+a*s_,-3)]);c.set_line_width(13);rgb(c,tuple(int(v*.7) for v in cc),1);c.stroke()
        c.save();c.translate(ox,-70);c.scale(1,.55);c.new_path();c.arc(0,0,60,0,7);c.restore();rgb(c,cc,1);c.fill();c.new_path();c.arc(ox+66,-88,21,0,7);c.fill();path(c,[(ox+62,-106),(ox+78,-122)]);c.set_line_width(6);rgb(c,(236,222,190),1);c.stroke()
    path(c,[(100,-60),(180,-66)]);c.set_line_width(7);rgb(c,(90,56,34),1);c.stroke();path(c,[(-120,-92),(104,-92),(92,-48),(-108,-48)],True);rgb(c,(140,88,48),1);c.fill()
    c.new_path();c.move_to(-124,-92);c.curve_to(-150,-230,-70,-246,-4,-240);c.curve_to(70,-246,142,-226,112,-92);c.close_path();rgb(c,(246,240,226),1);c.fill_preserve();c.set_line_width(4);rgb(c,(150,136,112),1);c.stroke()
    for k in(-62,-4,54):c.new_path();c.move_to(k*1.05,-94);c.curve_to(k*1.25-4,-170,k*1.15,-222,k*1.0,-240);c.set_line_width(4);rgb(c,(196,184,160),1);c.stroke()
    for wx,r in((-78,42),(66,34)):
        c.new_path();c.arc(wx,-r,r,0,7);c.set_line_width(10);rgb(c,(78,46,28),1);c.stroke();[(path(c,[(wx,-r),(wx+r*math.cos(i+t*5),-r+r*math.sin(i+t*5))]),c.set_line_width(5),c.stroke()) for i in np.arange(8)*math.pi/4]
    c.restore()
WG=[(0,1.0,760),(1,1.12,930),(2,1.24,1110),(3,1.36,1310),(4,1.5,1530)]
def rush(t):
    cam=zc(t,(31.95,-99.4,38.8,120,56,-4),(33.86,-101.6,38.9,120,56,4));f=paint(cam,[DAY],fog=.6);c=ctx(f);gline(c,P(cam,ML(LN,28,48)),RE,12);u=(t-31.95)
    for i,q,y in WG:wagon(c,W+360+(i*347)%520-u*(560+35*i),y,q,t+i)
    glow(c,'Families rushed in',130,W/2,350,t,32.24,33.86,YL);return f,c
def dust(c,t,al):
    for x,y,z,w in RD[:70]:X=((x+t*(.10+.12*z))%1.3-.15)*W;Y=500+y*1500;r=120+190*z;g=C.RadialGradient(X,Y,0,X,Y,r);g.add_color_stop_rgba(0,.80,.58,.34,.20*al);g.add_color_stop_rgba(1,.80,.58,.34,0);c.set_source(g);c.rectangle(X-r,Y-r,2*r,2*r);c.fill()
def drought(t):
    cam=zc(t,(33.86,-102.7,38.9,125,54,2),(35.2,-102.3,38.9,125,54,0),(37.45,-99.6,38.8,120,56,-4));f=paint(cam,[DAY],fog=.6);k=.62*S(t,33.9,35.0);g=f[...,:3].astype(np.float32);m=g.mean(2,keepdims=True)
    f[...,:3]=(g*(1-k)+(m*np.float32([.50,.86,1.22]))*k).clip(0,255);c=ctx(f);gline(c,P(cam,ML(LN,28,48)),RE,12)
    if t<35.2:farm(c,425,1120,.80,.0,t)
    else:
        u=t-35.2
        for i,q,y in WG:wagon(c,-420-(i*347)%420+u*(640+35*i),y,q,t+i,1)
    dust(c,t,S(t,33.9,34.8));glow(c,'Drought',210,W/2,350,t,34.24,35.3,OG);glow(c,'Thousands left',160,W/2,350,t,35.44,37.45,RE);return f,c
def space(t):
    v=K(t,(37.45,-60,30,math.log(420)),(38.9,-97,38,math.log(900)),(40.2,-99.5,38.5,math.log(1650)),(42.45,-99.8,38.5,math.log(1900)));g=Globe(v[0],v[1],math.exp(v[2]));f=g.draw(1.18);c=ctx(f);a=S(t,39.2,40.0)
    if a>0:L=[g(LN,la) for la in np.linspace(56,20,40)];gline(c,part(L,a),WH,8)
    glow(c,'Green',125,W/2+225,800,t,39.68,42.45,GR,-4);glow(c,'Brown',125,W/2-245,1000,t,41.05,42.45,OG,-4);return f,c
def drya(cam,f,e,al):                                  # dry land drawn as a soft orange layer up to longitude e
    c=ctx(f)
    for k in range(9):side(c,cam,-130,e-.9+.22*k,OG,al/6,(18,56))
    return c
def cant(t):
    cam=zc(t,(42.45,-99.6,38.9,62,30,-5),(47.35,-99.2,38.9,72,24,3));f=paint(cam,[DAY],fog=.3);u=S(t,45.75,47.3);c=drya(cam,f,-100+2.0*u,.44*R(t,42.5,43.1));states(c,cam,.35);gline(c,P(cam,ML(LN,18,56)),WH,11);x=cam(LN,39)[0]
    if 44.0<t<45.8:pq=max(.02,pop(t,44.02,.25));y0=1010;c.save();c.translate(x,y0);c.scale(pq,pq);c.new_path();c.rectangle(-62,-8,124,100);rgb(c,(255,196,60),1);c.fill_preserve();c.set_line_width(7);rgb(c,WH,1);c.stroke();c.new_path();c.arc(0,-8,42,math.pi,0);c.set_line_width(18);rgb(c,(235,235,235),1);c.stroke();c.new_path();c.arc(0,34,14,0,7);rgb(c,(70,46,16),1);c.fill();c.restore()
    glow(c,"Can't move",175,W/2,360,t,44.8,45.75,BL);glow(c,'Can move',190,W/2,360,t,46.3,47.35,OG);return f,c
def moved(t):
    u=S(t,49.6,51.7);e=LN+2.6*u;cam=zc(t,(47.35,-99.0,38.9,80,28,-4),(53.4,-98.7,38.9,104,20,2));f=paint(cam,[DAY],fog=.25);c=drya(cam,f,e,.40);states(c,cam,.4)
    side(c,cam,LN,e,RE,.34*R(t,49.6,49.9));dash(c,P(cam,ML(LN,18,56)),9,1);gline(c,P(cam,ML(e,18,56)),RE,13)
    if u>.05:
        L=P(cam,[(LN,37.2),(e,37.2)]);gline(c,L,WH,8);x,y=L[-1][:2];path(c,[(x-34,y-30),(x-4,y),(x-34,y+30)]);c.set_line_width(11);rgb(c,WH,1);c.stroke()
    lay(c,'1980',96,cam(LN,41)[0]-140,cam(LN,41)[1],t,48.7,99,-4);lay(c,'Now',96,cam(e,41)[0]+130,cam(e,41)[1],t,50.3,99,-4);n=int(round(140*u/5)*5);glow(c,f'{n} miles east',165,W/2,360,t,49.75,99,RE);return f,c
CUT=[3.42,5.68,6.97,9.6,11.3,15.0,18.4,20.7,25.15,28.78,31.95,33.86,37.45,42.45,47.35]
SCN=[A,most,here,no3,rainy,gulf,pacif,stays,old,count,poster,rush,drought,space,cant,moved]
