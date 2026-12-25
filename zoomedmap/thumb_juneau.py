import cv2,math,numpy as np,cairocffi as C
from PIL import Image,ImageDraw,ImageFont
W,H=2160,3840;F='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def bg(p,cx,cy,z=1.0,sat=1.12,con=1.06):
    i=cv2.imread(p);h,w=i.shape[:2];ch=h/z;cw=ch*W/H;x=min(max(cx-cw/2,0),w-cw);y=min(max(cy-ch/2,0),h-ch);s=H/ch
    o=cv2.warpAffine(i,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(o,(0,0),3);o=cv2.addWeighted(o,1.55,b,-.55,0)
    hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV).astype(np.float32);hsv[...,1]=np.clip(hsv[...,1]*sat,0,255);hsv[...,2]=np.clip((hsv[...,2]-128)*con+134,0,255);o=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB)
    return Image.fromarray(o).convert('RGBA'),lambda px,py:((px-x)*s,(py-y)*s)
def txt(im,s,size,x,y,col,stroke=26,sc=(8,14,30)):
    f=ImageFont.truetype(F,size);l,t,r,b=f.getbbox(s,stroke_width=stroke);p=70;w,h=r-l+2*p,b-t+2*p;ly=Image.new('RGBA',(w,h));ImageDraw.Draw(ly).text((p-l,p-t),s,font=f,fill=col,stroke_width=stroke,stroke_fill=sc)
    a=cv2.GaussianBlur(np.array(ly)[...,3],(0,0),20);q=np.zeros(a.shape+(4,),np.uint8);q[...,3]=(a*.75).astype(np.uint8)
    im.alpha_composite(Image.fromarray(q),(int(x-w/2)+10,int(y-h/2)+24));im.alpha_composite(ly,(int(x-w/2),int(y-h/2)));print(s,w-2*p)
def arrow(im,p0,p1,p2,w=62,fc=(1,.84,.08)):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s);d=math.atan2(p2[1]-p1[1],p2[0]-p1[0]);hd=170;e=(p2[0]-hd*.8*math.cos(d),p2[1]-hd*.8*math.sin(d))
    for ww,col in((w+44,(.03,.055,.12)),(w,fc)):
        c.set_source_rgb(*col);c.set_line_width(ww);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.move_to(*p0);c.curve_to(*p1,*p1,*e);c.stroke();c.move_to(*p2)
        for q in(2.55,-2.55):c.line_to(p2[0]+hd*1.4*math.cos(d+q),p2[1]+hd*1.4*math.sin(d+q))
        c.close_path();c.fill_preserve();c.set_line_width(ww-w+2);c.stroke()
    im.alpha_composite(Image.fromarray(np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[...,[2,1,0,3]].copy()))
YE,WH,RD=(255,217,40),(255,255,255),(255,52,44)
a,P=bg('../v3/road.png',600,1010,1.26,1.16,1.08)
txt(a,'STATE CAPITAL',350,W/2,380,WH,26);txt(a,'NO ROAD IN',455,W/2,860,YE,30)
a.convert('RGB').save('Short 03 thumbnail - No road in.jpg',quality=94)
import json,math as M
mer=lambda la:M.degrees(M.log(M.tan(M.pi/4+M.radians(la)/2)))
i=cv2.imread('../v3/L_hi.png');k=3072/2.6;ip=lambda lo,la:((lo+135.8)*k,(mer(59.6)-mer(la))*k)
S=2.15;cx,cy=ip(-134.62,58.47);o_=cv2.warpAffine(i,np.float32([[S,0,W/2-cx*S],[0,S,H*.56-cy*S]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);b_=cv2.GaussianBlur(o_,(0,0),5);o_=cv2.addWeighted(o_,1.4,b_,-.4,0)
o=Image.fromarray(cv2.cvtColor(o_,cv2.COLOR_BGR2RGB)).convert('RGBA');Q=lambda lo,la:((ip(lo,la)[0]-cx)*S+W/2,(ip(lo,la)[1]-cy)*S+H*.56);d=ImageDraw.Draw(o)
src=open('../v3/scenes3.py').read();import re
def R(n):return [Q(*p) for p in eval('['+re.search(n+r"=Q\((.*)\)",src).group(1)+']')]
for n in('NR','SR','DR'):
    p=R(n)
    for w,c in((64,(8,14,30)),(38,WH)):d.line(p,fill=c,width=w,joint='curve')
for n in('NR','SR','DR'):
    x,y=R(n)[-1];d.ellipse((x-96,y-96,x+96,y+96),fill=(8,14,30));d.ellipse((x-80,y-80,x+80,y+80),fill=RD);d.rounded_rectangle((x-46,y-14,x+46,y+14),8,fill=WH)
txt(o,'NO ROAD IN',455,W/2,420,YE,30);x,y=Q(-134.415,58.302);txt(o,'JUNEAU',300,x-60,y-210,WH,24)
o.convert('RGB').save('B.jpg',quality=94)
