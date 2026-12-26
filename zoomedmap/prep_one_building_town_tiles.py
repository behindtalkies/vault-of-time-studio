import cv2,glob,math,numpy as np
D='/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h)[:627,:1254] for h in r]) for r in R])
Xz=lambda z:lambda lo:(lo+180)/360*256*2**z
Yz=lambda z:lambda la:(1-math.log(math.tan(math.pi/4+math.radians(la)/2))/math.pi)/2*256*2**z
P12=lambda la,lo:(Xz(12)(lo)-90338,Yz(12)(la)-299358)
if __name__=='__main__':
    E=VS([['d18d9534'],['b02b2416']]).astype(np.float32);np.save('z0.npy',E[...,2]*256+E[...,1]+E[...,0]/256-32768)
    A=VS([['5fb5c1c7','d59d21fc'],['c756c456','c897b254'],['acdeca39','c6c04cf8'],['e9bb3728','a0dc8baa']]);cv2.imwrite('a0.png',A);C=VS([['cb22317f'],['d3093903']]);cv2.imwrite('c0.png',C);print(A.shape,C.shape)
