"""War Short 1: How fast did Germany collapse after D-Day? Fronts: US War Department, Atlas of the World Battle Fronts in Semimonthly Phases (public domain)."""
import json,sys,os
_K=json.load(open('/home/claude/war/short1/words2.json'))
import size;size.tall(99.633)
size.DUR=_K['dur']
from engine import *
from scipy import ndimage as nd
import datetime as dtm
w=lambda i:_K['w'][i][1]
BASE=Lay(KIT+'data/map_eu.png',-35,74,50,0)
# ---------- fronts ----------
Z=np.load(KIT+'data/fronts.npz');S0=20;FL0=-11.;_pad=int(round((my(72)-my(67))*S0));FT=math.degrees(2*math.atan(math.exp(math.radians(my(67)+_pad/S0)))-math.pi/2);fh,fw=Z['land'].shape;fh+=_pad
_up=lambda a:np.pad(a,((_pad,0),(0,0)),mode='edge')
_lat=np.degrees(2*np.arctan(np.exp(np.radians(my(FT)-(np.arange(fh)+.5)/S0)))-np.pi/2);_lon=FL0+(np.arange(fw)+.5)/S0;LO,LA=np.meshgrid(_lon,_lat)
day=lambda s:(dtm.date(1900+int(s[:2]),int(s[2:4]),int(s[4:]))-dtm.date(1944,6,6)).days
KD=sorted(k for k in Z.files if k[0]=='4');DAYS=[day(k) for k in KD]
def sdf(a):return np.clip(nd.distance_transform_edt(a)-nd.distance_transform_edt(~a),-60,60).astype(np.float32)
_cf=KIT+'data/sdf_cache3.npz'
if os.path.exists(_cf):PHI=list(np.load(_cf)['p'])
else:
    PHI=[]
    landm=Z['land']&~Z['neu']
    for k in KD:
        a=Z[k].copy();LA_=LA[_pad:];LO_=LO[_pad:]
        if k=='440915':a[(LO_<4.7)&(LA_<48.2)&(LA_>42.5)]=False
        if k in('440606','440615','440715'):a[(LO_>-2.5)&(LO_<2.6)&(LA_>48.2)&(LA_<50.6)]=True
        i=nd.distance_transform_edt(~landm,return_distances=False,return_indices=True);PHI.append(_up(nd.gaussian_filter(sdf(a[i[0],i[1]]),1.1)))      # carry the front over the water, so coasts stay sharp
    _W=(LO<8)&(LA>42.5)&(LA<51.2);_j=DAYS.index(39);_x=(57-39)/(70-39);_p=PHI[_j]*(1-_x)+PHI[_j+1]*_x;_p=np.where(_W,PHI[_j],_p).astype(np.float32);PHI.insert(_j+1,_p)      # day 57: Brittany not yet entered
    np.savez(_cf+'.tmp.npz',p=np.array(PHI));os.replace(_cf+'.tmp.npz',_cf)
W_=json.load(open(KIT+'data/world_today.json'));NEU=['Sweden','Switzerland','Spain','Portugal','Turkey','Ireland','Liechtenstein','Andorra']
SL=40;lh,lw=int((my(FT)-my(34))*SL),int(57*SL)
def rast(names,v=255):
    m=np.zeros((lh,lw),np.uint8)
    for n in names:
        for r in W_.get(n,[]):
            q=np.array(r,float);x=(q[:,0]-FL0)*SL;y=np.array([(my(FT)-my(clip(a,-80,84)))*SL for a in q[:,1]]);cv2.fillPoly(m,[np.int32((np.clip(np.stack([x,y],1),-9999,9999)*16).round())],v,cv2.LINE_AA,4)
    return m
LAND=rast(list(W_));_n=rast(NEU);LAND=np.where((_n>127)|(rast(['Algeria','Tunisia','Morocco','Libya','Egypt','Syria','Lebanon','Israel','Iraq','Georgia','Jordan'])>127),0,LAND).astype(np.uint8);UKI=rast(['United Kingdom']);FREE5=cv2.GaussianBlur(cv2.resize(rast(['Denmark','Netherlands']),(fw,fh),interpolation=cv2.INTER_AREA).astype(np.float32)/255,(0,0),.8)      # free on 5 May 1945
AFR=rast(['Algeria','Tunisia','Morocco'])
# east or west side of the meeting line
_py=[34,40,42,44,45.7,47,48.5,49.7,50.5,51.6,52.5,53,54.2,56,70];_px=[19.5,19,16.8,14.2,13.7,14.6,14.4,13.5,12.9,12.95,12.1,11.9,11.4,11.2,11.2]
SIDE=(LO-np.interp(LA,_py,_px)).astype(np.float32)
Afw=lambda s:np.array([[1/s,0,FL0+.5/s],[0,1/s,-my(FT)+.5/s],[0,0,1.]])
BULGE=[(6.42,50.62),(6.0,50.46),(5.55,50.34),(5.05,50.27),(4.96,50.2),(5.1,50.1),(5.45,49.98),(5.9,49.87),(6.15,49.8),(6.5,49.8)]
if 57 not in DAYS:DAYS.insert(DAYS.index(39)+1,57)
def phi(d):
    i=int(np.clip(np.searchsorted(DAYS,d,'right')-1,0,len(DAYS)-2));u=clip((d-DAYS[i])/(DAYS[i+1]-DAYS[i]));p=PHI[i]*(1-u)+PHI[i+1]*u
    if d>331.5:p=p-130*R(d,331.5,333)*FREE5
    if d>335:p=p-130*R(d,335,336)
    return p
