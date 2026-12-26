import cv2,glob,json,math,numpy as np
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/';g=lambda s:cv2.imread(glob.glob(D+'*'+s+'*')[0])
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
inv=lambda y:math.degrees(2*math.atan(math.exp(math.radians(y)))-math.pi/2)
# ---- federal land, BLM Surface Management Agency map (web mercator tiles)
def tb(l0,l1,b0,b1,z):
    n=2**z*256;X=lambda l:(l+180)/360*n;Y=lambda b:(1-math.asinh(math.tan(math.radians(b)))/math.pi)/2*n
    x0,x1,y0,y1=[math.floor(v) for v in(X(l0),X(l1),Y(b1),Y(b0))];L=lambda x:x/n*360-180;B=lambda y:math.degrees(math.atan(math.sinh(math.pi*(1-2*y/n))));return (L(x0),L(x1),B(y0),B(y1)),(x1-x0,y1-y0)
bn,(wn,hn)=tb(-120.2,-113.9,34.9,42.1,8);bc,(wc,hc)=tb(-116,-113.9,34.9,36.95,10);bl,(wl,hl)=tb(-115.5,-114.8,35.85,36.4,11)
N=np.vstack([g('dv9r38'),g('e0o94l'),g('l6an9l')])[:hn,:wn,0];C=np.vstack([g('wtb3ha'),g('ce098k'),g('lxdu8t')])[:hc,:wc,0];V=np.vstack([g('weuzbl'),g('lwbh22')])[:int(hl*1.5),:1530,0]
N,C,V=[np.ascontiguousarray(q).copy() for q in(N,C,V)];cv2.rectangle(C,(0,372),(190,392),255,-1);cv2.rectangle(C,(598,768+460),(792,768+482),255,-1);cv2.rectangle(C,(1388,1536+210),(1529,1536+228),255,-1)
cl=lambda m,k:cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((k,k),np.uint8))
N,C,V=cl(N,1),cl(C,3),cl(V,3)
def poly(m,b,rings):
    h,w=m.shape;o=np.zeros((h,w),np.uint8);t,s=mer(b[2]),mer(b[3])
    for r in rings:cv2.fillPoly(o,[np.int32([((x-b[0])/(b[1]-b[0])*w*16,(t-mer(y))/(t-s)*h*16) for x,y,*_ in r])],255,cv2.LINE_AA,4)
    return o
def rg(f,key):
    for q in json.load(open(f))['features']:
        if key(q['properties']):
            c=q['geometry'];return [r[0] for r in c['coordinates']] if c['type']=='MultiPolygon' else [c['coordinates'][0]]
CK=rg('../v7/2019_county.json',lambda p:p.get('STATEFP')=='32' and p['NAME']=='Clark');NV=rg('../v7/2020_state.json',lambda p:p.get('NAME')=='Nevada');UT=rg('../v7/2020_state.json',lambda p:p.get('NAME')=='Utah')
json.dump({'CK':CK,'NV':NV,'UT':UT,'bn':bn,'bc':bc,'bl':bl},open('geo9.json','w'))
def share(m,p,b):
    h=m.shape[0];t,s=mer(b[2]),mer(b[3]);w=np.cos(np.radians([inv(t-(i+.5)/h*(t-s)) for i in range(h)]))[:,None]**2;return float(((m/255.)*(p/255.)*w).sum()/((p/255.)*w).sum())
pc,pn=poly(C,bc,CK),poly(N,bn,NV);print('federal share: Clark County %.3f  Nevada %.3f'%(share(C,pc,bc),share(N,pn,bn)))
for n,m in(('F_nv',cv2.bitwise_and(N,pn)),('F_ck',C),('F_ckin',cv2.bitwise_and(C,pc)),('F_lv',V)):cv2.imwrite(n+'.png',m)
# ---- satellite
def merc(a,t,bt):
    h,w=a.shape[:2];y0,y1=mer(t),mer(bt);ys=y0-(np.arange(h)+.5)/h*(y0-y1);q=np.array([inv(y) for y in ys]);my=((t-q)/(t-bt)*h-.5).astype(np.float32);return cv2.remap(a,np.repeat(np.arange(w,dtype=np.float32)[None],h,0),np.repeat(my[:,None],w,1),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def look(A,am):
    f=A.astype(np.float32);k=((f.max(2)<95)&(f[...,2]<f[...,1]+6)&(f[...,2]<62)).astype(np.uint8)*255;k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5)));n,l,st,_=cv2.connectedComponentsWithStats(k);K=np.zeros_like(k)
    for i in range(1,n):
        if st[i,4]>am:K[l==i]=255
    K=cv2.GaussianBlur(K,(0,0),1.3).astype(np.float32)[...,None]/255
    x=np.clip(f/255,0,1)**1.18;hs=cv2.cvtColor(x.astype(np.float32),cv2.COLOR_BGR2HSV);hs[...,1]=np.clip(hs[...,1]*1.45,0,1);x=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR)*255;x=(x-128)*1.12+118
    o=(x*(1-K)+np.float32([150,104,34])*K).clip(0,255).astype(np.uint8);return cv2.addWeighted(o,1.3,cv2.GaussianBlur(o,(0,0),1.5),-.3,0)
A=np.vstack([g('qcak9w'),g('n3gf00'),g('jgkxwi')[:320]]);B=np.vstack([g('uazzqo'),g('iowxoz')[:725]])
cv2.imwrite('L_ck.png',merc(look(A,300),36.95,34.9));cv2.imwrite('L_lv.png',merc(look(B,500),36.4,35.85));n=g('nhcf49')[:,:636];n=cv2.resize(n,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC);cv2.imwrite('L_night.png',merc(cv2.GaussianBlur(n,(0,0),1.6),36.95,34.9))
a=cv2.resize(cv2.imread('L_ck.png'),(700,846));m=cv2.resize(cv2.imread('F_ckin.png'),(700,846));b=cv2.resize(cv2.imread('L_lv.png'),(860,846));q=cv2.resize(cv2.imread('F_lv.png'),(860,846));e=cv2.resize(cv2.imread('F_nv.png'),(560,846))
Y=np.uint8([40,217,255]);mix=lambda a,m:(a*(1-.55*(m/255.))+Y*.55*(m/255.)).astype(np.uint8);cv2.imwrite('/tmp/b.jpg',np.hstack([mix(a,m),mix(b,q),e]))
