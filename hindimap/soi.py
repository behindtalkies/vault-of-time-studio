import cv2,json,numpy as np
from scipy.optimize import least_squares
im=cv2.imread('/tmp/claude-tool-results/000f0fab-a3f9-5f50-a5df-8e9b238a1687/mcp-claude-in-chrome-blob-1798699391958-oofh4n-33fc3020.jpg');print(im.shape)
g=im[85:600,545:1020].astype(int);dark=(g.max(2)<150);dark[465:500,232:372]=0;dark[495:,:]&=True
dt=cv2.distanceTransform((~dark).astype(np.uint8),cv2.DIST_L2,5)
B=json.load(open('/home/claude/w/kit/data/india.json'))['INDIA']
def res(L,s):
    L=np.array(L);o=[L[0]]
    for a,b in zip(L,L[1:]):
        n=max(1,int(np.hypot(*(b-a))/s));o+=[a+(b-a)*k/n for k in range(1,n+1)]
    return np.array(o)
main=res(max(B,key=len),.05)[::2]
def lcc(P,p1,p2):
    l,f=np.radians(P[:,0]-82),np.radians(P[:,1]);p1,p2=np.radians([p1,p2]);t=lambda q:np.tan(np.pi/4+q/2);n=np.log(np.cos(p1)/np.cos(p2))/np.log(t(p2)/t(p1));F=np.cos(p1)*t(p1)**n/n;r=F/t(f)**n;r0=F/t(np.radians(22))**n;return np.c_[r*np.sin(n*l),r0-r*np.cos(n*l)]
def pj(q,P):v=lcc(P,12.5,35.2);return np.c_[q[0]+q[2]*v[:,0]+q[3]*v[:,1],q[1]-q[4]*v[:,1]+q[5]*v[:,0]]
def D(q,P):p=pj(q,P);return cv2.remap(dt,p[:,0].astype(np.float32),p[:,1].astype(np.float32),cv2.INTER_LINEAR,borderValue=60).ravel()
best=None
for s in(780,830,880):
    for dx in(-15,0,15):
        for dy in(-15,0,15):
            r=least_squares(lambda q:D(q,main),[245+dx,215+dy,s,0,s,0],loss='soft_l1',f_scale=2,x_scale=[1,1,20,20,20,20],diff_step=1e-3)
            if best is None or r.cost<best.cost:best=r
q=best.x;d=D(q,main);k=np.degrees(1)/((q[2]+q[4])/2)*111.;print(q,'km per px',6371/((q[2]+q[4])/2))
kmp=6371/((q[2]+q[4])/2);print('median km %.1f  90%% %.1f  99%% %.1f max %.1f'%tuple(np.r_[np.percentile(d,[50,90,99]),d.max()]*kmp))
w=main[d*kmp>45];print('far points',np.round(w[::6],1).tolist()[:20])
S=4;o=cv2.resize(im[85:600,545:1020],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
for L in B:
    p=pj(q,np.array(L));cv2.polylines(o,[np.int32((p+.5)*S)],True,(0,140,255),3,cv2.LINE_AA)
cv2.imwrite('/home/claude/w/s1/border_check.jpg',o)
