# python3 new_look.py N  -> vN/nN.py : Short N in the new style (no subtitles, no headlines, text only when needed)
import re,sys
K={2:['2.4 MILES','180 FT AT MOST','6 FEET THICK','5,000 TONS','THE 1980s','#','MILES SHORT','MILES AWAY','2010','$2.7 BILLION','1,600+','MILES OF ROAD','UNDER 50,000','PEOPLE','BIGGER THAN'],
3:['JUNEAU','ALASKA','32,000 PEOPLE','#','SQ MILES OF ICE','1974','$2.8 BILLION','$8 BILLION+',"IN TODAY'S MONEY",'MILES','$574 MILLION','2016'],
4:['80+ MILES','#','MILES EAST','1978'],
6:['WYOMING','#','MILES','300+ FEET'],
7:['49TH PARALLEL','1,200+','MILES','THE 1800s','575 FEET','NEARLY 800 FEET'],
8:['50 SQUARE MILES','#','JURORS','1872','2005','POPULATION'],
9:['88%','OF THE COUNTY','80%','OF NEVADA','1864','1976','2025','$#','AN ACRE','70,000 ACRES','5 MILLION+','ACRES'],
10:['POINT NEMO','# MILES','POPULATION:','ZERO','SINCE THE 1970s','ALMOST 300','OLD SPACECRAFT'],
11:['10 MILES APART','5 HOURS','GRAND CANYON','# MILES','1 MILE DEEP','800 FEET','1928','1929'],
12:['1835','THE 1840s','x#','11 BILLION','POUNDS'],
13:['#','MILES','12 DAYS','# MILES','1825','1848'],
14:['28 MILES','× #','WILLIS TOWER','1900'],
15:['1819','1870','#','300+','PEOPLE','# MILES','JUST 9'],
16:['CAIRO, ILLINOIS','100,000s','OF RAILROAD CARS','THE 1960s','AT ITS PEAK','#','TODAY'],
17:['1877','1892','THE 1920s'],
18:['800 MILES'],
19:['GREAT SALT LAKE','1959','20 MILES','2022'],
20:['# MILES','BY THE 1950s','1973'],
21:['# FT','282 FT BELOW','SEA LEVEL','85 MILES','# MILES'],
22:['1,000 ACRES','IN 3 HOURS','# FT DEEP'],
23:['WHITTIER','ALASKA','270 PEOPLE','# FEET','OF SNOW A YEAR','# MPH','# MILES','LONG'],
24:['1846','#','PEOPLE LIVE HERE','2020'],
25:['THE SALTON SEA','#Y','1905','2 YEARS TO STOP','# MILLION','ELECTRIC CARS']}
# text that needs new timing: {(text, old start): (new start, new end or None)}; a unit always appears together with its number
TM={2:{('180 FT AT MOST',12.0):(12.0,14.0),('MILES SHORT',35.5):(34.42,None),('MILES AWAY',39.1):(38.34,None),('BIGGER THAN',49.25):(47.75,50.4),('PEOPLE',51.42):(50.66,None),('MILES OF ROAD',56.05):(55.0,None)},
3:{('SQ MILES OF ICE',15.2):(14.24,None),('MILES',44.2):(43.68,None)},4:{('MILES EAST',39.9):(38.95,None)},6:{('MILES',12.0):(11.45,None),('MILES',15.58):(15.03,None)},7:{('MILES',15.6):(15.17,None)},
9:{('1976',38.30):(37.96,39.90),('OF THE COUNTY',10.26):(9.40,None),('OF NEVADA',17.2):(16.40,None),('ACRES',57.74):(57.10,None)},
10:{('OLD SPACECRAFT',34.54):(33.66,None)},12:{('POUNDS',49.36):(48.44,None)},13:{('MILES',12.9):(12.44,None)},15:{('PEOPLE',35.66):(35.12,None)},16:{('OF RAILROAD CARS',18.8):(17.76,None)},
18:{},23:{('OF SNOW A YEAR',24.0):(23.12,None),('LONG',48.3):(47.18,None)},24:{('PEOPLE LIVE HERE',38.0):(37.54,None)},25:{('ELECTRIC CARS',53.8):(52.42,None)}}
# a slow extra zoom where a shot stood still without its headline
DR={6:[(35.04,40.29)]}
GC={2:(30,235,110),3:(30,235,110),4:(255,190,30),6:(30,130,255),7:(255,190,30),9:(255,45,40),10:(30,235,110),12:(30,130,255),16:(30,130,255),18:(30,235,110),24:(255,190,30),25:(30,235,110)}
def need(n):
    r=[]
    for k in K[n]:
        if k=='#Y':r.append(r'(19|20)\d\d');continue
        r.append(re.escape(k).replace(r'\#',r'-?[\d,.]+\+?') if '#' in k else re.escape(k))
    return '^('+'|'.join(r)+')$'