ODER=[(16.2,53.1),(15.0,52.95),(14.5,52.78),(14.43,52.64),(14.62,52.48),(14.72,52.3),(15.2,52.12),(16.2,52.0)]      # Red Army on the Oder at Kienitz and Kuestrin, 31 January 1945
LOD=[(1,[(-1.32,49.50),(-1.18,49.36),(-.95,49.33),(-.60,49.30),(-.38,49.27),(-.17,49.24),(-.12,49.36),(-.5,49.42),(-.95,49.45),(-1.15,49.52)]),
 (12,[(-1.75,49.45),(-1.45,49.28),(-1.12,49.17),(-.75,49.13),(-.42,49.19),(-.14,49.18),(-.05,49.36),(-.5,49.5),(-1.1,49.72),(-1.55,49.75)]),
 (48,[(-1.95,49.28),(-1.55,49.18),(-1.14,49.09),(-.75,49.06),(-.40,49.10),(-.12,49.16),(-.02,49.36),(-.5,49.55),(-1.15,49.8),(-2.1,49.8)]),
 (57,[(-1.75,48.66),(-1.42,48.66),(-1.05,48.88),(-.72,48.98),(-.38,49.06),(-.10,49.15),(0.0,49.36),(-.5,49.55),(-1.15,49.8),(-2.1,49.8)])]   # 6 June, 18 June, 24 July, 2 August 1944
