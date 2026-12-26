from base26 import *
from unwrap import solve
import os,json
A=cv2.imread('mod.png');n=3762;N=1881
q=g('93bde0f4')[:627,:627].astype(np.float32);Z=q[...,2]*256+q[...,1]+q[...,0]/256-32768
for _ in range(4):Z,k=solve(Z)
md=cv2.medianBlur(Z,5);Z=np.where(np.abs(Z-md)>30,md,Z)
Z=cv2.GaussianBlur(cv2.warpAffine(Z,np.float32([[6,0,-900],[0,6,0]]),(N,N),flags=cv2.INTER_CUBIC),(0,0),4);print('height m',Z.min(),Z.max(),'town',Z[923,968])
H=((Z-Z[923,968])/1.205*1.45).astype(np.float32);np.save('H.npy',H);np.save('MK.npy',np.zeros((N,N),np.float32))
T=cv2.resize(A[:1254,600:1854],(n,n),interpolation=cv2.INTER_CUBIC).astype(np.float32);b=cv2.GaussianBlur(T,(0,0),3);T=T+.6*(T-b)
U=cv2.resize(H,(n,n),interpolation=cv2.INTER_CUBIC)*2;gx=cv2.Sobel(U,cv2.CV_32F,1,0,ksize=5)/128;gy=cv2.Sobel(U,cv2.CV_32F,0,1,ksize=5)/128;s=np.sqrt(1+gx*gx+gy*gy);v=np.array([.6,.45,.66]);v/=np.linalg.norm(v);sh=(.62+.52*np.clip((gx*v[0]+gy*v[1]+v[2])/s,0,1.2))[...,None]
N_=255*(np.clip(T,0,255)/255)**.86*np.float32([.96,1.0,1.04]);cv2.imwrite('TN.png',(N_*sh).clip(0,255).astype(np.uint8))
gr=cv2.cvtColor(np.clip(T,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32);gr=(gr-gr.mean())/gr.std()
old=cv2.imread('ph/old.jpg')
if old is not None:
    d=lambda x,y:((x/1.1+300-600)*3,(y/1.1)*3)
    C=[((1040,677),(812,636)),((1019,494),(780,275)),((1030,603),(797,493)),((1052,815),(836,918)),((1058,885),(843,1070)),((1112,998),(932,1297)),((895,692),(522,664)),((828,697),(378,690)),((918,825),(548,962)),((890,617),(521,520)),((1216,933),(1170,1190)),((1068,664),(885,628))]
    Q=cv2.resize(old,(1920,1440),interpolation=cv2.INTER_AREA);src=np.float32([c[1] for c in C]);e=np.float32([d(*c[0]) for c in C]);M,_=cv2.findHomography(src,e,0);print('error px (0.6 m each)',np.hypot(*(cv2.perspectiveTransform(src[None],M)[0]-e).T).round())
    W=cv2.cvtColor(cv2.warpPerspective(Q,M,(n,n),flags=cv2.INTER_CUBIC),cv2.COLOR_BGR2GRAY).astype(np.float32);k=np.zeros((1440,1920),np.uint8);k[14:-14,14:-14]=255;m=cv2.warpPerspective(k,M,(n,n));m=np.clip(cv2.distanceTransform((m>128).astype(np.uint8),cv2.DIST_L2,5)/150,0,1)
    W=cv2.GaussianBlur(W,(0,0),1.2);W=W+.7*(W-cv2.GaussianBlur(W,(0,0),4));a,b_=W[m>.9].mean(),W[m>.9].std();gr=(gr*b_*.8+a)*(1-m)+W*m
else:gr=gr*40+120
S=gr[...,None]*np.float32([.80,.95,1.06]);cv2.imwrite('TW.png',(S*(.5+.5*sh)).clip(0,255).astype(np.uint8))
cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(cv2.imread(k)[700:3300,800:3400],(800,800),interpolation=cv2.INTER_AREA) for k in('TN.png','TW.png')]))
for nme,p,c in(('ph_smoke','smoke',(0,768,60,1000)),('ph_crack','crack',(60,720,60,560)),('ph_empty','empty',(0,629,60,900)),('ph_trench','trench',(60,720,0,960)),('ph_fire','fire',(60,1525,0,1440))):
    i=cv2.imread('ph/'+p+'.jpg');i=i[c[0]:c[1],c[2]:c[3]];cv2.imwrite(nme+'.png',i)
