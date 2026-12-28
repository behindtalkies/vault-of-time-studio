# colour-matched map layers: Sentinel land in Blue Marble tones, sea by depth with relief
import cv2,numpy as np,json,math,pickle
from shapely.geometry import box as bx
M={h['n']:h for h in json.load(open('m/meta.json'))};_,LAND,_=pickle.load(open('states.pkl','rb'))
E0=np.load('/home/claude/v18/E0.npy',mmap_mode='r')
def lonlat(z,x0,y0,w,h):
    N=256*2**z;lo=(np.arange(w)+.5+x0)/N*360-180;y=(np.arange(h)+.5+y0)/N;la=np.degrees(np.arctan(np.sinh(math.pi*(1-2*y))));return lo.astype(np.float32),la.astype(np.float32)
def marble(lo,la):
    x=(lo+180)*60-.5;y=(90-la)*60-.5;y0,y1=int(y.min())-3,int(y.max())+4;x0,x1=int(x.min())-3,int(x.max())+4;q=np.ascontiguousarray(E0[max(0,y0):y1,max(0,x0):x1]);X,Y=np.meshgrid(x-max(0,x0),y-max(0,y0));return cv2.remap(q,X.astype(np.float32),Y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def tone(a):a=np.power(a.astype(np.float32)/255,.80)*255*1.16;return a
def rings(g):return [np.array(p.exterior.coords) for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon']
def pmask(z,x0,y0,w,h):
    N=256*2**z;m=np.zeros((h,w),np.uint8)
    for L in rings(LAND):
        X=(L[:,0]+180)/360*N-x0;Y=(1-np.arcsinh(np.tan(np.radians(L[:,1])))/math.pi)/2*N-y0;cv2.fillPoly(m,[np.int32(np.c_[X,Y]*16)],255,cv2.LINE_AA,4)
    return m
def shade(z,k):
    gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)/8*k;gy=cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)/8*k;n=np.sqrt(gx*gx+gy*gy+1);return (gx*.55+gy*.55+.63)/n/.63
DEP=np.float32([[0,222,166,84],[25,212,148,66],[90,190,124,48],[250,160,100,34],[900,126,76,24],[2200,104,58,18],[4000,84,44,14]])
def sea(z,k):
    d=np.clip(-z,0,5000);c=np.dstack([np.interp(d,DEP[:,0],DEP[:,i]) for i in(1,2,3)]).astype(np.float32);return c*np.clip(shade(np.minimum(z,0),k),.72,1.25)[...,None]
