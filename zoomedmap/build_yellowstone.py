# assembles r8.py: shared engine from Short 05 + the scenes of Short 08
s=open('/home/claude/v5/r5.py').read();cut=lambda a,b:s[s.index(a):s.index(b)]
eng=s[:s.index("SP={'warship'")].replace('DUR=1080,1920,30,60.5','DUR=1080,1920,30,61.2')+cut("_t={}\n","# ---------- map ----------")+cut("class View:","    def base(s):")+cut("def track(K):","q=lambda L:")+cut("def line(c,P","def route(")+cut("def ring(","MT={}")+cut("TM=[np.eye(3)]","# ---------- painted pictures")+"CY=H*.46\n"+cut("def pic4(n)","PT,PI")+cut("class PV:","def strip(")+cut("def grade(","for nm in('rW'")
sc=open('scenes8.py').read()
sub=cut("CAP=[];cur=[]","CUT=[").replace("59.6","60.62");end=cut("def frame(t):","if __name__")+s[s.index("if __name__"):]
open('r8.py','w').write(eng+sc.replace('##SUBS##',sub)+end)
import sys;sys.path.insert(0,'/home/claude');import capstyle;_s=open('r8.py').read();open('r8.py','w').write(capstyle.apply(_s) if 'Short 01 look' not in _s else _s)

_s=open('r8.py').read().replace('sc=1,out=.18','sc=1,out=.06').replace('al=(1-R(t,b-out,b))*R(t,a-.01,a+.06)','al=(1-R(t,b-out,b))*R(t,a-.01,a+.03)');open('r8.py','w').write(_s)
