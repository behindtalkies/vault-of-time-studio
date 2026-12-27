import cv2,numpy as np,glob,sys
sys.path.insert(0,'/home/claude');from hdec import dec
D=glob.glob('/tmp/claude-tool-results/*/')[0]
def g(k,i=cv2.INTER_CUBIC):
    a=cv2.imread(glob.glob(D+f'*{k}.png')[0]);return a if a.shape[1]==1254 else cv2.resize(a,(1254,627),interpolation=i)
def st(R,fn,gam=.72,sat=1.25):
    a=np.vstack([np.hstack([g(k) for k in r]) for r in R]);f=(a.astype(np.float32)/255)**gam*255;m=f.mean(2,keepdims=True);f=m+(f-m)*sat;f=np.clip(f,0,255).astype(np.uint8);cv2.imwrite(fn,f);print(fn,f.shape);return f
def hs(ks,fn,sc):
    for i,k in enumerate(ks):cv2.imwrite(f'/tmp/h{i}.png',g(k))
    H=dec([f'/tmp/h{i}.png' for i in range(len(ks))],0)*sc;np.save(fn,H.astype(np.float32));print(fn,H.shape,H.max());return H
