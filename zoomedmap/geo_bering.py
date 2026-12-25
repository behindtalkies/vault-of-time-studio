import json,numpy as np,math
L=lambda f:json.load(open(f'../s2/ne/{f}.json'))['features']
def polys(g):return [np.array(p[0])[:,:2] for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']])]
w=lambda a:np.c_[np.where(a[:,0]<0,a[:,0]+360,a[:,0]),a[:,1]]
def hav(a,b):
    la,lb=math.radians(a[1]),math.radians(b[1]);d=math.sin((lb-la)/2)**2+math.cos(la)*math.cos(lb)*math.sin(math.radians(b[0]-a[0])/2)**2;return 3958.8*2*math.asin(math.sqrt(d))
o={}
for f in L('ne_10m_admin_1_states_provinces'):
    n=f['properties']['name']
    if n in('Texas','Alaska','Chukchi Autonomous Okrug'):o[{'Chukchi Autonomous Okrug':'Chukotka'}.get(n,n)]=[(w(r) if n!='Texas' else r).round(4).tolist() for r in sorted(polys(f['geometry']),key=len,reverse=True) if len(r)>12]
rA,rR=[],[]
for f in L('ne_10m_roads'):
    g=f['geometry']
    if not g:continue
    for l in ([g['coordinates']] if g['type']=='LineString' else g['coordinates']):
        l=np.array([p[:2] for p in l]);t=f['properties']['type']
        if 'Highway' in t and -152<l[:,0].min() and l[:,0].max()<-138 and l[:,1].min()>59:rA.append(w(l).round(4).tolist())
        if t not in('Ferry Route','Unknown') and 126<l[:,0].min() and l[:,0].max()<153.5 and l[:,1].min()>58.5:rR.append(l.round(4).tolist())
E_=(-148.77+360,65.50);rA.append([E_,(-150.63+360,65.0),(-152.08+360,65.17)]);o['rA'],o['rR']=rA,rR
W_=(191.91,65.63);Dz=(190.35,66.08);P=np.vstack([np.array(r) for r in rR]);d=[hav(p,Dz) for p in P];i=int(np.argmin(d));print('Russia road end',P[i],round(d[i]),'mi | Alaska',round(hav((207.92,65.17),W_)),'| Nome',round(hav((194.59,64.50),W_)),'| strait',round(hav(W_,Dz),1),'| Tanana-Nome',round(hav((207.92,65.17),(194.59,64.5))))
o['RE']=P[i].tolist();json.dump(o,open('geo2.json','w'));print({k:len(v) for k,v in o.items()})
