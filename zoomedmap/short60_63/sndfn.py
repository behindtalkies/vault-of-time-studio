exec(open('/home/claude/sndkit.py').read())
def CUTS(t,s=WC):put(t-.30,s,.28,peak_at=t)
def ev(L):
    for a in L.split():
        k,t=a.split('@');t=float(t)
        if k=='c':CUTS(t,WS)
        elif k=='d':CUTS(t,WD)
        elif k=='h':H(t,.9,.8)
        elif k=='H':H(t,1.0,1.0)
        elif k=='l':H(t,.8,.6)
        elif k=='p':put(t,POP,.4)
        elif k=='t':put(t,THUD,.9,trim=.7)
        elif k=='w':put(t,SWISH,.28)
        elif k=='u':swell(t-1.0,1.1,.17,260,1300)
        elif k=='q':rumble(t,1.8,1.0)
        elif k=='x':scratch(t,.7,.3)
        elif k=='b':chime(t,.28)
        elif k=='k':crack(t,.5,int(t))
        elif k=='j':put(t,TAP,.34)
def motor(t0,d,vol,up=0.,f=62):                      # quad bike engine
    n=int(d*SR);y=np.arange(n)/SR;u=y/d;fr=f*(1+.10*np.sin(2*np.pi*.7*y)+up*u);ph=2*np.pi*np.cumsum(fr)/SR;s=np.sign(np.sin(ph))*.35+np.sin(ph*.5)*.6+np.sin(ph*2+.4)*.3+.5*band(n,80,700)*(.6+.4*np.sin(ph*.5));e=np.clip(np.minimum(y/.5,(d-y)/.4),0,1);add2(FX,t0,s*e,vol)
def siren(t0,d,vol):
    n=int(d*SR);y=np.arange(n)/SR;s=np.sign(np.sin(2*np.pi*(880+130*np.sign(np.sin(2*np.pi*2.07*y)))*y))*.3;e=np.clip(np.minimum(y/.05,(d-y)/.3),0,1);add2(FX,t0,band(n,300,3000)*0+s*e,vol)
def clank(t0,vol,f=410):                           # hammer on a steel pipe, deep underground: dull knock with an echo
    n=int(.7*SR);y=np.arange(n)/SR;q=sum(v*np.sin(2*np.pi*f*r*y+r)*np.exp(-y*d) for r,v,d in((1,1.,26),(2.31,.55,34),(3.9,.30,48),(6.2,.16,70)))+band(n,250,2600)*np.exp(-y*120)*1.3
    for dt,g in((0,1),(.061,.34),(.127,.20),(.214,.11)):add2(FX,t0+dt,q*g*.8,vol)
def drill(t0,d,vol,f=38):
    n=int(d*SR);y=np.arange(n)/SR;e=np.clip(np.minimum(y/.25,(d-y)/.2),0,1);add2(FX,t0,(band(n,120,1400)*(.5+.5*np.abs(np.sin(np.pi*f*.5*y)))+.3*np.sign(np.sin(2*np.pi*f*y)))*e,vol)
def rush(t0,d,vol):
    n=int(d*SR);y=np.arange(n)/SR;e=np.clip(np.minimum(y/.08,(d-y)/1.2),0,1);add2(FX,t0,band(n,150,1800)*(.8+.2*np.sin(2*np.pi*.9*y))*e,vol)
