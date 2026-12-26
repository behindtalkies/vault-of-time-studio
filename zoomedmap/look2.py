# New look from Short 26 (owner, 27 Dec 2026): no subtitles, small calm headline, taller photos
# keep = the few headlines that are really needed (place, year, key number). Everything else is not drawn.
def apply(o,keep):
    def z(a,b):
        nonlocal o
        assert a in o,a;o=o.replace(a,b)
    z("    subs(c,t);c._s.flush();return f","    c._s.flush();return f")
    i=o.index("def big(c,s_,q,y,t,a,b,col=WH):");j=o.index("\n\n",i)
    o=o[:i]+'KEEP='+repr(sorted(keep))+'''
def big(c,s_,q,y,t,a,b,col=WH):
    if s_ not in KEEP:return
    if (s_,q) not in _fit7:n=128 if q>=240 and len(s_)<9 else 84;_fit7[(s_,q)]=int(min(n,n*800/ImageFont.truetype(XB,n).getlength(s_)))
    put(c,s_,_fit7[(s_,q)],W/2,228+(y-205)*.66,t,a,b,col)'''+o[j:]
    z("k=(.72+.28*pop(t,a,.17))*sc","k=(.94+.06*R(t,a,a+.15))*sc")
    z("def capd(c):","def capd(c):return\ndef capd_old(c):")
    z("def topd(c,al=.4):\n","def topd(c,al=.4):\n    al*=.35\n")
    z("h,w=im.shape[:2];ch=1120;y0=290","h,w=im.shape[:2];ch=1500;y0=230")
    z('c.set_source(TOPG);c.rectangle(0,0,W,560);c.fill();','')
    i=o.rindex("pill(c,s_,50,W/2,1165");return o[:i]+"pill(c,s_,44,W/2,1500"+o[i+len("pill(c,s_,50,W/2,1165"):]
