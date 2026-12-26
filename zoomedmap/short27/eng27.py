import ctypes,numpy as np,cv2,math
_K=ctypes.CDLL('/home/claude/v27/cut.so');_fp=ctypes.POINTER(ctypes.c_float);_up=ctypes.POINTER(ctypes.c_ubyte);fa=lambda a:np.ascontiguousarray(a,np.float32);fq=lambda a:a.ctypes.data_as(_fp);uq=lambda a:a.ctypes.data_as(_up)
_F=ctypes.c_float;_kp=[]
SX,SY=-9256338.89-0,5203829.72                     # shaft
Zs=1.35177
def _tx(k,n,cx,cy,r):
    a=cv2.imread('/home/claude/v27/'+n+'.png');P=[np.ascontiguousarray(a)]
    h,w=a.shape[:2]
    for l in(1,2,3):P.append(np.ascontiguousarray(cv2.resize(a,(w>>l,h>>l),interpolation=cv2.INTER_AREA)))
    _kp.append(P);_K.settex(k,*[uq(p) for p in P],w,h,_F(cx),_F(cy),_F(r))
_tx(0,'t12',-9256215-SX,-(5204218-SY),12);_tx(1,'t3',-900,0,3);_tx(2,'t1',0,0,1)
SH=(-120.,60.)                                      # where the roads start on the map (salt pile next to Sanders St)
def mask():
    m=np.zeros((1200,1200),np.uint8);P=1.302*np.array([(500,-150),(560,500),(250,980),(-350,1500),(-950,1900),(-1500,1750),(-1750,1150),(-2350,900),(-2500,200),(-2050,-300),(-1950,-1000),(-1500,-1450),(-850,-1350),(-600,-850),(-100,-700),(250,-480)],float)
    cv2.fillPoly(m,[np.int32((P+[3800,2900])/5)],255);return m,cv2.contourArea(np.float32(P))/Zs**2/4046.86
MK_,AC=mask();_K.setmask(uq(MK_),1200,_F(-3800),_F(-2900),_F(5));_kp.append(MK_)
def cam(look,dist,yaw,pitch,f=1500.,lz=0.):         # look (x,y down the map), camera dist away
    y,p=math.radians(yaw),math.radians(pitch);return (look[0]-dist*math.cos(p)*math.cos(y),look[1]-dist*math.cos(p)*math.sin(y),lz*Zs+dist*math.sin(p),y,p,f)
def city(C,box=(0,0,0,0),depth=0.,glass=0.,grow=0.,salt=1.,lit=1.,t=0.,W=1080,H=1920,at=SH,sec=0):
    o=np.empty((H,W,4),np.uint8);k=W/1080;C=(*C[:5],C[5]*k);_K.city(fq(fa(C)),fq(fa([*box,depth,glass,grow,*at,salt,lit,t,sec])),uq(o),None,W,H);return o
def prj(C,x,y,z=0.,W=1080,H=1920):                  # z in real metres above ground
    cy,sy,cp,sp=math.cos(C[3]),math.sin(C[3]),math.cos(C[4]),math.sin(C[4]);a,b,c=x-C[0],y-C[1],z*Zs-C[2];fw=a*cy+b*sy;r=-a*sy+b*cy;d=fw*cp-c*sp;u=fw*sp+c*cp
    return (W/2+r/d*C[5],H*.46-u/d*C[5],d) if d>1 else None
def prm(C,x,y,z):
    cy,sy,cp,sp=math.cos(C[3]),math.sin(C[3]),math.cos(C[4]),math.sin(C[4]);a,b,c=x-C[0],y-C[1],z-C[2];fw=a*cy+b*sy;r=-a*sy+b*cy;d=fw*cp-c*sp;u=fw*sp+c*cp
    return (540+r/d*C[5],1920*.46-u/d*C[5],d) if d>.1 else None
S0,RM,HT=38.,18.,6.7
def mine(C,L,P=[],hole=(0,0,0),amb=.05,sh=1.,W=1080,H=1920,ht=HT,day=0,tx=0):
    o=np.empty((H,W,4),np.uint8);k=W/1080;C=(*C[:5],C[5]*k);L=fa(L).reshape(-1,8);p=fa(P).reshape(-1,14) if len(P) else np.zeros((1,14),np.float32)
    if len(P):r=np.where(p[:,0]==0,np.hypot(p[:,4],p[:,5]),np.maximum(p[:,4],p[:,5]));bb=[*(p[:,1]-r).tolist()[:0]];bb=[(p[:,1]-r).min(),(p[:,2]-r).min(),(p[:,3]-np.maximum(p[:,6],p[:,4]*(p[:,0]>0))).min()-3,(p[:,1]+r).max(),(p[:,2]+r).max(),(p[:,3]+np.maximum(p[:,6],np.maximum(p[:,4],p[:,5])*(p[:,0]>0))).max()]
    else:bb=[0]*6
    _K.mine(fq(fa(C)),fq(L),len(L),fq(p),len(P),fq(fa(bb)),fq(fa([S0,RM,ht,*hole,amb,sh,day,tx])),uq(o),W,H);return o
