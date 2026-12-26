import cv2,json,glob,numpy as np
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
from pyproj import Geod
G=Geod(ellps='WGS84')
B=cv2.imread('/mnt/user-data/uploads/Downloads/bluemarble-21600-zoomedmap.jpg')
def grade(a):                                    # bright, clean, same look as the other Shorts
    f=a.astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*1.22;f=255*(f.clip(0,255)/255)**.60;f=f*np.float32([.93,.95,.93])+np.float32([10,4,0]);return f.clip(0,255).astype(np.uint8)
o=np.vstack([grade(B[i:i+1200]) for i in range(0,10800,1200)])
for i in range(5):np.save(f'E{i}.npy',o);o=cv2.resize(o,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
F=json.load(open('/home/claude/v12/st500.json'));F=F.get('features',F);ST={}
for f in F:
    g=shape(f['geometry']).buffer(0).simplify(.012);g=list(g.geoms) if g.geom_type=='MultiPolygon' else [g];g=[p for p in g if p.area>.012] or [max(g,key=lambda p:p.area)];g.sort(key=lambda p:-p.area);ST[f['properties']['NAME']]=[np.round(p.exterior.coords,4)[:,:2].tolist() for p in g[:8]]
K=json.load(open('/home/claude/s2/ne/ne_10m_admin_0_countries_lakes.json'))['features'];af=[];ca=[]
for f in K:
    p=f['properties'];n=p.get('ADMIN') or p.get('admin');c=p.get('CONTINENT') or p.get('continent')
    if c=='Africa' and n!='Madagascar':af.append(shape(f['geometry']).buffer(.01))
    if n=='Egypt':af.append(shape(f['geometry']).buffer(.01))
    if n=='Canada':ca=[q for q in shape(f['geometry']).geoms if q.area>.3]
A=max(unary_union(af).geoms,key=lambda p:p.area).simplify(.05);A=A.intersection(Polygon([(-30,-20),(30,-20),(30,45),(-30,45)]));A=max(A.geoms,key=lambda p:p.area) if A.geom_type!='Polygon' else A
ns=[q for q in ca if q.intersects(Polygon([(-70,43),(-59,43),(-59,49),(-70,49)]))]
gc=lambda a,b,n=90:[a]+[list(x) for x in G.npts(*a,*b,n)]+[b]
mx=lambda la:np.degrees(np.log(np.tan(np.pi/4+np.radians(la)/2)));im=lambda y:np.degrees(2*np.arctan(np.exp(np.radians(y)))-np.pi/2)
def rh(a,b,n=92):t=np.linspace(0,1,n);return np.c_[a[0]+(b[0]-a[0])*t,im(mx(a[1])+(mx(b[1])-mx(a[1]))*t)].tolist()
ME,FL,OH=[-66.95,44.815],[-80.031,26.796],[-80.519,41.977];BED,GUE,OHA=[-9.26,32.577],[-16.93,21.908],[-14.466,26.194]
json.dump(dict(ST=ST,AF=np.round(A.exterior.coords,3)[:,:2].tolist(),CA=[np.round(q.simplify(.03).exterior.coords,3)[:,:2].tolist() for q in ns],MEg=gc(ME,BED),FLg=gc(FL,GUE),OHg=gc(OH,OHA),MEr=rh(ME,BED),FLr=rh(FL,GUE)),open('geo18.json','w'))
print(len(ST),len(A.exterior.coords),len(ns),{k:len(v[0]) for k,v in ST.items() if k in('Maine','Florida','Ohio')})
p=cv2.imread(glob.glob('/tmp/claude-tool-results/*/*626d1689.png')[0]);cv2.imwrite('ph_light.png',p[2:800,430:1140])
