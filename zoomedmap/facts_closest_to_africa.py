import json,numpy as np
N='/home/claude/s2/ne/';from math import *
from pyproj import Geod
G=Geod(ellps='WGS84')
def pts(g):
    C=g['coordinates'];C=[C] if g['type']=='Polygon' else C
    return [np.array(p[0])[:,:2] for p in C]
S=json.load(open(N+'ne_10m_admin_1_states_provinces.json'))['features'];K=json.load(open(N+'ne_10m_admin_0_countries_lakes.json'))['features']
af=[];isl={}
for f in K:
    p=f['properties']
    n=p.get('ADMIN') or p.get('admin');c=p.get('CONTINENT') or p.get('continent')
    P=pts(f['geometry'])
    if c=='Africa' and n not in('Madagascar','Cape Verde','Cabo Verde','Comoros','Sao Tome and Principe'):
        big=max(P,key=len);af+= [(q,n) for q in P if len(q)>400]
    if n in('Cape Verde','Cabo Verde'):isl['Cape Verde']=np.vstack(P)
    if n=='Spain':isl['Canary']=np.vstack([q for q in P if q[:,0].mean()<-12])
    if n=='Portugal':isl['Madeira/Azores']=np.vstack([q for q in P if -18<q[:,0].mean()<-15])
A=np.vstack([q for q,_ in af]);L=np.concatenate([[n]*len(q) for q,n in af])
def xyz(P):
    a=np.radians(P);return np.c_[np.cos(a[:,1])*np.cos(a[:,0]),np.cos(a[:,1])*np.sin(a[:,0]),np.sin(a[:,1])]
m=(A[:,0]<0);A=A[m];L=L[m];XA=xyz(A)
def best(P,B):
    d=xyz(P)@xyz(B).T;i,j=np.unravel_index(d.argmax(),d.shape);return G.inv(*P[i],*B[j])[2]/1609.344,P[i],B[j],j
r=[]
for f in S:
    p=f['properties']
    if p.get('iso_a2')=='US' or p.get('admin')=='United States of America':
        P=np.vstack(pts(f['geometry']));P=P[P[:,0]>-100]
        if len(P)<3:continue
        d,a,b,j=best(P,A);r.append((d,p['name'],a.round(3),b.round(3),L[j],[round(best(P,isl[k])[0]) for k in isl]))
r.sort(key=lambda x:x[0]);print(list(isl))
for x in r[:18]:print(round(x[0]),*x[1:])
print([(i,round(x[0]),x[1],x[2],x[3],x[4],x[5]) for i,x in enumerate(r) if x[1]=='Florida'])
g=lambda a,b:round(G.inv(*a,*b)[2]/1609.344)
print('Quoddy-Beddouza',g((-66.9499,44.8152),(-9.2833,32.5422)),'Singer Is-Guerguerat',g((-80.03,26.79),(-17.05,20.9)))
az=G.inv(-66.95,44.815,-9.28,32.54);az2=G.inv(-80.03,26.79,-17.05,21.3);print(az,az2);print([tuple(np.round(x,1)) for x in G.npts(-66.95,44.815,-9.28,32.54,9)])
def cap(n,s):
    for f in S:
        if f['properties']['name']==s:P=np.vstack(pts(f['geometry']));print(n,P[:,1].min().round(2),P[:,1].max().round(2),P[:,0].max().round(2))
cap('Maine','Maine');cap('FL','Florida')
