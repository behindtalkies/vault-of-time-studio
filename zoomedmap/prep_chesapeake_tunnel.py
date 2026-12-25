import cv2,numpy as np,glob
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/';g=lambda s:cv2.imread(glob.glob(D+'*'+s+'*')[0])
a=np.vstack([g('wawsy1'),g('zv1wtc')[512:]]);assert a.shape==(1024,1536,3)
ext=a[1023:763:-1].astype(np.float32)*np.linspace(1,.45,260)[:,None,None];a=np.vstack([a,ext.astype(np.uint8)]);H=a.shape[0]
def pm(ps,f):
    m=np.zeros((H,1536),np.uint8);[cv2.fillPoly(m,[np.int32(p)],255) for p in ps];return cv2.GaussianBlur(m,(0,0),f) if f else m
top=[(0,466),(30,452),(70,452),(110,470),(170,512),(240,556),(330,600),(430,632),(540,650),(680,654),(850,654),(960,650),(1080,632),(1190,602),(1290,560),(1370,516),(1430,476),(1470,456),(1505,450),(1536,462)]
bot=[(1536,486),(1500,492),(1460,525),(1400,585),(1310,642),(1210,685),(1100,715),(980,734),(850,740),(680,740),(550,734),(430,716),(320,686),(225,645),(130,588),(70,526),(35,494),(0,486)]
band=pm([top+bot],0);band=cv2.dilate(band,np.ones((7,7),np.uint8))
# ground with no tunnel: soil from below slides up over the band
soil=np.vstack([a[118:],a[-118:][::-1]]);m=cv2.GaussianBlur(band,(0,0),3.5).astype(np.float32)[...,None]/255
b0=(a*(1-m)+soil*.92*m).astype(np.uint8)
# islands and bridge ends lifted out, open water put back
P1=[(0,402),(76,402),(95,368),(150,352),(205,354),(255,380),(292,402),(300,432),(240,446),(160,446),(100,436),(70,455),(0,452)];P2=[(1536-x,y) for x,y in P1]
for P,sx in((P1,330),(P2,1536-330-330)):
    x0,x1=(0,330) if P is P1 else (1206,1536);ms=pm([[(x,y+(4 if y>400 else -8)) for x,y in P]],0);ms=cv2.dilate(ms,np.ones((9,9),np.uint8));ms=cv2.GaussianBlur(ms,(0,0),4)[:, x0:x1].astype(np.float32)[...,None]/255
    src=b0[:, sx:sx+330];src=src[:,::-1] if False else src
    b0[:,x0:x1]=(b0[:,x0:x1]*(1-ms)+src*ms).astype(np.uint8)
def cut(P):
    pm0=pm([P],0);gc=np.where(pm0>0,cv2.GC_PR_FGD,cv2.GC_BGD).astype(np.uint8);er=cv2.erode(pm0,np.ones((29,29),np.uint8));gc[er>0]=cv2.GC_FGD
    gc[(cv2.cvtColor(a,cv2.COLOR_BGR2HSV)[...,1]>120)&(np.mgrid[0:H,0:1536][0]<400)]=cv2.GC_BGD
    cv2.grabCut(a,gc,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);m=np.where((gc==1)|(gc==3),255,0).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(m);k=1+np.argmax(st[1:,4]);m=np.where((l==k),255,0).astype(np.uint8);m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8)),(0,0),1.1)
    return np.dstack([(a*(m[...,None]/255.)).astype(np.uint8),m])
cv2.imwrite('xs0.png',b0);cv2.imwrite('xs1.png',a);cv2.imwrite('xsi1.png',cut(P1)[:470,:310]);cv2.imwrite('xsi2.png',cut(P2)[:470,1226:]);cv2.imwrite('xsband.png',cv2.GaussianBlur(band,(0,0),2))
cv2.imwrite('xsv.jpg',cv2.resize(np.vstack([b0,a]),None,fx=.6,fy=.6))
