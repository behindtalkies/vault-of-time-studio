import cv2,numpy as np,sys
sys.path.insert(0,'engine')
import math
my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
D=dict(dach8=(8,5,55.3,None),don10=(10,7.6,48.9,'dach8'),don11=(11,8.3,48.3,'don10'),don13=(13,8.6,48.05,'don11'),wie10=(10,15.1,49.1,'dach8'),wie12=(12,16.1,48.5,'wie10'),wie14=(14,16.32,48.31,'wie12'),rhe10=(10,7.0,50.0,'dach8'),rhe12=(12,8.1,49.5,'rhe10'),rhe14=(14,8.31,49.27,'rhe12'),ham10=(10,8.8,54.2,'dach8'),ham12=(12,9.65,53.73,'ham10'),ham14=(14,9.84,53.6,'ham12'),rie10=(10,9.3,49.6,'dach8'),rie12=(12,10.25,49.1,'rie10'),rie14=(14,10.4,48.91,'rie12'))
G={'bm':(cv2.imread('data/map_dach.png').astype(np.float32),60.,-14.,my(66))}
def base(a):
    f=a.astype(np.float32);f=np.maximum(0,f-np.float32([20,14,9]));l=f.mean(2,keepdims=True);f=(l+(f-l)*1.25).clip(0,255);f=255*(f/235).clip(0,1)**.66;return f*np.float32([.84,1.0,1.02])
def bl(a,s):
    k=max(1,int(s/6));h,w=a.shape[:2];q=cv2.resize(a,(max(2,w//k),max(2,h//k)),interpolation=cv2.INTER_AREA);q=cv2.GaussianBlur(q,(0,0),s/k);return cv2.resize(q,(w,h),interpolation=cv2.INTER_LINEAR)
for n,(z,w,no,par) in D.items():
    a=base(cv2.imread(f'/home/claude/work/maps/{n}.png'));S=256*2**z/360;h_,w_=a.shape[:2];P,PS,PW,PN=G[par or 'bm']
    M=np.float32([[S/PS,0,(PW-w)*S],[0,S/PS,(my(no)-PN)*S]]);p=cv2.warpAffine(P,M,(w_,h_),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    s=w_/(16 if par is None else 7);k=.92 if par is None else .8 if z<=10 else .6
    if par is None:
        sea=((p[...,0]>p[...,2]*1.35)&(p[...,0]>95)).astype(np.float32);sea=cv2.GaussianBlur(cv2.morphologyEx(sea,cv2.MORPH_OPEN,np.ones((9,9))),(0,0),2)
        wt=(1-sea)[...,None]+1e-3;r=(bl(p*wt,s)/bl(wt*np.ones((1,1,3),np.float32),s))/(bl(a*wt,s)/bl(wt*np.ones((1,1,3),np.float32),s)+1)
        o=a*np.clip(r,.4,2.6)**k;o=o*(1-sea[...,None])+p*sea[...,None]
    else:o=a*np.clip(bl(p,s)/(bl(a,s)+1),.45,2.3)**k
    l=o.mean(2,keepdims=True);o=(o-l)*1.04+l;m=o.mean((0,1));o=((o-m)*1.08+m*1.06).clip(0,255);G[n]=(o,S,w,my(no));cv2.imwrite(f'maps/{n}.jpg',o.astype(np.uint8),[1,95])
