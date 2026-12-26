import cv2,json,math,glob,numpy as np
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
def grade(a,s=1.3,gm=.92):
    f=a.astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*s;return (255*(f/255).clip(0,1)**gm).astype(np.uint8)
def up(a,k):o=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(o,(0,0),1.6);return cv2.addWeighted(o,1.5,b,-.5,0)
A=cv2.imread('a0.png');B=cv2.imread('b0.png')
cv2.imwrite('L_a.png',grade(cv2.convertScaleAbs(up(A,1.25),alpha=.88),1.42,.92));cv2.imwrite('L_b.png',grade(cv2.convertScaleAbs(up(B,1.25),alpha=.88),1.42,.92))
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)));R_=180/20037508.342789
PXm=lambda x,y:((x*R_+145)*100,(mer(72)-y*R_)*100);px=lambda lo,la:((lo+145)*100,(mer(72)-mer(la))*100)
yc=4375181
BA=[*PXm(-9982876,yc+16156),*PXm(-9982876+35112,yc+16156-35112)];BB=[*PXm(-10020000,yc+48430),*PXm(-10020000+150480,yc+48430-112860)]
d=json.load(open('/home/claude/v12/st500.json'));S={}
for f in d['features']:
    n=f['properties'].get('NAME')
    if n in('Kentucky','Tennessee','Missouri'):
        q=f['geometry'];S[n]=[np.array(p[0]) for p in (q['coordinates'] if q['type']=='MultiPolygon' else [q['coordinates']])]
KM=max(S['Kentucky'],key=len);KB=min(S['Kentucky'],key=len);TN=S['Tennessee'][0];MO=max(S['Missouri'],key=len)
# the Bend: round the river side, keep the straight south side
r=KB[:-1] if (KB[0]==KB[-1]).all() else KB;lo=r[:,1].min();sw=min(range(len(r)),key=lambda i:(r[i,1]>lo+.002,r[i,0]));r=np.roll(r,-sw,0);se=max((i for i in range(len(r)) if r[i,1]<lo+.002),key=lambda i:r[i,0]);print('se',se,r[0],r[se],len(r))
arc=r[se:].tolist()+[r[0].tolist()] if se<len(r)/2 else r[:se+1].tolist()
P=np.array(arc)
for _ in range(3):P=np.vstack([P[:1],np.c_[.75*P[:-1]+.25*P[1:],.25*P[:-1]+.75*P[1:]].reshape(-1,2),P[-1:]])
bend=P
# river: Missouri's edge from north to south
i0=int(np.argmin(np.hypot(MO[:,0]+89.133,MO[:,1]-36.98)));i1=int(np.argmin(np.hypot(MO[:,0]+89.70,MO[:,1]-36.10)));n=len(MO)
a=MO[i0:i1+1] if i0<i1 else MO[i1:i0+1][::-1];b=np.vstack([MO[i0:],MO[:i1+1]]) if i0>i1 else np.vstack([MO[:i0+1][::-1],MO[i1:][::-1]])
rv=min((a,b),key=len)
for _ in range(2):rv=np.vstack([rv[:1],np.c_[.75*rv[:-1]+.25*rv[1:],.25*rv[:-1]+.75*rv[1:]].reshape(-1,2),rv[-1:]])
print('river',len(rv),rv[0],rv[-1])
q=KM[(KM[:,1]<36.515)&(KM[:,0]<-88.0)];q=q[np.argsort(-q[:,0])];print('line',len(q),q[:3],q[-3:])
line=np.vstack([q,[[-89.485,36.4975],[r[se][0],r[se][1]],[r[0][0],r[0][1]]]])
T=lambda P,x0,y1,k:[PXm(x0+x*k,y1-y*k) for x,y in P]
road=T([(480,75),(500,110),(541,195),(538,300),(533,390),(527,515),(524,655)],-9970000,4379000,14.765)+T([(366,165),(364,200),(342,222),(345,300),(368,345),(420,420),(455,490),(493,508),(495,560),(506,610),(508,662)],-9970000,4371500,18.984)
tip=px(-89.474,36.378);road+=[tuple(tip)]
r2=T([(755,662),(840,553),(980,372),(1093,220)],-9970000,4371500,18.984)+T([(305,195),(333,160),(420,130),(470,103),(570,62),(640,35)],-9956000,4377000,31.66)+T([(905,232),(985,200),(1003,178),(1030,166)],-9970000,4386000,40.08)
def rnd(P,k=2):
    P=np.array(P,float)
    for _ in range(k):P=np.vstack([P[:1],np.c_[.8*P[:-1]+.2*P[1:],.2*P[:-1]+.8*P[1:]].reshape(-1,2),P[-1:]])
    return P
m=lambda A_:[px(*p) for p in A_]
RD_=rnd(road+r2);RI=rnd(road);print('miles',np.hypot(*np.diff(RD_,axis=0).T).sum()*1113.19*.804/1609)
json.dump(dict(BA=BA,BB=BB,BEND=m(bend),KY=m(KM),TN=m(TN),RIV=m(rv),LINE=m(line),ROAD=RI.tolist(),TRIP=RD_.tolist(),TIP=tip),open('geo15.json','w'))
a=cv2.imread('L_b.png');k=lambda P:np.int32((np.array(P)-[BB[0],BB[1]])/np.array([BB[2]-BB[0],BB[3]-BB[1]])*[a.shape[1],a.shape[0]])
for P,c in((m(rv),(255,120,0)),(RD_,(0,0,255)),(m(bend),(0,255,255)),(m(line),(255,255,255))):cv2.polylines(a,[k(P)],False,c,3)
cv2.imwrite('/tmp/geo.jpg',a[700:1800,1100:2500])
def im(h,x0,y0,x1,y1,n):cv2.imwrite(n+'.png',g(h)[y0:y1,x0:x1])
im('f84a6d04',2,2,1186,666,'ph_lane');im('4e52a3c8',2,2,1186,682,'ph_riv');im('932137ec',14,14,988,752,'ph_cot')
