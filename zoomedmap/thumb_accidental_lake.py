src=open('/home/claude/thumb21/t21.py').read();exec(src[:src.index("import cairocffi as C,math as M")])
import os;os.chdir('/home/claude/thumb25')
o=cv2.imread('map.png').astype(np.float32);k=np.clip(1-(np.arange(H)-1100)/600,0,1)[:,None,None];k=k*k*(3-2*k);o=o*(1-.5*k);o=((o-118)*1.12+122).clip(0,255);hsv=cv2.cvtColor(o.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);hsv[...,1]=np.clip(hsv[...,1]*1.35,0,255);a=Image.fromarray(cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB)).convert('RGBA')
txt(a,'THIS LAKE WAS',340,W/2,390,WH,38);txt(a,'AN ACCIDENT',430,W/2,860,(255,217,40),38)
def tag(im,t,x,y,col,size=210):
    f=ImageFont.truetype(F,size);l,u,r,b=f.getbbox(t);w,h=r-l+130,b-u+100;q=Image.new('RGBA',(w+24,h+24),(0,0,0,0));d=ImageDraw.Draw(q);d.rounded_rectangle((0,0,w+23,h+23),60,fill=(255,255,255,255));d.rounded_rectangle((12,12,w+11,h+11),50,fill=col+(255,));d.text((12+65-l,12+50-u),t,font=f,fill=(255,255,255));im.alpha_composite(q,(int(x-w/2),int(y-h/2)))
tag(a,'CALIFORNIA',1000,2560,(190,30,36))
a.convert('RGB').save('Short 25 thumbnail - Accidental lake.jpg',quality=90);a.convert('RGB').resize((468,832)).save('t.png')
