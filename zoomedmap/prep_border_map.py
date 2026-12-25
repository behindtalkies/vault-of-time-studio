import json,math,cv2,numpy as np,glob
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
# --- the real border from the US Census state outlines (500k): feet north(+)/south(-) of 49.000
S=[]
for f in json.load(open('2020_state.json'))['features']:
    g=f['geometry']
    for p in(g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        for r in p:
            run=[]
            for x,y in r:
                if -122.757<x<-95.153 and 48.9965<y<49.0026:run.append((x,(y-49)*111200/.3048))
                else:
                    if len(run)>1:S+=run
                    run=[]
            if len(run)>1:S+=run
S=sorted(set((round(x,5),round(d,1)) for x,d in S));L=[S[0]]
for x,d in S[1:]:
    if x-L[-1][0]>.0008:L.append((x,d))
# drop single spikes that are digitising points, not border bends
X=np.array([a for a,_ in L]);D=np.array([b for _,b in L]);keep=np.ones(len(X),bool)
for i in range(1,len(X)-1):
    m=np.median(D[max(0,i-2):i+3])
    if abs(D[i]-m)>520:keep[i]=False
X,D=X[keep],D[keep];print(len(X),D.min(),D.max(),X[0],X[-1]);json.dump([list(X),list(D)],open('bend.json','w'))
N=(D>60);print('share of length north of 49:',round(float(np.trapezoid((np.interp(np.linspace(X[0],X[-1],20000),X,D)>0).astype(float),np.linspace(0,1,20000))),3))
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
plt.figure(figsize=(14,3));plt.plot(X,D,'-o',ms=2);plt.axhline(0);plt.savefig('/tmp/b.png')
# --- satellite of the Rockies crossing
T='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/';g=lambda s:cv2.imread(glob.glob(T+'*'+s+'*')[0])
A=np.vstack([g('z31gx7'),g('ifysd6'),g('15c1q5')]).astype(np.float32)
k=((A[...,2]<34)&(A.max(2)<78)).astype(np.uint8)*255;k=cv2.morphologyEx(cv2.medianBlur(k,5),cv2.MORPH_OPEN,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(k);k=np.zeros_like(k)
for i in range(1,n):
    if st[i,4]>1500:k[l==i]=255
K=cv2.GaussianBlur(k,(0,0),1.4).astype(np.float32)[...,None]/255
la=np.clip(A/255*1.10,0,1)**.74;h=cv2.cvtColor(la,cv2.COLOR_BGR2HSV);h[...,1]=np.clip(h[...,1]*1.08,0,1);la=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)*255
o=(la*(1-K)+np.float32([165,115,38])*K).clip(0,255).astype(np.uint8);cv2.imwrite('L_hi.png',cv2.addWeighted(o,1.25,cv2.GaussianBlur(o,(0,0),1.6),-.25,0))
