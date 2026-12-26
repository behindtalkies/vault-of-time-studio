import cv2,glob,numpy as np
g=lambda h:cv2.imread(glob.glob('/home/claude/caps/*-'+h+'.png')[0])[:627,:1254]
A=np.vstack([g(h) for h in('928c0074','db79cc62','0109aad2','2f44c9b4')]);B=np.vstack([g(h) for h in('8b0e9521','adaa06df','eadb7fce','b1510493')]);D=np.vstack([g(h) for h in('0eae9069','fed1c317','9754d00d','8436c203')])
M=np.vstack([g(h) for h in('730b24d8','b5d27cff','79c9dd2f','fd8092fa')])
def pop(i,s=1.18,v=1.04):h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]*=s;h[...,2]=np.clip((h[...,2]-128)*1.08+126*v,0,255);return cv2.cvtColor(h.clip(0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
for n,i in(('t12',A),('t3',B),('t1',D)):cv2.imwrite(n+'.png',pop(i))
E=np.load('/home/claude/v18/E0.npy',mmap_mode='r');h,w=M.shape[:2];X0,Y0,R=-9428760.87-w*250,5465442.18+h*250,6378137.;xs=X0+(np.arange(w)+.5)*500;ys=Y0-(np.arange(h)+.5)*500
lo=np.degrees(xs/R);la=np.degrees(2*np.arctan(np.exp(ys/R))-np.pi/2);mx,my=np.meshgrid(((lo+180)*60-.5).astype(np.float32),((90-la)*60-.5).astype(np.float32));a0,a1=int(my.min())-4,int(my.max())+6;b0,b1=int(mx.min())-4,int(mx.max())+6
S=np.ascontiguousarray(E[a0:a1,b0:b1]);bm=cv2.remap(S,mx-b0,my-a0,cv2.INTER_CUBIC).astype(np.float32)
m=(M.min(2)>235).astype(np.uint8);n,l,st,_=cv2.connectedComponentsWithStats(m);q=np.zeros_like(m)
for k in range(1,n):
    if st[k,4]>300:q[l==k]=255
q=cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)));wt=((bm[...,0]>bm[...,2]*1.05)&(bm.mean(2)<95)).astype(np.uint8)*255;q=np.maximum(q,cv2.dilate(wt,np.ones((3,3),np.uint8)));q[2508-560:]=255;sm=cv2.GaussianBlur(q,(0,0),4).astype(np.float32)[...,None]/255
b2=np.clip(bm*1.25+6,0,255);M=M*(1-sm)+b2*sm;cv2.imwrite('mich.png',pop(M.clip(0,255).astype(np.uint8),1.12,1.08))
