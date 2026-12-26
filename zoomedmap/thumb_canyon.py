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
YE,WH,RD_=(255,217,40),(255,255,255),(255,60,48)
import cairocffi as C,math as M

import json
J=json.load(open('p.json'));o=cv2.imread('map.png').astype(np.float32);yy=np.clip((np.arange(H)-880)/420,0,1)[:,None,None];yy=yy*yy*(3-2*yy);g=np.float32([96,48,14])*(1-np.arange(H)/1500).clip(0,1)[:,None,None]+np.float32([150,104,60])*(np.arange(H)/1500).clip(0,1)[:,None,None];o=o*yy+g*(1-yy);o=((o-118)*1.16+122).clip(0,255);hsv=cv2.cvtColor(o.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);hsv[...,1]=np.clip(hsv[...,1]*1.22,0,255);o=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB);a=Image.fromarray(o).convert('RGBA')
s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
def ln(P,w,k):
    for ww,col in((w+30,(.03,.05,.12)),(w,k)):c.set_line_width(ww);c.set_source_rgb(*col);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
ln(J['P'],44,(1,.85,.08));ln([J['S'],J['N']],34,(1,1,1))
for p in(J['S'],J['N']):
    for r,k in((84,(.03,.05,.12)),(66,(1,1,1)),(34,(1,.2,.16))):c.arc(*p,r,0,7);c.set_source_rgb(*k);c.fill()
s.flush();r=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,[2,1,0,3]].copy();a=Image.alpha_composite(a,Image.fromarray(r,'RGBA'))
txt(a,'10 MILES APART',300,W/2,300,WH,26);txt(a,'5 HOURS',560,W/2,780,YE,32)
a.convert('RGB').save('Short 11 thumbnail - 5 hours.jpg',quality=90);a.convert('RGB').resize((540,960)).save('t.png')
