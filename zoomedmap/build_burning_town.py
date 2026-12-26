import sys;sys.path.insert(0,'/home/claude');import capstyle,re
s=open('/home/claude/v5/r5.py').read();cut=lambda a,b:s[s.index(a):s.index(b)]
eng=s[:s.index("SP={'warship'")].replace('DUR=1080,1920,30,60.5','DUR=1080,1920,30,55.0')+cut("_t={}\n","# ---------- map ----------")+cut("class View:","    def base(s):")+cut("def track(K):","q=lambda L:")+cut("def line(c,P","def route(")+cut("def ring(","MT={}")+cut("TM=[np.eye(3)]","# ---------- painted pictures")+"CY=H*.46\n"+cut("def pic4(n)","PT,PI")+cut("class PV:","def strip(")+cut("def grade(","for nm in('rW'")
sub=cut("CAP=[];cur=[]","CUT=[").replace("59.6","55.0")
sub='''J=json.load(open('w.json'));WD=[['Atchafalaya' if q[0]=='Achafalaya' else q[0],*q[1:]] for q in J['words']]
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short26-burning-town-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\\(pause.*?\\)','',' '.join(re.findall(r'^\\d+\\. (.*)$',SC,flags=re.M))).replace('two hundred and fifty','250').replace('a hundred and fifty','150').replace('sixty','60').replace('twelve','12').split()
assert len(TK)==len(WD),(len(TK),len(WD),[(a,b[0]) for a,b in zip(TK,WD) if re.sub(r'\\W','',a).lower()!=re.sub(r'\\W','',b[0]).lower()][:6])
ST=[(k,WD[i][1]) for i,k in enumerate(TK)]
'''+sub
sc=open('scenes26.py').read().replace('##SUBS##',sub)
o=capstyle.apply(eng+sc+cut("def frame(t):","if __name__")+s[s.index("if __name__"):])
o=o.replace('sc=1,out=.18','sc=1,out=.06').replace('al=(1-R(t,b-out,b))*R(t,a-.01,a+.06)','al=(1-R(t,b-out,b))*R(t,a-.01,a+.03)')
import look2;o=look2.apply(o,{'60 YEARS':('glow',190,470,(255,120,30)),'CENTRALIA':('land',84,540,960,-3),'PENNSYLVANIA':('land',46,470,690,-3),'1962':('year',1520),'1981':('year',1330),'2020':('year',1500),'5 PEOPLE':('land',72,540,965,-2),'250 YEARS':('glow',190,560,(255,120,30))},{'TOWN DUMP':'Town dump','COAL':'Coal','A 12-YEAR-OLD BOY':None,'150 FT':'150 ft','15 FLOORS':'15 floors','AN ESTIMATE':None,'HOUSES: DRAWING':'Houses are drawn','TODAY':'Today','REAL PHOTO: CENTRALIA, 2006':'Real photo, 2006','REAL PHOTO: A FAILED TRENCH':'Real photo: a failed trench','REAL PHOTO: THE FIRE, 1969':'Real photo: the fire, 1969','REAL PHOTO: ROAD SPLIT BY HEAT':'Real photo: road split by heat','REAL PHOTO: CENTRALIA':'Real photo: Centralia'});open('r26.py','w').write(o)