YR=r'^(?:THE |BY THE |SINCE THE )?((?:1[6-9]|20)\d\d(?:s)?)$'
TAIL='''
# ---- new look
import re as _re,math
if 'rgb' not in globals():
    def rgb(c,q,a=1):c.set_source_rgba(q[0]/255,q[1]/255,q[2]/255,a)
_ND=_re.compile(%r);_YR=_re.compile(%r);_YY=%r
def _tx(c,s_,q,x,y,al=1.,rot=0.,n=2):
    su,w,h=text(s_,q,(255,255,255),XB);c.save();c.translate(x,y);c.rotate(math.radians(rot));c.set_source_surface(su,-w/2,-h/2);[c.paint_with_alpha(max(0,min(1,al))) for _ in range(n)];c.restore()
def _year(c,s_,t,a,b):
    a=float(a);b=float(b);u=1-(1-R(t,a,a+.5))**3;v=R(t,b-.3,b)**2 if b<DUR-.3 else 0.;c.save();c.translate(W/2+1300*(1-u)-1300*v,_YY);c.rotate(math.radians(-3-9*(1-u)+5*v+1.2*math.sin(t*1.3)))
    for ww,cc,aa in((15,(10,20,34),.5),(6,(240,244,248),1)):c.set_line_width(ww);rgb(c,cc,aa);c.move_to(-900,0);c.line_to(900,0);c.stroke()
    rgb(c,(10,20,34),.5);c.new_path();c.arc(0,0,21,0,7);c.fill();rgb(c,(255,255,255),1);c.arc(0,0,15,0,7);c.fill();_tx(c,s_,112,0,-84);c.restore()
_GL=%r;_TM=%r;_POS=%r;_REN=%r
_NM={'JUNEAU','ALASKA','WYOMING','49TH PARALLEL','POINT NEMO','GRAND CANYON','CAIRO, ILLINOIS','GREAT SALT LAKE','WHITTIER','THE SALTON SEA','CHUKOTKA, RUSSIA','POPULATION:','JURORS','WILLIS TOWER','AT ITS PEAK','TODAY','POPULATION'}
_KP={'USA','US','LA','NM','NY','II','K','CONSPIRACY','YES','CLOSED','STATE','DISTRICT','GPS','NASA','ISS'}
_LW={'OF','THE','AND','IN','TO','FROM','A','AT','ON','BY','FT','MI','IS'}
def _cs(s):                                      # normal letters, as on a map: LAKE MICHIGAN -> Lake Michigan
    if s!=s.upper() or not any(ch.isalpha() for ch in s) or s in _KP or len(s)<3:return s
    if _re.match(r'^(ABOUT |ALMOST |NEARLY |UNDER |MAYBE |JUST |IN )?[-~x×$]?[0-9.,/]+[+%%s]?(s| |$)',s) or s.split()[0] in('MILES','SQ','PEOPLE','POUNDS','OF','LONG','OLD','ELECTRIC','IN'):
        r=s.lower();return r[0].upper()+r[1:] if r[0].isalpha() and not s.split()[0] in('MILES','SQ','PEOPLE','POUNDS','OF','LONG','OLD','ELECTRIC','IN') else r
    o=[]
    for k,w in enumerate(s.split(' ')):
        b=w.strip(',.:?!+()"')
        o.append(w.lower() if _re.match('[0-9]+(ST|ND|RD|TH)$',b) else w if b in _KP or any(ch.isdigit() for ch in b) else w.lower() if (k and b in _LW) else w[:1]+w[1:].lower() if w[:1]!='"' else w[:2]+w[2:].lower())
    return ' '.join(o)
_gc={}
def _glow(s,q,col):
    k=(s,q,col)
    if k not in _gc:
        if len(_gc)>60:_gc.clear()
        fo=ImageFont.truetype(XB,q);l,tp,r,b=fo.getbbox(s);m=int(q*1.15);w,h=r-l+2*m,b-tp+2*m;im=Image.new('L',(w,h));ImageDraw.Draw(im).text((m-l,m-tp),s,font=fo,fill=255);a=np.array(im);sm=cv2.resize(a,(w//4+1,h//4+1),interpolation=cv2.INTER_AREA).astype(np.float32)
        g=cv2.GaussianBlur(sm,(0,0),q*.045)*1.0+cv2.GaussianBlur(sm,(0,0),q*.13)*1.35;g=np.clip(cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC)/255-.02,0,1)*.97;t=a.astype(np.float32)/255;dk=np.clip(cv2.resize(cv2.GaussianBlur(sm,(0,0),q*.05),(w,h),interpolation=cv2.INTER_CUBIC)/255-.02,0,1)*.45;wx=np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/(q*.55),0,1);wy=np.clip(np.minimum(np.arange(h),np.arange(h)[::-1])/(q*.55),0,1);wn=np.outer(wy*wy*(3-2*wy),wx*wx*(3-2*wx)).astype(np.float32);g=g*wn;dk=dk*wn
        A=1-(1-g)*(1-dk);C_=np.zeros((h,w,4),np.float32);wt=np.float32([255,255,255]);cl=np.float32(col)
        for j in range(3):C_[...,2-j]=cl[j]*g*(1-t)+wt[j]*t
        C_[...,3]=255*(A*(1-t)+t);_gc[k]=(surf(np.ascontiguousarray(np.minimum(C_,C_[...,3:4]).clip(0,255).astype(np.uint8))),w,h)
    return _gc[k]
def _gx(c,s,q,x,y,t,a,al,rot=-3):
    su,w,h=_glow(s,q,_GL);z=(.80+.20*(1-(1-R(t,a,a+.28))**3))*(1+.010*math.sin(t*3.2));c.save();c.translate(x,y);c.rotate(math.radians(rot));c.scale(z,z);c.set_source_surface(su,-w/2,-h/2);c.paint_with_alpha(max(0,min(1,al)));c.restore()
_put0=put_
def put_(c,s,px,x,y,t,a,b,*r,**k):
    if abs(x-W/2)<4 and (y<400 and px>=62 or y<530 and px>84):
        for (q_,o_),(na,nb) in _TM.items():
            if q_==s and abs(o_-a)<.06:a=na;b=nb or b;break
        if not a<t<b or not _ND.match(s):return
        m=_YR.match(s)
        if m:return _year(c,m.group(1),t,a,b)
        a=float(a);al=R(t,a,a+.15)*(1-R(t,b-.12,b)) if b<DUR-.3 else R(t,a,a+.15);S_=_cs(_REN.get(s,s));dg=any(ch.isdigit() for ch in s);Y=_POS.get(s,262+(y-200)*.80)
        if s in _NM or _REN.get(s) in _NM:q=92;q=int(min(q,q*820/ImageFont.truetype(XB,q).getlength(S_)));return _tx(c,S_,q,W/2,Y,.95*al,-3,2)
        q=140 if dg else 78;q=int(min(q,q*860/ImageFont.truetype(XB,q).getlength(S_)));return _gx(c,S_,q,W/2,Y+(0 if dg else 14),t,a,al)
    return _put0(c,_cs(s),px,x,y,t,a,b,*r,**k)
def subs(c,t):pass
_DR=%r
if _DR:
    _scene0=scene
    def scene(t):
        f,c=_scene0(t)
        for a,b in _DR:
            if a<=t<b:
                c._s.flush() if hasattr(c,'_s') else None;z=1+.07*(t-a)/(b-a);f=cv2.warpAffine(np.ascontiguousarray(f),np.float32([[z,0,W/2*(1-z)],[0,z,H*.46*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;c=ctx(f)
        return f,c
def topd(c,al=.4):pass
def capd(c):pass
if 'band' in globals() and band.__code__.co_varnames[:2]==('c','al'):
    def band(c,al=.42):pass
if 'pill' in globals():
    def pill(c,s_,q,x,y,t,a,col):
        if s_[:1]=='_':s_=s_[1:]
        al=R(t,a,a+.18)
        if al<=0:return
        if _re.match('REAL (?!LAKE)|POSTCARD|ILLUS|EXAMPLE',s_):_tx(c,_cs(s_),38,W/2,1610,.95*al,0,3)
        else:_tx(c,_cs(s_),min(q+6,58),x,y,al,-2,3)
'''
def make(n,yy=1500):
    s=open(f'/home/claude/v{n}/r{n}.py').read();i=s.index("if __name__=='__main__'")
    s=s.replace("c.set_source(TOPG);c.rectangle(0,0,W,560);c.fill();","").replace("ch=1120;y0=290","ch=1920;y0=0").replace("/190.;e=np.clip(e,0,1)","/190.+1;e=np.clip(e,0,1)");i=s.index("if __name__=='__main__'")
    s=s[:i]+TAIL%(need(n),YR,yy,GC.get(n,(30,130,255)),TM.get(n,{}),{2:{'180 FT AT MOST':1010},14:{'28 MILES':1270},16:{'100,000s':1360,'OF RAILROAD CARS':1450}}.get(n,{}),{2:{'180 FT AT MOST':'180 FT DEEP','BIGGER THAN':'CHUKOTKA, RUSSIA'},25:{'2 YEARS TO STOP':'NEARLY 2 YEARS'}}.get(n,{}),DR.get(n,[]))+s[i:];open(f'/home/claude/v{n}/n{n}.py','w').write(s)
if __name__=='__main__':
    Y={}
    for a in sys.argv[1:]:make(int(a),Y.get(int(a),1500))
