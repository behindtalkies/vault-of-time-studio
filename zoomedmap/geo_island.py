import json,math,numpy as np,warnings;warnings.filterwarnings('ignore')
from shapely.geometry import shape,box,LineString,Point,Polygon,MultiPolygon
from shapely.ops import transform,unary_union,linemerge
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)));PX=lambda x,y,z=None:((np.asarray(x)+145)*100.,(mer(72)-np.degrees(np.log(np.tan(np.pi/4+np.radians(np.asarray(y))/2))))*100)
J=json.load(open('/home/claude/v6/ne_10m_rivers_lake_centerlines.geojson'))['features'];J2=J+json.load(open('/home/claude/v6/ne_10m_rivers_north_america.geojson'))['features']
import networkx as nx
def path(names,a,b):              # shortest way along the named rivers
    G=nx.Graph()
    for f in J2:
        if f['geometry'] and names[0]=='Mississippi' and shape(f['geometry']).bounds[2]>-85:continue
        if f['geometry'] and (f['properties'].get('name') or '') in names:
            g=shape(f['geometry'])
            for l in getattr(g,'geoms',[g]):
                c=[(round(x,4),round(y,4)) for x,y in l.coords]
                for p,q in zip(c,c[1:]):
                    if p!=q:G.add_edge(p,q,w=math.hypot(p[0]-q[0],p[1]-q[1]))
    N=list(G)
    cs=list(nx.connected_components(G))
    # join pieces that nearly touch
    while len(cs)>1:
        best=None;A=np.array(list(cs[0]))
        for i,c in enumerate(cs[1:],1):
            B=np.array(list(c));d=((A[:,None]-B[None])**2).sum(2) if len(A)*len(B)<4e6 else None
            if d is None:continue
            k=np.unravel_index(d.argmin(),d.shape)
            if best is None or d[k]<best[0]:best=(d[k],tuple(A[k[0]]),tuple(B[k[1]]))
        G.add_edge(best[1],best[2],w=math.sqrt(best[0])*1.5);cs=list(nx.connected_components(G))
    n=lambda p:min(G,key=lambda q:math.hypot(q[0]-p[0],q[1]-p[1]))
    r=nx.shortest_path(G,n(a),n(b),weight='w');return [tuple(map(float,q)) for q in r]
chi=[(-87.602,41.889),(-87.622,41.888),(-87.637,41.883),(-87.641,41.866),(-87.632,41.853),(-87.655,41.846),(-87.70,41.832),(-87.745,41.820),(-87.79,41.808),(-87.816,41.796),(-87.835,41.772),(-87.87,41.742),(-87.91,41.713),(-87.95,41.695),(-88.00,41.682),(-88.05,41.650),(-88.066,41.61),(-88.068,41.575),(-88.082,41.535),(-88.093,41.515),(-88.14,41.485),(-88.18,41.445),(-88.225,41.405),(-88.26,41.39)]
ill=path(('Illinois',),(-88.26,41.39),(-90.44,38.97));print('ill',len(ill),ill[0],ill[-1])
mis=path(('Mississippi',),(-90.44,38.97),(-89.35,29.05));print('mis',len(mis),mis[0],mis[-1])
sea=[(-89.30,28.95),(-89.05,28.85),(-88.85,29.05),(-88.60,29.55),(-88.0,29.95),(-87.0,30.12),(-86.2,30.05),(-85.5,29.52),(-84.9,29.42),(-84.0,29.5),(-83.4,28.95),(-83.0,28.2),(-82.95,27.5),(-82.5,26.6),(-82.05,25.85),(-81.5,25.1),(-81.15,24.72),(-80.8,24.62),(-80.3,24.95),(-80.02,25.5),(-79.92,26.4),(-80.0,27.2),(-80.35,28.1),(-80.55,28.8),(-81.0,29.7),(-81.2,30.7),(-80.75,31.6),(-79.7,32.5),(-78.9,33.4),(-77.85,33.7),(-76.9,34.45),(-76.4,34.45),(-75.3,35.1),(-75.3,35.9),(-75.7,36.9),(-75.2,37.9),(-74.7,38.7),(-74.0,39.6),(-73.9,40.35),(-74.03,40.55),(-74.03,40.70)]
hud=[(-74.02,40.76),(-73.96,40.87),(-73.90,41.03),(-73.89,41.15),(-73.95,41.27)]+path(('Hudson',),(-73.95,41.31),(-73.69,42.79));print('hud',len(hud),hud[0],hud[-1])
er=path(('Mohawk','Erie Canal','Oneida - Erie Canal'),(-73.69,42.79),(-78.885,43.02));print('erie',len(er),er[0],er[-1],max(math.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(er,er[1:])))
lak=[(-78.90,42.95),(-78.92,42.86),(-79.4,42.70),(-80.5,42.42),(-81.7,42.10),(-82.5,41.85),(-83.0,41.88),(-83.13,42.05),(-83.11,42.24),(-83.03,42.325),(-82.92,42.36),(-82.7,42.47),(-82.50,42.62),(-82.47,42.85),(-82.42,43.02),(-82.35,43.4),(-82.5,44.1),(-82.95,44.6),(-83.15,45.1),(-83.6,45.55),(-84.4,45.75),(-84.73,45.815),(-85.2,45.85),(-85.75,45.60),(-86.25,45.1),(-86.6,44.5),(-86.75,43.7),(-86.8,43.0),(-87.0,42.4),(-87.35,42.0),(-87.55,41.89),(-87.602,41.889)]
R=[('chi',chi),('ill',ill),('mis',mis),('sea',sea),('hud',hud),('erie',er),('lak',lak)]
def dens(P,d):
    l=LineString(P);n=max(2,int(l.length/d));return [l.interpolate(i/n,normalized=True).coords[0] for i in range(n+1)]
