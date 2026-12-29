import cv2,json,math,numpy as np
D={m['n']:m for m in json.load(open('m/meta.json'))}
def ll(m,x,y):
    n=256*2**m['z'];X=(m['x0']+x)/n;Y=(m['y0']+y)/n;return X*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*Y))))
def poly(mask,m,k=2,mn=3000,eps=1.6):
    C,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);o=[]
    for c in sorted(C,key=cv2.contourArea,reverse=True):
        if cv2.contourArea(c)<mn:break
        c=cv2.approxPolyDP(c,eps,True)[:,0];o.append([ll(m,x*k,y*k) for x,y in c])
    return o
def prep(n,k=2):a=cv2.imread(f'raw_{n}.png');return cv2.medianBlur(cv2.resize(a,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA),7)
vis=[]
def big(mk,seeds):
    n,L,st,_=cv2.connectedComponentsWithStats(mk);o=np.zeros_like(mk)
    for x,y in seeds:
        r=L[max(0,y-6):y+7,max(0,x-6):x+7];r=r[r>0]
        if len(r):o[L==np.bincount(r).argmax()]=255
    return o
# Tennessee river, 54
for n,mn in(('ni14',2500),('ni15',4000)):
    a=prep(n);h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);H,S,V=[h[...,i].astype(int) for i in range(3)]
    mk=((H>78)&(H<102)&(S>85)&(V>70)&(V<150)).astype(np.uint8)*255;mk=cv2.morphologyEx(mk,cv2.MORPH_OPEN,np.ones((7,7)));mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((15,15)))
    c,l,st,_=cv2.connectedComponentsWithStats(mk);mk=np.isin(l,[i for i in range(1,c) if st[i,4]>mn]).astype(np.uint8)*255
    if n=='ni14':cv2.polylines(mk,[(np.array([(76,425),(70,470),(73,520),(80,560),(92,610),(88,650),(72,700)])*[1340/560,1422/700]).astype(np.int32)],False,255,44)
    P=poly(mk,D[n],2,mn);json.dump(dict(poly=P),open(f'riv54_{n}.json','w'));print(n,[len(p) for p in P]);v=a.copy();v[mk>0]=(255,60,0);vis.append(cv2.resize(v,(560,700)))
# Mississippi + Reelfoot, 55
a=prep('nm12');h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);H,S,V=[h[...,i].astype(int) for i in range(3)]
b=cv2.medianBlur(a,9);L=cv2.cvtColor(b,cv2.COLOR_BGR2LAB).astype(np.float32);d=np.min([np.sqrt((((L-np.array(r))*[.6,1.5,1.5])**2).sum(2)) for r in((87,131,138),(87,131,137))],0)
from skimage.graph import route_through_array as R
cv2.ellipse(d,(425,580),(9,45),0,0,360,99.,-1)
def RR(c):o=[];W=[(130,940),(403,400),(1170,306)];[o.extend(R(c,u,w,fully_connected=True,geometric=True)[0]) for u,w in zip(W,W[1:])];return o
p=RR(1+np.minimum(d,99)**2.2);p=np.array(p)[:,::-1]
co=np.zeros(a.shape[:2],np.uint8);cv2.polylines(co,[p.astype(np.int32)],False,255,60)
mk=((d<9)&(co>0)).astype(np.uint8)*255;mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,np.ones((7,7)));mk=cv2.morphologyEx(mk,cv2.MORPH_OPEN,np.ones((5,5)));c,l,st,_=cv2.connectedComponentsWithStats(mk);mk=np.isin(l,[i for i in range(1,c) if st[i,4]>1500]).astype(np.uint8)*255
RP=poly(mk,D['nm12'],2,1500)
# pull the line to the middle of the water
dt=cv2.distanceTransform(mk,cv2.DIST_L2,5);p=RR(np.where(mk>0,1+300/(1+dt)**2,900.));p=np.array(p)[::12,::-1].astype(float)
for _ in range(3):p[1:-1]=(p[:-2]+2*p[1:-1]+p[2:])/4
v=a.copy();v[mk>0]=(255,60,0);line=[ll(D['nm12'],x*2,y*2) for x,y in p];[cv2.circle(v,(int(x),int(y)),4,(0,255,255),-1) for x,y in p]
a2=prep('re14');h=cv2.cvtColor(a2,cv2.COLOR_BGR2HSV);H,S,V=[h[...,i].astype(int) for i in range(3)]
m2=((H>80)&(H<104)&(V<98)&(S>70)).astype(np.uint8)*255;m2=cv2.morphologyEx(m2,cv2.MORPH_OPEN,np.ones((9,9)));m2=cv2.morphologyEx(m2,cv2.MORPH_CLOSE,np.ones((17,17)));c,l,st,_=cv2.connectedComponentsWithStats(m2);I=[i for i in range(1,c) if st[i,4]>9000];m2=np.isin(l,I).astype(np.uint8)*255
LP=poly(m2,D['re14'],2,9000);v2=a2.copy();v2[m2>0]=(255,60,0);vis+=[cv2.resize(v,(560,700)),cv2.resize(v2,(500,700))];print('river',len(RP[0]),'line',len(line),line[0],line[-1],'lake',[len(q) for q in LP])
json.dump(dict(line=line,poly=RP,lakes=LP),open('riv55.json','w'));cv2.imwrite('/tmp/tr.jpg',np.hstack(vis))

g=cv2.cvtColor(cv2.imread('raw_gc15.png'),cv2.COLOR_BGR2GRAY)[1500:1850,1050:1380];C=cv2.HoughCircles(cv2.medianBlur(g,5),cv2.HOUGH_GRADIENT,1,60,param1=60,param2=12,minRadius=88,maxRadius=118);print(C[0][:4]);x,y,r=min(C[0],key=lambda q:abs(q[0]-154)+abs(q[1]-175));x+=1050;y+=1500
A,B=ll(D['gc15'],x,y),ll(D['gc15'],x,y+r);A,B=[tuple(map(float,q)) for q in(A,B)];json.dump([list(A),A[1]-B[1]],open('cen.json','w'));print(x,y,r,open('cen.json').read())
im=cv2.imread('raw_gc15.png');cv2.circle(im,(int(x),int(y)),int(r),(0,0,255),4);vis.append(cv2.resize(im[1300:2100,800:1500],(612,700)));cv2.imwrite('/tmp/tr.jpg',np.hstack(vis[2:]))
