import cv2,numpy as np
a=cv2.imread('close.png');g=a.astype(np.float32);l=g.mean(2);loc=cv2.blur(l,(61,61));gr=g[...,1]-np.maximum(g[...,2],g[...,0])
m=((l<88)&(l<loc-10)).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)))
n,L,s,_=cv2.connectedComponentsWithStats(m);k=np.zeros(n);k[1:]=s[1:,4]>=60;m=k[L].astype(np.float32)
r=np.random.default_rng(3);h,w=m.shape;nz=cv2.GaussianBlur(r.random((h,w)).astype(np.float32),(0,0),1.5);nz=(nz-nz.min())/(nz.max()-nz.min())
M=cv2.GaussianBlur(m,(0,0),1.);Z=M*(9+9*nz);np.save('Z.npy',Z.astype(np.float32))
t=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).astype(np.float32);M2=cv2.resize(M,None,fx=2,fy=2)[...,None];q=cv2.GaussianBlur(r.normal(0,1,(2*h,2*w)).astype(np.float32),(0,0),1.1)[...,None]
tr=np.float32([44,84,58])*(1+1.5*q)+t*.15;t=t*(1+.10*q)*(1-M2)+tr*M2;cv2.imwrite('T.png',np.clip(t,0,255).astype(np.uint8));cv2.imwrite('/tmp/m.jpg',cv2.resize(m*255,(900,675)))
Z*=.78;np.save('Z.npy',Z.astype(np.float32));np.save('M.npy',M.astype(np.float32));np.save('L.npy',np.where(m>0,L,0).astype(np.int32))
big=cv2.dilate(m.astype(np.uint8),np.ones((9,9)));i=cv2.inpaint(a,big,5,cv2.INPAINT_TELEA);i=cv2.resize(i,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).astype(np.float32);i=i*(1+.09*q);cv2.imwrite('T0.png',np.clip(i,0,255).astype(np.uint8))
f=i.mean(2,keepdims=True);n1=cv2.resize(r.normal(0,1,(40,54)).astype(np.float32),(2*w,2*h),interpolation=cv2.INTER_CUBIC)[...,None];n2=cv2.resize(r.normal(0,1,(420,560)).astype(np.float32),(2*w,2*h),interpolation=cv2.INTER_CUBIC)[...,None]
cv2.imwrite('Tg.png',np.clip(np.float32([72,138,128])*(1+.10*n1+.10*n2+.30*q)+(f-150)*.06,0,255).astype(np.uint8))      # prairie grass
cv2.imwrite('Tw.png',np.clip((f*.75+58)*np.float32([.40,.90,1.16])*(1+.05*q),0,255).astype(np.uint8))                    # wheat
cv2.imwrite('Td.png',np.clip((f*.42+88)*np.float32([.62,.86,1.10])*(1+.06*n1+.05*n2),0,255).astype(np.uint8))             # dust
