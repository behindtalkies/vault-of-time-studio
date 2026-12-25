import cv2,glob,numpy as np,math
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/'
def g(s):
    i=cv2.imread(glob.glob(D+'*'+s+'*')[0]);m=np.zeros(i.shape[:2],np.uint8);m[466:502,952:980]=255;return cv2.inpaint(i,m,5,cv2.INPAINT_TELEA)
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
A=np.vstack([np.hstack([g(a),g(b)]) for a,b in(('n5nnjw','fkrw8g'),('wgo4hu','ncjdqi'),('2sdnyx','xab644'),('0flfz3','ivteom'))]);B=np.vstack([g('l84fhl'),g('6v9g0k')])
def look(A,amin):
    f=A.astype(np.float32);d=((f[...,2]<34)&(f.max(2)<100)).astype(np.uint8)*255;d=cv2.morphologyEx(cv2.medianBlur(d,5),cv2.MORPH_OPEN,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(d);k=np.zeros_like(d)
    for i in range(1,n):
        if st[i,4]>amin:k[l==i]=255
    k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((7,7)));K=cv2.GaussianBlur(k,(0,0),1.4).astype(np.float32)/255;q=cv2.distanceTransform((k>127).astype(np.uint8),cv2.DIST_L2,5);dd=np.clip(q/70,0,1)[...,None]**.7
    s=np.float32([186,150,62])*(1-dd)+np.float32([140,88,22])*dd
    la=np.clip(f/255*1.10,0,1)**.74;h=cv2.cvtColor(la,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*1.12,0,1);la=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)*255
    o=(la*(1-K[...,None])+s*K[...,None]).clip(0,255).astype(np.uint8);return cv2.addWeighted(o,1.25,cv2.GaussianBlur(o,(0,0),1.6),-.25,0),k
def merc(a,t,bt,span):
    h,w=a.shape[:2];y0,y1=mer(t),mer(bt);H=int((y0-y1)*w/span);ys=y0-(np.arange(H)+.5)*span/w;q=np.degrees(2*np.arctan(np.exp(np.radians(ys)))-math.pi/2);my=((t-q)/(t-bt)*h-.5).astype(np.float32);mx=np.arange(w,dtype=np.float32);return cv2.remap(a,np.repeat(mx[None],H,0),np.repeat(my[:,None],w,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
a,k=look(A,2600);hi=merc(a,45,43.5,1.8);cv2.imwrite('L_hi.png',hi);cv2.imwrite('L_lake.png',merc(cv2.cvtColor(k,cv2.COLOR_GRAY2BGR),45,43.5,1.8)[...,0]);b,_=look(B,900);ps=merc(b,44.17,43.92,.3);cv2.imwrite('L_pass.png',ps)
def look2(a):
    f=a.astype(np.float32)/255;b,gg,r=cv2.split(f);sea=np.clip((b-r-.05)/.10,0,1)*np.clip((b-gg-.01)/.05,0,1);sea=cv2.GaussianBlur(sea,(0,0),.8)
    l=np.clip(f*1.12,0,1)**.62;h=cv2.cvtColor(l,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*1.10,0,1);l=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    d=np.clip((b-.10)/.40,0,1)[...,None]**.8;s=np.float32([.46,.27,.07])*(1-d)+np.float32([.86,.68,.30])*d;k=sea[...,None];return ((l*(1-k)+s*k)*255).clip(0,255).astype(np.uint8)
w=cv2.imread('/mnt/user-data/uploads/Downloads/bluemarble-21600-zoomedmap.jpg');X=lambda l:int((l+180)*60);Y=lambda l:int((90-l)*60);w=merc(look2(w[Y(72):Y(-5),X(-145):X(-50)]),72,-5,95);cv2.imwrite('L_wide.png',w);print(hi.shape,ps.shape,w.shape)
def grid(im,l0,l1,t,bt,c,st,out,Wd=1500):
    k=im.shape[1]/(l1-l0);P=lambda lo,la:((lo-l0)*k,(mer(t)-mer(la))*k);x0,y0=P(c[0],c[3]);x1,y1=P(c[1],c[2]);s=Wd/(x1-x0);q=cv2.resize(im[int(y0):int(y1),int(x0):int(x1)],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    lo=math.ceil(c[0]/st)*st
    while lo<c[1]:x=int((P(lo,45)[0]-x0)*s);cv2.line(q,(x,0),(x,q.shape[0]),(0,255,255),1);cv2.putText(q,'%.2f'%lo,(x+2,14),0,.5,(0,0,255),1,cv2.LINE_AA);lo+=st
    la=math.ceil(c[2]/st)*st
    while la<c[3]:y=int((P(0,la)[1]-y0)*s);cv2.line(q,(0,y),(q.shape[1],y),(0,255,255),1);cv2.putText(q,'%.2f'%la,(2,y-3),0,.5,(0,0,255),1,cv2.LINE_AA);la+=st
    cv2.imwrite(out,q)
grid(ps,-110.32,-110.02,44.17,43.92,(-110.32,-110.02,43.92,44.17),.02,'/tmp/g1.jpg');grid(hi,-111.2,-109.4,45,43.5,(-110.75,-109.85,43.8,44.76),.05,'/tmp/g2.jpg')