def hgt(n,z,x0,y0,w,h):
    H=M[n];a=np.load(f'm/{n}.npy').astype(np.float32);k=2.0**(z-H['z']);A=np.float32([[1/k,0,x0/k-H['x0']],[0,1/k,y0/k-H['y0']]]);return cv2.warpAffine(a,A,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
def blur(a,s,m=None):
    f=max(1,int(s/6));q=cv2.resize(a,None,fx=1/f,fy=1/f,interpolation=cv2.INTER_AREA);q=cv2.GaussianBlur(q,(0,0),s/f);return cv2.resize(q,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR)
def make(n,hn,ks,own=False,mix_=.62,gain=1.25,sg=60,relief=0.):
    H=M[n];w,h=H['w'],H['h'];a=cv2.imread(f'm/{n}.png');lo,la=lonlat(H['z'],H['x0'],H['y0'],w,h);ref=tone(marble(lo,la));z=hgt(hn,H['z'],H['x0'],H['y0'],w,h)
    if n=='aj13':                                    # modern sprawl, roads and airport painted over; the old town stays
        f=a.astype(np.float32);X,Y=np.meshgrid(lo,la);PX=[(2262,232),(2262,190),(2320,150),(2390,95),(2465,70),(2500,130),(2455,200),(2450,300),(2405,345),(2372,300),(2300,262)];q=np.zeros((h,w),np.uint8);cv2.fillPoly(q,[np.int32([((x-1970)/606*w,y/508*h) for x,y in PX])],255);PY=[(2050,270),(2130,262),(2255,255),(2262,300),(2130,300),(2050,300)];cv2.fillPoly(q,[np.int32([((x-1970)/606*w,y/508*h) for x,y in PY])],255);sea_=(cv2.GaussianBlur(f,(0,0),1.5)[...,0]>cv2.GaussianBlur(f,(0,0),1.5)[...,1]*1.1);town=((X-8.7385)*.744)**2+(Y-41.9185)**2<.0036**2;q[town]=0;q=cv2.GaussianBlur(q.astype(np.float32)/255,(0,0),26)*(1-sea_.astype(np.float32));src=np.roll(f,(-500,0),(0,1)) if 0 else f[60:60+h//4,int(w*.05):int(w*.05)+1];T_=f[int(h*.70):int(h*.98),int(w*.76):int(w*.99)];tile=np.zeros_like(f);w2=np.zeros((h,w),np.float32);R_=np.random.default_rng(5);n_=150;gw=np.exp(-((np.arange(n_)-n_/2)/(n_*.22))**2/2).astype(np.float32);gw=np.outer(gw,gw);Th=T_-blur(T_,40);[None for yy in range(0,h-n_,38) for xx in range(int(w*.38),w-n_,38) for a_,b_ in [(int(R_.integers(0,T_.shape[0]-n_)),int(R_.integers(0,T_.shape[1]-n_)))] if tile.__setitem__((slice(yy,yy+n_),slice(xx,xx+n_)),tile[yy:yy+n_,xx:xx+n_]+Th[a_:a_+n_,b_:b_+n_]*gw[...,None]) or w2.__setitem__((slice(yy,yy+n_),slice(xx,xx+n_)),w2[yy:yy+n_,xx:xx+n_]+gw*gw)];hi=tile/np.sqrt(w2+1e-3)[...,None];base_=np.float32([22,40,37])+T_.mean((0,1))*.42;q=q[...,None];a=(f*(1-q)+(base_+hi*1.25)*q).clip(0,255).astype(np.uint8)
    if own:                                          # sea found in the picture itself
        f=cv2.GaussianBlur(a.astype(np.float32),(0,0),1.0);s=((f[...,0]>f[...,1]*1.12)|((f.max(2)<34)&(z<3))).astype(np.uint8);k,lb,st,_=cv2.connectedComponentsWithStats(s);big=np.isin(lb,[i for i in range(1,k) if st[i,4]>w*h*.004]);l_=1-big.astype(np.uint8);k,lb,st,_=cv2.connectedComponentsWithStats(l_);l_=np.isin(lb,[i for i in range(1,k) if st[i,4]>60]).astype(np.float32);m=cv2.GaussianBlur(l_,(0,0),.8)
    else:m=pmask(H['z'],H['x0'],H['y0'],w,h).astype(np.float32)/255
    m3=m[...,None];f=np.power(a.astype(np.float32)/255,.62)*255;wm=blur(m,sg)[...,None]+1e-3;la_=blur(f*m3,sg)/wm;lr=blur(ref*m3,sg)/wm;L=(lr*mix_+la_*1.0*(1-mix_))+(f-la_)*gain;g=L.mean(2,keepdims=True);L=g+(L-g)*1.12
    if relief:L*=(1+relief*(np.clip(shade(np.maximum(z,0),ks),.5,1.5)-1))[...,None]
    zz=np.where(m>.5,0,np.minimum(z,-2));zz=cv2.GaussianBlur(zz.astype(np.float32),(0,0),1.5 if n=='eu8' else 5);S=sea(zz,ks)
    d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5);sc=dict(eu8=5,co10=9,co12=30,aj13=70)[n];t=np.exp(-d/sc)[...,None]*.55;S=S*(1-t)+np.float32([232,186,104])*t
    o=(L*m3+S*(1-m3)).clip(0,255).astype(np.uint8);cv2.imwrite(f'L_{n}.png',o);cv2.imwrite(f'M_{n}.png',(m*255).astype(np.uint8));print(n,o.shape,o.mean((0,1)));return o
if __name__=='__main__':
    make('eu8','euh',.006,relief=.55);make('co10','coh',.018,own=True,relief=.35);make('co12','coh',.05,own=True,sg=160);make('aj13','coh',.08,own=True,sg=260)
    # base: Blue Marble round Europe, 60 px per degree, Mercator
    S=60;L0,L1,T0,B0=-30,45,66,26;my=lambda q:math.degrees(math.log(math.tan(math.pi/4+math.radians(q)/2)));h=int((my(T0)-my(B0))*S);w=(L1-L0)*S;lo=L0+(np.arange(w)+.5)/S;m=my(T0)-(np.arange(h)+.5)/S;la=np.degrees(2*np.arctan(np.exp(np.radians(m)))-math.pi/2);cv2.imwrite('L_base.png',tone(marble(lo.astype(np.float32),la.astype(np.float32))).clip(0,255).astype(np.uint8));print('base',w,h)
