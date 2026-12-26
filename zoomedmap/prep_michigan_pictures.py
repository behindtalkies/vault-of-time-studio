import cv2,json,math,glob,numpy as np
for n in('mil','knife','snow','desk'):
    i=cv2.imread(n+'.0.png');i=cv2.resize(i,(1024,round(i.shape[0]*1024/i.shape[1])),interpolation=cv2.INTER_AREA) if i.shape[1]<1200 else cv2.resize(i,(1536,round(i.shape[0]*1536/i.shape[1])),interpolation=cv2.INTER_AREA);cv2.imwrite(n+'.png',i);print(n,i.shape)
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
# lakes: Short 01 blue, with the depth picture kept
lk=[x for x in json.load(open('/home/claude/v6/ne_10m_lakes.geojson'))['features'] if (x['properties'].get('name') or '') in('Lake Erie','Lake Superior','Lake Michigan','Lake Huron','Lake Saint Clair','Lake Ontario')]
a=cv2.imread('L_gl.png');k=3072/14;m=np.zeros(a.shape[:2],np.uint8)
for tx,ty in((0,0),(1536,0),(0,768),(1536,768),(0,1536),(1536,1536)):
    pass
for f in lk:
    g=f['geometry'];P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in P:
        r=[np.int32([[(x+94)*k*16,(mer(49.5)-mer(y))*k*16] for x,y in q]) for q in p];cv2.fillPoly(m,r,255,cv2.LINE_AA,4)
# cursor marks left by the browser capture (one per tile)
h_=a.shape[0];lat=lambda y:49.5-10.5*y/2304
for tx in(0,1536):
    for ty in(0,768,1536):
        X=tx+960;Y=(mer(49.5)-mer(lat(ty+482)))*k;q=np.zeros(a.shape[:2],np.uint8);cv2.rectangle(q,(int(X-10),int(Y-34)),(int(X+34),int(Y+36)),255,-1);a=cv2.inpaint(a,q,7,cv2.INPAINT_TELEA)
f=a.astype(np.float32);w=cv2.GaussianBlur(m,(0,0),1.2).astype(np.float32)[...,None]/255
d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5);d=np.clip(d/130,0,1)[...,None]**.7;s=np.float32([176,142,64])*(1-d)+np.float32([132,86,30])*d;n=(f.mean(2,keepdims=True)-cv2.GaussianBlur(f.mean(2),(0,0),20)[...,None])*.35
o=f*1.0;g_=255*(o/255)**.80;g_=(g_-g_.mean(2,keepdims=True))*1.0+g_.mean(2,keepdims=True);o=g_*(1-w)+(s+n)*w;cv2.imwrite('L_glb.png',o.clip(0,255).astype(np.uint8))
# Toledo sheet: same land tone, Lake Erie a little bluer
t=cv2.imread('L_tol.png').astype(np.float32);kt=t.shape[1]/2.3;mt=np.zeros(t.shape[:2],np.uint8)
for f_ in lk:
    g=f_['geometry'];P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in P:cv2.fillPoly(mt,[np.int32([[(x+85.2)*kt*16,(mer(42.35)-mer(y))*kt*16] for x,y in q]) for q in p],255,cv2.LINE_AA,4)
wt=cv2.GaussianBlur(mt,(0,0),9).astype(np.float32)[...,None]/255;t2=255*(t/255)**.80;blue=t2.mean(2,keepdims=True)*np.float32([1.35,1.08,.55]);t2=t2*(1-wt*.6)+blue*wt*.6;cv2.imwrite('L_tolb.png',t2.clip(0,255).astype(np.uint8))
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/';g=lambda s:cv2.imread(glob.glob(D+'*'+s+'.png')[0])
def warm(c,ga=1.):q=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;q=np.clip((q-.03)*1.03,0,1)**ga;lo,hi=np.float32([18,24,30]),np.float32([214,234,246]);return (lo+(hi-lo)*q[...,None]).astype(np.uint8)
c=g('e37bfca8');cv2.imwrite('car.png',warm(c));c=g('aba7e8e1');cv2.imwrite('tam.png',warm(c[:,:1300]));c=g('d3effd58');cv2.imwrite('cop.png',c[60:560,10:600]);print(c.shape)
H=520;cv2.imwrite('/tmp/q.jpg',np.hstack([cv2.resize(i,(int(i.shape[1]*H/i.shape[0]),H),interpolation=cv2.INTER_AREA) for i in [cv2.imread(x+'.png') for x in('mil','knife','snow','desk','L_glb','car','cop')]]))
