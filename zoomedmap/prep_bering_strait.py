import re
s=open('base2.py').read();exec(s[:s.index("A=np.zeros")]);exec(s[s.index("mer=lambda"):s.index("w=cv2.imread('/mnt")])
A=np.vstack([np.hstack([g('c9hv5p'),g('iwbd5u')]),np.hstack([g('49jjsi'),g('q3brod')])]);print(A.shape);a=look(A);h,w=a.shape[:2];pp=w/14;y0,y1=mer(68.8),mer(62.3);H=int((y0-y1)*pp);ys=y0-(np.arange(H)+.5)/pp;la=np.degrees(2*np.arctan(np.exp(np.radians(ys)))-math.pi/2);my=((68.8-la)/6.5*h-.5).astype(np.float32);mx=np.arange(w,dtype=np.float32)
o=cv2.remap(a,np.repeat(mx[None],H,0),np.repeat(my[:,None],w,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);cv2.imwrite('L_str.png',o);print(o.shape)
