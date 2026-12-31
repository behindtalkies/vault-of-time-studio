import json,math,heapq,numpy as np,cv2
src=open('flow.py').read().split("Z=np.load")[0];exec(src)
def back(par,w,x,y):
    o=[(x,y)];k=par[y,x]
    while k>=0:o.append((k%w,k//w));k=par[k//w,k%w]
    return o
def sm(P,n,s):
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,d[-1],n);Q=np.stack([np.interp(u,d,P[:,i]) for i in(0,1)],1);k=np.exp(-.5*(np.arange(-3*s,3*s+1)/s)**2);k/=k.sum();E=np.pad(Q,((3*s,3*s),(0,0)),'edge');E[:3*s]=2*Q[0]-Q[1:3*s+1][::-1];E[-3*s:]=2*Q[-1]-Q[-3*s-1:-1][::-1]
    return np.stack([np.convolve(E[:,i],k,'valid') for i in(0,1)],1)
# close view: 2x smaller heights
z=np.load('maps/h13.npz')['z'].astype(np.float32);z=cv2.GaussianBlur(z,(0,0),1.6);zs=cv2.resize(z,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).astype(float);F,par=fill(zs);h,w=zs.shape;ll,px=geo('h13')
P=par.ravel();root=np.full(h*w,-1)
for i in ORD:root[i]=i if P[i]<0 else root[P[i]]
# which sea: use the wide-map answer for the exit cells
R11=np.load('root.npy');l11,p11=geo('h11');W1=R11.shape[1];S=np.load('maps/h11.npz')['z'];cache={}
def side(r):
    if r not in cache:
        lo,la=ll(r%w*2,r//w*2);x,y=map(int,p11(lo,la));e=R11[y,x];cache[r]=l11(e%W1,e//W1)
    return cache[r]
lab=np.array([1 if side(r)[1]>31.2 or side(r)[0]<76.8 and side(r)[1]>31.1 else 0 for r in root],np.uint8).reshape(h,w)
print('ridge label N/S',[lab[int(px(77.1735,a)[1]/2),int(px(77.1735,a)[0]/2)] for a in(31.115,31.1075,31.105,31.1035,31.1015,31.095)])
cv2.imwrite('lab.png',lab*255)
c,_=cv2.findContours(lab,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE);c=max(c,key=len)[:,0,:];c=[q for q in c if 2<q[0]<w-3 and 2<q[1]<h-3]
print('crest pts',len(c),'near ridge',min((math.hypot(q[0]*2-px(77.1735,31.1046)[0],q[1]*2-px(77.1735,31.1046)[1]),tuple(q)) for q in c))
out={}
i0=min(range(len(c)),key=lambda i:math.hypot(c[i][0]*2-px(77.1735,31.1046)[0],c[i][1]*2-px(77.1735,31.1046)[1]))
out['crest']=[[float(a)*2,float(b)*2] for a,b in c]
q0=c[i0]
# one start cell each side, a few cells off the crest
def start(l):
    best=None
    for y in range(q0[1]-9,q0[1]+10):
        for x in range(q0[0]-9,q0[0]+10):
            if lab[y,x]==l:
                d=math.hypot(x-q0[0],y-q0[1])
                if 3<=d<5:
                    n=len(back(par,w,x,y))
                    if best is None or d<best[0]:best=(d,x,y,n)
    return best
for k,l in(('n3',1),('s3',0)):
    b=start(l);print(k,b);Q=back(par,w,b[1],b[2]);Q=sm([(x*2.,y*2.) for x,y in Q],len(Q)//2,2);out[k]=Q.tolist()
    lo,la=(77.1735,31.1075 if l else 31.1015);x,y=map(round,p11(lo,la));P1=np.load('par.npy')
    q=back(P1,W1,x,y);e=l11(*q[-1]);print('  wide route ends',e);out[k+'w']=[list(l11(*v)) for v in sm(q,len(q)//5,2)]
# rivers
G=json.load(open('ne_10m_rivers_lake_centerlines.geojson'));L=[]
for f in G['features']:
    g=f['geometry']
    if g:
        for l in([g['coordinates']] if g['type']=='LineString' else g['coordinates']):
            if len(l)>1 and 66<l[0][0]<95 and 6<l[0][1]<36:L.append((f['properties'].get('name') or '-',np.array([p[:2] for p in l])))
def seg(n,near):return min((l for k,l in L if k==n),key=lambda l:min(np.hypot(*(l-near).T)))
def one(n,a,b):return min((l for k,l in L if k==n),key=lambda l:min(np.hypot(*(l[0]-a))+np.hypot(*(l[-1]-b)),9))
def cut(l,a=None,b=None):
    i=0 if a is None else int(np.argmin(np.hypot(*(l-a).T)));j=len(l) if b is None else int(np.argmin(np.hypot(*(l-b).T)))+1;return l[i:j]
A=[np.array(out['n3w']),cut(one('Sutlej',(81.2,30.85),(76.76,31.41)),out['n3w'][-1]),one('Sutlej',(76.76,31.41),(76.44,31.42)),one('Sutlej',(76.44,31.42),(71.02,29.37)),cut(one('Chenab',(72.14,31.18),(70.64,29.04)),(71.02,29.37))]
I=one('Indus',(72.71,34.09),(67.66,24.11));A+=[cut(I,A[-1][-1]),one('Indus',(67.66,24.11),(67.53,24.06))]
Y=one('Yamuna',(78.34,30.92),(77.22,28.69));B=[np.array(out['s3w']),cut(Y,(77.6,30.42)),one('Yamuna',(77.22,28.69),(81.9,25.41))]
g=one('Ganges',(79.84,30.89),(89.09,23.98));B+=[cut(g,(81.9,25.41),(87.94,24.81)),one('Ganges',(87.94,24.81),(88.41,22.95)),np.array([(88.36,22.6),(88.15,22.25),(88.02,22.0),(88.08,21.7),(88.1,21.55)])]
K_=[one('Krishna',(73.8,17.99),(79,16.23)),one('Krishna',(79,16.23),(79.31,16.58)),one('Krishna',(79.31,16.58),(80.88,16.01)),np.array([(80.92,15.74)])]
km=lambda P:sum(12742*math.asin(math.sqrt(math.sin(math.radians(b[1]-a[1])/2)**2+math.cos(math.radians(a[1]))*math.cos(math.radians(b[1]))*math.sin(math.radians(b[0]-a[0])/2)**2)) for a,b in zip(P,P[1:]))
for n,X in(('A',A),('B',B),('K',K_)):
    print(n,'gaps km',[round(km([p[-1],q[0]])) for p,q in zip(X,X[1:])]);P_=np.vstack(X);print(n,len(P_),'length',round(km(P_)));out[n]=[[round(float(a),4),round(float(b),4)] for a,b in P_]
D=[(79.0,31.25),(78.55,31.22),(78.0,31.17),(77.6,31.15),(77.45,31.2),(77.33,31.16),(77.1735,31.1046),(77.05,30.98),(76.98,30.80),(77.05,30.5),(77.1,30.1),(76.93,29.6),(76.95,29.0),(77.12,28.62),(77.0,28.3),(76.75,27.95),(76.2,27.6),(75.6,27.2),(75.0,26.85),(74.65,26.45),(74.2,25.8),(73.6,25.25),(73.42,24.9),(73.6,24.62),(74.0,24.4),(74.5,24.12),(74.85,23.7),(75.15,23.2),(75.27,22.8),(75.62,22.38),(76.1,22.5),(76.8,22.75),(77.4,22.95),(78.2,23.1),(79.0,23.35),(79.7,23.45),(80.3,23.4),(81.0,23.1),(81.7,22.8),(81.65,22.62),(81.2,22.4),(80.5,22.42),(79.8,22.5),(79.2,22.45),(78.6,22.2),(78.3,21.8),(78.2,21.5),(77.6,21.2),(76.9,20.65),(76.2,20.45),(75.4,20.35),(74.7,20.3),(74.0,20.25),(73.55,20.05),(73.52,19.6),(73.52,19.05),(73.4,18.75),(73.42,18.3),(73.64,17.92),(73.72,17.4),(73.8,16.8),(74.0,16.2),(74.25,15.6),(74.6,15.0),(74.85,14.4),(74.95,13.9),(75.1,13.4),(75.2,13.1),(75.5,12.7),(75.45,12.36),(75.9,12.0),(76.1,11.75),(76.45,11.45),(76.65,11.2),(76.85,10.9),(76.85,10.6),(77.05,10.35),(77.1,10.1),(77.25,9.65),(77.3,9.2),(77.2,8.85),(77.35,8.45),(77.5,8.1)]
from itertools import pairwise
def X(a,b,c,d):
    s=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]);return s(a,b,c)*s(a,b,d)<0 and s(c,d,a)*s(c,d,b)<0
for a,b in pairwise(D):
    for n,l in L:
        for p,q in zip(l,l[1:]):
            if X(a,b,p,q):print('CROSS',n,a,b,p)
d=np.array(D);out['D']=sm(d,260,2).tolist()
json.dump(out,open('../kit/data/h02_lines.json','w'));print({k:len(v) for k,v in out.items()})
