# cs.sh NN : contact sheet, one frame each 1.75 s with its time
python3 - $1 <<'P'
import cv2,sys,numpy as np
n=sys.argv[1];v=cv2.VideoCapture(f'/home/claude/v{n}/Short {n}.mp4');T=int(v.get(7));o=[];k=0
for t in np.arange(.9,T/30-.1,1.72):
    v.set(1,int(t*30));f=v.read()[1];f=cv2.resize(f,(216,384),interpolation=cv2.INTER_AREA);cv2.rectangle(f,(0,362),(62,384),(0,0,0),-1);cv2.putText(f,f'{t:.1f}',(3,379),0,.5,(255,255,255),1,cv2.LINE_AA);o.append(f)
while len(o)%8:o.append(o[0]*0)
cv2.imwrite(f'/home/claude/v{n}/rev/sheet{n}.jpg',np.vstack([np.hstack(o[i:i+8]) for i in range(0,len(o),8)]),[1,88])
P
