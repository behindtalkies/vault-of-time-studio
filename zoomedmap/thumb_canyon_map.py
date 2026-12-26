src=open('r11.py').read();src=src.replace('./libray.so','./libray2.so');exec(src[:src.index("if __name__=='__main__'")])
C0=MX(-111.84,36.40);v=orb(0,0,1,((*C0,1700.),143000.,-9.,50.),((*C0,1700.),143000.,-9.,50.))
w,h=2160,3840;o=np.zeros((h,w,4),np.uint8);p=lambda a:a.ctypes.data_as(_p);cy=H*.60*2
LIB.render(p(o),None,w,h,0,h,p(v.e),p(v.R),p(v.U),p(v.F),_d(v.f*2.0),_d(cy),_f(EX*1.35),_f(420000.),p(np.float32([150,110,70,92,46,14])))
EX*=1.35
def pr(x,y):
    q=np.float64([x,y,hgt(x,y)*EX+150])-v.e;d=q@v.F;return w/2+v.f*2*(q@v.R)/d,cy-v.f*2*(q@v.U)/d
P=[pr(*MX(*q)) for q in GE['route']];cv2.imwrite('../thumb11/map.png',o[...,:3]);json.dump(dict(P=P,S=pr(*S3),N=pr(*N3)),open('../thumb11/p.json','w'));print(min(q[0] for q in P),max(q[0] for q in P),min(q[1] for q in P),max(q[1] for q in P))
