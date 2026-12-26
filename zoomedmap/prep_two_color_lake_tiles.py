import cv2,glob,numpy as np
D='/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h)[:627,:1254] for h in r]) for r in R])
if __name__=='__main__':
    B=VS([['a9da142e','203cd334','fd6e26d0'],['b22ee121','3d0009c7','88237a09'],['735d6056','c4d4d67b','25297240'],['9102d29e','dee49ad8','379ffada'],['3e7fe45c','95f24d66','be3686d0']]);cv2.imwrite('b0.png',B);print(B.shape)
    o=cv2.resize(B[:,900:2900],(1000,1568),interpolation=cv2.INTER_AREA)
    for i in range(0,1000,100):cv2.putText(o,str(900+i*2),(i,12),0,.4,(0,0,255),1);cv2.line(o,(i,0),(i,1568),(0,0,0),1)
    for i in range(0,1568,100):cv2.putText(o,str(i*2),(0,i+12),0,.4,(0,0,255),1);cv2.line(o,(0,i),(1000,i),(0,0,0),1)
    cv2.imwrite('/tmp/b.jpg',o)
