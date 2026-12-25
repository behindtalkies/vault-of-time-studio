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
def split(slope,mid):
    a,_=bg('../v4/la.png',512,860,1.0,1.22,1.1);b,_=bg('../v4/reno.png',512,770,1.0,1.18,1.12)
    A=Image.new('RGBA',(W,H));A.paste(a,(0,mid-2060));B=Image.new('RGBA',(W,H));B.paste(b,(0,mid-1130))
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).polygon([(0,mid+slope),(W,mid-slope),(W,H),(0,H)],fill=255);o=Image.composite(B,A,m);d=ImageDraw.Draw(o);d.line([(-50,mid+slope+5),(W+50,mid-slope-5)],fill=(8,14,30),width=80);d.line([(-50,mid+slope+5),(W+50,mid-slope-5)],fill=WH,width=44);return o
o=split(170,1700)
txt(o,'FARTHER WEST?',325,W/2,360,YE,26);txt(o,'LA',820,W/2,1010,WH,36);txt(o,'RENO',760,W/2,3010,WH,36)
o.convert('RGB').save('Short 04 thumbnail - LA or Reno.jpg',quality=94)
# map version
import math as M
mer=lambda la:M.degrees(M.log(M.tan(M.pi/4+M.radians(la)/2)))
im=cv2.imread('../v4/L_hi.png');k=3072/14;ip=lambda lo,la:((lo+125.5)*k,(mer(49.2)-mer(la))*k)
S=1.35;cx,cy=ip(-119.0,37.0);o_=cv2.warpAffine(im,np.float32([[S,0,W/2-cx*S],[0,S,H*.52-cy*S]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);b=cv2.GaussianBlur(o_,(0,0),4);o_=cv2.addWeighted(o_,1.5,b,-.5,0);o_=cv2.convertScaleAbs(o_,alpha=.92)
o=Image.fromarray(cv2.cvtColor(o_,cv2.COLOR_BGR2RGB)).convert('RGBA');P=lambda lo,la:((ip(lo,la)[0]-cx)*S+W/2,(ip(lo,la)[1]-cy)*S+H*.52)
d=ImageDraw.Draw(o);r=P(-119.81,39.53);l=P(-118.24,34.05);d.line([(r[0],0),(r[0],H)],fill=(8,14,30),width=66);d.line([(r[0],0),(r[0],H)],fill=YE,width=40)
def pin(x,y,col,q=1.):
    d.polygon([(x-88*q,y-190*q),(x+88*q,y-190*q),(x,y)],fill=(8,14,30));d.ellipse((x-150*q,y-400*q,x+150*q,y-100*q),fill=WH,outline=(8,14,30),width=int(20*q));d.polygon([(x-66*q,y-190*q),(x+66*q,y-190*q),(x,y-34*q)],fill=col);d.ellipse((x-112*q,y-362*q,x+112*q,y-138*q),fill=col);d.ellipse((x-44*q,y-294*q,x+44*q,y-206*q),fill=WH)
pin(*r,RD,1.25);pin(*l,(60,140,240),1.25)
txt(o,'FARTHER WEST?',325,W/2,360,YE,26);txt(o,'RENO',490,r[0]+720,r[1]-260,WH,30);txt(o,'LA',560,l[0]+520,l[1]-260,WH,30)
o.convert('RGB').save('B.jpg',quality=94)
