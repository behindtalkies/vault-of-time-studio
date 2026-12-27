import cv2,numpy as np
src=open('/home/claude/v30/prep30.py').read();src=src[:src.index("S=np.load('S.npy')")]
src=src.replace("m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32((C)*8)],255,cv2.LINE_AA,3);","m=C;").replace("l=np.clip((1+1.1*","gx,gy,sl=gx*RK,gy*RK,sl*RK;l=np.clip((1+1.1*");RK=1.;exec(src)
def big(m):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8));k=1+np.argsort(s[1:,4])[::-1];return l,s,k
def go(f,name,seed,bare,th,x0,x1,y0,y1,up,pad,minpx):
    Z=np.load(f)[y0:y1,x0:x1];Z=cv2.medianBlur(Z.astype(np.float32),3);Z=cv2.GaussianBlur(cv2.morphologyEx(Z,cv2.MORPH_OPEN,np.ones((9,9))),(0,0),1.2) if name=='a' else Z;l,s,k=big(Z>th);m=np.isin(l,[i for i in k if s[i,4]>=minpx]).astype(np.float32);Z=np.pad(Z*m,pad//up);m=np.pad(m,pad//up)
    Z=cv2.resize(Z,None,fx=up,fy=up,interpolation=cv2.INTER_CUBIC);m=(cv2.GaussianBlur(cv2.resize(m,None,fx=up,fy=up),(0,0),up*.9)>.5).astype(np.uint8)*255;print(name,Z.shape);island(Z,m,name,seed,bare)
import sys
A=np.load('A.npy');P=np.load('P.npy');K=np.load('K.npy')
for z in(A,P,K):ys,xs=np.where(z>4);print(xs.min(),xs.max(),ys.min(),ys.max())
def bb(z,t=8):l,s,k=big(z>t);b=s[k[0]];return b[0],b[1],b[0]+b[2],b[1]+b[3]
print(bb(A),bb(P),bb(K,3))
x0,y0,x1,y1=bb(A);go('A.npy','a',5,1200,3,max(0,x0-12),x1+12,max(0,y0-12),y1+12,3,300,400)
x0,y0,x1,y1=bb(P);go('P.npy','p',7,330,2,max(0,x0-12),x1+12,max(0,y0-12),y1+12,4,300,300)
RK=.30;go('K.npy','k',9,520,2,250,1100,150,1150,2,200,40)
