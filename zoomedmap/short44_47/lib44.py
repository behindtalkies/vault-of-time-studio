# reusable art from Shorts 40 to 43, plus exact outlines from Natural Earth
exec(open('/home/claude/lib36.py').read())
def take(n,*names):
    L=open(f'/home/claude/v{n}/body{n}.py').read().split('\n');o=[]
    for nm in names:
        i=next(k for k,l in enumerate(L) if l.startswith(f'def {nm}('));j=i+1
        while j<len(L) and (L[j].startswith(' ') or not L[j].strip()):j+=1
        while i>0 and L[i-1].startswith('@'):i-=1
        o+=L[i:j]
    return '\n'.join(o)
exec(take(41,'dome','manor','cross','ballot','fillc'));exec(take(42,'smooth','stream','rr_','storm','bolt','arrow'))
exec(take(43,'SC','lock','crown','coin','coins','hotel','store','person','radio','sh','robe','king','bubble','smoke','hut','palm'))
from shapely.geometry import Polygon as Pg,MultiPolygon,box as bx,shape,LineString as LS
from shapely.ops import unary_union as uu
_cf='/home/claude/ne_us.json'
if not os.path.exists(_cf):
    _d={}
    for x in json.load(open('/home/claude/s2/ne/ne_10m_admin_1_states_provinces.json'))['features']:
        p=x['properties']
        if p.get('iso_a2') in('US','CA'):_d[p['postal'] if p['iso_a2']=='US' else 'C_'+p['postal']]=x['geometry']
    json.dump(_d,open(_cf,'w'))
NE=json.load(open(_cf));sg=lambda k:shape(NE[k]).buffer(0)
def rings(g,mn=.0004):return [list(p.exterior.coords) for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>mn]
def area(c,cam,R_,col,al,w=0,la=1.,dx=0,dy=0):         # fill a list of rings; far points are clipped
    for L in R_:
        Q=[(clip(p[0],-9000,9000)+dx,clip(p[1],-9000,9000)+dy) for p in P(cam,L)]
        if len(Q)>2:
            if al>0:path(c,Q,True);rgb(c,col,al);c.fill()
            if w>0 and la>0:gline(c,Q,col,w,la,True)
def edge(c,cam,R_,w=3,al=.8,col=(255,255,255)):
    for L in R_:
        Q=[(clip(p[0],-9000,9000),clip(p[1],-9000,9000)) for p in P(cam,L)]
        if len(Q)>2:path(c,Q,True);c.set_line_width(w);rgb(c,col,al);c.stroke()
