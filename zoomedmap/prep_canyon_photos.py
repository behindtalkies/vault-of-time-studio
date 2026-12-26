import cv2,glob,numpy as np
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/';g=lambda s:cv2.imread(glob.glob(D+'*'+s+'.png')[0])
def two(a,b):A,B=g(a),g(b);o=np.zeros((768+B.shape[0]-0,1536,3),np.uint8);o[768:]=B;o[:768]=A;return o
P=dict(p28=(two('87857f17','d652d73f'),(80,158,1488,1136)),p29=(two('0f07e090','063465f0'),(68,98,1488,1118)),pnow=(two('5744570d','008616b5'),(48,64,1462,1066)),pfer=(two('26d51f27','c7eea420'),(6,6,1530,1160)))
for n,(i,(x0,y0,x1,y1)) in P.items():
    c=i[y0:y1,x0:x1]
    if n=='pnow':c=cv2.LUT(c,(255*(np.arange(256)/255)**.72).astype(np.uint8))
    else:
        q=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;q=np.clip((q-.03)*1.03,0,1);lo,hi=np.float32([18,24,30]),np.float32([214,234,246]);c=(lo+(hi-lo)*q[...,None]).astype(np.uint8)      # warm print tone
    cv2.imwrite(n+'.png',c);print(n,c.shape)
# the 1928 view from above: asphalt becomes a dirt road
i=cv2.imread('L_old.png');ox,oy=735-400,1639-330;m=np.zeros(i.shape[:2],np.uint8)
for L in([(-200,432),(0,418),(50,406),(105,366),(168,312),(232,290),(286,293)],[(232,284),(246,256),(292,244),(306,262),(286,276)],[(136,0),(108,70),(88,140),(82,240),(88,330),(108,366)],[(150,-140),(136,0)],[(500,404),(545,440),(610,466),(700,476),(800,484),(1000,492)],[(520,380),(530,412)]):cv2.polylines(m,[np.int32(L)+[ox,oy]],False,255,24)
f=i.astype(np.float32);h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV);y=f.mean(2);loc=cv2.blur(y,(61,61));dark=np.clip((loc*.99-y)/22,0,1);w=cv2.GaussianBlur((m/255.*dark).astype(np.float32),(0,0),2.2);w=np.clip(w*1.5,0,1)[...,None]
s=np.float32([148,172,196])*(.86+.14*(y/np.maximum(loc,1)))[...,None];o=f*(1-w)+s*w;cv2.imwrite('L_old.png',o.clip(0,255).astype(np.uint8));cv2.imwrite('/tmp/b.jpg',o[oy:oy+660,ox:ox+800])
