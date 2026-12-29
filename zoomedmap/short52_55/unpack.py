import json,cv2,numpy as np
b=open('/mnt/user-data/uploads/Downloads/zoomed-map-maps-52-55.bin','rb').read();H=json.loads(b[:4096]);o=4096
for h in H:
    d=b[o:o+h['size']];o+=h['size'];a=cv2.imdecode(np.frombuffer(d,np.uint8),1);assert a.shape[:2]==(h['h'],h['w']);cv2.imwrite(f"/home/claude/s52/raw_{h['n']}.png",a)
    if h['s']=='EO':f=(a.astype(np.float32)/255)**.72*255;m=f.mean(2,keepdims=True);a=(m+(f-m)*1.25).clip(0,255).astype(np.uint8)
    cv2.imwrite(f"/home/claude/s52/m/{h['n']}.jpg",a,[1,95])
json.dump(H,open('/home/claude/s52/m/meta.json','w'));print([h['n'] for h in H])
