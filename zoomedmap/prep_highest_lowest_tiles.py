import cv2,glob,numpy as np
D='/tmp/claude-tool-results/*/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h)[:627,:1254] for h in r]) for r in R])
if __name__=='__main__':
    E=VS([['e37951bb','f7e25f94'],['1f392479','7352bafe']]).astype(np.float32);Z=E[...,2]*256+E[...,1]+E[...,0]/256-32768
    A=VS([['5fe3bfdb','300ce14b','26c4467d','2ac58947'],['8f2cc22f','d3e6f36b','aa2febd6','0b40eee9'],['3f590b9e','07b5cc8b','21e8a2dd','9f55dd81'],['0874631d','8ebef663','e5b1e1dc','afbff1cb']])
    np.save('z0.npy',Z);cv2.imwrite('a0.png',A);i=np.unravel_index(Z.argmax(),Z.shape);j=np.unravel_index(Z.argmin(),Z.shape);print(Z.shape,A.shape,'max',Z.max(),i,'min',Z.min(),j)
    import math;X=lambda lo:(lo+180)/360*262144-44382;Y=lambda la:(1-math.log(math.tan(math.pi/4+math.radians(la)/2))/math.pi)/2*262144-101943;print('whitney',X(-118.2923),Y(36.5786),'badwater',X(-116.8258),Y(36.2461))
