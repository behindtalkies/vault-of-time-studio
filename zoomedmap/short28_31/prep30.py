import cv2,numpy as np
def sm(W,n=10):
    W=np.float32(W);k=len(W);o=[]
    for i in range(k):
        p0,p1,p2,p3=W[(i-1)%k],W[i],W[(i+1)%k],W[(i+2)%k]
        for u in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    return np.float32(o)
def island(Z,C,name,seed,bare):                       # smooth coast, sea at 0, painted by height, slope and light
    h,w=Z.shape;r=np.random.default_rng(seed);n=lambda k:cv2.resize(r.normal(0,1,(h//k+3,w//k+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32((C)*8)],255,cv2.LINE_AA,3);d=cv2.distanceTransform((m>127).astype(np.uint8),2,5)+n(6)*.9+n(18)*1.4;d2=cv2.distanceTransform((m<=127).astype(np.uint8),2,5)
    z=cv2.GaussianBlur(np.where(m>127,np.maximum(Z,4),0).astype(np.float32),(0,0),1.1);cl=np.clip(d/7,0,1);z=np.where((m>127)&(d>0),np.maximum(z*(cl**.6),4+18*cl),-6).astype(np.float32);z=cv2.GaussianBlur(z,(0,0),.7);z+=np.where(z>3,n(3)*1.1+n(8)*1.6,0)
    gx,gy=cv2.Sobel(z,5,1,0)/8/16,cv2.Sobel(z,5,0,1)/8/16;sl=np.hypot(gx,gy);l=np.clip((1+1.1*(gx*.75+gy*.62)*2.2)/1.0,.42,1.75)
    t=np.clip((z+n(10)*40+n(40)*50)/bare,0,1)[...,None];green=np.float32([52,104,92])*(1+.10*n(5)[...,None])+np.float32([6,16,20])*n(30)[...,None];rock=np.float32([78,94,112])*(1+.07*n(4)[...,None]);c=green*(1-t**1.7)+rock*t**1.7
    s=np.clip((sl-.34)*3.2,0,1)[...,None];c=c*(1-s)+np.float32([62,76,90])*s;sn=np.clip((z-bare*.86+n(12)*50)/120,0,1)[...,None]*(1-s*.75);c=c*(1-sn)+np.float32([244,240,236])*sn;c=c*l[...,None]
    sea=np.float32([104,62,22])*(1+.05*n(20)[...,None])+np.float32([60,62,30])*np.exp(-d2/16.)[...,None];foam=np.exp(-((d2-1.5)/2.0)**2)[...,None]*np.clip(.75+.35*n(5),0,1)[...,None];sea=sea*(1-foam)+np.float32([246,244,236])*foam
    a=np.clip(z/3,0,1)[...,None];c=cv2.resize(np.where(z[...,None]>1,c,sea).clip(0,255).astype(np.uint8),(w*2,h*2),interpolation=cv2.INTER_CUBIC);g=np.random.default_rng(3).normal(0,1,(h*2,w*2)).astype(np.float32);g=cv2.GaussianBlur(g,(0,0),.8)*9;c=np.clip(c+g[...,None],0,255).astype(np.uint8)
    np.save(name+'Z.npy',np.where(z>0,z,0).astype(np.float32));np.save(name+'M.npy',(z<=1).astype(np.float32));cv2.imwrite(name+'T.png',c);print(name,z.max())
S=np.load('S.npy');A=np.load('A.npy')
CS=[(272,478),(330,472),(425,462),(440,420),(490,398),(560,322),(610,305),(690,262),(760,268),(812,335),(880,350),(925,410),(965,455),(1020,502),(1095,515),(1125,575),(1098,632),(1030,652),(1002,690),(1040,732),(1048,775),(960,825),(866,888),(806,950),(760,988),(690,998),(640,955),(590,925),(470,910),(388,880),(368,810),(290,785),(262,720),(255,665),(300,655),(306,600),(275,560)]
CA=[(632,120),(668,130),(708,175),(730,215),(735,290),(728,318),(770,335),(778,365),(745,372),(706,390),(686,440),(655,488),(600,500),(572,520),(560,480),(535,455),(532,390),(540,345),(530,300),(515,265),(530,205),(570,165),(600,130)]
pad=300
P=lambda z,p:np.pad(z,p)
CS=sm(CS);CA=sm(CA);z=P(S[100:1200],pad);island(z,CS+[pad,pad-100],'s',5,900)
A2=cv2.resize(A[40:600,400:900],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);island(P(A2,pad),(CA-[400,40])*2+pad,'a',9,900)
