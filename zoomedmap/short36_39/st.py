import cv2,numpy as np,glob
D=glob.glob('/tmp/claude-tool-results/*/')[0]
def g(k):return cv2.imread(glob.glob(D+f'*{k}.png')[0])[:627,:1254]
def st(R,fn,gam=.72,sat=1.25,fill=None):
    a=np.vstack([np.hstack([g(k) for k in r]) for r in R])
    f=(a.astype(np.float32)/255)**gam*255;m=f.mean(2,keepdims=True);f=m+(f-m)*sat;cv2.imwrite(fn,np.clip(f,0,255).astype(np.uint8));print(fn,a.shape);return a
st([['4fa5a0ae','58e141c6'],['2969c600','16aa07fc'],['3fa331b0','379105b2']],'v36/close.png',.86,1.12)   # z15 centre -99.4617,35.040
st([['96a38dcf'],['703095db'],['9ac37d98']],'v36/mid.png',.86,1.1)      # z12
st([['a9fb7d42','0861228c'],['3e5ab9f7','360c9fa8'],['98f52ccc','e5dddb57']],'v39/pan.png')  # z8 -78.7,8.4
st([['3127f89c'],['ce1c9754'],['da1a07ce']],'v39/dar.png')   # z11 -77.5,8.1
st([['68ec30e1'],['458a5ff9'],['d0a15db7']],'v37/dc.png')    # z10 -77.03,38.9
st([['06a4da1b'],['e89cba2d'],['03624e30']],'v37/fl.png')    # z8 -82.67,30.24
import sys;sys.path.insert(0,'/home/claude');from hdec import dec
import os
for k,n in(('4be88893','h0'),('70aab672','h1'),('ce77a2c3','h2'),('3d3ca767','h3')):cv2.imwrite(f'v38/caps/{n}.png',g(k))
L=dec(['v38/caps/h0.png','v38/caps/h2.png'],0);Rr=dec(['v38/caps/h1.png','v38/caps/h3.png'],0);H=np.hstack([L,Rr])*2.2;np.save('v38/usZ.npy',H.astype(np.float32));print(H.shape,H.max())
v=np.vstack([cv2.resize(cv2.imread(p),(360,int(360*cv2.imread(p).shape[0]/cv2.imread(p).shape[1]))) for p in('v36/close.png','v36/mid.png')])
c=[cv2.resize(cv2.imread(p),(420,315)) for p in('v36/close.png','v39/pan.png')]+[cv2.resize(cv2.imread(p),(210,315)) for p in('v36/mid.png','v39/dar.png','v37/dc.png','v37/fl.png')]+[cv2.cvtColor(cv2.resize((H/4000*255).clip(0,255).astype(np.uint8),(420,210)),cv2.COLOR_GRAY2BGR)]
c[-1]=cv2.copyMakeBorder(c[-1],0,105,0,0,0);cv2.imwrite('/tmp/ab.jpg',np.hstack(c))
