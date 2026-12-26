import cv2,numpy as np
# 1928: no bridge. fill the two bridge strips from the gorge just above and below them
i=cv2.imread('L_brg.png');o=i.astype(np.float32);ox,oy=735-400,1639-330;m=np.zeros(i.shape[:2],np.uint8)
for a,b in(((300,250),(505,372)),((292,290),(490,408))):cv2.line(m,(a[0]+ox,a[1]+oy),(b[0]+ox,b[1]+oy),255,27)
g=np.float64([.42,-.907]);ys,xs=np.where(m>0);h,w=m.shape
def walk(s):
    d=np.full(len(xs),0.);done=np.zeros(len(xs),bool)
    for k in range(1,160):
        X=np.clip((xs+g[0]*s*k).round().astype(int),0,w-1);Y=np.clip((ys+g[1]*s*k).round().astype(int),0,h-1);z=(m[Y,X]==0)&~done;d[z]=k+3;done|=z
    return d,np.clip((xs+g[0]*s*d),0,w-1).astype(np.float32),np.clip((ys+g[1]*s*d),0,h-1).astype(np.float32)
A,B=walk(1),walk(-1);sa=cv2.remap(o,A[1][None],A[2][None],1)[0];sb=cv2.remap(o,B[1][None],B[2][None],1)[0];k=(A[0]/(A[0]+B[0]))[:,None];f=o.copy();n=np.random.default_rng(2).normal(0,3.5,(len(xs),1));f[ys,xs]=sa*(1-k)+sb*k+n
q=cv2.GaussianBlur(m,(0,0),2.2)[...,None]/255.;o=(o*(1-q)+f*q).clip(0,255).astype(np.uint8);cv2.imwrite('L_old.png',o)
def sky(n,P,con=1.12):
    i=cv2.resize(cv2.imread(n+'.0.png'),(1024,1536),interpolation=cv2.INTER_AREA).astype(np.float32);q=i.mean((0,1));i=(i-q)*con+q;s=np.repeat(cv2.GaussianBlur(i[:10].mean(0)[None],(401,1),0),P,0)+np.linspace(-22,0,P)[:,None,None];o=np.vstack([s,i]);o[P-24:P+24]=cv2.GaussianBlur(o[P-80:P+80],(0,0),10)[56:104]*(1-abs(np.linspace(-1,1,48)))[:,None,None]+o[P-24:P+24]*abs(np.linspace(-1,1,48))[:,None,None];cv2.imwrite(n+'.png',o.clip(0,255).astype(np.uint8))
sky('half',330)
c=o[oy:oy+660,ox:ox+800];cv2.imwrite('/tmp/b.jpg',np.hstack([c,cv2.resize(cv2.imread('half.png'),(362,660))]))
