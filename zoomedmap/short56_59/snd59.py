import json
AN=json.load(open('/home/claude/v59/an.json'))
def M_(T):
    if T<=29.8:return T
    for (a,b),(c,d) in zip(AN,AN[1:]):
        if T<=d:return a+max(0,T-b)*(c-a)/(d-b)
    return AN[-1][0]
P=dict(D=76.4,key=-3,prog=0,STOP=M_(56.0),GO=M_(56.25),END=M_(76.6),hot=[(M_(49.3),M_(63.3))],dark=[(9.75,18.1),(M_(63.4),M_(71))],ly=([0]+[M_(x) for x in [3.7,8.1,13.3,18.1,22.7,27,30,35,41.9,46,49.3,53.9,57.2,60.4,63.4,68,72,75.5]]+[76.4],[1.3,1.6,1.4,1.4,1.5,1.7,1.4,1.5,1.7,1.5,1.7,1.5,1.8,1.6,1.8,1.5,1.4,1.6,1.4,1.3]))
exec(open('/home/claude/sndfn.py').read())
def ev_(L):ev(' '.join('%s@%.2f'%(a.split('@')[0],M_(float(a.split('@')[1]))) for a in L.split()))
impact(0,.7)
ev_("""h@.15 h@2.25 b@3.85 w@4.6 h@6.4 d@8.09 l@8.25 l@8.5 c@9.75 h@13.5 c@14.4 h@14.65 w@14.7 t@15.15 w@15.35 t@15.8 w@16.0 t@16.45 w@16.65 t@17.05 h@17.15 d@18.1 h@18.55 l@20.05 h@21.35 w@21.3 h@22.95 t@23.3 t@23.7 t@24.1 t@24.5 t@24.9 t@25.3 w@25.8 c@26.9 h@27.15 h@28.55 d@31.72 w@32.05 b@32.6 h@33.25 l@34.5 h@35.35 w@35.4 b@36.6 h@36.85 w@37.8 j@38.3 j@38.9 h@39.45 j@39.5 j@40.1 j@40.7 j@41.3 c@41.88 h@43.25 p@44.7 b@44.8 x@46.6 x@47.4 H@47.95 d@49.3 h@49.95 h@51.95 w@52.8 j@53.85 j@54.2 j@54.55 h@53.95 j@54.9 j@55.25 u@56.2 H@56.25 c@57.22 p@57.5 h@57.55 c@59.1 h@59.35 c@60.4 H@61.5 d@63.35 h@64.75 w@65.0 h@66.95 c@67.95 h@68.55 d@71.2 h@71.4 w@73.9 h@73.0 b@75.45 u@75.9 H@76.0""")
motor(9.8,3.6,.06,0,52)
def buzz(t0,d,vol):
    n=int(d*SR);y=np.arange(n)/SR;e=np.clip(np.minimum(y/.2,(d-y)/.2),0,1);add2(FX,t0,sum(np.sign(np.sin(2*np.pi*f*(1+.01*np.sin(9*y))*y)) for f in(182,188,195))*.2*e,vol)
def ring_(t0,vol):
    n=int(.7*SR);y=np.arange(n)/SR;add2(FX,t0,(np.sin(2*np.pi*440*y)+np.sin(2*np.pi*480*y))*(.5+.5*np.sign(np.sin(2*np.pi*20*y)))*np.clip(np.minimum(y/.02,(.7-y)/.05),0,1),vol)
ring_(11.5,.05);ring_(12.35,.04);ring_(M_(57.55),.05);ring_(M_(58.4),.05);buzz(M_(59.1),4.2,.07);rush(M_(63.9),2.4,.05);drill(M_(63.5),3.2,.03,26);wind(M_(37.8),4,.08)
exec(open('/home/claude/sndmix.py').read())
