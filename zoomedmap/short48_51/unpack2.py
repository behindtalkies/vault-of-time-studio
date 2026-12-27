import json,cv2,numpy as np
b=open('/mnt/user-data/uploads/Downloads/zoomed-map-maps-49-51b.bin','rb').read();H=json.loads(b[:4096]);o=4096
for h in H:
    d=b[o:o+h['size']];o+=h['size']
    if h['s']=='J':open('/home/claude/s48/m/geo.json','wb').write(d);continue
    a=cv2.imdecode(np.frombuffer(d,np.uint8),1);f=(a.astype(np.float32)/255)**.72*255;m=f.mean(2,keepdims=True);a=(m+(f-m)*1.25).clip(0,255).astype(np.uint8);cv2.imwrite(f"/home/claude/s48/m/{h['n']}.png",a);print(h['n'],a.shape,a.mean((0,1)))
json.dump(H,open('/home/claude/s48/m/meta2.json','w'))
