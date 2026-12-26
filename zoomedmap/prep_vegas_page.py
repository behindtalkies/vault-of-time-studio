import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
i=cv2.imread('sign.0.png');h,w=i.shape[:2];q=w/1024;print(w,h)
Q=np.float32([(330,792),(905,900),(685,1325),(-115,1173)])*q
PW,PH=2000,1500;im=Image.new('L',(PW,PH),0);d=ImageDraw.Draw(im);f=ImageFont.truetype('/home/claude/fnt/pinyon.ttf',176)
L=['they forever disclaim','all right and title to the','unappropriated public lands'];XS=[330,300,285];YS=[330,560,800]
B=[]
for s,x,y in zip(L,XS,YS):
    d.text((x,y),s,font=f,fill=255,stroke_width=2,stroke_fill=255);B.append(d.textbbox((x,y),s,font=f));print(s,B[-1])
a=np.array(im);M=cv2.getPerspectiveTransform(np.float32([(0,0),(PW,0),(PW,PH),(0,PH)]),Q)
m=cv2.warpPerspective(a,M,(w,h),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255*.86
o=(i*(1-m)+np.float32([22,30,44])*m).astype(np.uint8);cv2.imwrite('sign.png',o,[cv2.IMWRITE_PNG_COMPRESSION,1])
x0=B[0][0]+d.textlength('they ',font=f);r=lambda x0,y0,x1,y1:(cv2.perspectiveTransform(np.float32([[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]]),M)[0]/q).round(1).tolist()
print('HL',r(x0-15,B[0][1]-12,B[0][2]+20,B[0][3]+10));cv2.imwrite('/tmp/s.jpg',cv2.resize(o,(800,1200)))
