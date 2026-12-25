import cv2,glob,numpy as np,math
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/'
N=[['j12cl3','anwo0d'],['szk2a4','6bthvt'],['h85dx8','xdwopb'],['4bt1fo','xzv9zs'],['674fx8','bxcm5y']]
def g(s):
    i=cv2.imread(glob.glob(D+'*'+s+'*')[0]);m=np.zeros(i.shape[:2],np.uint8);m[448:486,952:980]=255;return cv2.inpaint(i,m,5,cv2.INPAINT_TELEA)
A=np.vstack([np.hstack([g(a),g(b)]) for a,b in N]);print(A.shape)
def look(a):      # Short 01 look: bright land, clear blue sea
    f=a.astype(np.float32)/255;b,gg,r=cv2.split(f);sea=np.clip((b-r-.05)/.10,0,1)*np.clip((b-gg-.01)/.05,0,1);sea=cv2.GaussianBlur(sea,(0,0),.8)
    l=np.clip(f*1.12,0,1)**.62;h=cv2.cvtColor(l,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*1.10,0,1);l=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    d=np.clip((b-.10)/.40,0,1)[...,None]**.8;s=np.float32([.46,.27,.07])*(1-d)+np.float32([.86,.68,.30])*d
    k=sea[...,None];return ((l*(1-k)+s*k)*255).clip(0,255).astype(np.uint8)
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
def merc(a,la0,la1,ppd):   # la0 top, equirect -> mercator, same px per degree of longitude
    h,w=a.shape[:2];y0,y1=mer(la0),mer(la1);H=int(round((y0-y1)*w/ppd[1]));ys=y0-(np.arange(H)+.5)*ppd[1]/w;la=np.degrees(2*np.arctan(np.exp(np.radians(ys)))-math.pi/2);my=((la0-la)/(la0-la1)*h-.5).astype(np.float32)
    mx=np.arange(w,dtype=np.float32);return cv2.remap(a,np.repeat(mx[None],H,0),np.repeat(my[:,None],w,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
hi=merc(look(A),49.2,31.7,(0,14.0));cv2.imwrite('L_hi.png',hi);print('hi',hi.shape)
B=cv2.imread('/mnt/user-data/uploads/Downloads/bluemarble-21600-zoomedmap.jpg');x=lambda l:int((l+180)*60);y=lambda l:int((90-l)*60)
w=B[y(74):y(-22),x(-179):x(-88)];w=merc(look(w),74,-22,(0,91.0));cv2.imwrite('L_wide.png',w);print('wide',w.shape)
cv2.imwrite('/tmp/c.jpg',np.hstack([cv2.resize(hi,(760,int(hi.shape[0]*760/hi.shape[1]))),np.zeros((int(hi.shape[0]*760/hi.shape[1]),10,3),np.uint8),cv2.resize(w,(int(w.shape[1]*(hi.shape[0]*760/hi.shape[1])/w.shape[0]),int(hi.shape[0]*760/hi.shape[1])))]))
