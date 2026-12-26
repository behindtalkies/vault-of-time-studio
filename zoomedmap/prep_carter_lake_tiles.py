import cv2,glob,numpy as np
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h) for h in r]) for r in R])
if __name__=='__main__':
    A=VS([['3c498b6a','7c21ae39'],['939112a9','1a06040d'],['a6dbca0c','8c3d6179'],['b368107a','e4fb5795']]);B=VS([['3187fdab','ac407901'],['923116a3','748131e6'],['8f5bd195','b4836fab']])
    cv2.imwrite('a0.png',A);cv2.imwrite('b0.png',B);print(A.shape,B.shape)
