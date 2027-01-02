"""War Short 2: the torpedo that failed on perfect hits (USS Tinosa, 24 July 1943)."""
import json,sys,os,glob
_K=json.load(open('/home/claude/war/short2/words2.json'))
import size;size.tall(102.3);size.DUR=_K['dur']
from engine import *
import war
w=lambda i:_K['w'][i][1];B3='/home/claude/war/b3d/'
_p=cv2.imread(KIT+'data/map_pac.png').astype(np.float32);_l=_p.mean(2,keepdims=True);_p=np.clip((_l+(_p-_l)*.92)*1.28+np.float32([16,12,4]),0,255).astype(np.uint8);PAC=Lay(_p,108,76,36,0)
GR=(70,214,120);YL=(255,217,40)
# ---------- helpers shared with War Short 1 ----------
_s=open(KIT+'scenes/germany.py').read()
def _take(a,b):exec(_s[_s.index(a):_s.index(b)],globals())
_take('def plate(','def steps(');_take('def steps(','def mark(');_take('def mark(','def arr(');_take('def span(','def town(');_take('def town(','def gauge(')
_take('_clip={}','_gr=np.random')
_take('_gr=np.random','# ---------- cuts')
def clip3(name,u,zoom=1.,cx=.56,cy=.46,flip=False):
    F=sorted(glob.glob(B3+f'f2/{name}_[0-9]*.png'))
    if not F:F=sorted(glob.glob(B3+f'tst/{name}_[0-9]*.png'))
    if not F:f=np.full((H,W,4),60,np.uint8);f[...,3]=255;return f
    x=clip(u)*(len(F)-1);i=int(x);j=min(i+1,len(F)-1);g=x-i
    def ld(p):
        if p not in _clip:
            if len(_clip)>6:_clip.pop(next(iter(_clip)))
            a=cv2.imread(p).astype(np.float32)/255;a=np.clip((a-.42)*1.20+.42,0,1);l=a.mean(2,keepdims=True);a=np.clip(l+(a-l)*1.22,0,1);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);a=a+(a-cv2.GaussianBlur(a,(0,0),2.2))*.45;_clip[p]=(np.clip(a,0,1)*255).astype(np.uint8)
        return _clip[p]
    A,B=ld(F[i]),ld(F[j])
    if g<.02 or i==j:o=A
    else:
        k=(name,i)
        if _clip.get('k')!=k:
            d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);ga,gb=[cv2.resize(cv2.cvtColor(q,6),(W//2,H//2)) for q in(A,B)];_clip['k']=k;_clip['fl']=[cv2.resize(d.calc(p,q,None),(W,H))*2 for p,q in((ga,gb),(gb,ga))]
        X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));f1,f2=_clip['fl'];a=cv2.remap(A,X-f1[...,0]*g,Y-f1[...,1]*g,1,borderMode=1);b=cv2.remap(B,X-f2[...,0]*(1-g),Y-f2[...,1]*(1-g),1,borderMode=1);o=cv2.addWeighted(a,1-g,b,g,0)
    if zoom!=1:o=cv2.warpAffine(o,np.float32([[zoom,0,W*cx*(1-zoom)],[0,zoom,H*cy*(1-zoom)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=1)
    f=np.empty((H,W,4),np.uint8);f[...,:3]=o;f[...,3]=255;return f
def piece(t,*k):                                                 # piecewise straight clip position
    return float(np.interp(t,[q[0] for q in k],[q[1] for q in k]))
def film(name,u,t,k=1.,**z):f=moody(clip3(name,u,**z),t,k);return f
def motes(c,t,n=46,al=.5,seed=3):                                   # floating specks under water
    r=np.random.default_rng(seed);p=r.random((n,5))
    for a,b,d,e,g in p:
        x=(a*W+t*(20+60*d)+14*math.sin(t*1.3+g*9))%W;y=(b*H-t*(14+34*e))%H;rgb(c,(205,240,240),al*(.15+.55*g));c.arc(x,y,1.2+3.6*d*d,0,7);c.fill()
def rays(f,t,al=.16):                                              # soft light from the surface
    yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);a=(xx-W*.10)/(yy+260);m=np.clip(np.sin(a*34+t*.5)*.5+np.sin(a*71-t*.33)*.35+.15,0,1)*np.clip(1-yy/(H*.20),0,1)**1.3;m=cv2.resize(cv2.GaussianBlur(m,(0,0),3),(W,H))[...,None]*al;F=f[...,:3].astype(np.float32);f[...,:3]=np.clip(F+m*np.float32([215,235,175]),0,255).astype(np.uint8);return f
def flash(f,t,t0,d=.5,col=(255,190,110),pw=1.):
    u=(t-t0)/d
    if 0<=u<1:k=pw*(1-u)**2;f[...,:3]=np.clip(f[...,:3]*(1-k)+np.float32(col[::-1])*k+40*k,0,255).astype(np.uint8)
    return f
def shake(f,t,t0,a=16,d=.45):
    u=(t-t0)/d
    if 0<=u<1:f[...,:3]=cv2.warpAffine(f[...,:3],np.float32([[1.02,0,-W*.01+a*(1-u)**2*math.sin(t*77)],[0,1.02,-H*.01+a*(1-u)**2*math.cos(t*91)]]),(W,H),borderMode=1)
    return f
def xmark(c,x,y,r,q,col=RE,ok=False):
    if q<=.02:return
    c.save();c.translate(x,y);c.scale(q,q);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for wd,cc,a in((r*.62,(8,14,26),.55),(r*.40,col,1)):
        c.new_path();c.set_line_width(wd);rgb(c,cc,a)
        if ok:c.move_to(-r*.8,0);c.line_to(-r*.2,r*.6);c.line_to(r*.9,-r*.7)
        else:c.move_to(-r*.7,-r*.7);c.line_to(r*.7,r*.7);c.move_to(r*.7,-r*.7);c.line_to(-r*.7,r*.7)
        c.stroke()
    c.restore()
def sprite(p,hh=None):
    a=cv2.imread(B3+p,-1)
    if hh:a=cv2.resize(a,None,fx=hh,fy=hh,interpolation=cv2.INTER_AREA)
    a=a.astype(np.float32);a[...,:3]*=a[...,3:]/255;a=np.ascontiguousarray(a.clip(0,255).astype(np.uint8));return C.ImageSurface.create_for_data(a,C.FORMAT_ARGB32,a.shape[1],a.shape[0]),a.shape[1],a.shape[0],a
TK=sprite('sp_tanker.png');TP=sprite('sp_torp.png');SEA=cv2.imread(B3+'sp_sea.png');SEA=cv2.resize(SEA,(1500,2400),interpolation=cv2.INTER_CUBIC).astype(np.float32);SEA=np.clip(SEA*np.float32([1.28,1.05,.62])*.86+np.float32([26,12,0]),0,255);_m=cv2.GaussianBlur(SEA,(0,0),30);SEA=np.clip(_m*1.05+(SEA-_m)*2.1,0,255).astype(np.uint8)
def TV(c,k=1.17):c.save();c.translate(W*.52,985);c.scale(k,k);c.translate(-W*.545,-930)
def blit(c,S_,x,y,a,q,al=1.,sh=0):
    for p in range(2 if sh else 1):
        c.save();c.translate(x+(sh if sh and p==0 else 0),y+(sh if sh and p==0 else 0));c.rotate(a);c.scale(q,q)
        if sh and p==0:rgb(c,(2,8,18),.38*al);c.mask_surface(S_[0],-S_[1]/2,-S_[2]/2)
        else:c.set_source_surface(S_[0],-S_[1]/2,-S_[2]/2);c.paint_with_alpha(al)
        c.restore()
def seatop(t,z=1.,ox=0,oy=0):
    M=np.float32([[z,0,W/2-750*z+ox+10*math.sin(t*.4)],[0,z,H/2-1200*z+oy-7*t%40*0+12*math.cos(t*.33)]]);o=cv2.warpAffine(SEA,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);f=np.empty((H,W,4),np.uint8);f[...,:3]=(o*_VG).astype(np.uint8);f[...,3]=255;return f
def sub(c,x,y,a,q=1.9,al=1.,top=.84):                                       # submarine seen through the water
    c.save();c.translate(x,y);c.rotate(a);c.scale(q,q);c.push_group()
    for k,(cc,e) in enumerate((((3,20,38),7),((70,104,122),0),((112,150,164),-5))):
        L,B=100+e*.8,11.5+e*.45;c.new_path();c.move_to(L,0);c.curve_to(L*.86,-B,L*.5,-B,L*.1,-B);c.line_to(-L*.45,-B*.9);c.curve_to(-L*.8,-B*.6,-L*.95,-B*.2,-L,0);c.curve_to(-L*.95,B*.2,-L*.8,B*.6,-L*.45,B*.9);c.line_to(L*.1,B);c.curve_to(L*.5,B,L*.86,B,L,0);c.close_path();rgb(c,cc,.55 if k==0 else 1);c.fill()
    rgb(c,(30,50,64),1);rr_(c,-14,-6.5,38,13,6);c.fill();rgb(c,(120,150,160),1);rr_(c,-8,-4,20,8,4);c.fill();rgb(c,(40,62,76),1);c.rectangle(-94,-15,9,30);c.fill();c.rectangle(66,-15,7,30);c.fill();c.pop_group_to_source();c.paint_with_alpha(top*al);c.restore()
def track(c,a,b,u,t,al=1.,col=(235,250,255),sz=.085):                  # torpedo with its bubble track, a to b in pixels
    if u<=0 or al<=0:return
    u=min(u,1);x,y=mix(a[0],b[0],u),mix(a[1],b[1],u);an=math.atan2(b[1]-a[1],b[0]-a[0]);c.save();g=C.LinearGradient(a[0],a[1],x,y);g.add_color_stop_rgba(0,.9,.98,1,.05*al);g.add_color_stop_rgba(1,.92,.99,1,.75*al);c.set_source(g);c.set_line_cap(C.LINE_CAP_ROUND)
    for k,wd in enumerate((17,7)):c.set_line_width(wd);c.move_to(*a);c.line_to(x-38*math.cos(an),y-38*math.sin(an));c.stroke()
    c.restore();r=np.random.default_rng(5);d=math.hypot(x-a[0],y-a[1])
    for q in range(int(d/13)):v=r.random();z=r.uniform(-1,1)*11;rgb(c,WH,.5*al*v);c.arc(mix(a[0],x,v*.95)-math.sin(an)*z,mix(a[1],y,v*.95)+math.cos(an)*z,2+3*r.random(),0,7);c.fill()
    if u<1:blit(c,TP,x-30*math.cos(an),y-30*math.sin(an),an,sz,al,5)
def burst(c,x,y,t,t0,q=1.):                                         # explosion seen from above
    u=t-t0
    if not 0<u<2.4:return
    r=np.random.default_rng(int(t0*100));g=1-math.exp(-u*6);a=max(0,1-u/2.3)
    for k in range(3):
        c.push_group()
        for i in range(26):
            an=i/26*6.283+r.random()*.3;R_=(95-22*k)*q*g*r.uniform(.72,1.12);s=(34-7*k)*q*(.5+.7*g)*r.uniform(.7,1.2);cc=((236,246,250),(255,196,96),(255,120,40))[k];rgb(c,cc,1);c.arc(x+math.cos(an)*R_*(1-.28*k),y+math.sin(an)*R_*(1-.28*k),s,0,7);c.fill()
        c.pop_group_to_source();c.paint_with_alpha(a*.80 if k==0 else max(0,1-u*(1.1+.5*k)))
    if u<.16:rgb(c,(255,250,225),1-u/.16);c.arc(x,y,150*q,0,7);c.fill()
def tkwake(c,x,y,t,al):
    if al<=0:return
    r=np.random.default_rng(2)
    for i in range(150):
        v=(r.random()+t*.16)%1;s=1 if i%2 else -1;rgb(c,(236,246,250),.42*al*(1-v)**1.2);c.arc(x+s*(38+78*v)+r.uniform(-16,16)*(1+v),y+300+v*560,7+15*v*r.random(),0,7);c.fill()
# ---------- cuts ----------
T_M1=w(17)-.17;T_TR=w(29)-.10;T_TK=w(45)-.12;T_T1=w(60)-.10;T_T2=w(78)-.08;T_H1=w(99)-.06;T_T3=w(102)-.06;T_H2=w(107)-.10;T_T4=w(109)-.08;T_L=w(122)-.08;T_RT=w(132)-.10;T_HW=w(144)-.10;T_CL=w(148)-.08;T_C2=w(154)-.05;T_P=w(158)-.10;T_J=w(176)-.06;T_G=w(196)-.08;T_D=w(206)-.10;T_A=w(217)-.10;T_BN=w(235)-.10;T_E=w(265)-.10;T_BM=w(279)-.03
HU=1.9/(49/12)                                                   # place of the impact inside the "hit" clip
def under(f,t):f=rays(f,t);c=ctx(f);motes(c,t);return f,c
def A(t):                                                          # hook: the perfect hit that does nothing
    T0=w(9)-.22;u=piece(t,(0,.02),(T0,HU),(T_M1,.97));f=film('hit',u,t,1.0,zoom=1+.05*S(t,T0,T_M1));f=shake(f,t,T0,13,.4);f,c=under(f,t)
    if t>=T0:
        q=R(t,T0,T0+.7);x,y=W*.80,H*.515;rgb(c,WH,.75*(1-q));c.set_line_width(9*(1-q)+1);c.new_path();c.arc(x,y,20+210*q,0,7);c.stroke()
    glow(c,'PERFECT HIT',142,W/2,300,t,w(4)-.05,T0+.02,YL,-2);glow(c,'NOTHING',186,W/2,300,t,T0+.06,w(13)-.05,(255,60,50),-2);glow(c,'CLANG',190,W/2,300,t,w(15)+.20,T_M1,(255,217,40),-2);return f,c
SUBS=[(141.5,25.5,-.6),(150.5,33.0,.4),(137.5,12.5,2.6),(160.5,21.0,2.2),(147.9,6.9,.2),(133.5,4.5,-.4)]
def M1(t):                                                         # crews all over the Pacific report duds
    cam=zc(t,(T_M1,158,20,17,8,-3),(w(23),153,16,20,9,0),(w(26),148.6,7.6,74,12,2),(T_TR,148.9,7.3,92,13,2));f=paint(cam,[PAC],fog=.2);c=ctx(f);o=1-R(t,w(23),w(23)+.5)
    for i,(lo,la,a) in enumerate(SUBS):
        x,y,_=cam(lo,la);q=pop(t,T_M1+.05+.12*i,.3)*(1 if i==4 else o)
        if q<=.02:continue
        sub(c,x,y,a,1.0*q*(1+.35*S(t,w(23),T_TR)*(i==4)));k=pop(t,w(17)+.30+.2*i,.28)*o;xmark(c,x+52,y-52,24,k)
    hl(c,'DUD AFTER DUD',118,t,w(17)-.05,w(23)-.15,(255,60,50),y=300);hl(c,'ONE CAPTAIN',132,t,w(24)-.05,T_TR,YL,y=300);return f,c
TR=(151.8,7.4);PT=(147.87,6.93)
def M2(t):                                                         # date and place
    cam=zc(t,(T_TR,149.6,7.9,86,12,2),(w(41),150.3,7.3,118,15,-2),(w(44),148.4,6.95,170,17,0),(T_TK,148.1,6.95,235,18,2));f=paint(cam,[PAC],fog=.2);c=ctx(f);year(c,'24 JULY 1943',330,t,w(29)-.02,w(41)-.25)
    town(c,cam,'Truk',*TR,t,w(39)-.1,w(45),0,-64,86,RE)
    if t>w(37)-.1:
        x,y,_=cam(*TR);q=R(t,w(37)-.1,w(38)+.5);rgb(c,RE,.55*(1-q));c.set_line_width(7);c.new_path();c.arc(x,y,30+170*q,0,7);c.stroke()
    plate(c,'JAPANESE NAVAL BASE',44,W/2,1330,t,w(37)-.05,w(42))
    x,y,_=cam(*PT);q=pop(t,w(42)-.05,.35);sub(c,x,y,.35,1.9*max(.02,q),1,.95) if q>.02 else None;hl(c,'USS TINOSA',138,t,w(44)-.06,T_TK,BL,y=300);return f,c
def TKR(t):                                                        # 3D tanker through the eyes of the periscope
    u=R(t,T_TK,T_T1);f=film('tanker',u,t,1.02,zoom=1.0+.10*u,cx=.5,cy=.52);c=ctx(f);glow(c,'TONAN MARU NO. 3',102,W/2,300,t,w(50)-.05,w(54)-.08,RE,-2);glow(c,'19,000 TONS',146,W/2,300,t,w(54)-.05,w(57)-.02,YL,-2);glow(c,'NO ESCORT',150,W/2,300,t,w(58)-.05,T_T1,GR,-2);return f,c
TX,TY=720,860                                                     # tanker on the top view
def ship(c,t,mv,y=TY,roll=0):tkwake(c,TX,y,t,mv);blit(c,TK,TX,y,roll,.47,1,16)
def arc90(c,x,y,a0,a1,r,col,q):
    if q<=0:return
    c.save();c.set_line_width(9);rgb(c,col,q);c.new_path();c.arc(x,y,r,a0,a0+(a1-a0)*q);c.stroke();c.restore()
S1=(235,1480);HA,HB=(TX-50,TY+170),(TX-48,TY+255)
def T1(t):                                                         # two shots from a bad angle
    z=1.06+.05*R(t,T_T1,T_T2);mv=1-S(t,w(72),w(77));f=seatop(t,z,0,30*(t-T_T1)*.6);f=flash(f,t,w(72),.35,pw=.5);f=shake(f,t,w(72),15);c=ctx(f);TV(c);a=math.atan2(HA[1]-S1[1],HA[0]-S1[0]);ship(c,t,mv);sub(c,*S1,a,1.75)
    n=(S1[0]+120*math.cos(a),S1[1]+120*math.sin(a))
    track(c,n,HA,(t-w(65))/(w(72)-w(65)),t,1-R(t,w(72)+.5,w(73)+.5));track(c,(n[0]+26,n[1]+30),HB,(t-w(65)-.4)/(w(72)-w(65)),t,1-R(t,w(72)+.9,w(73)+.9))
    burst(c,HA[0]+8,HA[1],t,w(72),1.1);burst(c,HB[0]+8,HB[1],t,w(72)+.4,1.15)
    lay(c,'USS Tinosa',50,S1[0]+70,S1[1]+150,t,T_T1+.1,T_T2,0);lay(c,'tanker',50,TX+185,TY-60,t,T_T1+.1,T_T2,0)
    c.restore();glow(c,'BAD ANGLE',150,W/2,300,t,w(68)-.08,w(70)-.05,(255,140,50),-2);glow(c,'2 EXPLODE',156,W/2,300,t,w(71)+.25,w(75)-.05,GR,-2);glow(c,'DEAD IN THE WATER',100,W/2,300,t,w(76)-.1,T_T2,BL,-2);return f,c
S2=(245,TY+20);HC=(TX-52,TY+20)
def T2(t):                                                         # now a perfect right angle
    f=seatop(t,1.11);c=ctx(f);TV(c);ship(c,t,0);u=S(t,w(83)-.1,w(88)+.1);p=[(S1[0],S1[1]),(110,1330),(70,1020),(S2[0],S2[1])];k=[(1-u)**3,3*u*(1-u)**2,3*u*u*(1-u),u**3];x=sum(a*q[0] for a,q in zip(k,p));y=sum(a*q[1] for a,q in zip(k,p));a0=math.atan2(HA[1]-S1[1],HA[0]-S1[0]);an=a0+(-math.pi/2-a0)*math.sin(math.pi*min(1,u*1.0))**1*.9 if u<.5 else mix(-math.pi/2,0,S(u,.5,1))
    if 0<u<1:
        an=math.atan2(sum(3*b for b in[(1-u)**2*(p[1][1]-p[0][1]),2*u*(1-u)*(p[2][1]-p[1][1]),u*u*(p[3][1]-p[2][1])]),sum(3*b for b in[(1-u)**2*(p[1][0]-p[0][0]),2*u*(1-u)*(p[2][0]-p[1][0]),u*u*(p[3][0]-p[2][0])]));an=mix(an if an<1 else an-2*math.pi,0,S(u,.62,1))
        if u<.18:an=mix(a0,an,u/.18)
    sub(c,x,y,an if u>0 else a0,1.75)
    if t>w(89)-.1:
        al=1-R(t,w(98)-.2,w(98));c.save();c.push_group();dim(c,(S2[0]+185,S2[1]-120),(HC[0],HC[1]-120),S(t,w(89)-.1,w(91)+.1),YL);c.pop_group_to_source();c.paint_with_alpha(al);c.restore();plate(c,'half a mile',54,(S2[0]+185+HC[0])/2,S2[1]-195,t,w(89),w(98)-.05)
    if t>w(94)-.1:
        q=R(t,w(94)-.1,w(95)+.1);rgb(c,GR,.95*q);c.set_line_width(10);c.new_path();c.move_to(HC[0],HC[1]+84*q);c.line_to(HC[0]-84*q,HC[1]+84*q);c.line_to(HC[0]-84*q,HC[1]);c.stroke();lay(c,'90°',96,HC[0]-165,HC[1]+150,t,w(95)-.08,T_H1,0)
    track(c,(S2[0]+175,S2[1]),HC,(t-w(98)+.05)/(T_H1-w(98)+.05),t);c.restore();glow(c,'THE PERFECT SHOT',104,W/2,300,t,w(93)-.05,T_H1,GR,-2);return f,c
def H1(t):
    T0=w(100)+.28;f=film('hit',piece(t,(T_H1,HU-.05),(T0,HU),(T_T3,HU+.30)),t,1.0,zoom=1.30,cx=.86,cy=.50);f=shake(f,t,T0,15);f,c=under(f,t);glow(c,'HIT',190,W/2,300,t,w(100)-.02,w(101)-.06,YL,-2);glow(c,'NOTHING',186,W/2,300,t,w(101)-.03,T_T3,(255,60,50),-2);return f,c
def T3(t):
    f=seatop(t,1.14);c=ctx(f);TV(c);ship(c,t,0);sub(c,*S2,0,1.75);xmark(c,HC[0]-8,HC[1],30,pop(t,T_T3+.05,.25));track(c,(S2[0]+175,S2[1]+20),(HC[0],HC[1]+95),(t-w(103)+.05)/(T_H2-w(103)+.05),t);c.restore();glow(c,'AGAIN',180,W/2,300,t,w(104)-.06,T_H2,YL,-2);return f,c
def H2(t):
    T0=w(107)+.24;f=film('hit',piece(t,(T_H2,HU-.05),(T0,HU),(T_T4,HU+.34)),t,.98,zoom=1.75,cx=.95,cy=.50);f=shake(f,t,T0,18);f,c=under(f,t);glow(c,'NOTHING',196,W/2,300,t,w(108)-.04,T_T4,(255,60,50),-2);return f,c
def T4(t):                                                         # every perfect shot is a dud, the two bad ones worked
    f=seatop(t,1.12);c=ctx(f);TV(c);ship(c,t,0);sub(c,*S2,0,1.75)
    for i in range(8):
        y=TY-215+i*57;t0=T_T4+.02+.19*i;track(c,(S2[0]+175,S2[1]),(TX-58,y),(t-t0)/.34,t,.55*(1-R(t,t0+.5,t0+1.1)),sz=.06);xmark(c,TX-70,y,21,pop(t,t0+.34,.22))
    q=pop(t,w(117)-.08,.3)
    for j,p in enumerate((HA,HB)):
        if q>.02:c.save();rgb(c,GR,.9);c.set_line_width(8);c.new_path();c.arc(TX+4,p[1]+34,44*q,0,7);c.stroke();c.restore();xmark(c,TX+4,p[1]+34,26,pop(t,w(117)-.02+.14*j,.3),GR,True)
    c.restore();glow(c,'EVERY ONE A DUD',112,W/2,300,t,w(110)-.05,w(115)-.05,(255,60,50),-2);glow(c,'ONLY THE BAD SHOTS WORKED',76,W/2,300,t,w(115)-.02,T_L,GR,-2);return f,c
def L1(t):                                                         # the last torpedo
    f=seatop(t,1.3);F=f[...,:3].astype(np.float32);f[...,:3]=(F*.42).astype(np.uint8);c=ctx(f);q=pop(t,w(125)-.1,.45) if t>w(125)-.1 else 0
    k=S(t,T_L,w(124));
    if t<w(125):sub(c,W*.42+20*k,900,0,3.1,1-R(t,w(125)-.25,w(125)-.02));glow(c,'HE STOPS',158,W/2,300,t,w(124)-.1,w(125)-.05,BL,-2)
    if q>.02:
        g=C.RadialGradient(W/2,900,40,W/2,900,620);g.add_color_stop_rgba(0,.45,.75,.85,.42*q);g.add_color_stop_rgba(1,.1,.3,.4,0);c.set_source(g);c.rectangle(0,280,W,1240);c.fill();blit(c,TP,W/2+10*math.sin(t),900+8*math.sin(t*1.7),-.20+.02*math.sin(t*.9),.66*q,1,22)
        glow(c,'1 LEFT',200,W/2,300,t,w(126)-.02,w(129)-.06,YL,-2);glow(c,'MARK 14',170,W/2,300,t,w(129)-.03,T_RT,YL,-2)
    return f,c
HN=(202.05,21.35)
def RT(t):                                                         # home to Hawaii
    cam=zc(t,(T_RT,152,9.5,26,10,-3),(w(136),166,13.5,13.8,8,0),(w(141),178,15.5,11.9,7,1),(T_HW,180,16,11.7,7,1));f=paint(cam,[PAC],fog=.2);c=ctx(f);P=[PT,(160,10.5),(175,15.6),(190,19.3),HN];u=S(t,T_RT+.1,w(141)+.1);x,y,a=war.route(c,cam,P,u,(255,255,255),9);blit(c,TP,x,y,a,.155,1,8)
    town(c,cam,'Truk',*TR,t,T_RT,T_HW,-20,-58,60,RE);town(c,cam,'Pearl Harbor',*HN,t,w(140),T_HW,-90,-62,60,BL);m=3700*clip((t-T_RT)/(w(138)-T_RT))**.7;m=int(round(m/50)*50);glow(c,f'{m:,} MILES',150,W/2,300,t,w(134)-.2,w(142)-.06,YL,-2);glow(c,'EVIDENCE',176,W/2,300,t,w(143)-.10,T_HW,(255,60,50),-2);return f,c
def HW(t):
    cam=zc(t,(T_HW,202.2,20.9,58,12,-2),(T_CL,203.1,20.7,128,16,2));f=paint(cam,[PAC],fog=.2);c=ctx(f);town(c,cam,'Kahoolawe',203.39,20.55,t,T_HW+.25,T_CL,-30,74,74,RE);nm(c,cam,'HAWAII',72,202.4,21.9,t,T_HW+.05,T_CL,-3);hl(c,'ADMIRAL LOCKWOOD',98,t,w(145)-.05,T_CL,BL,y=300);return f,c
CU=1.15/(27/12)
def tests(c,t,a,b):
    for i,(t0,ok) in enumerate(((a,1),(a+.22,1),(b,0))):
        q=pop(t,t0,.3)
        if q<=.02:continue
        x=W/2+(i-1)*200;rgb(c,(8,16,30),.72);rr_(c,x-74*q,1255-74*q,148*q,148*q,26);c.fill();xmark(c,x,1255,40,q,GR if ok else RE,bool(ok))
def CL(t):                                                         # live shots at the cliff: two explode
    T0=w(152)+.08;f=film('cliff',piece(t,(T_CL,.0),(T0,CU)),t,1.05);f=flash(f,t,T0,.8,(255,170,80),1.) if t>=T0 else f;f=shake(f,t,T0,20,.6);f,c=under(f,t);glow(c,'LIVE FIRE TEST',124,W/2,300,t,w(148)-.02,T_C2,YL,-2);tests(c,t,T0+.1,99);return f,c
def C2(t):                                                         # the third is a dud
    T0=w(156)-.05;f=film('cliff',piece(t,(T_C2,.18),(T0,CU),(T_P,1)),t,1.05,zoom=1.12,cx=.8);f=shake(f,t,T0,12);f,c=under(f,t);tests(c,t,-9,T0);glow(c,'DUD',200,W/2,300,t,T0-.02,T_P,(255,60,50),-2);return f,c
def tagl(c,s,x,y,x2,y2,t,a,b,col=WH):                                # label with a thin pointer
    if not a<t<b:return
    al=R(t,a,a+.18)*(1-R(t,b-.15,b));u=R(t,a,a+.25);rgb(c,WH,.9*al);c.set_line_width(5);c.new_path();c.move_to(x2,y2);c.line_to(mix(x2,x,u),mix(y2,y,u));c.stroke();c.arc(x2,y2,9,0,7);c.fill();plate(c,s,54,x,y,t,a+.05,b)
def P1(t):
    f=film('demo',R(t,T_P,T_J),t,1.12);c=ctx(f);glow(c,'INSIDE',168,W/2,270,t,T_P+.05,w(163)-.1,BL,-2);tagl(c,'firing pin',230,1390,W*.50,980,t,w(164)-.05,w(168),YL);tagl(c,'rails',870,1390,W*.78,930,t,w(170)-.1,w(174),WH);tagl(c,'cap',860,470,W*.53,700,t,w(173)-.05,T_J,RE);return f,c
def P2(t):                                                         # a perfect hit: the pin sticks
    T0=w(187)+.30;f=film('jam',piece(t,(T_J,0),(T0,.55/1.9),(w(192),.62),(T_G,1)),t,1.12);f=shake(f,t,T0,22,.6);c=ctx(f);glow(c,'PERFECT HIT',142,W/2,270,t,w(177)-.05,w(183)-.12,YL,-2);glow(c,'50+ MPH',176,W/2,270,t,w(183)-.1,w(187)-.06,WH if 0 else BL,-2);glow(c,'PIN STICKS',160,W/2,270,t,w(194)-.05,T_G,(255,60,50),-2)
    k=S(t,T0,T0+.25)*(1-R(t,w(194)-.3,w(194)))
    if k>0:
        for j in range(3):arrow(c,(70,900+j*130),(70+190*k,900+j*130),(255,60,50),26,.85*k)
    xmark(c,W*.50,1420,62,pop(t,w(195)-.02,.3));return f,c
def P3(t):
    T0=w(198);TS=w(204)+.06;f=film('ok',piece(t,(T_G,0),(T0,.55/1.3),(TS,.98/1.3),(T_D,1)),t,1.12);f=flash(f,t,TS,.5,(255,200,120),.55);c=ctx(f);glow(c,'GLANCING HIT',132,W/2,270,t,w(197)-.05,w(202)-.05,(255,140,50),-2);glow(c,'IT FIRES',172,W/2,270,t,TS-.05,T_D,GR,-2);xmark(c,W*.50,1420,62,pop(t,TS+.05,.3),GR,True);return f,c
def DR(t):                                                         # drop test
    T0=w(214)+.34;f=film('drop',piece(t,(T_D,0),(T0,30/43),(T0+1.15,1),(T_A,1)),t,1.05,zoom=1+.05*R(t,T_D,T_A));f=shake(f,t,T0,26,.5);c=ctx(f);glow(c,'90 FEET',176,W/2,270,t,w(211)-.05,w(214)+.1,YL,-2);glow(c,'7 OF 10 FAIL',146,W/2,270,t,w(215)-.05,T_A,(255,60,50),-2)
    for i in range(10):
        q=pop(t,w(215)-.35+.07*i,.25)
        if q>.02:x=W/2+(i%5-2)*150;y=1250+(i//5)*130;rgb(c,(8,16,30),.74);rr_(c,x-56*q,y-56*q,112*q,112*q,20);c.fill();xmark(c,x,y,28,pop(t,w(215)+.05+.085*i,.25),RE if i<7 else GR,i>=7)
    return f,c
def AM(t):                                                         # the strange new order
    f=seatop(t,1.1);c=ctx(f);TV(c);ship(c,t,0);o=R(t,w(225)-.2,w(225)+.1);a=(190,TY-120);h=(TX-52,TY-120);sub(c,a[0]-60,a[1],0,1.5,1-.45*o);track(c,(a[0]+90,a[1]),h,(t-T_A)/.95,t,1-.45*o);xmark(c,h[0]-6,h[1],44,pop(t,w(222)-.1,.3))
    b=(190,1500);g=(TX-40,TY+240);an=math.atan2(g[1]-b[1],g[0]-b[0]);q=R(t,w(225)-.1,w(225)+.25)
    if q>0:sub(c,b[0],b[1],an,1.5,q);track(c,(b[0]+105*math.cos(an),b[1]+105*math.sin(an)),g,(t-w(226))/1.1,t);xmark(c,g[0]+40,g[1]+5,46,pop(t,w(226)+1.1,.3),GR,True);burst(c,g[0],g[1],t,w(226)+1.1,.95)
    c.restore();glow(c,'BETTER AIM',140,W/2,300,t,w(218)-.05,w(221)-.08,YL,-2);glow(c,'WORSE RESULT',128,W/2,300,t,w(222)-.1,w(225)-.05,(255,60,50),-2);glow(c,'NEW ORDER',156,W/2,300,t,w(229)-.1,w(231)-.06,BL,-2);glow(c,"DON'T HIT STRAIGHT",98,W/2,300,t,w(231)-.03,T_BN,(255,140,50),-2);return f,c
def BN(t):                                                         # the cure on the workshop bench
    f=film('bench',piece(t,(T_BN,0),(w(248)-.2,.24),(w(255)+.1,.86),(T_E,1)),t,1.12);c=ctx(f);glow(c,'LIGHTER PIN',150,W/2,270,t,w(239)-.05,w(243)-.1,GR,-2);glow(c,'MADE AT PEARL HARBOR',86,W/2,270,t,w(246)-.35,w(248)-.05,BL,-2);glow(c,'JAPANESE PLANES',112,W/2,270,t,w(255)-.05,w(260)-.05,(255,140,50),-2)
    if t>w(260)-.1:year(c,'7 DECEMBER 1941',300,t,w(260)-.08,T_E)
    return f,c
def EN(t):
    f=film('hit',piece(t,(T_E,.02),(T_BM,HU)),t,1.0,zoom=1.06,cx=.6);f,c=under(f,t);glow(c,'22 MONTHS',172,W/2,300,t,w(269)-.08,w(274)-.02,YL,-2);glow(c,'PERFECT SHOT',138,W/2,300,t,w(276)-.05,T_BM,GR,-2);return f,c
def BM(t):
    f=film('boom',.09+.91*R(t,T_BM,size.DUR)**.8,t,1.08);f=flash(f,t,T_BM,.4,(255,215,150),1.);f=shake(f,t,T_BM,30,.8);f,c=under(f,t);return f,c
SCN0=[A,M1,M2,TKR,T1,T2,H1,T3,H2,T4,L1,RT,HW,CL,C2,P1,P2,P3,DR,AM,BN,EN,BM]
CUT=[T_M1,T_TR,T_TK,T_T1,T_T2,T_H1,T_T3,T_H2,T_T4,T_L,T_RT,T_HW,T_CL,T_C2,T_P,T_J,T_G,T_D,T_A,T_BN,T_E,T_BM]
def _m(fn):
    def g(t):f,c=fn(t);mark(c);return f,c
    return g
SCN=[_m(q) for q in SCN0]
