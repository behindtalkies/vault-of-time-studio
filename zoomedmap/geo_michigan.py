import json,math,numpy as np,warnings;warnings.filterwarnings('ignore')
from shapely.geometry import shape,box,LineString,Point,MultiPolygon
from shapely.ops import transform,unary_union
from shapely import affinity
g=json.load(open('st500.json'));S={}
for f in g['features']:
    n=f['properties'].get('NAME') or f['properties'].get('STUSPS')
    if n in('Michigan','Ohio','Wisconsin','Indiana'):S[n]=shape(f['geometry']).buffer(0)
A=lambda x,y,z=None:(3958.8*(np.radians(np.asarray(x))+1.5),3958.8*np.sin(np.radians(np.asarray(y))))
ar=lambda p:transform(A,p).area
P=[p for p in S['Michigan'].geoms];big=sorted(P,key=lambda p:-p.area);LP=big[0];UPm=big[1];print('LP',LP.bounds,ar(LP),'UP main',UPm.bounds,ar(UPm))
up=[p for p in P if p.centroid.y>45.75 and not(p.centroid.x>-84.9 and p.centroid.y<45.9) and p is not LP];print('UP parts',len(up),ar(unary_union(up)))
lk={x['properties'].get('name'):shape(x['geometry']) for x in json.load(open('/home/claude/v6/ne_10m_lakes.geojson'))['features']}
LM=lk['Lake Michigan'];c=[p for q in ([LM] if LM.geom_type=='Polygon' else LM.geoms) for p in q.exterior.coords]
s=min(c,key=lambda p:p[1]);n_=max(c,key=lambda p:p[1]);print('lake south tip',s,'north tip',n_)
XL=n_[0];W_=unary_union(up).intersection(box(-95,44,XL,49));E_=unary_union(up).intersection(box(XL,44,-80,49));print('west part',ar(W_),'share',ar(W_)/ar(unary_union(up)))
for la in(41.60,41.61,41.6167,41.62):
    st=S['Ohio'].intersection(box(-84.9,la,-83.0,42.2));print(la,round(ar(st)),st.geom_type,[ (round(q.bounds[0],2),round(q.bounds[2],2),round(ar(q))) for q in getattr(st,'geoms',[st])][:6])
# ---------- export ----------
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)));PX=lambda x,y,z=None:((np.asarray(x)+145)*100.,(mer(72)-np.degrees(np.log(np.tan(np.pi/4+np.radians(np.asarray(y))/2))))*100)
LAS=s[1];strip=S['Ohio'].intersection(box(-84.9,LAS,-83.0,42.2));strip=max(strip.geoms,key=lambda p:p.area) if strip.geom_type!='Polygon' else strip
# cut the thin sliver east of Maumee Bay
strip=strip.intersection(box(-84.9,41,-83.36,42.2));strip=max(getattr(strip,'geoms',[strip]),key=lambda p:p.area);print('strip',ar(strip),strip.bounds)
def rings(p,tol,mn=3):
    q=transform(PX,p).simplify(tol);return [[[round(a,2),round(b,2)] for a,b in g.exterior.coords] for g in sorted(getattr(q,'geoms',[q]),key=lambda g:-g.area) if g.geom_type=='Polygon' and g.area>mn]
wm=max(getattr(W_,'geoms',[W_]),key=lambda p:p.area)
wi=transform(PX,S['Wisconsin']);uw=transform(PX,UPm);bd=wi.buffer(1.2).intersection(uw.exterior);bd=max(getattr(bd,'geoms',[bd]),key=lambda g:g.length) if bd.geom_type!='LineString' else bd
from shapely.ops import linemerge
bd=wi.buffer(1.5).intersection(uw.exterior);bd=linemerge(bd) if bd.geom_type=='MultiLineString' else bd;print('border pieces',bd.geom_type,[round(g.length) for g in getattr(bd,'geoms',[bd])][:8]);bl=sorted(getattr(bd,'geoms',[bd]),key=lambda g:-g.length)[0]
# slices of 468 square miles each, from the west
PK=[];x0=wm.bounds[0]
while len(PK)<40:
    lo,hi=x0,wm.bounds[2]
    if ar(wm.intersection(box(x0,44,hi,49)))<468:break
    for _ in range(40):
        m=(lo+hi)/2
        if ar(wm.intersection(box(x0,44,m,49)))<468:lo=m
        else:hi=m
    PK.append(rings(wm.intersection(box(x0,44,lo,49)),.35,.5));x0=lo
sp=transform(PX,strip);UPA=rings(unary_union(up),.35,2);json.dump(dict(UPA=UPA,LP=rings(unary_union([LP]+[p for p in P if p not in up]),.45,4),UPW=rings(W_,.35,2),UPE=rings(E_,.35,2),WI=rings(S['Wisconsin'],.6,6),OH=rings(S['Ohio'],.6,6),ST=rings(strip,.12,.5),PK=PK,BD=[list(map(float,q)) for q in bl.simplify(.4).coords],TIP=[float(v) for v in PX(*s)],LAS=LAS,XL=XL),open('geo12.json','w'));print('packed',len(PK),'strip',[len(r) for r in rings(strip,.12,.5)])