def B(x,y,z,hx,hy,hz,col,yaw=0,e=0):return [0,x,y,z,hx,hy,hz,*[q/255 for q in col],math.cos(yaw),math.sin(yaw),e,0]
def WHL(x,y,z,r,h,col=(28,28,32),yaw=0):return [2,x,y,z,r,h,r,*[q/255 for q in col],math.cos(yaw),math.sin(yaw),0,0]
def SPH(x,y,z,r,col,e=0):return [1,x,y,z,r,r,r,*[q/255 for q in col],1,0,e,0]
def PST(x,y,z,r,h,col):return [3,x,y,z,r,h,h,*[q/255 for q in col],1,0,0,0]
def truck(x,y,yaw,ex=0.,up=0.,parts=None):          # yellow mine dump truck; ex = how far apart
    Y,K,G=(246,176,20),(44,46,54),(120,124,134);c,s=math.cos(yaw),math.sin(yaw);o=[]
    D=[('b',0,(-.2,0,1.05,3.7,.55,.22,K)),('b',1,(2.75,0,2.15,1.0,1.25,.95,Y)),('b',1,(3.05,0,2.55,.74,1.28,.42,(60,90,110))),('b',2,(3.95,0,1.55,.5,1.2,.5,Y)),('b',3,(-1.15,0,1.75,2.55,1.5,.16,Y)),('b',3,(-1.15,1.45,2.45,2.55,.10,.62,Y)),('b',3,(-1.15,-1.45,2.45,2.55,.10,.62,Y)),('b',3,(1.35,0,2.6,.10,1.5,.85,Y)),
       ('w',4,(2.75,1.35,.85,.85,.34)),('w',5,(2.75,-1.35,.85,.85,.34)),('w',6,(-1.0,1.35,.85,.85,.38)),('w',7,(-1.0,-1.35,.85,.85,.38)),('w',8,(-2.9,1.35,.85,.85,.38)),('w',9,(-2.9,-1.35,.85,.85,.38)),('l',2,(4.46,.8,1.6)),('l',2,(4.46,-.8,1.6))]
    OF={0:(0,0,0),1:(1.6,0,1.9),2:(2.6,0,.2),3:(-1.2,0,2.6),4:(1.2,2.2,0),5:(1.2,-2.2,0),6:(-.2,2.6,0),7:(-.2,-2.6,0),8:(-1.6,2.2,0),9:(-1.6,-2.2,0)}
    for k,g,q in D:
        a=OF[g];e=ex if not isinstance(ex,dict) else ex.get(g,0);X,Y_,Z_=q[0]+a[0]*e,q[1]+a[1]*e,q[2]+a[2]*e+(up.get(g,0) if isinstance(up,dict) else up);wx,wy=x+X*c-Y_*s,y+X*s+Y_*c
        if parts is not None and g not in parts:continue
        if k=='b':o.append(B(wx,wy,Z_,q[3],q[4],q[5],q[6],yaw))
        elif k=='w':o+=[WHL(wx,wy,Z_,q[3],q[4],(34,34,38),yaw),WHL(wx,wy,Z_,q[3]*.5,q[4]+.03,(190,150,40),yaw)]
        else:o.append(B(wx,wy,Z_,.06,.2,.14,(255,244,200),yaw,1))
    return o
def person(x,y,col=(240,110,30),s=1.):
    return [PST(x-.13*s,y,.42*s,.12*s,.42*s,(40,50,80)),PST(x+.13*s,y,.42*s,.12*s,.42*s,(40,50,80)),PST(x,y,1.15*s,.25*s,.34*s,col),PST(x-.32*s,y,1.12*s,.085*s,.33*s,col),PST(x+.32*s,y,1.12*s,.085*s,.33*s,col),SPH(x,y,1.62*s,.15*s,(196,150,120)),SPH(x,y,1.70*s,.17*s,(250,210,40))]
