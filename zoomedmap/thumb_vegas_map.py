import sys;sys.argv=['x','none'];src=open('r9.py').read();i=src.rindex("if __name__") if "if __name__" in src else src.index("sys.argv");
i=src.rfind('\n',0,i)+1
exec(src[:i])
import cv2
v=K((0,-115.17,36.235,.72),(1,-115.17,36.235,.72))(0)
f=base(v);o=f[...,:3].copy()
n=base(v,1)[...,:3]
P=np.int32([v(*p) for p in FEN]);m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[P],255);m=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.
g=FC.draw(f,v,.95)[...,:3]
q=o.astype(np.float32);l=q.mean(2);hp=np.clip(l-cv2.GaussianBlur(l,(0,0),6)-7,0,60)/60;gl=cv2.GaussianBlur(hp,(0,0),5)*2.2+hp*1.5+cv2.GaussianBlur(hp,(0,0),28)*1.6
city=np.clip(q*np.float32([.42,.30,.26])+gl[...,None]*np.float32([70,175,255]),0,255)
out=(g*(1-m)+(city)*m).astype(np.uint8);cv2.imwrite('../thumb9/map.png',out);np.save('../thumb9/fen.npy',P)
