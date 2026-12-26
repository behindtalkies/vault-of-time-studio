import cv2,numpy as np,glob,json
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/';g=lambda s:cv2.imread(glob.glob(D+'*'+s+'*.png')[0])
def st(T):
    o=np.zeros((1668,2508,3),np.uint8)
    for i,s in enumerate(T):
        t=g(s);x=1254*(i%2);y=627*(i//2);w=min(1254 if i%2 else 1536,2508-x);h=min(768,1668-y);o[y:y+h,x:x+w]=t[:h,:w]
    return o
A=st(['f3afdef2','cc943634','a42b3197','98849a09','98df512b','a9616db6']);E=st(['130c4566','18949776','fba57a62','f73361d3','1b442a89','05a57613']);cv2.imwrite('iss_earth.png',E)
# cut the station out of black space
f=A.astype(np.float32);l=f.max(2);l=np.where(np.arange(2508)[None]<1254*1.,l,l);bg=cv2.GaussianBlur(cv2.erode(l,np.ones((25,25))),(0,0),20);m=(l-bg*1.0>26).astype(np.uint8)*255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));n,lb,s_,_=cv2.connectedComponentsWithStats(m);k=np.zeros_like(m)
for i in range(1,n):
    if s_[i,4]>2500:k[lb==i]=255
hl,hh=[None]*2
inv=255-k;n,lb,s_,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if s_[i,4]<900:k[lb==i]=255
a=cv2.GaussianBlur(k,(0,0),1.1);ys,xs=np.where(k>0);x0,x1,y0,y1=xs.min()-6,xs.max()+7,ys.min()-6,ys.max()+7
c=np.clip(f*1.18+6,0,255).astype(np.uint8);o=np.dstack([c,a])[max(0,y0):y1,max(0,x0):x1];cv2.imwrite('iss_cut.png',o);print('cut',o.shape)
for q in 'raft isle sky fire sink capsule floor burn splash'.split():cv2.imwrite(q+'.png',cv2.resize(cv2.imread(q+'.0.png'),(1024,1536),interpolation=cv2.INTER_AREA))
# sky: remove the glow at the horizon that looks like city lights
i=cv2.imread('sky.png').astype(np.float32);H0=1062;y=np.arange(1536);t=i[600:900].mean((0,1));gl=cv2.GaussianBlur(i,(0,0),14);w=np.clip((y-860)/90,0,1)*(y<H0);ref=np.float32([44,36,28]);k=np.clip(ref/np.maximum(gl,1),0,1);i=i*(1-w[:,None,None]*(1-k));cv2.imwrite('sky.png',i.clip(0,255).astype(np.uint8))
# usa cut-out in the New York centered map
import math
R=3958.8;la0,lo0=40.71,-74.01;u=cv2.imread('us_col.png');sea=cv2.imread('us_sea.png',0);N=u.shape[0];mpp=1.5
def xy(la,lo):
    a,b,p,q=map(math.radians,(la,lo,la0,lo0));c=math.acos(min(1,math.sin(p)*math.sin(a)+math.cos(p)*math.cos(a)*math.cos(b-q)));k=c/math.sin(c) if c>1e-6 else 1;return R*k*math.cos(a)*math.sin(b-q),-R*k*(math.cos(p)*math.sin(a)-math.sin(p)*math.cos(a)*math.cos(b-q))
J=json.load(open('../v7/2019_state.json'));mk=np.zeros((N,N),np.uint8);OUT=[]
for F in J['features']:
    if F['properties'].get('NAME') in('Alaska','Hawaii','Puerto Rico') or F['geometry'] is None:continue
    G=F['geometry'];P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
    if not(-126<P[0][0][0][0]<-66):continue
    for r in P:
        q=np.float32([xy(b,a_) for a_,b in r[0]]);
        if len(q)>40:OUT.append(q.round(1).tolist())
        cv2.fillPoly(mk,[np.int32((q/mpp+N/2)*16)],255,cv2.LINE_AA,4)
mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((5,5)));ys,xs=np.where(mk>0);b=[xs.min()-4,xs.max()+5,ys.min()-4,ys.max()+5];cv2.imwrite('usa.png',np.dstack([np.clip(u*1.12+8,0,255).astype(np.uint8),cv2.GaussianBlur(mk,(0,0),1)])[b[2]:b[3],b[0]:b[1]]);g_=json.load(open('geo10.json'));g_['usa']=[(b[0]-N/2)*mpp,(b[2]-N/2)*mpp,(b[1]-N/2)*mpp,(b[3]-N/2)*mpp];g_['states']=OUT;json.dump(g_,open('geo10.json','w'));print(len(OUT),g_['usa'])
def on(p,c,w):
    q=cv2.imread(p,-1);q=cv2.resize(q,None,fx=w/q.shape[1],fy=w/q.shape[1],interpolation=cv2.INTER_AREA);a=q[...,3:]/255.;return (q[...,:3]*a+np.float32(c)*(1-a)).astype(np.uint8)
S=np.zeros((1000,1900,3),np.uint8)
def put(i,x,y):S[y:y+i.shape[0],x:x+i.shape[1]]=i[:1000-y,:1900-x]
put(on('iss_cut.png',(120,70,20),620),0,0);put(on('usa.png',(120,60,10),620),0,520);put(cv2.resize(E,(560,372)),640,0)
for n_,q in enumerate('sky capsule floor burn splash'.split()):put(cv2.resize(cv2.imread(q+'.png'),(240,360)),640+n_*250,400)
cv2.imwrite('/tmp/p.jpg',S)
