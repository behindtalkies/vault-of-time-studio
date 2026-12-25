import cv2,glob,numpy as np,math
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/';g=lambda s:cv2.imread(glob.glob(D+'*'+s+'*')[0])
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
N=[['nadb55','cfrkjk'],['2jvzec','gfy9vp'],['us2con','f827d4'],['x43lbf','2cjeo3'],['bfsuq2','w78443']]
A=np.vstack([np.hstack([g(a),g(b)]) for a,b in N]);print(A.shape)
A=cv2.medianBlur(A,3);f=A.astype(np.float32);b,gg,r=cv2.split(f)
# sea = dark or blue and not green, cleaned; then one smooth Short 01 blue with a soft shore
hsv=cv2.cvtColor(A,cv2.COLOR_BGR2HSV);sea=((f.max(2)<62)&(gg<b+12))|((b>r+14)&(b>gg-10)&(f.max(2)<150)&(hsv[...,1]>70))
sea=cv2.medianBlur(sea.astype(np.uint8)*255,11);sea=cv2.morphologyEx(sea,cv2.MORPH_CLOSE,np.ones((9,9)));sea=cv2.morphologyEx(sea,cv2.MORPH_OPEN,np.ones((9,9)))
n,l,st,_=cv2.connectedComponentsWithStats(sea);k=np.zeros_like(sea)
for i in range(1,n):
    if st[i,4]>26000:k[l==i]=255
inv=255-k;n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<900:k[l==i]=255
K=cv2.GaussianBlur(k,(0,0),1.6).astype(np.float32)/255;d=cv2.distanceTransform((k>127).astype(np.uint8),cv2.DIST_L2,5);dd=np.clip(d/110,0,1)[...,None]**.7
s=np.float32([176,142,66])*(1-dd)+np.float32([128,78,22])*dd;rng=np.random.default_rng(1);nz=sum(cv2.resize(rng.normal(0,1,(A.shape[0]//q+1,A.shape[1]//q+1)).astype(np.float32),(A.shape[1],A.shape[0]),interpolation=cv2.INTER_CUBIC)*w for q,w in((3,1.),(14,1.4),(80,2.)));s=s+nz[...,None]
la=np.clip(f/255,0,1)**.80;h=cv2.cvtColor(la,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*.94,0,1);la=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)*255
o=(la*(1-K[...,None])+s*K[...,None]).clip(0,255).astype(np.uint8);o=cv2.addWeighted(o,1.25,cv2.GaussianBlur(o,(0,0),1.6),-.25,0);cv2.imwrite('sea.png',k)
def merc(a,t,bt,span):
    h,w=a.shape[:2];y0,y1=mer(t),mer(bt);H=int((y0-y1)*w/span);ys=y0-(np.arange(H)+.5)*span/w;q=np.degrees(2*np.arctan(np.exp(np.radians(ys)))-math.pi/2);my=((t-q)/(t-bt)*h-.5).astype(np.float32);mx=np.arange(w,dtype=np.float32);return cv2.remap(a,np.repeat(mx[None],H,0),np.repeat(my[:,None],w,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
hi=merc(o,59.6,57.9,2.6);cv2.imwrite('L_hi.png',hi);print('hi',hi.shape)
def look(a):
    f=a.astype(np.float32)/255;b,gg,r=cv2.split(f);sea=np.clip((b-r-.05)/.10,0,1)*np.clip((b-gg-.01)/.05,0,1);sea=cv2.GaussianBlur(sea,(0,0),.8)
    l=np.clip(f*1.12,0,1)**.62;h=cv2.cvtColor(l,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*1.10,0,1);l=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    d=np.clip((b-.10)/.40,0,1)[...,None]**.8;s=np.float32([.46,.27,.07])*(1-d)+np.float32([.86,.68,.30])*d;k=sea[...,None];return ((l*(1-k)+s*k)*255).clip(0,255).astype(np.uint8)
w=cv2.imread('/mnt/user-data/uploads/Downloads/bluemarble-21600-zoomedmap.jpg');X=lambda l:int((l+180)*60);Y=lambda l:int((90-l)*60)
w=merc(look(w[Y(75):Y(35),X(-179):X(-100)]),75,35,79);cv2.imwrite('L_wide.png',w);print('wide',w.shape)
cv2.imwrite('/tmp/c.jpg',np.hstack([cv2.resize(hi,(int(hi.shape[1]*1100/hi.shape[0]),1100)),cv2.resize(w,(int(w.shape[1]*1100/w.shape[0]),1100))]))
m=merc(cv2.cvtColor(k,cv2.COLOR_GRAY2BGR),59.6,57.9,2.6)[...,0];cv2.imwrite('L_sea.png',cv2.GaussianBlur(m,(0,0),2))
