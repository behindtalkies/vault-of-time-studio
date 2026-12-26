import cv2,math,sys,glob,os,numpy as np
from PIL import Image,ImageDraw,ImageFont
XB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
W,H=1080,1920
R,G,B,Y,O,M,T=(255,40,30),(30,235,110),(20,130,255),(255,195,20),(255,110,20),(255,40,200),(20,220,220)
def text(im,s,x,y,q,rot=-3,glow=None):
    q=int(min(q,q*1000/ImageFont.truetype(XB,q).getlength(s)));f=ImageFont.truetype(XB,q);l,t,r,b=f.getbbox(s);hw=(r-l)/2+38;x=min(max(x,hw),W-hw);m=int(q*1.2);w,h=r-l+2*m,b-t+2*m;a=Image.new('L',(w,h));ImageDraw.Draw(a).text((m-l,m-t),s,font=f,fill=255);a=a.rotate(-rot,resample=Image.BICUBIC,expand=True);a=np.array(a).astype(np.float32)/255;h,w=a.shape
    x0,y0=int(x-w/2),int(y-h/2);F=np.zeros((H,W),np.float32);xa,ya=max(x0,0),max(y0,0);xb,yb=min(x0+w,W),min(y0+h,H);F[ya:yb,xa:xb]=a[ya-y0:yb-y0,xa-x0:xb-x0]
    d=np.clip(cv2.GaussianBlur(F,(0,0),q*.07)*1.3,0,1)[...,None]*.6;im=im*(1-d)
    if glow:
        c=np.float32(glow[::-1])
        for sg,k in((q*.30,1.25),(q*.12,1.25),(q*.045,1.1)):g=np.clip(cv2.GaussianBlur(F,(0,0),sg)*k,0,.97)[...,None];im=im*(1-g)+c*g
    return im*(1-F[...,None])+255*F[...,None]
def arrow(im,x0,y0,x1,y1,bend=.25,w=26):
    mx,my=(x0+x1)/2-(y1-y0)*bend,(y0+y1)/2+(x1-x0)*bend;u=np.linspace(0,1,60)[:,None];P=(1-u)**2*np.float32([x0,y0])+2*u*(1-u)*np.float32([mx,my])+u*u*np.float32([x1,y1]);d=P[-1]-P[-8];d/=np.hypot(*d);n=np.float32([-d[1],d[0]]);L=w*2.9;K=[p for p in P if (p-P[-1])@d<-L*.6];F=np.zeros((H,W),np.uint8)
    for a,(p,q) in enumerate(zip(K,K[1:])):cv2.line(F,tuple(int(v*16) for v in p),tuple(int(v*16) for v in q),255,int(w*(.45+.55*a/len(K)))+2,cv2.LINE_AA,4)
    cv2.fillPoly(F,[np.int32(np.float32([P[-1],P[-1]-d*L+n*w*1.55,P[-1]-d*L-n*w*1.55])*16)],255,cv2.LINE_AA,4);F=F.astype(np.float32)/255;s=np.clip(cv2.GaussianBlur(np.roll(F,8,0),(0,0),9)*1.2,0,1)[...,None]*.6;im=im*(1-s);return im*(1-F[...,None])+255*F[...,None]
def base(n,t,c=(540,960),z=1.):
    i=cv2.imread(f'/home/claude/th2/c{n:02d}_{t}.png');i=cv2.warpAffine(i,np.float32([[z,0,540-c[0]*z],[0,z,960-c[1]*z]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]=np.clip(h[...,1]*1.22,0,255);i=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32);i=np.clip((i-118)*1.1+120,0,255);yy,xx=np.mgrid[0:H,0:W];v=1-.35*np.clip((((xx-540)/700)**2+((yy-900)/1150)**2)-.45,0,1);return i*v[...,None]
def dark(im,cx,cy,rx,ry,k=.45):   # spotlight: subject bright, rest darker
    yy,xx=np.mgrid[0:H,0:W];d=np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2);v=k+(1-k)*np.clip(1.6-d,0,1);return im*v[...,None]
def noent(im,x,y,r):
    F=im.clip(0,255).astype(np.uint8);[cv2.circle(F,(int(x*16),int(y*16)),int(q*16),c,-1,cv2.LINE_AA,4) for q,c in((r*1.22,(255,255,255)),(r,(30,30,225)))];cv2.rectangle(F,(int(x-r*.6),int(y-r*.17)),(int(x+r*.6),int(y+r*.17)),(255,255,255),-1,cv2.LINE_AA);return F.astype(np.float32)
S=eval(open('/home/claude/thspec.py').read())
if __name__=='__main__':
    O_=[]
    for n in ([int(a) for a in sys.argv[1:]] or sorted(S)):
        e=S[n];im=base(n,*e[0])
        if len(e)>3:im=dark(im,*e[3])
        if n==3:im=noent(np.minimum(im,190),205,483,62)
        for a in e[2]:im=arrow(im,*a)
        for a in e[1]:im=text(im,*a)
        im=im.clip(0,255).astype(np.uint8);p=f'/home/claude/th2/Short {n:02d} thumbnail - new.jpg';cv2.imwrite(p,im,[1,93])
    I=[cv2.resize(cv2.imread(f'/home/claude/th2/Short {n:02d} thumbnail - new.jpg'),(230,409),interpolation=cv2.INTER_AREA) for n in sorted(S) if os.path.exists(f'/home/claude/th2/Short {n:02d} thumbnail - new.jpg')]
    while len(I)%8:I.append(np.zeros_like(I[0]))
    cv2.imwrite('/home/claude/th2.jpg',np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]))
