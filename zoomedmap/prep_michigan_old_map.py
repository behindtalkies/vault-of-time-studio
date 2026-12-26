import cv2,numpy as np
i=cv2.imread('old34.png');q=2631/1500
L=[(48,430),(47,490),(52,515),(75,530),(105,523),(140,495),(165,450),(168,400),(158,330),(168,250),(190,190),(235,150),(278,108),(292,70),(262,46),(215,38),(175,45),(160,75),(120,140),(95,200),(62,275),(47,350)]
Rr=[(848,170),(845,260),(858,330),(872,400),(895,440),(925,452),(962,450),(978,420),(975,340),(960,270),(945,200),(935,160),(960,110),(975,92),(935,92),(890,100),(850,120),(845,150)]
g=cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),5).astype(np.float32);loc=cv2.GaussianBlur(g,(0,0),90);dark=((loc-g)>7).astype(np.uint8)
m=np.zeros(g.shape,np.uint8)
for P in(L,Rr):
    p=np.zeros_like(m);cv2.fillPoly(p,[np.int32(np.array(P)*q)],1);a=cv2.erode(p,np.ones((25,25)));b=cv2.dilate(p,np.ones((25,25)));m|=a|(b&dark)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
f=i.astype(np.float32);y=f.mean(2,keepdims=True);y=np.clip((y-150)*1.35+150,0,255);f=y*np.float32([.80,.93,1.0]);w=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None];tint=y*np.float32([1.25,.78,.42]);o=(f*(1-w)+tint*w).clip(0,255);e=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((7,7))).astype(np.float32);e=cv2.GaussianBlur(e,(0,0),1.5)[...,None];o=o*(1-e*.8)+np.float32([70,40,10])*e*.8
cv2.imwrite('old34b.png',o.clip(0,255).astype(np.uint8));cv2.imwrite('/tmp/o.jpg',cv2.resize(o.clip(0,255).astype(np.uint8),(1200,int(1414*1200/2631))))
c=cv2.imread('/home/claude/v12/cop.png');mk=np.full(c.shape[:2],cv2.GC_PR_BGD,np.uint8);hs=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);v=hs[...,2];mk[v<150]=cv2.GC_PR_FGD;mk[v<95]=cv2.GC_FGD;mk[v>165]=cv2.GC_BGD;cv2.grabCut(c,mk,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);k=(((mk==1)|(mk==3))&(v<165)&(np.arange(c.shape[0])[:,None]<470)).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(k);k=(l==1+s[1:,4].argmax()).astype(np.uint8);k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5)))
S=1.9;C=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).astype(np.float32);K=cv2.GaussianBlur(cv2.resize(cv2.erode(k,np.ones((3,3))).astype(np.float32),(C.shape[1],C.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),1.6).clip(0,1)[...,None]
h,w=C.shape[:2];yy,xx=np.mgrid[0:h,0:w];r=np.hypot((xx-w/2)/w,(yy-h*.5)/h)[...,None];bg=np.float32([40,34,34])*(1.5-1.7*r).clip(.25,2);sh=cv2.GaussianBlur(np.roll(K[...,0],26,0),(0,0),22)[...,None];bg=bg*(1-.7*sh)
C=255*(C/255).clip(0,1)**.78*np.float32([.92,1.0,1.18]);o=bg*(1-K)+C*K;cv2.imwrite('copd.png',o.clip(0,255).astype(np.uint8));cv2.imwrite('/tmp/c.jpg',cv2.resize(o.clip(0,255).astype(np.uint8),(700,int(h*700/w))))
