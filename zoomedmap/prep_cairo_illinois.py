import cv2,json,math,numpy as np
from base16 import g
def grade(a,s=1.4,gm=.92):
    f=a.astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*s;return (255*(f/255).clip(0,1)**gm).astype(np.uint8)
def up(a,k):o=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(o,(0,0),1.6);return cv2.addWeighted(o,1.5,b,-.5,0)
A=cv2.imread('a0.png');B=cv2.imread('b0.png')
cv2.imwrite('L_a.png',grade(cv2.convertScaleAbs(up(A,1.5),alpha=.86)));cv2.imwrite('L_b.png',grade(cv2.convertScaleAbs(up(B,1.25),alpha=.86)))
mer=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)));R_=180/20037508.342789
PXm=lambda x,y:((x*R_+145)*100,(mer(72)-y*R_)*100)
xc,yc=-9926359,4438828
BA=[*PXm(xc-10032,yc+10032),*PXm(xc+10032,yc-10032)];BB=[*PXm(xc-50160,yc+37620),*PXm(xc+50160,yc-37620)]
a=lambda P:[(xc-10032+x*16,yc+10032-y*16) for x,y in P];b=lambda P:[(xc-50160+x*80,yc+37620-y*80) for x,y in P]
def sm(P,step=60,n=11):
    P=np.array(P,float);t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,t[-1],int(t[-1]/step));q=np.c_[np.interp(u,t,P[:,0]),np.interp(u,t,P[:,1])];k=np.hanning(n+2)[1:-1];k/=k.sum();h=n//2;q=np.pad(q,((h,h),(0,0)),'reflect',reflect_type='odd');return np.c_[np.convolve(q[:,0],k,'valid'),np.convolve(q[:,1],k,'valid')]
m=lambda P:[PXm(*p) for p in P]
OH=b([(1254,222),(1180,175),(1080,115),(980,75),(900,75),(830,105),(770,155),(725,230),(690,275)])+a([(705,0),(645,90),(600,180),(578,290),(582,380),(612,450),(660,530),(730,605),(800,665),(870,728),(960,760)])
MI=b([(140,0),(165,22),(215,30),(218,110),(250,180),(300,250),(335,300),(330,370),(370,410),(430,445),(470,482),(505,450),(495,415),(445,385),(437,345),(470,312)])+a([(60,0),(110,130),(170,270),(260,350),(350,400),(420,460),(450,560),(455,680),(490,790),(560,850),(640,865),(720,820),(800,785),(880,768),(960,770)])
DN=a([(960,765),(1040,810),(1100,900),(1115,1000),(1100,1090),(1070,1180),(1045,1254)])+b([(690,670),(668,760),(690,830),(705,880),(660,930)])
LEV=[(492,428),(478,500),(476,560),(500,605),(560,638),(640,648),(694,642),(664,600),(612,540),(577,470),(556,420),(520,424),(492,428)]
TOWN=[(500,436),(489,500),(492,540),(512,585),(570,615),(630,634),(682,634),(650,594),(600,538),(568,470),(550,428)]
TIP=[(492,428),(478,520),(496,610),(560,650),(585,690),(600,735),(680,768),(775,766),(836,744),(775,700),(700,640),(640,580),(585,485),(556,420)]
RB=[(500,412),(540,412),(556,410),(625,400),(700,398)]
B1=[(835,612),(768,694)];B2=[(778,742),(795,848)]
CAR=[(930,628),(870,618),(835,613),(768,694),(776,725),(778,742),(795,852),(740,885),(680,920),(620,1010),(560,1100)]
FER=[(575,455),(655,455)];FE2=[(690,625),(790,650)]
json.dump(dict(BA=BA,BB=BB,OH=m(sm(OH)),MI=m(sm(MI)),DN=m(sm(DN)),LEV=m(sm(a(LEV),40,5)),TOWN=m(a(TOWN)),TIP=m(a(TIP)),RB=m(sm(a(RB),40,7)),B1=m(a(B1)),B2=m(a(B2)),CAR=m(sm(a(CAR),40,9))),open('geo16.json','w'))
v=cv2.resize(cv2.imread('L_a.png'),(1254,1254),interpolation=cv2.INTER_AREA);k=lambda P:np.int32((np.array(P)-BA[:2])/(BA[2]-BA[0])*1254)
G=json.load(open('geo16.json'))
for n,c in(('OH',(255,200,0)),('MI',(0,80,255)),('DN',(255,0,255)),('LEV',(255,255,255)),('TOWN',(0,255,255)),('TIP',(0,255,0)),('RB',(0,0,255)),('CAR',(0,0,0)),('B1',(0,0,255)),('B2',(0,0,255))):cv2.polylines(v,[k(G[n])],False,c,2)
cv2.imwrite('/tmp/g.jpg',v[200:1000,400:1200])
def st(h1,h2,off,n):
    p=g(h1)[:off,2:1252];q=g(h2)[:626,2:1252];cv2.imwrite(n+'.png',np.vstack([p,q]))
st('301d61b0','63e08c5b',211,'ph_br');st('983a24f6','eebeac77',313,'ph_clo');st('a073ffef','773ded01',313,'ph_hou')
cv2.imwrite('ph_com.png',g('9f93bf25')[4:684,2:1138]);cv2.imwrite('ph_sb.png',g('716cfa1e')[24:680,4:1186]);cv2.imwrite('ph_fl.png',g('b09e38ec')[4:640,2:1186])
