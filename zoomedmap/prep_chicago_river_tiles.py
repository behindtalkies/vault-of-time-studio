import cv2,glob,numpy as np
D='/tmp/claude-tool-results/2a188a4c-e5f5-5f4c-81bc-c605ae82d523/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h) for h in r]) for r in R])
C=VS([['ac50f106','afe2975b'],['6ec07544','5caf47eb'],['d0dae4ff','370bb8c3'],['ee413dc1','ccdbf006']])
M=VS([['405beff3','9b5d27ea'],['e1cc8adf','9580e223'],['762f6270','28aa289b']])
if __name__=='__main__':
    cv2.imwrite('c0.png',C);cv2.imwrite('m0.png',M)
    cv2.imwrite('/tmp/c.jpg',cv2.resize(C,(1400,1400),interpolation=cv2.INTER_AREA));cv2.imwrite('/tmp/m.jpg',cv2.resize(M,(1536,1152),interpolation=cv2.INTER_AREA))
    P=[('elev',['29552453','a5cadce7'],0),]
    H=300;cv2.imwrite('/tmp/p.jpg',np.vstack([np.hstack([cv2.resize(g(h),(600,300)) for h in r]) for r in (['29552453','a5cadce7','b41d929e'],['8107b20b','cdce3a08','8228f2bd'],['5efa2125','4cfe3053','90921aa5'],['2e247366','f9fc0fd5','c2aa3b4e'])]))
