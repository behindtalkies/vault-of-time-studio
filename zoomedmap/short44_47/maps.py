import sys;sys.path.insert(0,'/home/claude/s40');from st import *
O=[st([['3be95f3f'],['8cdc252c'],['d2922dcc']],'v44/m8.png',.74,1.15),st([['e168f548'],['43629d40'],['0e5c48a6']],'v44/beach.png',.86,1.1),st([['64bc7fcc'],['ada6958d'],['6c8b8129']],'v45/nw.png',.74,1.15),
st([['d9a37295'],['02ba55d2'],['70fd0a43']],'v46/sup.png',.74,1.15),st([['afde39b3'],['d6cacfe4'],['b4f58c0f']],'v46/wf.png',.74,1.15),st([['0794be8c','4c133328'],['41802f38','1964ff30']],'v47/T.png',.80,1.12)]
A=np.hstack([hs(['cd6f8a0d','1edc3bba'],'/tmp/l.npy',2.2),hs(['b14bebea','8c384dba'],'/tmp/r.npy',2.2)]);np.save('v47/Z.npy',A);print(A.shape,A.min(),A.max())
cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(o,(int(560*o.shape[1]/o.shape[0]),560)) for o in O]))
