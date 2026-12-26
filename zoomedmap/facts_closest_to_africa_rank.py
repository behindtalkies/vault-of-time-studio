exec(open('/home/claude/d18.py').read().split("r=[]")[0])
F=json.load(open('/home/claude/v12/st500.json'));F=F.get('features',F);r=[]
for f in F:
    n=f['properties']['NAME'];P=np.vstack(pts(f['geometry']));P=P[(P[:,0]>-100)&(P[:,0]<0)]
    if len(P)<3:continue
    d,a,b,j=best(P,A);r.append((d,n,a.round(3).tolist(),b.round(3).tolist(),best(P,isl['Cape Verde'])[0]))
r.sort()
for i,x in enumerate(r[:26]):print(i+1,round(x[0]),x[1],x[2],x[3],round(x[4]))
g=lambda a,b:round(G.inv(*a,*b)[2]/1609.344)
print('Maine east of FL meridian',g((-80.03,44.815),(-66.95,44.815)))
T=np.vstack([q for q,n in af if n=='Tunisia']);print('Tunisia top',T[T[:,1].argmax()])
print('Africa mainland west',A[A[:,0].argmin()])
json.dump(r,open('/home/claude/rank18.json','w'))
