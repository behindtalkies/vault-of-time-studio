import numpy as np,cv2,json
from scipy import ndimage as nd
from scipy.spatial import cKDTree
Z=np.load('held.npz');S=20;L0,T=-11.,67.
W=json.load(open('../kit/data/world_today.json'));h,w=Z['land'].shape
my=lambda a:np.degrees(np.log(np.tan(np.pi/4+np.radians(a)/2)))
lon=L0+(np.arange(w)+.5)/S;lat=np.degrees(2*np.arctan(np.exp(np.radians(my(T)-(np.arange(h)+.5)/S)))-np.pi/2);LO,LA=np.meshgrid(lon,lat)
def rast(names):
    m=np.zeros((h,w),np.uint8)
    for n in names:
        for r in W[n]:
            q=np.array(r,float)[:,:2];cv2.fillPoly(m,[np.int32(np.clip(np.stack([(q[:,0]-L0)*S,(my(T)-my(np.clip(q[:,1],-80,84)))*S],1),-9999,9999).round())],1)
    return m>0
land=Z['land'];neu=Z['neu'];NO=rast(['Norway']);free=rast([n for n in W if n in('United Kingdom','Algeria','Tunisia','Morocco','Iceland','Cyprus','Syria','Faroe Islands','Faeroe Is.','Ireland','Malta')])
FI=rast(['Finland'])
D=[k for k in Z.files if k[0]=='4'];H={}
for d in D:
    a=Z[d].copy();o=Z['ok'+d]
    a[NO]=True                                  # Norway stayed occupied to the end
    if d<'440910':a|=FI
    H[d]=a
band=LA<45.15   # bottom strip of the 1 Feb picture had not loaded
H['450201'][band]=(H['450115']&H['450315'])[band]
first=H['440615'].copy();first|=(LO>-2.2)&(LO<.6)&(LA<49.9)&(LA>48.3)&land;H={'440606':first,**H}
# beachhead on the evening of D-Day is too thin for this scale: drawn by the film, not in the mask
for d,a in H.items():
    a&=land&~neu&~free&~(((LO>31.5)&(LA<59.5))|(LO>36)|((LO<-1)&(LA>50.2)))
    l,n=nd.label(a);z=nd.sum(a,l,range(1,n+1))
    for i,q in enumerate(z,1):
        if q<60 and not (NO&(l==i)).any() and d>'440901':a[l==i]=False
    u=land&~neu&~free&~a;l,n=nd.label(u);z=nd.sum(u,l,range(1,n+1))
    for i,q in enumerate(z,1):
        if q<25:a[l==i]=True
def xyz(m):la,lo=np.radians(LA[m]),np.radians(LO[m]);return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],1)
kmi=3958.8;ar=(np.pi/180/S)**2*np.cos(np.radians(LA))**2*kmi**2
for d,a in H.items():
    u=land&~neu&~free&~a;l,n=nd.label(u,np.ones((3,3)))
    e=l[(np.abs(LO-30)<.1)&(np.abs(LA-54.5)<.1)];E=l==np.bincount(e).argmax()
    wpt=(49.3,-.6)if d=='440615' else(49.2,-1.)
    Wm=(l==np.bincount(l[(np.abs(LO-(-.9))<.15)&(np.abs(LA-49.2)<.1)&(l>0)]).argmax()) if d!='440606' else (np.abs(LO+.6)<.05)&(np.abs(LA-49.33)<.05)
    if not Wm.any():print(d,'joined: fronts touch at this scale','held sq mi',int(a.dot(1).sum() and (ar[a]).sum()));continue
    Wm&=LA>47.5;E&=(LA>47.0)&(LA<56);t=cKDTree(xyz(E));q,i=t.query(xyz(Wm));j=q.argmin();mi=2*np.arcsin(q[j]/2)*kmi;A_=(LO[Wm][j],LA[Wm][j]);B_=(LO[E][i[j]],LA[E][i[j]])
    print(d,'gap %.0f mi'%mi,'from %.1f,%.1f to %.1f,%.1f'%(*A_,*B_),'held sq mi',int(ar[a].sum()))
np.savez_compressed('fronts.npz',land=land,neu=neu,**H)
