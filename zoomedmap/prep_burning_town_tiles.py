import cv2,glob,math,numpy as np
D='/home/claude/caps/mcp-claude-in-chrome-blob-'
g=lambda h:cv2.imread(glob.glob(D+'*-'+h+'.png')[0])
VS=lambda R:np.vstack([np.hstack([g(h)[:627,:1254] for h in r]) for r in R])
MOD=lambda:VS([['3bc29e68','f8e8c87e'],['26c0fefb','cfaa01a9'],['842f4506','5291d86d'],['d847b321','d248da44']])
