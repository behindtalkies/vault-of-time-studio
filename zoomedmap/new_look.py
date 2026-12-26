# python3 new_look.py N  -> vN/nN.py : Short N in the new style (no subtitles, no headlines, text only when needed)
import re,sys
K={2:['2.4 MILES','180 FT AT MOST','6 FEET THICK','5,000 TONS','THE 1980s','#','MILES SHORT','MILES AWAY','2010','$2.7 BILLION','1,600+','MILES OF ROAD'],
3:['JUNEAU','ALASKA','32,000 PEOPLE','#','SQ MILES OF ICE','1974','$2.8 BILLION','$8 BILLION+',"IN TODAY'S MONEY",'MILES','$574 MILLION','2016'],
4:['80+ MILES','#','MILES EAST','1978'],
6:['WYOMING','#','MILES','300+ FEET'],
7:['49TH PARALLEL','1,200+','MILES','THE 1800s','575 FEET','NEARLY 800 FEET'],
8:['50 SQUARE MILES','#','JURORS','1872','2005','POPULATION'],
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
_put0=put_
_POS=%r;_REN=%r
def put_(c,s,px,x,y,t,a,b,*r,**k):
    if abs(x-W/2)<4 and (y<400 and px>=62 or y<470 and px>84):
        if not a<t<b or not _ND.match(s):return
        m=_YR.match(s)
        if m:return _year(c,m.group(1),t,a,b)
        al=R(t,a,a+.15)*(1-R(t,b-.12,b)) if b<DUR-.3 else R(t,a,a+.15);q=min(px,112 if any(ch.isdigit() for ch in s) else 78);q=int(min(q,q*820/ImageFont.truetype(XB,q).getlength(s)));return _tx(c,_REN.get(s,s),q,W/2,_POS.get(s,235+(y-200)*.72),al)
    return _put0(c,s,px,x,y,t,a,b,*r,**k)
def subs(c,t):pass
def topd(c,al=.4):pass
def capd(c):pass
if 'band' in globals() and band.__code__.co_varnames[:2]==('c','al'):
    def band(c,al=.42):pass
if 'pill' in globals():
    def pill(c,s_,q,x,y,t,a,col):
        if s_[:1]=='_':s_=s_[1:]
        al=R(t,a,a+.18)
        if al<=0:return
        if _re.match('REAL|POSTCARD|ILLUS|EXAMPLE',s_):_tx(c,s_[0]+s_[1:].lower() if 0 else s_,34,W/2,1600,.95*al,0,3)
        else:_tx(c,s_,min(q,52),x,y,al,0,3)
'''
def make(n,yy=1500):
    s=open(f'/home/claude/v{n}/r{n}.py').read();i=s.index("if __name__=='__main__'")
    s=s.replace("c.set_source(TOPG);c.rectangle(0,0,W,560);c.fill();","").replace("ch=1120;y0=290","ch=1920;y0=0").replace("/190.;e=np.clip(e,0,1)","/190.+1;e=np.clip(e,0,1)");i=s.index("if __name__=='__main__'")
    s=s[:i]+TAIL%(need(n),YR,yy,{14:{'28 MILES':1270},16:{'100,000s':1360,'OF RAILROAD CARS':1450}}.get(n,{}),{25:{'2 YEARS TO STOP':'NEARLY 2 YEARS'}}.get(n,{}))+s[i:];open(f'/home/claude/v{n}/n{n}.py','w').write(s)
if __name__=='__main__':
    Y={}
    for a in sys.argv[1:]:make(int(a),Y.get(int(a),1500))
