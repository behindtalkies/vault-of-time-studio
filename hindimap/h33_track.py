import cv2,numpy as np
N=len(__import__('os').listdir('seg/f'));G=[cv2.imread(f'seg/f/{i+1:04d}.jpg',0) for i in range(N)];M=[np.eye(3)];m=np.zeros_like(G[0]);m[700:,:]=255
cl=cv2.createCLAHE(4,(12,12));G=[cl.apply(g) for g in G];tot=[]
for a,b in zip(G,G[1:]):
    p=cv2.goodFeaturesToTrack(a,1500,.004,9,mask=None);q,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(31,31));k=s[:,0]==1;p,q=p[k],q[k]
    sel=(p[:,0,0]<520)&(p[:,0,1]>520)
    A,inl=cv2.estimateAffine2D(p[sel],q[sel],ransacReprojThreshold=1.2);A=np.vstack([A,[0,0,1]]);M.append(A@M[-1]);tot.append((sel.sum(),int(inl.sum())))
np.save('trk.npy',np.array(M));print(N,min(tot),M[-1],M[N//2])
T=[]
for i in(0,N//3,2*N//3,N-1):
    f=cv2.imread(f'seg/f/{i+1:04d}.jpg')
    for x in range(60,700,90):
        for y in range(600,1900,150):
            q=M[i]@[x,y,1];cv2.circle(f,(int(q[0]),int(q[1])),7,(0,0,255),-1);cv2.putText(f,f'{x},{y}',(int(q[0]),int(q[1])),0,.5,(255,0,0),1)
    T.append(cv2.resize(f,(480,853)))
cv2.imwrite('trk.jpg',np.hstack(T))
