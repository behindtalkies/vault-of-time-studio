# makes painted stills move: water really flows (two cross-faded phases), chosen parts swing or grow
import cv2,numpy as np
Y,X=np.mgrid[0:1536,0:1024].astype(np.float32)
def poly(ps,f=9):
    m=np.zeros((1536,1024),np.uint8)
    for p in ps:cv2.fillPoly(m,[np.int32(p)],255)
    return cv2.GaussianBlur(m,(0,0),f).astype(np.float32)/255
def water(static,hor,f=9):
    m=(1-poly(static,f))*np.clip((Y-hor)/60,0,1);return m
class Live:
    def __init__(s,im,m,hor,vx,vy,T=1.5,amp=5):
        s.im=im;s.m=m;p=np.clip((Y-hor)/(1536-hor),0,1);s.p=p;s.vx=vx*(.15+p)*m;s.vy=vy*(.15+p)*m;s.T=T;s.amp=1.7*amp*m*(.2+p);s.a=cv2.merge([(m*255).astype(np.uint8)]*4)
        s.L=1/(26+70*p);s.q=np.cumsum(s.L,axis=0)
    def __call__(s,t,dx=0,dy=0):
        w=np.sin(s.q*2.2+X*.012-t*3.0)+.6*np.sin(s.q*3.7-X*.021-t*4.1);ox=s.amp*.5*np.sin(s.q*1.7+X*.017+t*2.2)+dx;oy=s.amp*w+dy
        r=[]
        for h in(0,.5):
            u=((t/s.T+h)%1)-.5;r.append(cv2.remap(s.im,(X-s.vx*u*s.T+ox).astype(np.float32),(Y-s.vy*u*s.T+oy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101))
        k=abs(2*((t/s.T)%1)-1);o=cv2.addWeighted(r[0],1-k,r[1],k,0)
        # sparkle: crests catch the light as they pass
        g=np.clip(w-.55,0,1)*s.m*(.25+s.p)*26;o=cv2.add(o,cv2.merge([g.astype(np.uint8)]*3+[np.zeros_like(g,np.uint8)]));o[...,3]=255;return o
def grow(cx,cy,rx,ry,k):   # local push-in
    d=((X-cx)/rx)**2+((Y-cy)/ry)**2;e=np.exp(-d**2);return -(X-cx)*e*k,-(Y-cy)*e*k
class Hook:                       # opening picture: ship drifts, sea and light move, tunnel streams past the car
    VX,VY=418,1182
    def __init__(s,im,cm):
        s.im=im;cm=cv2.dilate(cm,np.ones((3,3),np.uint8));s.cm=cv2.GaussianBlur(cm,(0,0),1.4).astype(np.float32)/255
        arch=[(78,1370)]+[(500+422*np.cos(a),1330-418*np.sin(a)) for a in np.linspace(np.pi,0,40)]+[(922,1366),(1024,1418),(1024,1536),(0,1536),(0,1440)]
        s.tun=poly([arch],5)*(1-poly([[(465,930),(560,930),(560,1000),(465,1000)]],4)*0)
        s.sea=np.clip((Y-398)/14,0,1)*np.clip((850-Y)/40,0,1);s.fo=poly([[(60,385),(300,370),(430,318),(620,320),(760,372),(910,388),(910,402),(60,402)]],4)
        s.up=np.clip((760-Y)/70,0,1);s.R=np.hypot(X-s.VX,Y-s.VY)
        s.shx=np.float32(X*.021+Y*.006);s.c=cv2.merge([s.cm]*4)
    def __call__(s,t,ship=0,car=1.,run=1.):
        base=None;T=.62;r=[]
        for h in(0,.5):
            u=((t/T+h)%1)-.5;z=.20*u*s.tun*run*np.clip(s.R/160,0,1);dx=(X-s.VX)*z;dy=(Y-s.VY)*z
            fu=u*T*150*s.fo
            ox=dx+fu-ship*s.up+s.sea*2.6*np.sin(Y*.05+t*2.1);oy=dy+s.sea*2.4*np.sin(X*.03+t*2.6)+s.fo*3*np.sin(X*.06-t*7)
            r.append(cv2.remap(s.im,(X+ox).astype(np.float32),(Y+oy).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101))
        k=abs(2*((t/T)%1)-1);o=cv2.addWeighted(r[0],1-k,r[1],k,0)
        g=1+s.sea*.22*np.sin(s.shx*2.2+t*1.5)*np.sin(s.shx*.9-t*1.1+1)          # rays swell and fade
        lamp=s.tun*(.10*np.sin(s.R*.030+t*13)*run);o=np.clip(o.astype(np.float32)*(g+lamp)[...,None],0,255).astype(np.uint8)
        # car on its own layer, closing in
        M=np.float32([[car,0,s.VX*(1-car)],[0,car,s.VY*(1-car)+1.2*np.sin(t*21)]]);ci=cv2.warpAffine(s.im,M,(1024,1536),flags=cv2.INTER_CUBIC);cm=cv2.warpAffine(s.cm,M,(1024,1536))[...,None]
        y0,y1,x0,x1=1100,1536,200,860;o[y0:y1,x0:x1]=(o[y0:y1,x0:x1]*(1-cm[y0:y1,x0:x1])+ci[y0:y1,x0:x1]*cm[y0:y1,x0:x1]).astype(np.uint8)
        for hx,hy in((463,1278),(630,1279)):
            x,y=s.VX+(hx-s.VX)*car,s.VY+(hy-s.VY)*car;q=(1+.06*np.sin(t*17))*np.exp(-(((X[y0:y1,x0:x1]-x)/46)**2+((Y[y0:y1,x0:x1]-y)/30)**2))*105;o[y0:y1,x0:x1]=cv2.add(o[y0:y1,x0:x1],cv2.merge([(q*.8).astype(np.uint8),(q*.95).astype(np.uint8),q.astype(np.uint8),np.zeros_like(q,np.uint8)]))
        o[...,3]=255;return o
