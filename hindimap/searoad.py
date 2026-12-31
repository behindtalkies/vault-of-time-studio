# drone view: a road on a thin strip of sand between two seas. L = left sea roughness 0..1, Rr = right, g = grey sky
from engine import *
def _noise(n,b,seed):
    r=np.random.default_rng(seed);f=np.fft.fft2(r.normal(size=(n,n)));k=np.hypot(*np.meshgrid(np.fft.fftfreq(n),np.fft.fftfreq(n)))*n;k[0,0]=1;a=k**(-b);a[0,0]=0;z=np.real(np.fft.ifft2(f*a));return ((z-z.mean())/z.std()).astype(np.float32)
NA,NB_=_noise(1024,1.5,3),_noise(1024,.9,5);NB_=cv2.GaussianBlur(NB_,(0,0),1.2);NB_/=NB_.std()
HY=int(H*.355)
def nz(T,u,v):n=1024;u,v=np.broadcast_arrays(u,v);return cv2.remap(T,np.mod(u,n-1).astype(np.float32),np.mod(v,n-1).astype(np.float32),cv2.INTER_LINEAR)
class Road:
    def __init__(s,t,h=45,cx=0,f=1100,speed=22,z0=0):s.t,s.h,s.cx,s.f,s.zc=t,h,cx,f,speed*t+z0
    def __call__(s,X,Z,up=0):return W/2+(X-s.cx)*s.f/Z,HY+(s.h-up)*s.f/Z,s.f/Z      # world to screen, Z = metres ahead
    def draw(s,L=.12,Rr=.75,g=0.):
        t=s.t;y=np.arange(HY+2,H,dtype=np.float32);Z1=s.h*s.f/(y-HY);x=np.arange(W,dtype=np.float32);Z=np.repeat(Z1[:,None],W,1);X=(x[None]-W/2)*Z/s.f+s.cx;Zw=Z+s.zc;fa=lambda m:np.clip(m*s.f/Z/3.,0,1)     # detail of m metres fades far away
        ed=lambda sd:15.5+3.2*nz(NA,Zw*1.3+sd*300,np.full_like(Zw,sd*77+9.))*.8+1.2*nz(NB_,Zw*3,np.full_like(Zw,sd*31.+5));o=np.zeros((len(y),W,3),np.float32)
        # sand
        n1,n2=nz(NA,X*6,Zw*6),nz(NB_,X*22,Zw*22);sand=np.float32([150,196,226])*(1+.05*n1+.05*n2*fa(.25))[...,None];gr=np.clip(nz(NA,X*3+400,Zw*3)*1.1-.9,0,1)*(np.abs(X)>5.5);sand=sand*(1-.6*gr[...,None])+np.float32([70,120,96])*.6*gr[...,None]
        # road
        ax=np.abs(X);px=1.2*Z/s.f;a=np.clip((3.9-ax)/px+.5,0,1);rd=np.float32([92,86,82])*(1+.05*n2*fa(.3)+.03*n1)[...,None];da=((Zw%9)<4.2);mk=np.clip((.16-ax)/px+.5,0,1)*da+np.clip((.13-np.abs(ax-3.45))/px+.5,0,1);rd=rd*(1-mk[...,None])+np.float32([235,240,240])*mk[...,None]
        sh=np.clip((4.9-ax)/px/3+.5,0,1);sand=sand*(1-.18*sh[...,None]);o[:]=sand*(1-a[...,None])+rd*a[...,None]
        for sd,q in((-1,L),(1,Rr)):
            d=X*sd-ed(sd);w=np.clip(d/(px*1.5)+.3,0,1);run=(1.6+3.2*q)*np.sin(t*.9+Zw*.02+sd)      # swash moves on the beach
            wd=d-run*.5;w=np.clip(wd/(px*1.5)+.5,0,1);dep=1-np.exp(-np.maximum(0,wd)/26)
            if sd<0:c0,c1=np.float32([165,214,170]),np.float32([96,140,62])
            else:c0,c1=np.float32([226,206,96]),np.float32([166,84,10])
            c=c0*(1-dep[...,None])+c1*dep[...,None]
            u,v=X*sd,Zw;r1=nz(NB_,u*9+t*26,v*5+t*9);r2=nz(NB_,u*3.1-t*9,v*2.2+t*12);r3=nz(NA,u*.8+t*3,v*.6);fr=np.clip(1.15-s.h/Z*1.6,0,1)
            c=c*(1+(.05+.05*q)*r1*fa(.5)+(.05+.06*q)*r2*fa(1.6)+.05*r3)[...,None];c=c*(1-.42*fr[...,None]**2)+np.float32([232,214,190])*.42*fr[...,None]**2
            sp=np.clip(r1*fa(.4)-2.1,0,1)*.7;c+=255*sp[...,None]*(.5+.5*(1-q))
            if q>.02:                                   # breaking waves roll to the shore
                L_=15+7*q;ph=(wd+t*(3.5+3*q)+5.5*nz(NA,v*.9+40,np.full_like(v,12.*sd)+t*2)+1.6*r2)/L_;k=ph-np.floor(ph);cr=np.exp(-((k-.5)/.085)**2)+.55*np.clip(1-(k-.5)/.35,0,1)*(k>.5)*np.clip(.9+.7*r1,0,1);am=np.clip(1.25-np.maximum(0,wd)/(30+75*q),0,1)*np.clip(.62+.5*nz(NA,v*1.6+sd*90,np.floor(ph)*37.),0,1)*min(1,q*1.35);fo=np.clip(cr*am*(.75+.35*r1),0,1)*fa(2.2)**.5
                bk=np.exp(-((k-.38)/.09)**2)*am*.30;c=c*(1-bk[...,None]);c=c*(1-fo[...,None])+np.float32([252,250,244])*fo[...,None]
                wc=np.clip(nz(NB_,u*2.0+t*8,v*4+t*3)-2.35+1.0*q,0,1)*fa(1.5)*q*.8*(wd>30);c=c*(1-wc[...,None])+np.float32([250,248,242])*wc[...,None]
            fe=np.exp(-((wd-.5)/(1.0+.9*q))**2)*(.8+.25*r1);fe=np.clip(fe,0,1)*.92;c=c*(1-fe[...,None])+np.float32([252,250,246])*fe[...,None]
            wet=np.clip(1-(-wd)/(3.5+3*q),0,1)*(wd<0)*.30;o=o*(1-(wet*(ax>4.3))[...,None]);o=o*(1-w[...,None])+c*w[...,None]
        hz=np.clip((Z-260)/2400,0,1)[...,None]**.8*.8;o=o*(1-hz)+np.float32([232,214,188])*hz
        f=np.empty((H,W,4),np.uint8);k=(np.arange(HY+2)/(HY+2))[:,None];top=np.float32([196,120,38]);bot=np.float32([238,218,190]);sk=(top*(1-k)+bot*k)[:,None,:]*np.ones((1,W,1),np.float32);yy=np.arange(HY+2,dtype=np.float32)[:,None]*np.ones((1,W),np.float32);per=260./(HY+60-yy)
        cl=nz(NA,(x[None]-W/2)*per*.55+t*7+200,per*260.)*.8+.35*nz(NB_,(x[None]-W/2)*per*1.7+t*9,per*700.);cl=np.clip(cl*.75-.35+.9*g,0,1)[...,None]*np.clip((HY-yy)/120,0,1)[...,None];sk=sk*(1-cl)+np.float32([255,252,248])*cl
        a=np.vstack([sk,o]);
        if g>0:l=a.mean(2,keepdims=True);a=(a*(1-.45*g)+l*.45*g)*(1-.26*g)+np.float32([12,5,0])*g
        f[...,:3]=a.clip(0,255);f[...,3]=255;return f
