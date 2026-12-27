import cv2,numpy as np,math,json
my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
E0=np.load('/home/claude/v18/E0.npy',mmap_mode='r');E2=np.asarray(np.load('/home/claude/v18/E2.npy',mmap_mode='r'))
def mk(fn,L0,L1,T,B,S,E,n):
    w=int((L1-L0)*S);h=int((my(T)-my(B))*S);x,y=np.meshgrid(np.arange(w)/S+L0,my(T)-np.arange(h)/S);la=np.degrees(2*np.arctan(np.exp(np.radians(y)))-np.pi/2);y0=max(0,int((90-T)*n)-3);r=slice(y0,int((90-B)*n)+4);a=int((L0+180)*n);b=int((L1+180)*n)+4;W=360*n
    c=np.hstack([np.asarray(E[r,a:min(b,W)]),np.asarray(E[r,0:b-W])]) if b>W else np.asarray(E[r,a:b]);m=cv2.remap(np.ascontiguousarray(c),((x-L0)*n).astype(np.float32),((90-la)*n-y0).astype(np.float32),cv2.INTER_CUBIC)
    f=(m.astype(np.float32)/255)**.76*255*1.12;g=f.mean(2,keepdims=True);f=g+(f-g)*1.2;cv2.imwrite(fn,f.clip(0,255).astype(np.uint8));print(fn,f.shape)
mk('world.png',95,352,83.5,-78,14,E2,15);mk('north.png',125,312,79,12,32,E0,60)
t=json.load(open('/home/claude/npm28/x_world-atlas-2.0.2.tgz/package/countries-50m.json'));sc,tr=t['transform']['scale'],t['transform']['translate']
def arc(i):
    a=t['arcs'][i if i>=0 else ~i];x=y=0;o=[]
    for dx,dy in a:x+=dx;y+=dy;o.append([x*sc[0]+tr[0],y*sc[1]+tr[1]])
    return o if i>=0 else o[::-1]
g=[g for g in t['objects']['countries']['geometries'] if g['properties']['name']=='Russia'][0];R=[sum([arc(i)[(1 if k else 0):] for k,i in enumerate(p[0])],[]) for p in g['arcs']];json.dump([r for r in R if len(r)>12],open('rus.json','w'));print(len(R))
