import numpy as np,cv2,heapq,json
z=np.load('/home/claude/w/kit/data/b3maps/kuh12.npz')['z'].astype(np.float32);z=cv2.GaussianBlur(z,(0,0),1.5);z=cv2.resize(z,(z.shape[1]//2,z.shape[0]//2),interpolation=cv2.INTER_AREA);h,w=z.shape
F=np.full((h,w),-1,int);seen=np.zeros((h,w),bool);Q=[];order=[]
for x in range(w):
    for y in(0,h-1):
        if not seen[y,x]:heapq.heappush(Q,(z[y,x],y,x));seen[y,x]=1
for y in range(h):
    for x in(0,w-1):
        if not seen[y,x]:heapq.heappush(Q,(z[y,x],y,x));seen[y,x]=1
while Q:
    e,y,x=heapq.heappop(Q);order.append(y*w+x)
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            a,b=y+dy,x+dx
            if (dy or dx) and 0<=a<h and 0<=b<w and not seen[a,b]:seen[a,b]=1;F[a,b]=y*w+x;heapq.heappush(Q,(max(e,z[a,b]),a,b))
A=np.ones(h*w);f=F.ravel()
for c in order[::-1]:
    if f[c]>=0:A[f[c]]+=A[c]
A=A.reshape(h,w);np.savez('/home/claude/w/kit/data/b3maps/kuflow.npz',F=F,A=A)
im=cv2.resize(cv2.imread('/home/claude/w/kit/data/b3maps/ku13.png'),(w*2,h*2));m=cv2.resize((np.log(A)/np.log(A.max())),(w*2,h*2));im[m>.5]=(255,200,60);cv2.imwrite('/tmp/ku.jpg',im);print(h,w,A.max(),z.min(),z.max())
