import json,math,heapq,numpy as np
def hv(a,b):
    p=math.radians;d=math.sin(p(b[1]-a[1])/2)**2+math.cos(p(a[1]))*math.cos(p(b[1]))*math.sin(p(b[0]-a[0])/2)**2;return 12742*math.asin(math.sqrt(d))
S=[('Dibrugarh',94.91,27.48),('New Tinsukia',95.37,27.49),('Naharkatiya',95.33,27.29),('Simaluguri',94.77,26.96),('Mariani',94.31,26.66),('Furkating',93.98,26.47),('Dimapur',93.73,25.905),('Diphu',93.44,25.84),('Lumding',93.17,25.75),('Hojai',92.86,26.0),('Jagi Road',92.2,26.12),('Guwahati',91.75,26.18),('Goalpara',90.63,26.13),('New Bongaigaon',90.55,26.47),('Kokrajhar',90.27,26.40),('New Alipurduar',89.53,26.49),('New Cooch Behar',89.47,26.35),('New Jalpaiguri',88.44,26.68),('Kishanganj',87.95,26.10),('Malda',88.13,25.02),('Rampurhat',87.78,24.17),('Barddhaman',87.87,23.25),('Dankuni',88.29,22.68),('Kharagpur',87.32,22.34),('Balasore',86.92,21.50),('Bhadrak',86.50,21.06),('Cuttack',85.89,20.47),('Bhubaneswar',85.84,20.27),('Khurda Road',85.70,20.15),('Brahmapur',84.80,19.30),('Palasa',84.42,18.76),('Srikakulam',83.92,18.41),('Vizianagaram',83.40,18.11),('Visakhapatnam',83.29,17.72),('Samalkot',82.17,17.05),('Rajahmundry',81.78,16.99),('Eluru',81.10,16.71),('Vijayawada',80.62,16.52),('Ongole',80.05,15.50),('Nellore',79.99,14.46),('Renigunta',79.51,13.65),('Katpadi',79.14,12.97),('Salem',78.11,11.67),('Erode',77.72,11.33),('Tiruppur',77.34,11.11),('Coimbatore',76.97,11.0),('Palakkad',76.64,10.80),('Thrissur',76.21,10.515),('Aluva',76.355,10.11),('Ernakulam',76.29,9.99),('Kottayam',76.52,9.59),('Chengannur',76.61,9.32),('Kollam',76.595,8.886),('Trivandrum',76.952,8.487),('Nagercoil',77.44,8.18),('Kanyakumari',77.548,8.086)]
d=json.load(open('ne_10m_railroads.geojson'));N={};pt=[];adj=[]
def nd(p):
    k=(round(p[0],3),round(p[1],3))
    if k not in N:N[k]=len(pt);pt.append(k);adj.append({})
    return N[k]
for f in d['features']:
    g=f['geometry'];c=g['coordinates'] if g['type']=='MultiLineString' else [g['coordinates']]
    for l in c:
        if not any(75<p[0]<97 and 7<p[1]<29 for p in l):continue
        for a,b in zip(l,l[1:]):
            i,j=nd(a),nd(b)
            if i!=j:w=hv(a,b);adj[i][j]=w;adj[j][i]=w
P=np.array(pt)
# join near-touching ends
g={}
for i,p in enumerate(pt):g.setdefault((int(p[0]/.03),int(p[1]/.03)),[]).append(i)
for i,p in enumerate(pt):
    if len(adj[i])==1:
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                for j in g.get((int(p[0]/.03)+dx,int(p[1]/.03)+dy),[]):
                    if j!=i and j not in adj[i]:
                        w=hv(p,pt[j])
                        if w<3:adj[i][j]=w*1.5;adj[j][i]=w*1.5
def near(q):r=np.hypot((P[:,0]-q[0])*.92,P[:,1]-q[1]);i=int(r.argmin());return i,r[i]*111
def path(a,b):
    D={a:0};pr={};H=[(0,a)]
    while H:
        x,u=heapq.heappop(H)
        if u==b:break
        if x>D[u]:continue
        for v,w in adj[u].items():
            if x+w<D.get(v,1e9):D[v]=x+w;pr[v]=u;heapq.heappush(H,(x+w,v))
    if b not in D:return None,0
    o=[b]
    while o[-1]!=a:o.append(pr[o[-1]])
    return o[::-1],D[b]
MAN={('Guwahati','Goalpara'):[(91.75,26.18),(91.5,26.10),(91.2,26.0),(90.95,26.03),(90.75,26.08),(90.63,26.13)],('Nellore','Renigunta'):[(79.99,14.46),(79.92,14.15),(79.72,13.80),(79.51,13.65)],('Trivandrum','Nagercoil'):[(76.952,8.487),(77.05,8.40),(77.18,8.32),(77.33,8.23),(77.44,8.18)]}
R=[];st=[];tot=0
for (na,xa,ya),(nb,xb,yb) in zip(S,S[1:]):
    i,ra=near((xa,ya));j,rb=near((xb,yb));p,L=path(i,j);s=hv((xa,ya),(xb,yb));ok=p and L<1.7*s+8 and ra<14 and rb<14
    st.append((na,len(R)));seg=[pt[k] for k in p] if ok else MAN.get((na,nb),[(xa,ya),(xb,yb)])
    if not ok:print('straight',na,nb,round(s),round(L),round(ra),round(rb))
    R+=[tuple(q) for q in seg];tot+=L if ok else s
st.append((S[-1][0],len(R)-1));print('km',round(tot),len(R));json.dump(dict(r=R,st=st),open('route.json','w'))
print('straight',hv((94.91,27.48),(77.548,8.086)),'Delhi-Singapore',hv((77.10,28.566),(103.99,1.36)),'Delhi-Moscow',hv((77.1,28.57),(37.4,55.97)))
