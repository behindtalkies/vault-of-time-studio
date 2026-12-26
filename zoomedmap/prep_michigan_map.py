import cv2,glob,json,math,numpy as np,sys
sys.argv=['x'];exec(open('../v11/base11.py').read().split("FA=VS(")[0])
src=open('/home/claude/vault-of-time-studio/zoomedmap/prep_reno_map.py').read();exec(src[src.index('def look(a)'):src.index('mer=lambda')])
def merc(a,la0,la1):
    h,w=a.shape[:2];return None
# regional NASA Blue Marble, 14 x 10.5 degrees
R=VS([['1d9858aa','ce1e58f9'],['55e0f2b5','dd55a3f6'],['1ec9045b','2b9d37b0']]);print(R.shape)
for (x,y) in ((949,474),(955,480)):pass
def tomerc(a,lo0,lo1,la0,la1):
    h,w=a.shape[:2];ppd=w/(lo1-lo0);y0,y1=mer(la0),mer(la1);H=int(round((y0-y1)*ppd));ys=y0-(np.arange(H)+.5)/ppd;la=np.array([inv(v) for v in ys]);my=((la0-la)/(la0-la1)*h-.5).astype(np.float32);mx=np.arange(w,dtype=np.float32);return cv2.remap(a,np.repeat(mx[None],H,0),np.repeat(my[:,None],w,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
hi=tomerc(look(R),-94,-80,49.5,39.0);cv2.imwrite('L_gl.png',hi);print('gl',hi.shape)
# Toledo: Sentinel-2, west half 2022-07-21, east half 2023-09-01
w1=VS([['f9110c6f','4b48e395'],['1d073425','0228d6fb']]).astype(np.float32);e1=VS([['05cacc6e'],['43ea598d']]).astype(np.float32);E1=w1.copy();E1[:,1536:]=e1
# color match east to west on the overlap 1536..2050, then blend
ov=(slice(None),slice(1560,2000));m0=w1[ov];m1=e1[:,24:464];ok=(m0.max(2)<120)&(m1.max(2)<120)&(m0.min(2)>8)&(m1.min(2)>8)
for c in range(3):
    a,b=m0[...,c][ok],m1[...,c][ok];e1[...,c]=(e1[...,c]-b.mean())*min(1.25,a.std()/b.std())+a.mean()
E1[:,1536:]=e1;k=np.clip((np.arange(3072)-1540)/160,0,1)[None,:,None].astype(np.float32);o=w1*(1-k)+E1*k
o=cv2.GaussianBlur(o,(0,0),.6);cv2.imwrite('/tmp/tol_raw.png',o.clip(0,255).astype(np.uint8))
b=(-85.2,-82.9,42.35,41.2);t=tomerc(o.clip(0,255).astype(np.uint8),b[0],b[1],b[2],b[3]).astype(np.float32)
# tone to the regional map
B=cv2.resize(hi[int((mer(49.5)-mer(42.35))*3072/14):int((mer(49.5)-mer(41.2))*3072/14),int((94-85.2)*3072/14):int((94-82.9)*3072/14)],(t.shape[1],t.shape[0]),interpolation=cv2.INTER_CUBIC).astype(np.float32)
t=255*(t/255).clip(0,1)**.72;lt,lb=blur(t,150),blur(B,150);t=(t+(lb-lt)*.9).clip(0,255);m=t.mean(2,keepdims=True);t=(m+(t-m)*1.1).clip(0,255);cv2.imwrite('L_tol.png',t.astype(np.uint8));print('tol',t.shape)
h=900;cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h),interpolation=cv2.INTER_AREA) for i in(hi,t.astype(np.uint8))]))
