src=open('/home/claude/v33/maps33.py').read();src=src[:src.index("mk('world.png'")];exec(src)
E2_=E2
mk('/home/claude/v37/wide.png',-178,-20,78,-35,18,E0,60)
S=8192/360.;x=(np.arange(5016)/2.+475)/8192*360-180;y=(np.arange(2508)/2.+2161)/8192;la=np.degrees(np.arctan(np.sinh(np.pi*(1-2*y))));X,Y=np.meshgrid(x,la)
u,v=((X+180)*60-.5).astype(np.float32),((90-Y)*60-.5).astype(np.float32);u0,v0=int(u.min())-2,int(v.min())-2;c=np.asarray(E0[v0:int(v.max())+4,u0:int(u.max())+4]);m=cv2.remap(c,u-u0,v-v0,cv2.INTER_CUBIC)
f=(m.astype(np.float32)/255)**.76*255*1.12;g=f.mean(2,keepdims=True);f=g+(f-g)*1.15;Z=np.load('/home/claude/v38/usZ.npy');Z=np.maximum(Z,0);Z=cv2.GaussianBlur(Z,(0,0),.7);np.save('/home/claude/v38/Z.npy',Z.astype(np.float32))
B=cv2.resize(Z,(5016,2508),interpolation=cv2.INTER_CUBIC);gx,gy=cv2.Sobel(B,5,1,0)/8,cv2.Sobel(B,5,0,1)/8;l=np.clip(1+(gx*.7+gy*.6)/190,.45,1.6)[...,None];sn=np.clip((B-1900)/900,0,1)[...,None]
f=f*(1-sn)+np.float32([250,244,238])*sn;f=f*l;cv2.imwrite('/home/claude/v38/T.png',f.clip(0,255).astype(np.uint8));print(Z.shape,Z.max())