def car(c,r,X,Z,col=(240,240,244)):                    # small car seen from behind and above
    x,y,s=r(X,Z);q=s*1.0
    if q<2 or y>H+200:return
    c.save();c.translate(x,y);c.scale(q,q);c.save();c.scale(1,.35);c.new_path();c.arc(.15,.2,1.35,0,7);c.restore();rgb(c,(0,0,0),.4);c.fill();dk=tuple(int(v*.72) for v in col)
    rr_(c,-.9,-1.55,1.8,1.45,.22);rgb(c,dk,1);c.fill();rr_(c,-.92,-2.2,1.84,1.25,.25);rgb(c,col,1);c.fill();rr_(c,-.7,-2.05,1.4,.55,.12);rgb(c,(40,54,74),1);c.fill()
    for k in(-1,1):rr_(c,k*.68-.17,-1.0,.34,.22,.05);rgb(c,(230,44,36),1);c.fill();rr_(c,k*.68-.17,-.3,.34,.32,.06);rgb(c,(26,26,30),1);c.fill()
    c.restore()
def fboat(c,x,y,q,t,col=(226,60,48),rock=1.,face=1):   # wooden fishing boat with two fishermen
    if q<=.02:return
    a=math.sin(t*2.1+x*.01)*.055*rock;c.save();c.translate(x,y+math.sin(t*2.6+x)*5*rock*q);c.rotate(a);c.scale(q*face,q)
    c.save();c.scale(1,.16);c.new_path();c.arc(0,60,150,0,7);c.restore();rgb(c,(8,30,40),.35);c.fill()
    c.new_path();c.move_to(-150,-34);c.curve_to(-120,26,96,30,132,0);c.line_to(178,-64);c.curve_to(110,-32,-60,-26,-150,-34);c.close_path();rgb(c,col,1);c.fill_preserve();c.set_line_width(6);rgb(c,WH,1);c.stroke();path(c,[(-140,-14),(-20,-2),(140,-26)]);c.set_line_width(9);rgb(c,(255,214,70),1);c.stroke()
    for fx,cc in((-70,(40,120,210)),(38,(250,180,40))):
        path(c,[(fx,-30),(fx,-84)]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(28);rgb(c,cc,1);c.stroke();c.new_path();c.arc(fx,-116,15,0,7);rgb(c,(120,78,52),1);c.fill();path(c,[(fx,-76),(fx+34,-58)]);c.set_line_width(9);c.stroke()
    path(c,[(74,-60),(120,-190)]);c.set_line_width(6);rgb(c,(120,84,50),1);c.stroke();path(c,[(-104,-36),(-160,30)]);c.set_line_width(7);c.stroke();c.restore()
