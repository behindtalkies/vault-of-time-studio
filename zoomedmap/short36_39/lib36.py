RD=np.random.default_rng(8).random((520,4))
def mount(c,x,y,q,al=1):
    for dx,h,w in((-150,210,190),(140,240,210),(0,330,260)):
        X=x+dx*q;a,b,p=(X-w*q,y),(X+w*q,y),(X,y-h*q);path(c,[a,b,p],True);rgb(c,(112,100,96),al);c.fill();path(c,[p,b,(X-10*q,y)],True);rgb(c,(70,64,68),al);c.fill();path(c,[p,(X-w*.30*q,y-h*.70*q),(X-w*.12*q,y-h*.76*q),(X,y-h*.66*q),(X+w*.13*q,y-h*.77*q),(X+w*.30*q,y-h*.70*q)],True);rgb(c,WH,al);c.fill()
def rain(c,t,x0,x1,al=1.,y0=-60,y1=H+60,n=420,sl=.10):
    for x,y,z,w in RD[:n]:
        k=(t*(1.5+.9*z)+y)%1;X=x0+(x1-x0)*x-k*(y1-y0)*sl*0;Y=y0+(y1-y0)*k;L_=46+50*z;path(c,[(X,Y),(X-L_*sl,Y+L_)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(3+3*z);rgb(c,(196,226,255),al*(.45+.45*z));c.stroke()
def bez(P_,n=40):
    a,b,c_,d=P_;return [((1-u)**3*a[0]+3*(1-u)**2*u*b[0]+3*(1-u)*u*u*c_[0]+u**3*d[0],(1-u)**3*a[1]+3*(1-u)**2*u*b[1]+3*(1-u)*u*u*c_[1]+u**3*d[1]) for u in np.linspace(0,1,n)]
def head(c,L,s,col):
    if len(L)<4:return
    (x0,y0),(x1,y1)=L[-4][:2],L[-1][:2];a=math.atan2(y1-y0,x1-x0);path(c,[(x1+s*math.cos(a),y1+s*math.sin(a)),(x1+s*.8*math.cos(a+2.3),y1+s*.8*math.sin(a+2.3)),(x1+s*.8*math.cos(a-2.3),y1+s*.8*math.sin(a-2.3))],True);rgb(c,col,1);c.fill_preserve();c.set_line_width(5);rgb(c,WH,1);c.stroke()
def cloud(c,x,y,q,dark=0,al=1):
    B_=((-95,12,52),(-45,-26,66),(22,-42,78),(82,-8,58),(118,22,38),(-6,18,66),(56,22,52),(-60,24,46));a,b=mix(255,120,dark),mix(206,78,dark)
    for dx,dy,r in B_:c.new_path();c.arc(x+dx*q,y+(dy+14)*q,r*q,0,7);rgb(c,(b,b+6,b+14),al);c.fill()
    for dx,dy,r in B_:c.new_path();c.arc(x+(dx-4)*q,y+(dy-4)*q,r*q*.93,0,7);rgb(c,(a,a,a),al);c.fill()
def farm(c,x,y,q,g,t):                                 # house, barn and a field; g = how green
    c.save();c.translate(x,y);c.scale(q,q);gc=tuple(int(mix(a,b,g)) for a,b in zip((176,138,82),(84,158,58)));path(c,[(-420,60),(430,60),(560,250),(-560,250)],True);rgb(c,tuple(int(v*.62) for v in gc),1);c.fill()
    for r in range(5):
        yy=78+r*36;s_=1+r*.09
        for k in range(26):
            X=(-410+k*33)*s_;h=(30+8*math.sin(k*2.1+r))*(.45+.55*g)*s_;b=(1-g)*14*(1 if k%2 else -1)+4*math.sin(t*2+k*.7);path(c,[(X,yy+16),(X+b,yy+16-h)]);c.set_line_width(8*s_);rgb(c,gc,1);c.stroke()
    path(c,[(-150,60),(-150,-60),(60,-60),(60,60)],True);rgb(c,(214,196,168),1);c.fill();path(c,[(60,60),(60,-60),(130,-84),(130,36)],True);rgb(c,(164,144,118),1);c.fill();path(c,[(-172,-54),(-110,-146),(92,-168),(76,-58)],True);rgb(c,(128,70,48),1);c.fill();path(c,[(76,-58),(92,-168),(146,-80)],True);rgb(c,(96,52,38),1);c.fill()
    [(c.rectangle(a,-30,40,44),rgb(c,(70,86,104),1),c.fill()) for a in(-126,12)];c.rectangle(-62,-34,46,94);rgb(c,(96,60,40),1);c.fill();c.restore()
def dust(c,t,al):
    for x,y,z,w in RD[:70]:X=((x+t*(.10+.12*z))%1.3-.15)*W;Y=500+y*1500;r=120+190*z;g=C.RadialGradient(X,Y,0,X,Y,r);g.add_color_stop_rgba(0,.80,.58,.34,.20*al);g.add_color_stop_rgba(1,.80,.58,.34,0);c.set_source(g);c.rectangle(X-r,Y-r,2*r,2*r);c.fill()
def dim(c,a,b,u,col=WH):                              # measuring line between two screen points
    if u<=0:return
    x,y=mix(a[0],b[0],u),mix(a[1],b[1],u);gline(c,[a[:2],(x,y)],col,8);d=math.hypot(b[0]-a[0],b[1]-a[1]);nx,ny=-(b[1]-a[1])/d*26,(b[0]-a[0])/d*26
    for p in(a,(x,y)):path(c,[(p[0]-nx,p[1]-ny),(p[0]+nx,p[1]+ny)]);c.set_line_width(8);rgb(c,WH,1);c.stroke()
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
def splash(c,x,y,t,a,q=1):
    if t<a or t>a+1.6:return
    u=t-a;[(c.save(),c.translate(x,y),c.scale(1,.42),c.new_path(),c.arc(0,0,(30+330*k)*q,0,7),c.restore(),c.set_line_width(13*(1-k)+1),rgb(c,WH,.95*(1-k)),c.stroke()) for k in [clip(u*1.05-j*.18,0,1) for j in range(3)] if 0<k<1];rn=np.random.default_rng(6)
    for i in range(34):
        an=rn.random()*6.283;v=.5+rn.random();w=clip(u*1.5/(.8+.4*rn.random()),0,1);d=210*v*w*q;h=430*v*4*w*(1-w)*.62*q;s_=(8+15*rn.random())*q*(1-w*.5)
        if w<1:c.new_path();c.arc(x+d*math.cos(an),y+d*math.sin(an)*.42-h,s_,0,7);rgb(c,((255,255,255),(170,222,255),(110,190,250))[i%3],.95);c.fill()
gp=lambda g,L:[p for p in (g(*p) for p in L) if p[2]>.02]
P=lambda cam,L:[p for p in (cam(*p) for p in L) if 0<p[2]<12]
ST=json.load(open('/home/claude/states.json'));OKS=[max(p,key=len) for k,p in ST.items() if k not in('02','15','72','60','66','69','78')];pl=lambda k:max(ST[k],key=len)
def G_(t,*k):v=K(t,*[(q[0],q[1],q[2],math.log(q[3])) for q in k]);return Globe(v[0],v[1],math.exp(v[2]))
def states(c,cam,al,w=2.4):
    for q in OKS:
        L=P(cam,q)
        if len(L)>2:path(c,L);c.set_line_width(w);rgb(c,WH,al);c.stroke()
def fill(c,cam,L,col,al,w=0):
    Q=P(cam,L)
    if len(Q)>2 and al>0:
        path(c,Q,True);rgb(c,col,al);c.fill()
        if w:gline(c,Q,col,w,min(1,al*3),True)
def lp(l,x,y):return l.L0+x/l.S,math.degrees(2*math.atan(math.exp(math.radians(l.m0-y/l.S)))-math.pi/2)   # picture pixel to lon, lat
