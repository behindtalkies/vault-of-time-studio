import sys,json,cv2,numpy as np,math;sys.path.insert(0,'/home/claude/v51')
from geo51 import *
M={h['n']:h for h in json.load(open('/home/claude/s48/m/meta.json'))}
def px(h,x,y):N=2**h['z']*256;return ((x+180)/360*N-h['x0'],(1-math.asinh(math.tan(math.radians(y)))/math.pi)/2*N-h['y0'])
SEED=[(-75.545,39.66),(-75.5555,39.62),(-75.56,39.58),(-75.555,39.54),(-75.555,39.50),(-75.565,39.47),(-75.575,39.44),(-75.545,39.40),(-75.5,39.37),(-75.515,39.70),(-75.505,39.73),(-75.48,39.76),(-75.45,39.79),(-75.42,39.805),(-75.36,39.83),(-75.30,39.85),(-75.535,39.56),(-75.54,39.52),(-75.53,39.41),(-75.56,39.645),(-75.525,39.545)]
def wat(n,k,th):
    a=cv2.imread(f'/home/claude/s48/m/{n}.png');g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32);d=np.abs(g-cv2.GaussianBlur(g,(0,0),2.5));e=cv2.GaussianBlur(d,(0,0),k);f=a.astype(np.float32);gr=cv2.GaussianBlur(f[...,1]-(f[...,2]+f[...,0])/2,(0,0),k)
    m=((e<th)&(gr<9)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));h=M[n];o=np.zeros_like(m);_,lb=cv2.connectedComponents(m)
    for s in SEED:
        x,y=map(int,px(h,*s))
        if 0<=x<m.shape[1] and 0<=y<m.shape[0] and lb[y,x]>0:o[lb==lb[y,x]]=1
    o=cv2.morphologyEx(o,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(41,41)));o=cv2.morphologyEx(o,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(15,15)));o=cv2.dilate(o,np.ones((3,3),np.uint8),iterations=int(k*.8));return a,o
if __name__=='__main__':
    O=[]
    for n,k,th in(('de12',3,2.6),('de14',5,2.4)):
        a,o=wat(n,k,th);cv2.imwrite(f'/home/claude/v51/w_{n}.png',o*255);b=a.copy();b[o>0]=(255,120,0);b=cv2.addWeighted(a,.4,b,.6,0);O+=[cv2.resize(q,(int(a.shape[1]*1000/a.shape[0]),1000),interpolation=3) for q in(b,)]
    cv2.imwrite('/tmp/m4.jpg',np.hstack(O))
