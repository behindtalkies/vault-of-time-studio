# old Earth: the map without the Indian land, and that land as a loose piece that can move. Simplified drawing, not an exact reconstruction
from land3d import *
S0=30;BI=cv2.imread(KIT+'data/map_india.png');BJ=json.load(open(KIT+'data/india.json'))
MX=lambda lo:(lo-30)*S0
MY=lambda la:(my(66)-my(la))*S0
def _mk():
    a=cv2.resize(BI,(int(100*S0),int((my(66)-my(-45))*S0)),interpolation=cv2.INTER_AREA);h,w=a.shape[:2];f=a.astype(np.float32);land=((f[...,0]<f[...,2]*1.22)|(f[...,1]>f[...,0]*1.0)|(f.min(2)>150)).astype(np.uint8);land=cv2.morphologyEx(land,cv2.MORPH_OPEN,np.ones((5,5)));
    P=[(66.3,25.2),(66.8,27.5),(67.3,29.8),(69.5,31.2),(70.6,33.4),(72.5,34.8),(74,35.8),(76.5,36),(79,33.4),(81,31),(84,29.3),(88,28.3),(92,28.0),(95.5,29.2),(97.0,28.0),(95.2,26.6),(94.2,24.2),(92.6,22.4),(92.0,20.8),(89.5,20.8),(86.5,18.5),(82.5,14),(82.3,9),(82.2,5.4),(79.3,5.4),(77,7.2),(74.6,11),(71.8,16.5),(71.8,19.6),(68,20.8),(67.4,23.3)]
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32([(MX(x),MY(y)) for x,y in P])],1);ind=np.zeros((h,w),np.uint8)
    for L in BJ['INDIA']:
        if len(L)>60 and np.mean([p[0] for p in L])<91.5:cv2.fillPoly(ind,[np.int32([(MX(x),MY(y)) for x,y in L])],1)
    pc=((m&land)|ind);n,lb,st,_=cv2.connectedComponentsWithStats(pc);keep=[i for i in range(1,n) if st[i,4]>350];pc=np.isin(lb,keep).astype(np.uint8)
    # ocean under the piece: real deep sea copied from the south
    hole=cv2.dilate(pc|m,np.ones((9,9)));sea=a.copy();y0,y1=int(MY(38)),int(MY(4));x0,x1=int(MX(62)),int(MX(99));src=a[int(MY(-8)):int(MY(-8))+(y1-y0),x0:x1].copy();hs=np.zeros_like(a);hs[y0:y1,x0:x1]=src;hf=cv2.GaussianBlur(hole.astype(np.float32),(0,0),9)[...,None];hf=np.clip(hf*2.2-.35,0,1);b=a*(1-hf)+hs*hf
    # before the crash there was no high Himalaya or Tibet: calm green-brown coast land
    tb=np.zeros((h,w),np.float32);cv2.fillPoly(tb,[np.int32([(MX(x),MY(y)) for x,y in[(66,31),(70,36),(74,39),(88,39),(104,38),(104,25),(97,24),(94,29),(84,30),(78,34),(70,33)]])],1.);tb=cv2.GaussianBlur(tb,(0,0),24)[...,None];gx=a[int(MY(29)):int(MY(29))+90,int(MX(108)):int(MX(108))+90].reshape(-1,3).mean(0);low=cv2.GaussianBlur(a,(0,0),2).astype(np.float32);l=low.mean(2,keepdims=True);tl=np.float32(gx)*(.86+.24*np.clip(l/140,0,1.2));isl=(b[...,0]>b[...,2]*1.25)[...,None];b=np.where(isl,b,b*(1-tb*.85)+tl*tb*.85)
    sh=cv2.GaussianBlur(((b[...,0]<b[...,2]*1.25)).astype(np.float32),(0,0),7)[...,None];b=np.where((b[...,0]>b[...,2]*1.25)[...,None],b+np.float32([60,52,10])*np.clip(sh*1.4,0,1),b)
    pa=a.astype(np.float32);sn=np.clip((pa.min(2)-128)/45,0,1)*np.clip((MY(28.2)-np.arange(h)[:,None])/70,0,1);sn=cv2.GaussianBlur(sn.astype(np.float32),(0,0),6)[...,None];pa=pa*(1-sn)+np.float32([70,112,96])*sn;al=cv2.GaussianBlur(pc.astype(np.float32),(0,0),1.3)
    return b.clip(0,255).astype(np.uint8),np.dstack([pa.clip(0,255),al*255]).astype(np.uint8),pc
_f=KIT+'data/s5maps/old.npz'
if not os.path.exists(_f):b,p,c_=_mk();np.savez(_f,b=b,p=p,c=c_)
_z=np.load(_f);OLD,PIECE,PC=_z['b'],_z['p'],_z['c'];_k=np.clip((OLD.shape[0]-12-np.arange(OLD.shape[0]))/240.,0,1)[:,None,None];OLD=(OLD*_k+np.float32([96,44,10])*(1-_k)).astype(np.uint8);OL=Lay(OLD,30,66,S0,0);CL,CA=(79.,22.)       # piece turns round this point
_ct=[c[:,0,:] for c in cv2.findContours(PC,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0] if len(c)>60]
class Isl:                                              # piece at lon, lat with turn (degrees)
    def __init__(s,lo,la,ro=0):s.lo,s.la,s.ro=lo,la,ro;k=math.cos(math.radians(CA))/math.cos(math.radians(la));r=math.radians(ro);c,q=math.cos(r)*k,math.sin(r)*k;x0,y0=MX(CL),MY(CA);x1,y1=MX(lo),MY(la);s.A=np.array([[c,-q,x1-c*x0+q*y0],[q,c,y1-q*x0-c*y0],[0,0,1.]])
    def pt(s,x,y):v=s.A@np.array([x,y,1.]);return v[0]/S0+30,math.degrees(2*math.atan(math.exp(math.radians(my(66)-v[1]/S0)))-math.pi/2)
    def ll(s,lo,la):return s.pt(MX(lo),MY(la))
    def draw(s,f,cam,al=1.,sh=1.):
        Mp=cam.H@np.array([[1/S0,0,30],[0,1/S0,-my(66)],[0,0,1.]])@s.A;q=cv2.warpPerspective(PIECE,Mp,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0));a=q[...,3:].astype(np.float32)/255*al;d=cv2.GaussianBlur(np.roll(a[...,0],(int(16*sh),int(12*sh)),(0,1)),(0,0),14)[...,None]*.5*sh;w=cv2.resize(cv2.GaussianBlur(cv2.resize(a[...,0],None,fx=.25,fy=.25),(0,0),7),(W,H))[...,None]
        b=f[...,:3]*(1-d*(1-a));b=b+np.float32([70,62,20])*np.clip(w*1.6,0,1)*(1-a);f[...,:3]=(b*(1-a)+q[...,:3].astype(np.float32)*a).clip(0,255).astype(np.uint8)
    def edge(s,cam):return [[cam(*s.pt(*p))[:2] for p in c[::4]] for c in _ct]
    def rings(s):return [[s.ll(*p) for p in L] for L in BJ['INDIA'] if len(L)>60 and np.mean([p[0] for p in L])<91.5]