def flood(l,land,deep=(112,66,24),shal=(168,140,58),lake=None,sc=60.,keep=.0):   # repaint the water of a picture layer
    a=l.P[0];h,w=a.shape[:2];f=lambda L:np.int32([[((x-l.L0)*l.S)*16,((l.m0-my(y))*l.S)*16] for x,y in L]);m=np.zeros((h,w),np.uint8);b=bx(l.L0-1,lp(l,0,h)[1]-1,l.L0+w/l.S+1,lp(l,0,0)[1]+1)
    if land is not None:cv2.fillPoly(m,[f(q) for q in rings(land.intersection(b),0)],255,cv2.LINE_AA,4)
    else:m[:]=255
    if lake is not None:cv2.fillPoly(m,[f(q) for q in rings(lake.intersection(b),0)],0,cv2.LINE_AA,4)
    d=cv2.distanceTransform((m<128).astype(np.uint8),cv2.DIST_L2,5);t=np.exp(-d/sc)[...,None];n=cv2.resize(np.random.default_rng(2).normal(0,1,(h//24+2,w//24+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)[...,None]
    s=np.float32(deep)*(1-t)+np.float32(shal)*t+n*2;k=(m/255.).astype(np.float32)[...,None];o=(a*k+(s*(1-keep)+a*keep)*(1-k)).clip(0,255).astype(np.uint8);l.P=[o]
    for _ in range(3):l.P.append(cv2.resize(l.P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
LAND=lambda:uu([shape(x['geometry']).buffer(0) for x in json.load(open('/home/claude/s2/ne/ne_10m_land.json'))['features']][:1]) 
def river_(name,f='ne_10m_rivers_north_america',b=None):
    o=[]
    for x in json.load(open(f'/home/claude/s2/ne/{f}.json'))['features']:
        if (x['properties'].get('name') or '')==name:
            g=x['geometry'];o+=[g['coordinates']] if g['type']=='LineString' else g['coordinates']
    return [L for L in o if b is None or (b[0]<L[0][0]<b[2] and b[1]<L[0][1]<b[3])]
def tagp(c,x,y,s,q,col=(214,44,40),rot=-.12):         # price tag
    if q<=.02:return
    su,w,h=text(s,92,WH,XB)[:3];c.save();c.translate(x,y);c.rotate(rot);c.scale(q,q);W_=w+90
    for dx,dy,cc,al in((8,14,(0,0,0),.4),(0,0,WH,1)):path(c,[(-W_/2-74+dx,dy),(-W_/2+dx,-76+dy),(W_/2+dx,-76+dy),(W_/2+dx,76+dy),(-W_/2+dx,76+dy)],True);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(18);rgb(c,cc,al);c.fill_preserve();c.stroke()
    path(c,[(-W_/2-66,0),(-W_/2,-68),(W_/2-6,-68),(W_/2-6,68),(-W_/2,68)],True);rgb(c,col,1);c.fill();c.new_path();c.arc(-W_/2-14,0,13,0,7);rgb(c,WH,1);c.fill();c.set_source_surface(su,-w/2+14,-h/2);c.paint();c.restore()
def match(l,ref,land,gain=1.0,sg_=26,lake=None):       # close picture takes its overall colour from the wide one; water comes from the wide one
    a=l.P[0].astype(np.float32);h,w=a.shape[:2];k=ref.S/l.S;M=np.float32([[k,0,(l.L0-ref.L0)*ref.S],[0,k,(ref.m0-l.m0)*ref.S]]);r=cv2.warpAffine(ref.P[0],M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    f=lambda L:np.int32([[((x-l.L0)*l.S)*16,((l.m0-my(y))*l.S)*16] for x,y in L]);m=np.zeros((h,w),np.uint8);b=bx(l.L0-1,lp(l,0,h)[1]-1,l.L0+w/l.S+1,lp(l,0,0)[1]+1)
    if land is None:m[:]=255
    else:cv2.fillPoly(m,[f(q) for q in rings(land.intersection(b),0)],255,cv2.LINE_AA,4)
    if lake is not None:cv2.fillPoly(m,[f(q) for q in rings(lake.intersection(b),0)],0,cv2.LINE_AA,4)
    m=(m/255.).astype(np.float32);sm=lambda z:cv2.resize(cv2.GaussianBlur(cv2.resize(z,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),sg_/8),(w,h),interpolation=cv2.INTER_CUBIC)
    q=sm(m)[...,None]+1e-3;la=sm(a*m[...,None])/q;lr=sm(r*m[...,None])/q;W0=sm(1-m)[...,None]+1e-3;wr=sm(r*(1-m)[...,None])/W0;o=(lr+(a-la)*gain)*m[...,None]+wr*(1-m)[...,None];o=o.clip(0,255).astype(np.uint8);l.P=[o]
    for _ in range(3):l.P.append(cv2.resize(l.P[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
@SC
def gent(c,suit=(52,62,96),hair=(150,140,130),arms=0,hat=0,t=0,st=1):   # man of the 1800s with a face, long coat and bow tie
    sh(c,96);sk=(226,180,146);dk=tuple(int(v*.72) for v in suit)
    for s_ in(-1,1):path(c,[(s_*18,-90),(s_*22,-8)]);c.set_line_width(32);rgb(c,(58,54,60),1);c.stroke();path(c,[(s_*20,-6),(s_*36,-6)]);c.set_line_width(16);rgb(c,(26,24,26),1);c.stroke()
    path(c,[(-50,-196),(50,-196),(64,-62),(20,-70),(0,-96),(-20,-70),(-64,-62)],True);c.set_line_width(12);rgb(c,suit,1);c.fill_preserve();c.stroke();path(c,[(-17,-202),(17,-202),(0,-120)],True);rgb(c,(250,250,246),1);c.fill();path(c,[(-20,-202),(0,-120),(-34,-150)],True);rgb(c,dk,1);c.fill();path(c,[(20,-202),(0,-120),(34,-150)],True);c.fill();path(c,[(-16,-202),(0,-193),(-16,-184)],True);rgb(c,(170,30,40),1);c.fill();path(c,[(16,-202),(0,-193),(16,-184)],True);c.fill();[(c.new_path(),c.arc(4,-108+k*18,3.4,0,7),rgb(c,(230,200,110),1),c.fill()) for k in range(2)]
    for s_ in(-1,1):
        up=arms if s_==1 else max(0,arms-1);L=[(s_*50,-184),(s_*78,-140),(s_*66,-92)] if up<.5 else [(s_*50,-184),(s_*88,-206+5*math.sin(t*5)),(s_*80,-268+9*math.sin(t*5))]
        path(c,L);c.set_line_width(27);rgb(c,suit,1);c.stroke();c.new_path();c.arc(*L[-1],14,0,7);rgb(c,sk,1);c.fill()
    c.rectangle(-11,-222,22,26);rgb(c,sk,1);c.fill();c.save();c.translate(0,-256);c.scale(1,1.14);c.new_path();c.arc(0,0,38,0,7);c.restore();rgb(c,sk,1);c.fill();c.new_path();c.arc(0,-268,41,math.pi*.96,math.pi*2.04);c.close_path();rgb(c,hair,1);c.fill();[(c.new_path(),c.arc(s_*37,-256,13,0,7),c.fill()) for s_ in(-1,1)];path(c,[(-30,-266),(30,-266),(26,-256),(-26,-256)],True);rgb(c,sk,1);c.fill()
    for s_ in(-1,1):c.new_path();c.arc(s_*14,-254,4.8,0,7);rgb(c,(34,28,28),1);c.fill();path(c,[(s_*7,-267),(s_*21,-268)]);c.set_line_width(5);rgb(c,hair,1);c.stroke()
    path(c,[(0,-250),(5,-240),(-1,-239)]);c.set_line_width(4);rgb(c,(196,144,112),1);c.stroke();path(c,[(-14,-229),(0,-233),(14,-229)] if st else [(-11,-227),(11,-227)]);c.set_line_width(8 if st else 5);rgb(c,hair if st else (170,96,84),1);c.stroke()