from scipy.interpolate import splprep,splev
def smooth(P):t,_=splprep(np.array(P).T,s=0,k=3);return list(zip(*[map(float,v) for v in splev(np.linspace(0,1,len(P)*8),t)]))
full=[];mark={}
for k,P in R:
    P=smooth(P) if k in('sea','lak') else P;mark[k]=len(full);full+=P
hv=lambda a,b:3958.8*math.hypot(math.radians(a[0]-b[0])*math.cos(math.radians((a[1]+b[1])/2)),math.radians(a[1]-b[1]))
mi=[0]
for a,b in zip(full,full[1:]):mi.append(mi[-1]+hv(a,b))
print('drawn route miles',round(mi[-1]),{k:round(mi[i]) for k,i in mark.items()},'erie line',round(sum(hv(a,b) for a,b in zip(er,er[1:]))),'chi to LaSalle')
S=json.load(open('st500.json'));US=unary_union([shape(f['geometry']).buffer(0) for f in S['features']])
loop=Polygon(full).buffer(0);loop=max(getattr(loop,'geoms',[loop]),key=lambda g:g.area)
isl=US.intersection(loop);lk=unary_union([shape(x['geometry']).buffer(0) for x in json.load(open('/home/claude/v6/ne_10m_lakes.geojson'))['features'] if (x['properties'].get('name') or '') in('Lake Erie','Lake Michigan','Lake Huron','Lake Saint Clair','Lake Ontario')])
isl=isl.difference(lk.buffer(.004));parts=sorted(getattr(isl,'geoms',[isl]),key=lambda g:-g.area);A=lambda x,y,z=None:(3958.8*np.radians(np.asarray(x)),3958.8*np.sin(np.radians(np.asarray(y))));print('island parts',len(parts),[round(transform(A,p).area) for p in parts[:8]])
main=parts[0];holes=[h for h in main.interiors if Polygon(h).area>.02];print('holes',len(holes))
ne=[p for p in parts[:40] if p.area>.0012]
def rings(ps,tol,mn):
    o=[]
    for p in ps:
        q=transform(PX,Polygon(p.exterior)).simplify(tol)
        for g in getattr(q,'geoms',[q]):
            if g.area>mn:o.append([[round(a,2),round(b,2)] for a,b in g.exterior.coords])
    return o
eastland=rings(ne,1.2,8);fine=rings(ne[:1],.25,2);print('pts',[len(r) for r in eastland][:6],len(fine[0]))
rt=[[round(float(v),3) for v in PX(*p)] for p in full]
# canal gaps: Erie from Albany to Buffalo; I and M Canal from Bridgeport to LaSalle
las=(-89.09,41.325);i0=8;im=[(-87.66,41.845)]+chi[6:];il2=[p for p in ill if p[0]>las[0]];im=im+il2+[las];print('IM miles',round(sum(hv(a,b) for a,b in zip(im,im[1:]))))
json.dump(dict(IS=eastland,ISF=fine,RT=rt,MI=mi,MK=mark,ER=[[float(v) for v in PX(*p)] for p in er],IM=[[float(v) for v in PX(*p)] for p in im],CEN=[float(v) for v in PX(*main.centroid.coords[0])]),open('geo13.json','w'))
