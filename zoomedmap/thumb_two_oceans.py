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
YE,WH,BL,OG=(255,217,40),(255,255,255),(90,200,255),(255,170,60)
a,P=bg('../v6/fork.png',512,800,1.04,1.30,1.45)
import cairocffi as C
g=np.array(a.convert('RGB')).astype(np.float32);g=255*(g/255)**.86;a=Image.fromarray(g.clip(0,255).astype(np.uint8)).convert('RGBA')
import math as M
def arr(p0,p1,col,w=120):
    global a
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(s);x0,y0=p0;x1,y1=p1;d=M.atan2(y1-y0,x1-x0);h=w*2.1;ex,ey=x1-h*.8*M.cos(d),y1-h*.8*M.sin(d);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    def tri():c.move_to(x1,y1);[c.line_to(x1+h*1.4*M.cos(d+q),y1+h*1.4*M.sin(d+q)) for q in(2.56,-2.56)];c.close_path()
    c.set_source_rgba(.03,.05,.12,1);c.set_line_width(w+64);c.move_to(x0,y0);c.line_to(ex,ey);c.stroke();tri();c.set_line_width(66);c.fill_preserve();c.stroke();c.set_source_rgb(*[q/255 for q in col]);c.set_line_width(w);c.move_to(x0,y0);c.line_to(ex,ey);c.stroke();tri();c.fill();s.flush()
    r=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,[2,1,0,3]];a=Image.alpha_composite(a,Image.fromarray(r.copy(),'RGBA'))
arr((770,2060),(400,2760),BL);arr((1390,2060),(1760,2760),OG)
f=cv2.imread('../v6/leaf.0.png').astype(np.float32);b0=np.median(f[:40].reshape(-1,3),0);m=np.clip((np.sqrt(((f-b0)**2).sum(2))-70)/60,0,1);f[...,0]=np.minimum(f[...,0],f[...,1]*.55);y_=np.where(m.max(1)>.5)[0];x_=np.where(m.max(0)>.5)[0];q=np.dstack([f[...,::-1],m*255])[y_[0]:y_[-1],x_[0]:x_[-1]].clip(0,255).astype(np.uint8);l=Image.fromarray(q,'RGBA');k=760/l.size[1];l=l.resize((int(l.size[0]*k),760),Image.LANCZOS).rotate(24,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',a.size,(0,0,0,0));al=l.split()[3];o=Image.new('RGBA',l.size,(5,10,20,190));sh.paste(o,(1080-l.size[0]//2+14,1560-l.size[1]//2+40),al);from PIL import ImageFilter;a=Image.alpha_composite(a,sh.filter(ImageFilter.GaussianBlur(26)));sh=Image.new('RGBA',a.size,(0,0,0,0));sh.paste(l,(1080-l.size[0]//2,1560-l.size[1]//2),al);a=Image.alpha_composite(a,sh)
txt(a,'1 CREEK',480,W/2,380,WH,30);txt(a,'2 OCEANS',480,W/2,850,YE,30)
txt(a,'PACIFIC',250,560,2960,BL,24);txt(a,'ATLANTIC',250,1590,2960,OG,24)
a.convert('RGB').save('Short 06 thumbnail - 1 creek 2 oceans.jpg',quality=88)
