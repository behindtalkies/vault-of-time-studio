import cv2,numpy as np,glob
D=glob.glob('/tmp/claude-tool-results/*/')[0];g=lambda k:cv2.imread(glob.glob(D+f'*{k}.png')[0],0)
A,B=g('1378e85c'),g('0e1d8bee');O=[]
def bl(a,s):q=cv2.resize(a,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(q,(0,0),s/8),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC)
import sys;sys.path.insert(0,'/home/claude/s40');from st import st
st([['976aa426'],['7761c75b'],['a1e24ae0']],'v41/dc11.png',.60,1.05)
def go(fn,m,tint=(104,78,36)):
    a=cv2.imread(fn).astype(np.float32);h,w=a.shape[:2];far='dc11' in fn
    m=cv2.GaussianBlur(cv2.resize(m,(w,h),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255,(0,0),1.6);m=np.clip((m-.5)*3+.5,0,1);gr=a.mean(2);sat=a.max(2)-a.min(2)
    if not far:m=m*(1-np.clip(cv2.GaussianBlur(((gr>(192 if 'alx' in fn else 158))&(sat<42)).astype(np.float32),(0,0),1.)*1.6,0,1))
    m=m[...,None];n=(gr-cv2.GaussianBlur(gr,(0,0),6))[...,None];o=np.clip(a*(1-m)+(np.float32(tint)+n*.5)*m,0,255).astype(np.uint8);cv2.imwrite(fn.replace('.png','w.png'),o);O.append(cv2.resize(o,(int(800*w/h),800),interpolation=cv2.INTER_AREA))
go('v41/dc13.png',A[:,:836]);go('v41/pen.png',A[:,836:]);go('v41/dc11.png',B[:,:418]);go('v41/alx.png',B[:,418:836])
b=cv2.imread('v37/dc.png');O.append(cv2.resize(b,(int(800*b.shape[1]/b.shape[0]),800)));print(b.shape);cv2.imwrite('/tmp/b.jpg',np.hstack(O))
