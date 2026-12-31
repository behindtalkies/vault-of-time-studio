"""python3 tools/thumb.py scenes/g01.py out.png SECOND 'Zeile 1' 'Zeile 2' [y] : a clean picture of the scene with big glowing words"""
import sys,os,runpy;sys.path[:0]=[os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),d) for d in('engine','.')]
p,out,t=sys.argv[1],sys.argv[2],float(sys.argv[3]);L=sys.argv[4:6];Y=float(sys.argv[6]) if len(sys.argv)>6 else 300;keep=sys.argv[7].split(',') if len(sys.argv)>7 else []
sys.argv=['x'];G=runpy.run_path(p,run_name='scene');ns=G['SCN'][0].__globals__;import numpy as np;from PIL import Image
no=lambda *a,**k:None
g0=ns['glow']
if os.environ.get('CAM'):v=[float(q) for q in os.environ['CAM'].split(',')];ns['cam3']=lambda t,*k:(tuple(v[:3]),tuple(v[3:6]),v[6])
for k in('glow','year','label','lay','dim'):
    if k in ns and k not in keep:ns[k]=no
f=G['SCN'][sum(t>=k-1e-6 for k in G['CUT'])](t);f,c=f;H,W=f.shape[:2]
for i,(s,col) in enumerate(zip(L,((255,205,40),(255,60,48)))):
    if s:g0(c,s,330,W/2,Y+i*250,t,t-2,t+5,col,-4)
Image.fromarray(np.ascontiguousarray(f[...,2::-1])).save(out);print(out,W,H)
