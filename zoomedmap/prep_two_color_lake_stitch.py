from base19 import *
P=lambda h:g(h)[:868,:1400]
R=[['fed11020','47d823cc'],['ea887e32','8c05b755'],['4c0581a7','00b59871']]
o=np.vstack([np.hstack([P(a),P(b)]) for a,b in R]);print(o.shape);cv2.imwrite('nasa0.png',o)
S=np.vstack([np.hstack([g(h)[:627,:1254] for h in r]) for r in [['f650dd23','1d620897'],['e77f0929','c93ddefa'],['df8a36e3','4efd38c8']]]);cv2.imwrite('s0.png',S);print(S.shape)
def grid(i,x0,y0,w,h,W_,st):
    k=W_/w;o=cv2.resize(i[y0:y0+h,x0:x0+w],(W_,int(h*k)),interpolation=cv2.INTER_AREA)
    for x in range((x0//st+1)*st,x0+w,st):cv2.line(o,(int((x-x0)*k),0),(int((x-x0)*k),o.shape[0]),(0,0,0),1);cv2.putText(o,str(x),(int((x-x0)*k)+2,12),0,.42,(0,0,255),1)
    for y in range((y0//st+1)*st,y0+h,st):cv2.line(o,(0,int((y-y0)*k)),(W_,int((y-y0)*k)),(0,0,0),1);cv2.putText(o,str(y),(2,int((y-y0)*k)-2),0,.42,(0,0,255),1)
    return o
B=cv2.imread('b0.png');cv2.imwrite('/tmp/b.jpg',grid(B,900,300,2300,2700,1100,200))
M=cv2.getRotationMatrix2D((1500,1150),180-33.2,1.0);r=cv2.warpAffine(o,M,(2800,2604));cv2.imwrite('/tmp/n.jpg',cv2.resize(r,(900,837),interpolation=cv2.INTER_AREA));cv2.imwrite('/tmp/s.jpg',grid(S,0,0,2508,1881,1250,200))
