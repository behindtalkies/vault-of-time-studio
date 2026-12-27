import sys;sys.path.insert(0,'/home/claude/s40');from st import *
O=[]
O.append(st([['b1f79cc0','9bf3f7a0'],['aad72ae6','0c558721'],['b3f69366','98cce1a4'],['22ce385e','53d92feb']],'v40/m10.png',.86,1.05))  # z10 -110.55,35.95 rows -1..2
O.append(st([['37a0a55d'],['229a88a6'],['04de701f']],'v40/m8.png',.9,1.0))
O.append(st([['4b5f5b9b'],['a4af3b0a'],['5260f45b']],'v40/tc.png',.86,1.1))
O.append(st([['f0c05ad6','c461185d'],['4c37acda','a243e648'],['2265773c','827c5830']],'v41/dc13.png',.86,1.1))
O.append(st([['7aef14b8'],['0f7942e4'],['290ecc16']],'v41/pen.png',.86,1.1))
O.append(st([['0ccf71f4'],['2702c0d4'],['f5972474']],'v41/dc11.png',.80,1.2))
O.append(st([['2ccf97d0'],['9d039407'],['27d8e812']],'v41/alx.png',.86,1.1))
O.append(st([['084bf12d'],['adc8f1d8'],['d1b396aa']],'v43/T0.png',.8,1.1))
O.append(st([['db2ebdfb']],'v43/kau.png',.8,1.1))
H=hs(['8f2b1afa','8fbc41f6','f8fbbe1d'],'v43/Z0.npy',.25);H2=hs(['81820336'],'v43/kZ.npy',1.)
O.append(cv2.cvtColor((H/400*255).clip(0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR));O.append(cv2.cvtColor((H2/1600*255).clip(0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR))
O.append(g('47dbb392'));O.append(g('816896aa'));O.append(g('ec6006ca'));[cv2.imwrite(f'v40/{n}.png',g(k)) for k,n in(('47dbb392','v0'),('816896aa','v1'),('ec6006ca','v2'))]
cv2.imwrite('/tmp/a.jpg',np.vstack([np.hstack([cv2.copyMakeBorder((q:=cv2.resize(o,None,fx=min(300/o.shape[1],400/o.shape[0]),fy=min(300/o.shape[1],400/o.shape[0]))),0,400-q.shape[0],0,300-q.shape[1],0) for o in O[i:i+7]]+[np.zeros((400,300*(7-len(O[i:i+7])),3),np.uint8)]) for i in(0,7)]))
