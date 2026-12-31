import cv2,numpy as np,json,math
M={h['n']:h for h in json.load(open('/home/claude/s60/meta_new.json'))};G='/home/claude/s60/'
day=cv2.imread('/home/claude/v31/day.png')
def base(n):                                    # blue marble picture on the same grid
    h=M[n];S=256*2**h['z']/360;lon0=h['x0']/S-180;Yt=h['y0']/S;yd=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)*180
    sx=70/S;X=(lon0+136)*70+np.arange(h['w'])*sx;Y=(Yt-yd(56))*70+np.arange(h['h'])*sx
    m=np.meshgrid(X.astype(np.float32),Y.astype(np.float32));return cv2.remap(day,m[0],m[1],cv2.INTER_CUBIC)
def fill(n):
    a=cv2.imread(G+f'raw_{n}.png').astype(np.float32);b=np.load(G+f'{n}_bad.npy')>0;B=base(n).astype(np.float32);w=cv2.GaussianBlur(cv2.dilate(b.astype(np.float32),np.ones((9,9))),(0,0),5)[...,None];w=np.maximum(w,b[...,None]);return a,b,B,w
a,b,B,w=fill('dk10');lake=np.float32([112,74,38]);bl=(a[...,0]>a[...,1]+4)&(a[...,0]>70)
wt=(B[...,0]>B[...,1]+3)&(B[...,0]>B[...,2]+6);B=np.where(wt[...,None],lake,B);a=np.where(b[...,None],B,a);a=np.where((bl&~b)[...,None],lake*.9+a*.1,a);a=np.where(w>.02,a*(1-w)+B*w,a);cv2.imwrite('/home/claude/s52/m/dk10.jpg',a.clip(0,255).astype(np.uint8),[1,95])
def lakefix(n,mn):
    a=cv2.imread(G+f'raw_{n}.png').astype(np.float32);p=G+f'{n}_bad.npy';import os
    b=np.load(p)>0 if os.path.exists(p) else np.zeros(a.shape[:2],bool);s=cv2.GaussianBlur(a,(0,0),3);m=((s[...,0]>s[...,1]+2)&(s[...,0]>s[...,2]+12))|b;m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25)));q,l,st,_=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
    for i in range(1,q):
        if st[i,4]>mn:k[l==i]=1
    dist=cv2.distanceTransform(k,cv2.DIST_L2,5);u=np.clip(dist/70,0,1)[...,None];col=np.float32([122,104,52])*(1-u)+lake*u;w=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.5)[...,None];a=a*(1-w)+(col*.9+a*.1*(~b[...,None])+col*.1*b[...,None])*w;cv2.imwrite(f'/home/claude/s52/m/{n}.jpg',a.clip(0,255).astype(np.uint8),[1,95])
lakefix('dk13',60000);lakefix('dk16',30000)
a,b,B,w=fill('nv10');a=np.where(b[...,None],B,a);a=np.where(w>.02,a*(1-w)+B*w,a);cv2.imwrite('/home/claude/s52/m/nv10.jpg',a.clip(0,255).astype(np.uint8),[1,95])
for n in('ks14','nv12','hd16','lm14'):
    a=cv2.imread(G+f'raw_{n}.png');cv2.imwrite(f'/home/claude/s52/m/{n}.jpg',a,[1,95])
json.dump(list(M.values()),open('/home/claude/s52/m/meta.json','w'))
v=[cv2.resize(cv2.imread(f'/home/claude/s52/m/{n}.jpg'),(480,443)) for n in('dk10','dk13','dk16','nv10')];cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack(v[:2]),np.hstack(v[2:])]))
