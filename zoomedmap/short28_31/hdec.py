import cv2,numpy as np
def dec(fs,h0):                                      # heights back from the coloured capture
    a=np.vstack([cv2.imread(f)[:627,:1254] for f in fs]).astype(np.float32);C,F=a[...,1]*8,a[...,0]/7.9
    k=np.floor(C/64);best=None
    for d in(-1,0,1):
        for s in(0,1):
            v=(k+d)*64+(F if s==0 else 64-F);e=np.abs(v-C)
            if best is None:best=[v,e]
            else:m=e<best[1];best[0]=np.where(m,v,best[0]);best[1]=np.where(m,e,best[1])
    return best[0]+h0
