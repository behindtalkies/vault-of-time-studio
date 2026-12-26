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

r=cv2.imread('../v10/raft.0.png');q=r.shape[1]/1024
o=np.zeros((H,W,3),np.float32)
# ocean with the raft fills the lower part, black space with stars and the real station above
yh=1500;crop=r[int(150*q):int(1536*q),int(80*q):int(944*q)];cw=cv2.resize(crop,(W,int(crop.shape[0]*W/crop.shape[1])),interpolation=cv2.INTER_LANCZOS4)[:H-yh].astype(np.float32);cw=(cw-60)*1.18+62;o[yh:yh+cw.shape[0]]=cw
if yh+cw.shape[0]<H:o[yh+cw.shape[0]:]=cw[-1].mean(0)
y=np.arange(yh)[:,None,None]/yh;o[:yh]=np.float32([60,26,8])*y**2+np.float32([255,190,110])*y**14*.9
g=np.random.default_rng(4);o=o.clip(0,255).astype(np.uint8)
for _ in range(240):
    X,Y=int(g.uniform(0,W)),int(g.uniform(0,1300));v=int(g.uniform(110,255));cv2.circle(o,(X,Y),int(g.integers(2,6)),(v,v,v),-1,cv2.LINE_AA)
gl=np.zeros((H,W),np.float32);gl[yh-6:yh+6]=1;gl=cv2.GaussianBlur(cv2.resize(gl,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),9);gl=cv2.resize(gl,(W,H))[...,None];o=(o+gl*np.float32([255,210,140])*3).clip(0,255).astype(np.uint8)
a=Image.fromarray(cv2.cvtColor(o,cv2.COLOR_BGR2RGB)).convert('RGBA')
s=cv2.imread('../v10/iss_cut.png',-1);ws=1560;s=cv2.resize(s,(ws,int(s.shape[0]*ws/s.shape[1])),interpolation=cv2.INTER_AREA);S=Image.fromarray(cv2.cvtColor(s,cv2.COLOR_BGRA2RGBA)).rotate(-9,expand=True,resample=Image.BICUBIC);a.alpha_composite(S,(int(W/2-S.width/2),980))
txt(a,'NEAREST',430,W/2,330,WH,28);txt(a,'HUMANS: UP',430,W/2,800,YE,30)
print(cw.shape)
a.convert('RGB').save('Short 10 thumbnail - Nearest humans up.jpg',quality=90);a.convert('RGB').resize((540,960)).save('t.png')
