src=open('/home/claude/thumb21/t21.py').read();exec(src[:src.index("import cairocffi as C,math as M")])
p=cv2.imread('/home/claude/v23/ph_tower.png');h,w=p.shape[:2];x0,cw=236,880;k=W/cw;q=cv2.resize(p[:,x0:x0+cw],(W,int(h*k)),interpolation=cv2.INTER_LANCZOS4);q=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),3),-.45,0);y0=1330;o=np.zeros((H,W,3),np.float32)
sky=np.linspace(0,1,y0+260)[:,None,None];o[:y0+260]=np.float32([112,62,22])*(1-sky)+np.float32([214,190,160])*sky
n=q.shape[0];f=np.clip(np.arange(n)/260.,0,1)[:,None,None];f=f*f*(3-2*f);o[y0:y0+n]=o[y0:y0+n]*(1-f)+q*f if y0+n<=H else (o[y0:]*(1-f[:H-y0])+q[:H-y0]*f[:H-y0])
if y0+n<H:e=cv2.GaussianBlur(q[-60:],(0,0),40)[-1:];o[y0+n:]=e;s_=slice(y0+n-160,y0+n+160);o[s_]=cv2.GaussianBlur(o[s_].astype(np.float32),(0,0),40)
g=np.clip((np.arange(H)-3250)/500,0,1)[:,None,None];o=o*(1-.65*g);hsv=cv2.cvtColor(o.clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);hsv[...,1]=np.clip(hsv[...,1]*1.35,0,255);a=Image.fromarray(cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2RGB)).convert('RGBA')
txt(a,'1 TOWN',620,W/2,430,WH,40);txt(a,'1 BUILDING',470,W/2,1060,(255,217,40),38)
a.convert('RGB').save('Short 23 thumbnail - 1 town 1 building.jpg',quality=90);a.convert('RGB').resize((468,832)).save('t.png')
