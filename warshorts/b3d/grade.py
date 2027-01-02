import cv2,numpy as np
def grade(im,c=1.25,s=1.22,warm=1.03,piv=.46):
    f=im[...,:3].astype(np.float32)/255;f=np.clip((f-piv)*c+piv,0,1);g=f.mean(2,keepdims=True);f=np.clip(g+(f-g)*s,0,1);f[...,2]*=warm;f[...,0]/=warm;return (np.clip(f,0,1)*255).astype(np.uint8)