RW,BW,AM=(226,48,52),(56,132,255),(255,190,60)
def front(f,cam,dw,de,al=1.,bulge=0.,wtint=.20,held=.46,pocket=0.,relief=0.):
    """dw, de = days after D-Day shown on the western and eastern side"""
    M=cam.H@Afw(S0);K=dict(dsize=(W,H),borderMode=cv2.BORDER_CONSTANT);side=cv2.warpPerspective(SIDE,M,flags=cv2.INTER_LINEAR,borderValue=30.,**K)
    p=cv2.warpPerspective(phi(dw),M,flags=cv2.INTER_CUBIC,borderValue=-60.,**K)
    if de!=dw:p2=cv2.warpPerspective(phi(de),M,flags=cv2.INTER_CUBIC,borderValue=-60.,**K);e=np.clip(side/1.0+.5,0,1);p=p*(1-e)+p2*e
    ld=cv2.warpPerspective(LAND,cam.H@Afw(SL),flags=cv2.INTER_LINEAR,borderValue=0,**K).astype(np.float32)/255
    uk=cv2.warpPerspective(UKI,cam.H@Afw(SL),flags=cv2.INTER_LINEAR,borderValue=0,**K).astype(np.float32)/255
    def shape_(P):
        b=np.zeros((H//2,W//2),np.uint8);cv2.fillPoly(b,[np.int32(np.array([cam(*q)[:2] for q in smooth(P,8)])*8)],255,cv2.LINE_8,4);b=b>0
        if not b.any():return None
        return cv2.GaussianBlur((cv2.distanceTransform(b.astype(np.uint8),2,3)-cv2.distanceTransform((~b).astype(np.uint8),2,3)),(0,0),1.5)
    if bulge>.01:
        b=shape_([(mix(6.55,lo,bulge) if lo<6.3 else lo,mix(50.2,la,.45+.55*bulge)) for lo,la in BULGE])
        if b is not None:p=np.maximum(p,cv2.resize(b,(W,H))*2*S0/cam.z)
    if pocket>.01:
        rx,ry=.135*pocket,.082*pocket;b=shape_([(5.72+rx*math.cos(a),50.0+ry*math.sin(a)) for a in np.linspace(0,2*math.pi,12,endpoint=False)])
        if b is not None:p=np.minimum(p,-cv2.resize(b,(W,H))*2*S0/cam.z)
        if relief>.01:
            lo_=49.72;up_=mix(49.74,50.0,relief);b=shape_([(5.56,lo_),(5.60,mix(lo_,up_,.6)),(5.66,up_),(5.78,up_),(5.84,mix(lo_,up_,.6)),(5.90,lo_)])
            if b is not None:p=np.minimum(p,-cv2.resize(b,(W,H))*2*S0/cam.z)
    if dw<71:
        D_=[q[0] for q in LOD];i=int(np.clip(np.searchsorted(D_,max(dw,1),'right')-1,0,2));u=clip((max(dw,1)-D_[i])/(D_[i+1]-D_[i]));b=shape_([(mix(a[0],e_[0],u),mix(a[1],e_[1],u)) for a,e_ in zip(LOD[i][1],LOD[i+1][1])])
        if b is not None:p=np.minimum(p,-cv2.resize(b,(W,H))*2*S0/cam.z)
    k_=min(R(de,237.5,240),1-R(de,276,282))
    if k_>.01:
        b=shape_([(mix(15.9,lo,k_),la) for lo,la in ODER])
        if b is not None:p=np.minimum(p,-cv2.resize(b,(W,H))*2*S0/cam.z)
    z=cam.z/S0;q=p*z;h_=np.clip(q/1.6+.5,0,1)*ld*(1-uk);E_=np.clip(side/.35+.5,0,1)*(1-uk);o=(1-np.clip(q/1.6+.5,0,1))*ld
    F=f[...,:3].astype(np.float32)
    def lay_(m,col,a,mult=.0):
        nonlocal F;m=(m*a*al)[...,None];c_=np.float32(col[::-1]);l=F.mean(2,keepdims=True)/255;F=F*(1-m)+(c_*(.55+.62*l))*m
    lay_(o*(1-E_),BW,wtint);lay_(o*E_,AM,wtint);lay_(h_,RW,held)
    ln=np.exp(-(q/5.5)**2)*ld*(1-uk);gl=np.exp(-(q/26.)**2)*ld*(1-uk)*np.where(q>-60,1,0)
    for m,a in((gl,.42),(ln,1.)):
        col=(np.float32(BW[::-1])*(1-E_[...,None])+np.float32(AM[::-1])*E_[...,None]);mm=(m*a*al)[...,None];F=F*(1-mm)+(col*(1. if a<1 else .45)+(0 if a<1 else 255*.55))*mm
    f[...,:3]=np.clip(F,0,255).astype(np.uint8);f[...,3]=255;return f
# ---------- numbers on screen ----------
GX=[0,49,70,87,101,193,223,240,282,299,313,323,336];GY=[1100,1000,850,640,600,480,470,365,310,200,80,0,0]
def date(d):q=dtm.date(1944,6,6)+dtm.timedelta(days=int(d+.5));return f'{q.day} {q.strftime("%B").upper()} {q.year}'
def panel(c,t,gap,d=None,al=1.,big=1.,lab='APPROX. GAP BETWEEN THE FRONTS'):
    if al<=0:return
    g=int(round(gap/10)*10);s=f'{g:,}';c.save();c.push_group()
    gr=C.LinearGradient(0,0,0,470);gr.add_color_stop_rgba(0,.02,.05,.10,.62);gr.add_color_stop_rgba(.6,.02,.05,.10,.34);gr.add_color_stop_rgba(1,.02,.05,.10,0);c.set_source(gr);c.rectangle(0,0,W,470);c.fill()
    a=text(s,168,WH,XB);b=text('MILES',64,(255,217,40),XB);p=56;tw=a[1]-2*p+b[1]-72+26;x=W/2-tw/2
    c.save();c.translate(W/2,262);c.scale(big,big);c.translate(-W/2,-262);c.set_source_surface(a[0],x-p,262-a[2]/2);c.paint();c.set_source_surface(b[0],x+a[1]-2*p+26-36,262+34-b[2]/2);c.paint();c.restore()
    e=text(lab,31,(214,226,240),SB);c.set_source_surface(e[0],W/2-e[1]/2,140-e[2]/2);c.paint()
    if d is not None:
        e=text(f'{date(d)}   ·   DAY {int(d+.5)}',42,WH,XB);c.set_source_surface(e[0],W/2-e[1]/2,386-e[2]/2);c.paint()
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
GL=[(0,-.9,49.35,24.2,51.0),(49,-.2,49.2,23.4,53.0),(70,1.4,48.5,20.2,50.0),(87,6.0,49.4,20.3,50.2),(101,7.0,50.7,20.7,50.3),(193,8.2,48.9,18.2,47.1),(223,8.1,48.9,18.3,47.8),(240,6.9,50.8,14.7,52.4),(282,7.0,51.6,14.1,52.8),(299,10.3,51.0,14.8,51.8),(313,12.2,52.3,14.1,52.5),(322.5,12.85,51.56,13.15,51.56),(336,13.,51.56,13.,51.56)]
def gapline(c,cam,d,al,t=0):
    if al<=0:return
    T_=[q[0] for q in GL];v=[np.interp(d,T_,[q[k] for q in GL]) for k in(1,2,3,4)];a,b=cam(v[0],v[1]),cam(v[2],v[3]);c.save();c.push_group();path(c,[a[:2],b[:2]]);c.set_line_width(17);rgb(c,(6,12,24),.5);c.stroke();path(c,[a[:2],b[:2]]);c.set_line_width(8);rgb(c,(255,217,40),1);c.stroke()
    for p in(a,b):rgb(c,(6,12,24),.5);c.arc(p[0],p[1]+3,19,0,7);c.fill();rgb(c,(255,217,40),1);c.arc(p[0],p[1],15,0,7);c.fill();rgb(c,(20,24,34),1);c.arc(p[0],p[1],7,0,7);c.fill()
    c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def plate(c,s,px,x,y,t,a,b):                                        # label on a dark see-through bar
    if not a<t<b:return
    q=text(s,px,WH,XB);p=max(36,px//3);al=R(t,a,a+.15)*(1-R(t,b-.15,b));w_=q[1]-2*p;c.save();rgb(c,(8,16,30),.80*al);rr_(c,x-w_/2-30,y-px*.86,w_+60,px*1.72,18);c.fill();c.set_source_surface(q[0],x-q[1]/2,y-q[2]/2);c.paint_with_alpha(al);c.restore()
def steps(t,*k):                                                    # date against time: never runs backward, stands still where two values are equal
    T_=[q[0] for q in k];i=int(np.clip(np.searchsorted(T_,t,'right')-1,0,len(k)-2));return mix(k[i][1],k[i+1][1],S(t,T_[i],T_[i+1]))
def mark(c):                                                       # small Full Arc mark, top right
    c.save();c.translate(W-132,58);a=text('THE FULL',20,WH,XB);c.set_source_surface(a[0],46-a[1]/2,-4-a[2]/2);c.paint_with_alpha(.72);rgb(c,WH,.72);c.rectangle(2,12,88,27);c.fill();a=text('ARC',20,(206,30,38),XB);c.set_source_surface(a[0],46-a[1]/2,25-a[2]/2);c.paint_with_alpha(.95);c.restore()
def arr(c,cam,P,u,col,w=26,al=1.,t=0):                              # broad attack arrow on the map with moving light
    if u<=.02 or al<=0:return
    Q=part([cam(*p)[:2] for p in smooth(P,16)],u)
    if len(Q)<3:return
    c.save();c.push_group();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);n=len(Q);a=math.atan2(Q[-1][1]-Q[max(0,n-5)][1],Q[-1][0]-Q[max(0,n-5)][0]);hx,hy=Q[-1];ca,sa=math.cos(a),math.sin(a);hd=[(hx+ca*w*1.9,hy+sa*w*1.9),(hx-sa*w*1.45,hy+ca*w*1.45),(hx+sa*w*1.45,hy-ca*w*1.45)]
    for off,cc,aa in((8,(6,12,24),.45),(0,WH,1),(-1,col,1)):
        g=0 if off<0 else 7
        L=[];Rr=[]
        for i,(x,y) in enumerate(Q):
            j,k=max(0,i-2),min(n-1,i+2);b=math.atan2(Q[k][1]-Q[j][1],Q[k][0]-Q[j][0]);ww=w*(.34+.36*i/(n-1))+g*.55;L.append((x-math.sin(b)*ww,y+math.cos(b)*ww+max(0,off)));Rr.append((x+math.sin(b)*ww,y-math.cos(b)*ww+max(0,off)))
        path(c,L+Rr[::-1],True);rgb(c,cc,aa);c.fill();path(c,[(x,y+max(0,off)) for x,y in hd],True);c.fill_preserve();c.set_line_width(g*1.6+3);c.stroke()
    path(c,Q);c.set_dash((24,70),-(t*170)%94);c.set_line_width(w*.24);rgb(c,WH,.6);c.stroke();c.set_dash([]);c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def span(c,cam,a,b,u,s,t,t0,t1,col=WH,dy=-62,px=58):                 # measuring line with a label
    if not t0<t<t1:return
    al=1-R(t,t1-.2,t1);A,B=cam(*a),cam(*b);c.save();c.push_group();dim(c,A,B,u,col);c.pop_group_to_source();c.paint_with_alpha(al);c.restore();lay(c,s,px,(A[0]+B[0])/2,(A[1]+B[1])/2+dy,t,t0+.15,t1,0)
def town(c,cam,s,lo,la,t,a,b,dx=0,dy=-46,px=46,col=WH):
    if not a<t<b:return
    k=max(.01,pop(t,a,.3))*(1-R(t,b-.15,b));x,y,_=cam(lo,la);rgb(c,(8,14,24),.5*k);c.arc(x,y+3,17*k+.1,0,7);c.fill();rgb(c,WH,k);c.arc(x,y,14*k+.1,0,7);c.fill();rgb(c,col if col!=WH else (30,36,48),k);c.arc(x,y,8*k+.1,0,7);c.fill();lay(c,s,px,x+dx,y+dy,t,a,b,0)
def gauge(c,x,y,q,v,t,al=1.,col=WH):                                # fuel gauge, v = 1 full, 0 empty
    if al<=0 or q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.push_group();rgb(c,(8,14,24),.82);c.arc(0,0,172,0,7);c.fill();c.set_line_width(9);rgb(c,WH,.95);c.arc(0,0,172,0,7);c.stroke()
    a0,a1=math.radians(205),math.radians(335);c.set_line_width(20);rgb(c,(235,240,248),.9);c.arc(0,14,118,a0,a1);c.stroke();rgb(c,(240,44,40),1);c.arc(0,14,118,a0,a0+.42);c.stroke()
    for s,a in(('E',a0-.02),('F',a1+.02)):e=text(s,56,(255,80,70) if s=='E' else WH,XB);c.set_source_surface(e[0],math.cos(a)*92-e[1]/2,14+math.sin(a)*92+44-e[2]/2);c.paint()
    a=mix(a0,a1,v)+.012*math.sin(t*31)*(v<.1);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(13);rgb(c,(255,70,55),1);c.move_to(0,40);c.line_to(math.cos(a)*112,14+math.sin(a)*112);c.stroke();rgb(c,WH,1);c.arc(0,40,17,0,7);c.fill()
    if v<.12 and (t*3)%1<.6:rgb(c,(255,60,50),1)
    else:rgb(c,(120,60,58),1)
    c.rectangle(-22,84,26,36);c.fill();c.rectangle(-18,76,18,9);c.fill();c.set_line_width(5);c.move_to(6,92);c.curve_to(20,92,16,116,22,116);c.stroke();c.pop_group_to_source();c.paint_with_alpha(al);c.restore()
def truck(c,x,y,a,q,al=1.):
    c.save();c.translate(x,y);c.rotate(a);c.scale(q*(1 if math.cos(a)>0 else 1),q if math.cos(a)>0 else -q);rgb(c,(6,10,18),.35*al);c.rectangle(-44,-16,92,42);c.fill();rgb(c,(96,108,58),al);c.rectangle(-46,-34,58,46);c.fill();rgb(c,(126,138,80),al);c.rectangle(-46,-40,58,20);c.fill();rgb(c,(82,94,50),al);c.rectangle(14,-24,30,36);c.fill();rgb(c,(190,214,230),al);c.rectangle(26,-20,14,13);c.fill()
    for X in(-30,-10,30):rgb(c,(20,20,22),al);c.arc(X,13,9.5,0,7);c.fill();rgb(c,(150,150,140),al);c.arc(X,13,3.6,0,7);c.fill()
    c.restore()
def barrel(c,x,y,q):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);rgb(c,(6,10,18),.35);c.rectangle(-17,-38,44,48);c.fill();rgb(c,(196,54,40),1);c.rectangle(-20,-42,40,46);c.fill();rgb(c,(232,92,70),1);c.rectangle(-20,-42,13,46);c.fill();rgb(c,(140,34,26),1)
    for Y in(-42,-27,-12,1):c.rectangle(-21,Y,42,4);c.fill()
    c.restore()
# ---------- 3D shots ----------
import glob
_clip={}
def clip3(name,u,zoom=1.):
    F=sorted(glob.glob(f'/home/claude/war/b3d/f/{name}_*.png'))
    if not F:return np.full((H,W,4),60,np.uint8)
    x=clip(u)*(len(F)-1);i=int(x);j=min(i+1,len(F)-1);g=x-i
    def ld(p):
        if p not in _clip:
            if len(_clip)>6:_clip.pop(next(iter(_clip)))
            a=cv2.imread(p).astype(np.float32)/255;a=np.clip((a-.46)*1.24+.46,0,1);l=a.mean(2,keepdims=True);a=np.clip(l+(a-l)*1.2,0,1);_clip[p]=(np.clip(cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4),0,1)*255).astype(np.uint8)
        return _clip[p]
    A,B=ld(F[i]),ld(F[j])
    if g<.02 or i==j:o=A
    else:                                                       # motion between two 3D frames
        k=(name,i)
        if _clip.get('k')!=k:
            d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);ga,gb=[cv2.resize(cv2.cvtColor(q,6),(W//2,H//2)) for q in(A,B)];_clip['k']=k;_clip['fl']=[cv2.resize(d.calc(p,q,None),(W,H))*2 for p,q in((ga,gb),(gb,ga))]
        X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));f1,f2=_clip['fl'];a=cv2.remap(A,X-f1[...,0]*g,Y-f1[...,1]*g,1,borderMode=1);b=cv2.remap(B,X-f2[...,0]*(1-g),Y-f2[...,1]*(1-g),1,borderMode=1);o=cv2.addWeighted(a,1-g,b,g,0)
    if zoom!=1:o=cv2.warpAffine(o,np.float32([[zoom,0,W*.56*(1-zoom)],[0,zoom,H*.44*(1-zoom)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=1)
    f=np.empty((H,W,4),np.uint8);f[...,:3]=o;f[...,3]=255;return f
_gr=np.random.default_rng(9);GRN=cv2.GaussianBlur(_gr.normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),1.1);GRN/=GRN.std()
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_VG=np.clip(1.06-.36*(((_xx/W-.5)/.72)**2+((_yy/H-.52)/.70)**2),.58,1)[...,None]
def moody(f,t,k=.74):
    a=f[...,:3].astype(np.float32)/255;l=a.mean(2,keepdims=True);a=l+(a-l)*.72;a=np.clip(a,0,1)**1.13*k*_VG;h=np.clip((l-.55)/.4,0,1);a=a*(1-h)+a*np.float32([.84,.95,1.10])*h;a=a*(1-.0)+np.float32([.030,.018,.008])*(1-l)
    n=int(t*24);g=GRN[(n*37)%64:(n*37)%64+H,(n*53)%64:(n*53)%64+W,None];f[...,:3]=np.clip((a+g*.010)*255,0,255).astype(np.uint8);return f
# ---------- cuts ----------
T_LAND=w(41)-.05;T_NOR=w(46)-.12;T_EAST=w(55)-.1;T_MID=w(78)-.1;T_TANK=w(112)-.12;T_FUEL=w(119)-.1;T_SLOW=w(132)-.12;T_JAN=w(180)-.12;T_BR=w(200)-.12;T_X=w(210)-.05;T_RH=w(214)+.12;T_MAR=w(215)-.1
T0=w(13)-.12
def A(t):                                                            # hook: the whole collapse in three seconds, back to day 0, the two sides, the number
    d=336*clip((t-.72)/2.36)**1.12*(1-S(t,3.45,T0-.02)) if t<T0 else 0
    cam=zc(t,(0,13.2,50.6,26.5,6,-3),(3.2,12.6,50.9,32,10,2),(T0+.3,12.6,50.6,27.5,10,1),(6.4,12.5,50.6,28.5,12,2),(8.6,11.9,50.9,29.5,10,0),(12.4,11.0,51.0,31,8,-1),(T_LAND+.3,5.0,50.6,48,8,-2))
    f=paint(cam,[BASE],fog=.25);front(f,cam,d,d,held=.50);c=ctx(f)
    a1=.95*S(t,w(13)-.1,w(17)+.35);a2=S(t,w(21)-.1,w(25)+.35);ou=1-R(t,w(34)+.2,w(34)+.6)
    arr(c,cam,[(-3.4,51.9),(-2.0,50.8),(-.9,49.7)],max(a1,.0),BW,30,ou,t);
    for P in([(36,56.2),(33.6,55.6),(32.0,55.1)],[(33,51.6),(30,51.3),(27.4,51.2)],[(34.5,48.3),(32.5,48.1),(30.8,47.9)]):arr(c,cam,P,a2,AM,27,ou,t)
    plate(c,'WESTERN ALLIES',42,250,655,t,w(14)-.1,w(34)+.5);plate(c,'SOVIETS',46,W-170,565,t,w(22)-.1,w(34)+.5)
    if t<T0:
        glow(c,f'{336-int(d+.5)} DAYS LEFT',150,W/2,300,t,-.2,T0,(255,60,50),-2);plate(c,date(d),54,W/2,1300,t,-.2,T0)
        rgb(c,RW,.95*(1-R(t,T0-.2,T0)));rr_(c,W/2-372,1381,38,38,8);c.fill();plate(c,'HELD BY GERMANY AND ITS ALLIES',36,W/2+30,1400,t,-.2,T0)
    gapline(c,cam,0,R(t,w(26),w(26)+.3))
    panel(c,t,1100,0,R(t,w(26)-.1,w(26)+.3),.9+.1*min(1.,max(0.,pop(t,w(26)-.1,.4)))+.15*math.sin(math.pi*R(t,w(30),w(33)+.2))+.13*math.sin(math.pi*R(t,w(34),w(36)+.5)))
    return f,c
def B_(t):                                                           # 3D landing boats
    f=moody(clip3('land',R(t,T_LAND,T_NOR)),t,1.0);c=ctx(f);year(c,'6 JUNE 1944',330,t,T_LAND+.1,T_NOR);plate(c,'NORMANDY',72,W/2,1330,t,w(45)-.05,T_NOR);return f,c
def N_(t):                                                           # seven weeks close to the beach
    u=R(t,T_NOR,T_EAST);d=steps(t,(T_NOR,1),(T_NOR+.35,1),(w(51),47),(w(53)-.05,48),(T_EAST,57));cam=zc(t,(T_NOR,-.75,49.15,215,14,-3),(w(52),-.7,49.05,190,16,0),(T_EAST,-.6,48.95,175,18,3));f=paint(cam,[BASE],fog=.3);front(f,cam,max(d,1.),16,held=.5);c=ctx(f)
    for i,(x1,y1) in enumerate(((-1.17,49.44),(-.87,49.40),(-.57,49.37),(-.45,49.36),(-.27,49.33))):arr(c,cam,[(x1+.10+(x1+.7)*.35,50.16),(x1+.03,49.85),(x1,y1+.07)],S(t,T_NOR-.35+.06*i,T_NOR+.35+.06*i),BW,15,1-R(t,w(49),w(50)),t)
    arr(c,cam,[(-1.2,49.22),(-1.27,49.0),(-1.36,48.80)],S(t,w(52)-.1,T_EAST-.05),BW,34,1,t)
    town(c,cam,'Caen',-.36,49.18,t,T_NOR+.5,T_EAST,92,40);town(c,cam,'Cherbourg',-1.62,49.63,t,T_NOR+.7,T_EAST,-150,4);nm(c,cam,'Paris',50,2.35,48.72,t,T_NOR+.4,T_EAST,0)
    hl(c,'7 WEEKS',150,t,w(49)-.05,T_EAST,BL,y=300);return f,c
_r=np.random.default_rng(4);UN=[(25.9+(i%7)*.98+(.45 if i//7%2 else 0)+_r.uniform(-.12,.12),52.75+(i//7)*.82+_r.uniform(-.1,.1),_r.uniform(0,1)) for i in range(28)];UN.sort(key=lambda q:-q[0])
def E_(t):                                                           # summer 1944 in the east
    d=mix(16,68,S(t,w(61)-.1,w(77)+.7));cam=zc(t,(T_EAST,29.5,54.0,46,16,4),(w(68),26.8,53.6,47,18,1),(T_MID,23.5,52.9,44,16,-3));f=paint(cam,[BASE],fog=.3);front(f,cam,30,d,held=.5);c=ctx(f)
    hl(c,'JUNE 1944: THE EAST',84,t,T_EAST+.05,w(61)-.1,AM,y=300)
    for i,P in enumerate(([(34.6,55.9),(31.5,55.2),(27.6,54.9)],[(34.2,54.1),(31,53.9),(27.2,53.7)],[(33.6,52.3),(30.5,52.6),(26.9,52.7)])):arr(c,cam,P,S(t,w(61)-.25+.08*i,w(64)+.1*i),AM,32,1-R(t,w(70),w(72)),t)
    pa_=R(t,T_EAST+.05,T_EAST+.3);rgb(c,(8,16,30),.55*pa_);rr_(c,178,384,W-356,246,22);c.fill()
    for i,(lo,la,h_) in enumerate(UN):                                # 28 division markers, going out one by one
        x,y=W/2+(i%7-3)*98,420+(i//7)*58;i=(i*11)%28;a=pop(t,T_EAST+.15+.02*i);k=R(t,w(72)-.1+.055*i,w(72)+.16+.055*i)
        if a<=0 or k>=1:continue
        c.save();c.translate(x,y-30*k);c.rotate(.5*k*(h_-.5));c.scale(1.12*a*(1+.35*k),1.12*a*(1+.35*k));al=1-k;rgb(c,(6,10,20),.45*al);c.rectangle(-25,-13,54,36);c.fill();rgb(c,mix(np.array((62,68,78)),np.array((255,220,180)),min(1,k*3)),al);c.rectangle(-27,-18,54,36);c.fill_preserve();c.set_line_width(4);rgb(c,WH,al);c.stroke();c.new_path();c.restore()
    hl(c,'28 GERMAN DIVISIONS',98,t,w(68)-.1,T_MID,(255,60,50),y=290)
    hl(c,'DESTROYED',150,t,w(77)-.08,T_MID,(255,60,50),y=560);town(c,cam,'Warsaw',21.01,52.23,t,w(69),T_MID,0,52)
    return f,c
def dayM(t):return steps(t,(T_MID,57),(w(80),70),(w(85)-.1,70),(w(86),80),(w(91)+.3,80),(w(95),101),(T_TANK,101))
def M_(t):                                                           # August and September: the gap falls
    d=dayM(t);cam=zc(t,(T_MID,11.8,50.0,29,10,2),(w(86),10.0,50.0,33,13,0),(w(97),13.0,50.2,32,12,-2),(T_TANK,9.5,50.2,37,12,-1));f=paint(cam,[BASE],fog=.25);front(f,cam,d,d);c=ctx(f)
    arr(c,cam,[(-1,48.8),(.6,48.5),(2.0,48.75)],S(t,w(85)-.5,w(87)),BW,24,1-R(t,w(92),w(92)+.4),t);arr(c,cam,[(2.6,48.9),(4.2,49.4),(5.6,49.9)],S(t,w(92)-.1,w(97)),BW,26,1-R(t,w(106),w(107)+.3),t)
    town(c,cam,'Paris',2.35,48.86,t,w(85)-.05,w(106),-20,62,54);nm(c,cam,'GERMANY',60,11.4,51.4,t,T_MID+.3,w(92),-2)
    hl(c,'OVER BY CHRISTMAS?',96,t,w(103)-.15,w(106)-.05,YL,y=1330)
    gapline(c,cam,d,1);panel(c,t,np.interp(d,GX,GY),d,1,1+.13*math.sin(math.pi*R(t,w(80),w(84)+.2))+.13*math.sin(math.pi*R(t,w(95),w(97)+.5)));return f,c
def G_A(t):                                                          # 3D tank without fuel
    f=moody(clip3('tank',R(t,T_TANK,T_FUEL)),t,1.02);c=ctx(f);gauge(c,W*.25,1330,1.05*max(.02,pop(t,w(112)+.05,.3)),.66*(1-S(t,w(113)-.1,w(118)+.15))+.10,t);glow(c,'RUNNING OUT OF GAS',100,W/2,300,t,w(115)-.05,T_FUEL,(255,60,50),-2);return f,c
RO=[(-1.2,49.33),(-.9,48.85),(.3,48.65),(1.6,48.5),(2.9,48.75),(4.2,48.95),(5.35,49.15),(6.05,49.1)]
def F_(t):                                                           # fuel in Normandy, trucks on a long road
    cam=zc(t,(T_FUEL,-.2,49.05,170,16,-3),(w(123),.8,48.95,140,16,-1),(w(125),2.15,48.95,112,16,0),(T_SLOW,2.2,48.95,109,17,2));f=paint(cam,[BASE],fog=.3);front(f,cam,101,101,held=.5);c=ctx(f);x,y,_=cam(-.95,49.3)
    Q=[cam(*p)[:2] for p in smooth(RO,14)];u=S(t,w(123),w(126));dash(c,part(Q,u),10,1,(255,236,140))
    k=0
    for r_ in range(4):
        for i in range(7-r_):
            a=pop(t,T_FUEL+.02+.035*k,.22);k+=1;barrel(c,x-10+(i-3)*40+r_*20,y-18-r_*40,a*.98)
    plate(c,'FUEL',58,x-10,y-240,t,T_FUEL+.1,T_SLOW)
    L=[0]
    for a,b in zip(Q,Q[1:]):L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    for i in range(5):
        v=(.05+i*.195+.030*(t-w(124)))
        if v>u or t<w(123)+.2:continue
        j=max(0,min(len(Q)-2,int(np.searchsorted(L,v*L[-1]))-1));g=(v*L[-1]-L[j])/max(1e-6,L[j+1]-L[j]);truck(c,mix(Q[j][0],Q[j+1][0],g),mix(Q[j][1],Q[j+1][1],g)-14,math.atan2(Q[j+1][1]-Q[j][1],Q[j+1][0]-Q[j][0])*.8,1.05)
    town(c,cam,"Patton's army",6.1,49.1,t,w(125)+.15,T_SLOW,-90,-64,50,BW);hl(c,'TOO FAR, TOO SLOW',92,t,w(127)-.1,T_SLOW,YL,y=300);return f,c
def dayS(t):return steps(t,(T_SLOW,101),(T_SLOW+.2,101),(w(154)-.3,191),(w(154),193),(T_JAN,193))
def L_(t):                                                           # autumn, then the Bulge
    d=dayS(t);cam=zc(t,(T_SLOW,13.0,49.9,33,12,1),(w(142),12.8,49.9,35,13,-1),(w(147),10.5,50.0,42,15,-1),(w(153),8.0,50.1,58,16,-2),(w(160),6.0,50.12,200,18,0),(w(170),5.85,50.1,215,20,3),(T_JAN,6.0,50.05,190,20,1));bu=S(t,w(161),w(165)+.3)*(1-.34*S(t,w(168),w(173)))
    f=paint(cam,[BASE],fog=.3);front(f,cam,d,d,held=.48,bulge=bu,pocket=S(t,w(160),w(161)+.2),relief=S(t,w(168),w(170)));c=ctx(f)
    gapline(c,cam,d,1-R(t,w(144),w(145)))
    for i,P in enumerate(([(13.2,51.9),(11.0,51.5),(8.0,50.75)],[(13.3,50.9),(11.0,50.6),(8.1,50.25)],[(13.0,49.9),(11.0,49.7),(8.2,49.75)])):arr(c,cam,P,S(t,w(146)-.1+.12*i,w(153)+.25),RE,26,1-R(t,w(156)-.1,w(157)),t)
    arr(c,cam,[(6.75,50.32),(6.1,50.22),(5.42,50.17)],S(t,w(161)-.1,w(165)+.25),RE,40,1-R(t,w(170),w(171)),t)
    for P in([(5.25,51.0),(5.42,50.8),(5.5,50.6)],[(5.6,49.25),(5.72,49.45),(5.72,49.66)]):arr(c,cam,P,S(t,w(167)-.1,w(169)+.2),BW,36,1,t)
    town(c,cam,'Bastogne',5.72,50.0,t,w(160)+.1,w(172)-.1,165,14,48,BW);nm(c,cam,'BELGIUM',70,4.35,50.78,t,w(157),w(163),-3)
    span(c,cam,(6.3,50.68),(5.0,50.52),S(t,w(163),w(165)+.2),' ',t,w(163),w(167)-.1,RE,-60,60)
    if t>w(163)+.1:a_,b_=cam(6.3,50.68),cam(5.0,50.52);plate(c,'50 miles',58,(a_[0]+b_[0])/2,(a_[1]+b_[1])/2-78,t,w(163)+.15,w(167)-.1)
    hl(c,'BATTLE OF THE BULGE',88,t,w(157)-.1,w(166)-.05,RE,y=300)
    pa=1-R(t,w(154)-.2,w(154)+.1);panel(c,t,np.interp(d,GX,GY),d,pa*R(t,T_SLOW-.05,T_SLOW+.15))
    if t>w(154):year(c,'16 DECEMBER 1944',330,t,w(154)-.02,w(157)-.12)
    a=pop(t,w(172)-.1,.3);gauge(c,W*.25,1330,1.05*max(.0,a),.55*(1-S(t,w(173),w(178)+.1))+.12,t);glow(c,'LOW ON GAS, TOO',104,W/2,300,t,w(176)-.1,T_JAN,(255,60,50),-2);return f,c
def dayJ(t):return steps(t,(T_JAN,220),(w(183)-.1,220),(w(190)+.1,240),(w(197)+.1,241),(w(199),274),(T_BR,274))
def J_(t):                                                           # January: from the Vistula to the Oder
    d=min(dayJ(t),274);cam=zc(t,(T_JAN,20.5,52.0,52,14,3),(w(184),20.0,52.1,54,16,2),(w(190),16.9,52.3,58,18,-1),(w(195),14.3,52.4,104,20,-3),(w(197)+.25,14.2,52.4,106,20,-2),(w(199)+.1,7.9,50.7,120,18,1),(T_BR,7.3,50.6,150,18,2));f=paint(cam,[BASE],fog=.3);front(f,cam,max(d,223),d,held=.5);c=ctx(f)
    for i,P in enumerate(([(21.9,52.6),(19,52.9),(15.5,52.85)],[(22.0,51.6),(19,51.9),(15.6,52.3)],[(21.9,50.5),(19.4,50.9),(16.9,51.3)])):arr(c,cam,P,S(t,w(183)-.1+.1*i,w(190)+.1),AM,32,1-R(t,w(191),w(192)+.3),t)
    town(c,cam,'Warsaw',21.01,52.23,t,T_JAN+.2,w(185)-.1,130,6);town(c,cam,'Berlin',13.4,52.52,t,w(184),w(198)+.1,-20,-54,56,RE);town(c,cam,'Remagen',7.23,50.58,t,w(199)-.05,T_BR,0,-62,70,BW)
    span(c,cam,(21.0,50.1),(14.75,49.9),S(t,w(185)-.1,w(190)),'300 miles',t,w(185)-.1,w(191),AM,64,62);plate(c,'IN 3 WEEKS',56,W/2,1330,t,w(188),w(191))
    span(c,cam,(14.40,52.60),(13.5,52.53),S(t,w(193)-.1,w(195)),'40 miles',t,w(193)-.1,w(198)+.1,YL,70,64)
    hl(c,'12 JANUARY 1945',104,t,T_JAN+.05,w(185)-.15,AM,y=300);hl(c,'7 MARCH 1945',110,t,w(198)-.05,T_BR,BL,y=300);return f,c
def R2_(t):                                                          # men running across
    f=moody(clip3('cross',.12+.88*R(t,T_X,T_RH+.15),1+.10*R(t,T_X,T_RH)),t,1.06);c=ctx(f);glow(c,'STILL STANDING',112,W/2,300,t,w(210)-.1,T_RH,BL,-2);return f,c
def R_(t):                                                           # 3D bridge
    f=moody(clip3('bridge',R(t,T_BR,T_X)*.7,1.28),t,1.02);c=ctx(f);glow(c,'REMAGEN',138,W/2,300,t,w(201)-.1,T_X,BL,-2);plate(c,'RIVER RHINE',56,W/2,1330,t,w(202),T_X);return f,c
def dayZ(t):return steps(t,(T_RH,275),(T_MAR,281),(w(216),282),(w(222)+.1,282),(w(224),299),(w(226)+.1,299),(w(228),313),(w(229)+.45,313),(w(235),318),(w(239)+.25,321.6),(w(242)+.05,323),(w(253),323.5))
def Z_(t):                                                           # Rhine to Torgau
    d=min(325,dayZ(t));cam=zc(t,(T_RH,8.2,50.8,84,16,2),(T_MAR,10.4,51.4,55,14,0),(w(222),11.0,51.5,52,12,-2),(w(229),12.2,51.5,58,13,0),(w(234),12.6,51.5,66,15,2),(w(239),13.0,51.55,150,20,3),(w(244),13.0,51.55,190,22,0),(w(248),12.95,51.5,150,16,-2),(w(253)+.5,12.9,50.9,42,10,0),(w(254),12.9,50.9,41,10,0))
    f=paint(cam,[BASE],fog=.28);front(f,cam,d,d,held=.5);c=ctx(f)
    arr(c,cam,[(6.9,50.5),(7.5,50.65),(8.3,50.75)],S(t,T_RH-.2,T_RH+.5),BW,38,1-R(t,w(217),w(218)),t)
    for P in([(8.0,51.9),(9.6,52.1),(11.0,52.4)],[(8.6,50.5),(10.2,50.8),(11.6,51.2)]):arr(c,cam,P,S(t,w(222),w(229)),BW,24,1-R(t,w(232),w(234)),t)
    arr(c,cam,[(15.6,51.6),(14.6,51.6),(13.75,51.58)],S(t,w(230),w(235)),AM,30,1-R(t,w(238),w(239)),t)
    gapline(c,cam,d,R(t,T_MAR-.1,T_MAR+.2)*(1-R(t,w(239)-.1,w(239)+.2)));town(c,cam,'Berlin',13.4,52.52,t,w(219),w(233),10,-76,50,RE)
    town(c,cam,'Torgau',13.0,51.56,t,w(239)-.1,w(252),0,-118,76)
    for s_,P,co in((-1,[(11.4,51.40),(11.8,51.47),(12.555,51.557)],BW),(1,[(14.6,51.63),(14.2,51.61),(13.445,51.563)],AM)):arr(c,cam,P,S(t,w(240)-.1,w(242)+.22),co,42,1-R(t,w(249),w(250)),t)
    if t>w(242):
        x,y,_=cam(13.0,51.56);q=R(t,w(242)+.1,w(242)+1.2);rgb(c,WH,.8*(1-q));c.set_line_width(10*(1-q)+1);c.arc(x,y,40+300*q,0,7);c.stroke()
    g=np.interp(d,GX,GY)
    g=0 if t>w(242)+.1 else max(g,10)
    if t>w(249)-.1:hl(c,'CUT IN TWO',132,t,w(251)-.1,w(254)-.1,RE,y=1330)
    panel(c,t,g,min(d,323),R(t,T_MAR-.1,T_MAR+.2),1+.35*math.sin(math.pi*R(t,w(247)-.05,w(249)))+.08*sum(math.sin(math.pi*R(t,w(i),w(j)+.3)) for i,j in((217,221),(225,226),(229,230))));return f,c
def Q_(t):                                                           # the end: thirteen more days
    d=steps(t,(w(254)-.2,323),(w(266)-.1,323),(w(269),334),(w(270)+.15,335),(w(272)+.1,336),(999,336));cam=zc(t,(w(254)-.15,12.9,50.9,41,10,0),(w(266),12.7,50.6,32,9,2),(size.DUR,13.3,50.6,27.5,8,-3));f=paint(cam,[BASE],fog=.25);front(f,cam,d,d,held=.50,wtint=.22);c=ctx(f)
    glow(c,'323 DAYS',165,W/2,300,t,w(256)-.15,w(266)-.05,BL,-2);plate(c,'to close the gap',58,W/2,440,t,w(262)-.1,w(266)-.05)
    if t>w(266)-.1:glow(c,f'DAY {int(d+.5)}',175,W/2,300,t,w(266)-.1,99.9,YL,-2);plate(c,date(d),58,W/2,450,t,w(266)-.05,999)
    if t>w(271):
        glow(c,'GERMANY',170,W/2,1130,t,w(271),999,RE,-2);glow(c,'SURRENDERS',150,W/2,1290,t,w(271)+.08,999,RE,-2)
    return f,c
SCN0=[A,B_,N_,E_,M_,G_A,F_,L_,J_,R_,R2_,Z_,Q_]
CUT=[T_LAND,T_NOR,T_EAST,T_MID,T_TANK,T_FUEL,T_SLOW,T_JAN,T_BR,T_X,T_RH,w(254)-.15]
def _m(fn):
    def g(t):f,c=fn(t);mark(c);return f,c
    return g
SCN=[_m(q) for q in SCN0]
