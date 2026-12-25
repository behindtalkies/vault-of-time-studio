import sys;sys.path.insert(0,'/home/claude');import capstyle,re
s=open('/home/claude/v5/r5.py').read();cut=lambda a,b:s[s.index(a):s.index(b)]
eng=s[:s.index("SP={'warship'")].replace('DUR=1080,1920,30,60.5','DUR=1080,1920,30,61.9')+cut("_t={}\n","# ---------- map ----------")+cut("class View:","    def base(s):")+cut("def track(K):","q=lambda L:")+cut("def line(c,P","def route(")+cut("def ring(","MT={}")+cut("TM=[np.eye(3)]","# ---------- painted pictures")+"CY=H*.46\n"+cut("def pic4(n)","PT,PI")+cut("class PV:","def strip(")+cut("def grade(","for nm in('rW'")
sub=cut("CAP=[];cur=[]","CUT=[").replace("59.6","61.4")
sub='''J=json.load(open('w.json'));WD=J['words']
SC=open('/home/claude/vault-of-time-studio/zoomedmap/short03-juneau-script.md').read().split('## 1. Narration')[1].split('## 2.')[0]
TK=re.sub(r'\\(pause.*?\\)','',' '.join(re.findall(r'^\\d+\\. (.*)$',SC,flags=re.M))).replace('thirty-two thousand','32,000').replace('fifteen hundred','1,500').replace('nineteen seventy-four','1974').replace('Two point eight billion dollars','$2.8 billion').replace('eight billion','$8 billion').replace('Forty-eight','48').replace('five hundred and seventy-four million dollars','$574 million').replace('twenty sixteen','2016').split()
assert len(TK)==len(WD),(len(TK),len(WD),[(a,b[0]) for a,b in zip(TK,WD) if re.sub(r'\\W','',a).lower()!=re.sub(r'\\W','',b[0]).lower()][:6])
ST=[(k,WD[i][1]) for i,k in enumerate(TK)]
'''+sub
sc=open('scenes3.py').read().replace('##SUBS##',sub)
o=capstyle.apply(eng+sc+cut("def frame(t):","if __name__")+s[s.index("if __name__"):])
o=o.replace('sc=1,out=.18','sc=1,out=.06').replace('al=(1-R(t,b-out,b))*R(t,a-.01,a+.06)','al=(1-R(t,b-out,b))*R(t,a-.01,a+.03)');open('r3.py','w').write(o)
