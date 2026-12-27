# opening on the real map + small label fixes for Short 09 (run after new_look.py 9)
p='/home/claude/v9/n9.py';s=open(p).read()
def z(a,b,n=1):
    global s
    assert s.count(a)>=1,a;s=s.replace(a,b,n)
z("def map_(t):\n","""MA=K((-.6,-115.165,36.13,.30),(0,-115.165,36.13,.34),(1.0,-115.13,36.09,1.05),(2.0,-115.08,36.0,1.72),(2.4,-115.08,36.0,1.76),(3.2,-115.17,36.03,1.25),(4.6,-115.17,36.02,1.02))
def map_(t):
""")
a=s.index("        v=MB(t);f=base(v,1)");b=s.index("    if t<20.69:",a)
s=s[:a]+"""        v=MA(t);f=base(v,0);c=ctx(f);x,y=v(*LV);u=S(t,2.95,3.5)
        if u>0:                                      # everything outside the fence goes dark
            P=[v(*q) for q in FEN];c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(0,0,W,H);c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];c.close_path();c.set_source_rgba(.03,.04,.09,.42*u*(1-S(t,4.2,4.53)));c.fill();c.restore()
        fence(c,v,S(t,2.95,3.6),t,1)
        k=1-S(t,1.0,1.35)
        if k>0:_gx(c,'Las Vegas',200,W/2,H*.44,t,-1,k,-4)
        r=pop(t,1.55,.25)*(1-S(t,2.5,2.8))
        if r>.02:                                    # a tiny city: ring and name
            c.new_path();c.set_line_width(26);c.set_source_rgba(1,.18,.14,.28*r);c.arc(x,y,105*r,0,7);c.stroke();c.set_line_width(9);c.set_source_rgba(1,1,1,r);c.arc(x,y,105*r,0,7);c.stroke();_tx(c,'Las Vegas',62,x,y+165,r,-4)
        if t>3.28:_gx(c,'No land left?',165,W/2,395,t,3.28,R(t,3.28,3.4)*(1-R(t,4.42,4.53)))
        return f,c
"""+s[b:]
z("v=MC(t);f=base(v,1-S(t,4.53,5.0))","v=MC(t);f=base(v,0)")
z("mix(60,1500,S(t,14.2,16.5))","mix(60,1500,S(t,13.5,16.3))");z("f=FN.draw(f,v,.62,(x,y,","f=FN.draw(f,v,.62,(x,y,")
z("    if t<2.30:\n","    if t<0:\n")
z("def _cs(s):","def _cs(s):\n    if s in _FX:return _FX[s]\n    return _cs1(s)\n_FX={'OF NEVADA':'of Nevada','AN ACRE':'an acre','ACRES':'acres',\"ALL THAT'S\":\"All that's\",'LEFT':'left'}\ndef _cs1(s):")
z("_POS={}","_POS={'70,000 ACRES':270}")
z("(12.9,-115.17,36.06,.70),","(12.9,-115.17,36.06,.70),(13.75,-115.5,36.7,3.2),")
z("MA=K(","_base0=base\n_LC=np.clip((np.arange(256)-128)*1.22+118,0,255).astype(np.uint8)\ndef base(v,*a):                                    # richer desert colors\n    f=_base0(v,*a);h=cv2.cvtColor(f[...,:3],cv2.COLOR_BGR2HSV);h[...,1]=cv2.convertScaleAbs(h[...,1],alpha=1.38);g=cv2.LUT(cv2.cvtColor(h,cv2.COLOR_HSV2BGR),_LC);o=np.empty_like(f);o[...,:3]=g;o[...,3]=255;return np.ascontiguousarray(o)\nMA=K(")
z('CUT=[2.30,4.53,','CUT=[')
z('if t<5.3:fence','if t<4.9:fence')
z('1-S(t,4.8,5.3)','1-S(t,4.55,4.9)')
open(p,'w').write(s)
