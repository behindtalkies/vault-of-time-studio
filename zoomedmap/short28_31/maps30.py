import cv2,numpy as np,math,json
my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
S=60;L0,L1,T,B=140,250,74,8;w=int((L1-L0)*S);h=int((my(T)-my(B))*S);E=np.load('/home/claude/v18/E0.npy',mmap_mode='r');x,y=np.meshgrid(np.arange(w)/S+L0,my(T)-np.arange(h)/S);la=np.degrees(2*np.arctan(np.exp(np.radians(y)))-np.pi/2)
y0=int((90-T)*60)-3;r=slice(y0,int((90-B)*60)+4);c=np.hstack([np.asarray(E[r,(140+180)*60:360*60]),np.asarray(E[r,0:(250-180)*60+8])]);m=cv2.remap(np.ascontiguousarray(c),((x-L0)*60).astype(np.float32),((90-la)*60-y0).astype(np.float32),cv2.INTER_CUBIC)
f=(m.astype(np.float32)/255)**.76*255*1.12;mm=f.mean(2,keepdims=True);f=mm+(f-mm)*1.2;b=cv2.GaussianBlur(f,(0,0),1.4);cv2.imwrite('ak.png',(f*1.5-b*.5).clip(0,255).astype(np.uint8))
S=420;L0,L1,T,B=177,184,52.75,50.55;w=int((L1-L0)*S);h=int((my(T)-my(B))*S);r=np.random.default_rng(6);n=lambda k:cv2.resize(r.normal(0,1,(h//k+3,w//k+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
sea=np.float32([112,66,22])*(1+.05*n(30)+.07*n(160))[...,None]+n(2)[...,None]*2
ST=json.load(open('/home/claude/states.json'))['02'];mk=np.zeros((h,w),np.uint8)
def sm(W,k=8):
    W=np.float32(W);n_=len(W);o=[]
    for i in range(n_):
        p0,p1,p2,p3=W[(i-1)%n_],W[i],W[(i+1)%n_],W[(i+2)%n_]
        for u in np.linspace(0,1,k,endpoint=False):o.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    return np.float32(o)
for q in ST:
    q=[(a+360 if a<0 else a,b) for a,b in q]
    if min(a for a,b in q)<176.5 or max(a for a,b in q)>185 or min(a for a,b in q)>179.4 and max(a for a,b in q)<179.8:continue
    P=sm([((a-L0)*S,(my(T)-my(b))*S) for a,b in q[:-1]]);cv2.fillPoly(mk,[np.int32(P*8)],255,cv2.LINE_AA,3)
hh=cv2.distanceTransform((mk>127).astype(np.uint8),2,5);hh=np.minimum(hh,34)*(1+.5*n(9)+.4*n(22))*.9;hh=cv2.GaussianBlur(hh,(0,0),1.5);gx,gy=cv2.Sobel(hh,5,1,0)/8,cv2.Sobel(hh,5,0,1)/8;l=np.clip(1+.55*(gx+gy),.45,1.6);t=np.clip(hh/42,0,1)[...,None]
land=(np.float32([52,104,92])*(1-t)+np.float32([84,104,122])*t)*l[...,None];a=mk[...,None]/255.;d=cv2.distanceTransform((mk<128).astype(np.uint8),2,5);sea+=np.float32([60,62,30])*np.exp(-d/9)[...,None];o=sea*(1-a)+land*a
def put(tex,M,ox,oy,zs):                              # place a painted island at its exact position
    im=cv2.imread(tex);m=cv2.resize(1-np.load(M),(im.shape[1],im.shape[0]));k=S/(256*4096/360*zs);lon=ox/(256*4096)*360;lon=lon-180 if lon>=0 else lon
    lon=lon if lon>0 else lon+360;X=(lon-L0)*S;Y=(oy/(256*4096)*360-(180-my(T)))*S;A=np.float32([[k,0,X],[0,k,Y]]);im=cv2.GaussianBlur(im,(0,0),1/k*.42);m=cv2.GaussianBlur(m,(0,0),1/k*.42);i=cv2.warpAffine(im,A,(w,h));q=cv2.warpAffine(m,A,(w,h))[...,None];global o;o=o*(1-q)+np.clip(i*1.05,0,255)*q
put('sT.png','sM.npy',1046784-300,345970+100-300,2);put('aT.png','aM.npy',1965+400-150,349519+40-150,4)
cv2.imwrite('close.png',o.clip(0,255).astype(np.uint8));cv2.imwrite('/tmp/ab.jpg',cv2.resize(o.clip(0,255).astype(np.uint8),(1500,int(1500*h/w)),interpolation=3));print(w,h)
