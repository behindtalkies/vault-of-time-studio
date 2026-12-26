src=open('/home/claude/thumb21/t21.py').read();exec(src[:src.index("import cairocffi as C,math as M")])
o=cv2.imread('map.png').astype(np.float32);k=np.clip(1-(np.arange(H)-1200)/700,0,1)[:,None,None];k=k*k*(3-2*k);o=o*(1-.5*k);o=((o-118)*1.10+126).clip(0,255);hsv=cv2.cvtColor(o.astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);hsv[...,1]=np.clip(hsv[...,1]*1.22,0,255);a=Image.fromarray(cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB)).convert('RGBA')
txt(a,'4 CROSSINGS',430,W/2,400,WH,38);txt(a,'EVERY DAY',480,W/2,920,(255,217,40),38)
def tag(im,t,x,y,col,size=230):
    f=ImageFont.truetype(F,size);l,u,r,b=f.getbbox(t);w,h=r-l+130,b-u+100;q=Image.new('RGBA',(w+24,h+24),(0,0,0,0));d=ImageDraw.Draw(q);d.rounded_rectangle((0,0,w+23,h+23),60,fill=(255,255,255,255));d.rounded_rectangle((12,12,w+11,h+11),50,fill=col+(255,));d.text((12+65-l,12+50-u),t,font=f,fill=(255,255,255));im.alpha_composite(q,(int(x-w/2),int(y-h/2)))
tag(a,'CANADA',1650,1390,(190,30,36));tag(a,'USA',1010,2860,(20,70,150))
a.convert('RGB').save('Short 24 thumbnail - 4 crossings every day.jpg',quality=90);a.convert('RGB').resize((468,832)).save('t.png')
