"""Finds every visible event of a scene file (headline, name, dot ...) by a quick dry run, so each gets its sound."""
import runpy,numpy as np,sys,os,json
def events(p):
    import size,engine,gm;EV={}
    def rec(k,i_txt,i_a):
        def w(*a,**q):
            t=a[TI[k]];s=a[i_a];key=(k,str(a[i_txt])[:40] if i_txt is not None else '',round(float(s),2))
            if t>=s-1e-6:EV.setdefault(key,1)
        return w
    TI=dict(glow=5,lay=5,dotp=4,label=4,year=3,ringp=5)
    sys.argv=['x'];os.environ['DRY']='1';G=runpy.run_path(p,run_name='scene');S_=G['SCN'];CUT=G['CUT'];ns=S_[0].__globals__
    import gl3
    def d3(s,names,mesh,eye,at,fv=38.,near=.3,far=3000.,roll=0.,**k):s.V=gl3.persp(fv,s.w/s.h,near,far)@gl3.look(eye,at);return np.zeros((s.h,s.w,4),np.uint8)
    gl3.R3.draw=d3;Z=np.zeros((size.H,size.W,4),np.uint8);ns['pm']=lambda *a,**k:Z.copy()
    for k,(a,b) in dict(glow=(1,6),lay=(1,6),dotp=(None,5),label=(1,5),year=(1,4)).items():ns[k]=rec(k,a,b)
    X=[0]
    def cr(c,x,y,r,q):
        if q>.02:EV.setdefault(('cross','',round(X[0],2)),1) if not any(e[0]=='cross' and X[0]-e[2]<6 for e in EV) else 0
    def dm(c,a,b,u,*z):
        if u>0:EV.setdefault(('dim','',round(X[0],2)),1) if not any(e[0]=='dim' and X[0]-e[2]<6 for e in EV) else 0
    ns['cross']=cr;ns['dim']=dm
    for t in np.arange(0,size.DUR,.1):X[0]=t;S_[sum(t>=k-1e-6 for k in CUT)](float(t))
    return sorted(EV,key=lambda e:e[2]),CUT,size.DUR,G
if __name__=='__main__':
    AR=list(sys.argv);E,C_,D,G=events(AR[1]);json.dump(dict(ev=E,cut=C_,dur=D,big=G.get('BIG',[]),water=G.get('WATER',[]),swell=G.get('SWELL',[]),stop=G.get('STOP_',None),dark=G.get('DARK',[]),hot=G.get('HOT',[]),fx=G.get('FX_',[])),open(AR[2],'w'));print(len(E),'events')
