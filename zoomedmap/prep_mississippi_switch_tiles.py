import cv2,glob,numpy as np
D='/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h) for h in r]) for r in R])
if __name__=='__main__':
    A=VS([['2f14625e','a4b90ab7','082a47ea'],['e8f14638','f27c10b2','498bbae8'],['d8f128ca','a6f7f862','4569bd3e'],['cf019bcf','40105756','960af729'],['70f59448','bce0834d','cd56cfb6']]);C=VS([['00e0f59f','5c499240'],['a6400d64','5a5d765a'],['6fd89d79','5c24fef1']])
    cv2.imwrite('a0.png',A);cv2.imwrite('c0.png',C);print(A.shape,C.shape)
