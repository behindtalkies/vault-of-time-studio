import cv2,glob,numpy as np
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h) for h in r]) for r in R])
if __name__=='__main__':
    A=VS([['59828820','88167800'],['72021909','dc4ec9b7'],['645a5c94','0f99bd9b'],['c3d534a1','2c4b2ac8']]);B=VS([['f35fdf3f','a42acb4c'],['c18a7e6f','ea7a13e9'],['df1f99bd','83780715']])
    cv2.imwrite('a0.png',A);cv2.imwrite('b0.png',B);print(A.shape,B.shape)
    cv2.imwrite('/tmp/a.jpg',cv2.resize(A,(1254,1254),interpolation=cv2.INTER_AREA));cv2.imwrite('/tmp/b.jpg',cv2.resize(B,(1254,940),interpolation=cv2.INTER_AREA))
