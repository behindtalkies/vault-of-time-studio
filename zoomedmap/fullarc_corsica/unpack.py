import json,cv2,numpy as np
b=open('/mnt/user-data/uploads/Downloads/zoomed-map-maps-corsica.bin','rb').read();H=json.loads(b[:4096]);o=4096
for h in H:
    d=b[o:o+h['size']];o+=h['size'];a=cv2.imdecode(np.frombuffer(d,np.uint8),1)
    if h['s']=='TT':B,G,R=[a[...,i].astype(np.float32) for i in range(3)];z=R*256+G+B/256-32768;np.save(f"/home/claude/fa/m/{h['n']}.npy",z);print(h['n'],z.shape,z.min(),z.max())
    else:cv2.imwrite(f"/home/claude/fa/m/{h['n']}.png",a);print(h['n'],a.shape,a.mean((0,1)))
json.dump(H,open('/home/claude/fa/m/meta.json','w'))
