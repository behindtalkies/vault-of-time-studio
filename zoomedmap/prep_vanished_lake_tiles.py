import cv2,glob,numpy as np
D='/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h)[:627,:1254] for h in r]) for r in R])
if __name__=='__main__':
    A=VS([['ae1070f8','4025aa67','0ef042cd'],['c8bac9bb','cef1c78d','f02fc4f4'],['be4bae15','191eec2c','89cdf620'],['bb994b80','4d15fefe','7d06aa43']])
    R=VS([['5454b278','c2e5952d'],['63eeca98','3dca02e6'],['343305c0','c6f12e4b'],['b9fa5a21','eb74fcb4']]);cv2.imwrite('a0.png',A);cv2.imwrite('r0.png',R);print(A.shape,R.shape)
    # lake mask: brown grey water, flood from the middle
    s=cv2.GaussianBlur(A,(0,0),3).astype(int);b,gg,r=s[...,0],s[...,1],s[...,2]
    w=((gg-r<4)&(r-b<42)&(gg<175)).astype(np.uint8);w[:,:1254+60]=0;w[:627,:]=0;w[:627+30,1254+640:1254+760]*=1
    w=cv2.morphologyEx(w,cv2.MORPH_OPEN,np.ones((11,11)));n,l=cv2.connectedComponents(w);L=(l==l[1000,1254+600]).astype(np.uint8);L=cv2.morphologyEx(L,cv2.MORPH_CLOSE,np.ones((41,41)));print('lake acres',L.sum()*(2.0687**2)/4046.86)
    cv2.imwrite('lake0.png',L*255);v=A.copy();v[L>0]=v[L>0]//2+np.uint8([110,40,0]);cv2.imwrite('/tmp/m.jpg',cv2.resize(v,(1254,836),interpolation=cv2.INTER_AREA))
