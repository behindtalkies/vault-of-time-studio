import json,math,heapq,numpy as np,cv2
M={q['n']:q for q in json.load(open('maps/meta.json'))}
def geo(n):
    m=M[n];N=256*2**m['z'];return lambda x,y:((m['x0']+x)/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*(m['y0']+y)/N))))),lambda lo,la:((lo+180)/360*N-m['x0'],(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N-m['y0'])
ORD=[]
def fill(Z):                                   # priority flood: every cell drains, gives the way out
    h,w=Z.shape;F=np.full((h,w),np.inf);par=np.full((h,w),-1,np.int64);q=[]
    for y in range(h):
        for x in range(w):
            if x in(0,w-1) or y in(0,h-1):F[y,x]=Z[y,x];q.append((Z[y,x],y,x))
    heapq.heapify(q);seen=np.isfinite(F);ORD.clear()
    while q:
        e,y,x=heapq.heappop(q);ORD.append(y*w+x)
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                a,b=y+dy,x+dx
                if 0<=a<h and 0<=b<w and not seen[a,b]:seen[a,b]=True;F[a,b]=max(Z[a,b],e);par[a,b]=y*w+x;heapq.heappush(q,(F[a,b],a,b))
    return F,par
Z=np.load('maps/h11.npz')['z'].astype(float);h,w=Z.shape;ll,px=geo('h11');print(Z.shape,Z.min(),Z.max())
F,par=fill(Z)
def way(lo,la):
    x,y=map(round,px(lo,la));o=[(x,y)];k=par[y,x]
    while k>=0:o.append((k%w,k//w));k=par[k//w,k%w]
    return o
# exit side of every cell
ex=np.zeros((h,w),np.int32);order=np.argsort(F,axis=None)
root=np.full(h*w,-1);P=par.ravel()
for i in ORD:root[i]=i if P[i]<0 else root[P[i]]
R=root.reshape(h,w);u,c=np.unique(R,return_counts=True)
for i in np.argsort(-c)[:8]:print('exit',[round(v,3) for v in ll(u[i]%w,u[i]//w)],c[i],Z.ravel()[u[i]])
for n,p in {'north of Ridge':(77.1735,31.1075),'south of Ridge':(77.1735,31.1015),'Ridge':(77.1735,31.1046)}.items():
    W_=way(*p);print(n,len(W_),'z',Z[W_[0][1],W_[0][0]],'end',[round(v,3) for v in ll(*W_[-1])],Z[W_[-1][1],W_[-1][0]])
np.save('root.npy',R);np.save('par.npy',par)
