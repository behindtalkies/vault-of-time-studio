# On-screen text rules from Short 26 (owner, 27 Dec 2026), copied from how GeoGlobeTales does it:
# no subtitles, no headline, no boxes. keep={headline in the scene code: how to draw it}; every other headline is not drawn.
#  ('year',y)              a thin line with a dot slides in, the year above it, over empty space
#  ('glow',size,y,colour)  one key number or name that glows
#  ('land',size,x,y,angle) a place name lying on the map, tilted and slightly see-through
# say={old label: new label or None}: labels are plain text on the thing itself; photo notes are small.
def apply(o,keep,say={}):
    def z(a,b):
        nonlocal o
        assert a in o,a;o=o.replace(a,b)
    z("    subs(c,t);c._s.flush();return f","    c._s.flush();return f")
    i=o.index("def big(c,s_,q,y,t,a,b,col=WH):");j=o.index("\n\n",i)
    o=o[:i]+'HKEEP='+repr(keep)+'\nHSAY='+repr(say)+'''
def tx(c,s_,q,x,y,al=1.,rot=0.,col=(255,255,255),k=1.):
    su,w,h=text(s_,q,col,XB);c.save();c.translate(x,y);c.rotate(math.radians(rot));c.scale(k,k);c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(clip(al));c.restore()
def big(c,s_,q,y,t,a,b,col=WH):
    if s_ not in HKEEP or not a<t<b:return
    K=HKEEP[s_];al=R(t,a,a+.18)*(1-R(t,b-.15,b)) if b<59 else R(t,a,a+.18)
    if K[0]=='year':
        u=1-(1-R(t,a,a+.5))**3;v=R(t,b-.3,b)**2;c.save();c.translate(W/2+1300*(1-u)-1300*v,K[1]);c.rotate(math.radians(-3-9*(1-u)+5*v+1.2*math.sin(t*1.3)))
        for ww,cc,aa in((13,(10,20,34),.45),(6,(240,244,248),1)):c.set_line_width(ww);rgb(c,cc,aa);c.move_to(-900,0);c.line_to(900,0);c.stroke()
        rgb(c,(10,20,34),.45);c.arc(0,0,20,0,7);c.fill();rgb(c,(255,255,255),1);c.arc(0,0,15,0,7);c.fill();tx(c,s_,112,0,-84);c.restore()
    elif K[0]=='glow':
        _,n,yy,cl=K;p=.86+.14*(1-(1-R(t,a,a+.25))**3)+.012*math.sin(t*4);w=ImageFont.truetype(XB,n).getlength(s_);n=int(min(n,n*900/w));w=min(w,900)
        c.save();c.translate(W/2,yy);c.scale(w*.62,n*1.15);g=C.RadialGradient(0,0,0,0,0,1);g.add_color_stop_rgba(0,*[q/255 for q in cl],.62*al);g.add_color_stop_rgba(.55,*[q/255 for q in cl],.26*al);g.add_color_stop_rgba(1,*[q/255 for q in cl],0);c.set_source(g);c.arc(0,0,1,0,7);c.fill();c.restore();tx(c,s_,n,W/2,yy,al,-2,(255,255,255),p)
    else:_,n,x,yy,r=K;tx(c,s_,n,x,yy,.86*al,r)'''+o[j:]
    i=o.index("def pill(c,s_,q,x,y,t,a,col):");j=o.index("\ndef text2(",i)
    o=o[:i]+'''def pill(c,s_,q,x,y,t,a,col):
    s_=HSAY.get(s_,s_)
    if s_ is None:return
    al=R(t,a,a+.18)
    if al<=0:return
    if s_[:4] in('Real','Hous'):[tx(c,s_,40,W/2,1640,a_*al) for a_ in(1,1,1)]
    else:tx(c,s_,60,x,y,.95*al,-2)'''+o[j:]
    z("def capd(c):","def capd(c):return\ndef capd_old(c):")
    z("def topd(c,al=.4):\n","def topd(c,al=.4):\n    return\n")
    z("h,w=im.shape[:2];ch=1120;y0=290","h,w=im.shape[:2];ch=1920;y0=0")
    z("c.set_source(TOPG);c.rectangle(0,0,W,560);c.fill();","")
    z("/190.;e=np.clip(e,0,1)","/190.+1;e=np.clip(e,0,1)")
    return o
