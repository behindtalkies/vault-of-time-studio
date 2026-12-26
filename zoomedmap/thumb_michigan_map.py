import os;os.chdir('/home/claude/v12')
src=open('r12.py').read().replace('W,H,FPS,DUR=1080,1920','W,H,FPS,DUR=2160,3840');exec(src[:src.index("if __name__=='__main__'")])
CY=H*.68
v=K((0,-86.75,45.55,9.3),(1,-86.75,45.55,9.3))(0);f=base(v);f=cv2.convertScaleAbs(f,alpha=1.12,beta=4);f[...,3]=255;f=np.ascontiguousarray(f);c=ctx(f);f,c=tilt(f,c,.5,0)
fillT(c,GE['WI'][:1],v,(60,200,150),.42);edgeT(c,GE['WI'][:1],v,WH,9,.9)
slab(c,GE['LP'][:3],v,70,(60,160,255),1);slab(c,GE['UPA'][:2],v,150,(255,70,50),1,.42);B=[tm(*v(*p)) for p in GE['BD']];line(c,B,(255,225,40),34)
c._s.flush();cv2.imwrite('../thumb12/map.png',f[...,:3])
g=lambda lo,la:tm(*v(*px(lo,la)))
json.dump(dict(up=g(-87.3,46.35),wi=g(-89.7,44.4),lp=g(-84.7,43.6)),open('../thumb12/p.json','w'))
