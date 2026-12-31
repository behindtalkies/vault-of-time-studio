import cv2,numpy as np,glob,json,math
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/mcp-claude-in-chrome-blob-1798744'
P={'dk16':(16,4191240,5843346,['409747-6mcfiw','409747-3dqmzr']),'dk13':(13,523223,729714,['409748-j1yfwv','409748-n6ly3m']),'dk10':(10,64610,90676,['415001-9wqwgw','415001-8z5tjp']),'ks14':(14,993270,1599554,['415001-yjpxnh','415002-36e1y8']),'nv10':(10,46624,102130,['419022-qqsmve','419023-g3ylf0']),'nv12':(12,188837,410681,['419023-2i35uf','419023-w10j71']),'hd16':(16,3040664,6586526,['423413-4ni1ed','423413-8qpkvg']),'lm14':(14,759205,1645603,['423413-ww6o2x','423413-h40fn5'])}
mf='/home/claude/s52/m/meta.json';M=[h for h in json.load(open(mf)) if h['n'] not in P]
for n,(z,x0,y0,L) in P.items():
    a=np.vstack([cv2.imread(glob.glob(D+q+'*')[0])[:719,:1559] if i else np.pad(cv2.imread(glob.glob(D+q+'*')[0])[:719,:1559],((0,1),(0,0),(0,0)),mode='edge') for i,q in enumerate(L)])
    # remove the mouse pointer
    for k in(0,1):
        y=360+720*k;m=np.zeros(a.shape[:2],np.uint8);m[y-2:y+26,780:799]=255;a=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA)
    f=a.astype(np.int16);s=f.max(2)-f.min(2);bad=((f.min(2)>247)|((abs(f-128).max(2)<4))|(f.max(2)<6)).astype(np.uint8);bad=cv2.morphologyEx(bad,cv2.MORPH_OPEN,np.ones((9,9)))
    print(n,a.shape,'bad',round(float(bad.mean()),3))
    if bad.mean()>.001:
        d=cv2.dilate(bad,np.ones((7,7)));np.save(f'/home/claude/s60/{n}_bad.npy',d)
    cv2.imwrite(f'/home/claude/s60/raw_{n}.png',a);M.append(dict(n=n,s='US',z=z,x0=x0,y0=y0,w=a.shape[1],h=a.shape[0],bad=0,size=0))
json.dump(M,open('/home/claude/s60/meta_new.json','w'))
def px(n,lon,lat):z,x0,y0,_=P[n];N=2**z*256;return ((lon+180)/360*N-x0,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*N-y0)
print('arabia',px('ks14',-94.67278,39.17417));print('dam',px('hd16',-114.7377,36.0161))
N=2**16*256;X=4191240+812;Y=5843346+618;print('falls',X/N*360-180,math.degrees(math.atan(math.sinh(math.pi*(1-2*Y/N)))))
