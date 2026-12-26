import cv2,glob,json,math,numpy as np
from skimage.graph import route_through_array
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/';g=lambda s:cv2.imread(glob.glob(D+'*'+s+'.png')[0])
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)));inv=lambda y:math.degrees(2*math.atan(math.exp(math.radians(y)))-math.pi/2)
VS=lambda T:np.vstack([np.hstack([g(a) for a in r]) for r in T])
BM=cv2.imread('/mnt/user-data/uploads/Downloads/bluemarble-21600-zoomedmap.jpg')
def bm(b,w,h):
    X=b[0]+(np.arange(w)+.5)/w*(b[1]-b[0]);yt=mer(b[2]);yb=mer(b[3]);Yv=np.array([inv(yt+(k+.5)/h*(yb-yt)) for k in range(h)]);mx=np.repeat(((X+180)*60-.5)[None],h,0).astype(np.float32);my=np.repeat(((90-Yv)*60-.5)[:,None],w,1).astype(np.float32);return cv2.remap(BM,mx,my,cv2.INTER_CUBIC)
def box(l0,w,la,rows,cols=1):return [l0,l0+w*cols,la,inv(mer(la)-rows*w/2)]
def blur(a,s):
    k=max(1,int(s/6));q=cv2.resize(a,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(q,(0,0),s/k),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)
def tone(i,ga=.80,sat=1.22):
    i=(255*(i.clip(0,255)/255)**ga);m=i.mean(2,keepdims=True);return (m+(i-m)*sat).clip(0,255)
def fuse(I,b,s,amt=.85,hole=None,cuts=((),())):
    """fine detail from the USGS picture, broad color from the NASA picture; each photo block is matched by itself, so no seams"""
    h,w=I.shape[:2];B=bm(b,w,h).astype(np.float32);A=I.astype(np.float32);lb=blur(B,s);O=A.copy();v=np.ones((h,w),np.float32) if hole is None else 1-hole.astype(np.float32);t=(A*v[...,None]).sum((0,1))/v.sum()
    Xs=[0,*cuts[0],w];Ys=[0,*cuts[1],h]
    for x0,x1 in zip(Xs,Xs[1:]):
        for y0,y1 in zip(Ys,Ys[1:]):
            m=np.zeros((h,w),np.float32);m[y0:y1,x0:x1]=v[y0:y1,x0:x1];n=blur(m,s)[...,None];lo=blur(A*m[...,None],s)/np.maximum(n,1e-3);O[y0:y1,x0:x1]=(A+(lb*(t.mean()/lb.mean())-lo)*amt)[y0:y1,x0:x1]
    if hole is not None:k=cv2.GaussianBlur(hole.astype(np.float32),(0,0),9)[...,None].clip(0,1);O=O*(1-k)+B*(t.mean()/B.mean())*k
    return O
FA=VS([['efe98d48','e43c666f'],['2302e930','fdd461ba'],['52b80425','bbe9a213']]);bA=box(-116.2,3,38.3,3,2)
f=FA.astype(int);ho=((f.min(2)>249)|(f.max(2)<9)).astype(np.uint8);ho=cv2.morphologyEx(ho,cv2.MORPH_OPEN,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(ho);k=np.zeros_like(ho)
for i in range(1,n):
    if st[i,4]>600:k[l==i]=1
k=cv2.dilate(k,np.ones((13,13)));cv2.imwrite('L_far.png',tone(fuse(FA,bA,46,.9,k,((1100,),(840,)))).astype(np.uint8))
RG=VS([['2b341715','11521621'],['e3b7793e','ddb366ee'],['fc225b04','bbb0dd72'],['f5d42242','115ccaa2'],['ab3cc0fc','fde7231e']]);bR=box(-112.55,.675,36.95,5,2);cv2.imwrite('L_reg.png',tone(fuse(RG,bR,150,.55)).astype(np.uint8))
RM=VS([['579da981'],['3f623ea7']]);bM=box(-112.24,.3,36.25,2);cv2.imwrite('L_rim.png',tone(RM.astype(np.float32)).astype(np.uint8))
MA=VS([['ae8fb373'],['e60960e2'],['536d98d0']]);bC=box(-111.691,.12,36.915,3);cv2.imwrite('L_mar.png',tone(MA.astype(np.float32),.86,1.12).astype(np.uint8))
BR=VS([['fb3cb591'],['9bf76796'],['69c3c2ff'],['6a410083']]);bB=box(-111.643,.024,36.838,4);cv2.imwrite('L_brg.png',tone(BR.astype(np.float32),.86,1.12).astype(np.uint8))
import sys
def Z(T):
    a=np.vstack([g(s) for s in T]).astype(np.float32);z=(a[...,2]*256+a[...,1])/20+700;c=a[...,0]/255*2200+700;bad=abs(z-c)>16;print('dem',z.min(),z.max(),'bad',bad.mean());z[bad]=cv2.medianBlur(z,5)[bad];return z
z=Z(['793f7b02','01fe4a14','fe5e5dc9']);bZ=box(-112.4,.9,36.95,3);np.save('dem.npy',z);zf=Z(sys.argv[1:4]);np.save('demf.npy',zf);bF=box(-111.691,.12,36.915,3)
P=[(int(a)/1e4-113,int(b)/1e4+35) for a,b in (q.split() for q in open('route.txt').read().split(','))]
ppd=1536/.9;ij=lambda lo,la:(int((mer(bZ[2])-mer(la))*ppd),int((lo-bZ[0])*ppd));q=cv2.resize(z,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);q=np.minimum(q,cv2.resize(cv2.erode(z,np.ones((3,3))),(q.shape[1],q.shape[0]),interpolation=cv2.INTER_AREA))
def low(lo,la,r=22):i,j=ij(lo,la);i//=2;j//=2;s=q[i-r:i+r,j-r:j+r];a,b=np.unravel_index(s.argmin(),s.shape);return i-r+a,j-r+b
a,b=low(-112.08,36.10),low(-111.634,36.817,6);R,_=route_through_array(np.exp((q-650)/55.),a,b);RV=[(bZ[0]+(c+.5)*2/ppd,inv(mer(bZ[2])-(r+.5)*2/ppd)) for r,c in R]
hv=lambda a,b:3958.8*math.hypot(math.radians(a[0]-b[0])*math.cos(math.radians((a[1]+b[1])/2)),math.radians(a[1]-b[1]))
print('route mi',sum(hv(a,b) for a,b in zip(P,P[1:])),'river mi',sum(hv(a,b) for a,b in zip(RV,RV[1:])),'villages',hv(P[0],P[-1]))
json.dump(dict(route=P,river=RV,bA=bA,bR=bR,bM=bM,bC=bC,bB=bB,bZ=bZ,bF=bF),open('geo11.json','w'))
def mk(n,b,S=700):
    i=cv2.imread(n+'.png');s=S/i.shape[0];o=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);w=o.shape[1];X=lambda p:(int((p[0]-b[0])/(b[1]-b[0])*w),int((mer(b[2])-mer(p[1]))/(mer(b[2])-mer(b[3]))*S))
    for L,c in((P,(0,220,255)),(RV,(255,120,0))):
        for u,v in zip(L,L[1:]):cv2.line(o,X(u),X(v),c,1,cv2.LINE_AA)
    return o
O=[mk(n,b) for n,b in(('L_far',bA),('L_reg',bR),('L_mar',bC),('L_brg',bB))];cv2.imwrite('/tmp/m.jpg',np.hstack(O))
