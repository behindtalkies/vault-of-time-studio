import cv2,numpy as np
def paint(Z,name,deep,relief,green):
    Z=cv2.GaussianBlur(Z.astype(np.float32),(0,0),.8);h,w=Z.shape;r=np.random.default_rng(4);n=lambda k:cv2.resize(r.normal(0,1,(h//k+3,w//k+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
    B=cv2.GaussianBlur(Z,(0,0),40);d=np.clip((Z-B)/1800,-.6,1.4);gx,gy=cv2.Sobel(Z,5,1,0)/8*relief,cv2.Sobel(Z,5,0,1)/8*relief;l=np.clip(1+1.25*(gx*.75+gy*.62),.40,1.75)
    u=np.clip((Z+deep)/deep,0,1);stops=[(0,(58,66,88)),(.30,(74,92,122)),(.55,(92,122,160)),(.80,(120,158,196)),(1,(150,196,226))]
    c=np.stack([np.interp(u,[s[0] for s in stops],[s[1][i] for s in stops]) for i in range(3)],2).astype(np.float32);c*=(1+.05*n(3)+.05*n(12)+.06*n(60)+.18*d)[...,None]
    t=np.clip((Z-10)/60,0,1)[...,None];e=np.clip((Z-1500)/1600,0,1)[...,None];g=np.float32([52,112,84])*(1+.12*n(4)+.10*n(16))[...,None];rk=np.float32([64,78,96])*(1+.10*n(4))[...,None];c=c*(1-t)+(g*(1-e)+rk*e)*t
    c=np.clip(c*l[...,None],0,255).astype(np.uint8);c=cv2.resize(c,(w*2,h*2),interpolation=cv2.INTER_CUBIC);q=np.random.default_rng(3).normal(0,1,(h*2,w*2)).astype(np.float32);q=cv2.GaussianBlur(q,(0,0),.8)*8;cv2.imwrite(name+'T.png',np.clip(c+q[...,None],0,255).astype(np.uint8));np.save(name+'Z.npy',Z);print(name,Z.shape)
C=np.load('chain.npy');paint(C[:,150:2300],'c',6500,1/420.,1)
H=np.load('haw.npy');H=cv2.resize(H.astype(np.float32),None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC);paint(H,'h',5800,1/230.,1)
