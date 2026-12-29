import sys
n,D=sys.argv[1:3];s=open('/home/claude/v51/r51.py').read();b=open('/home/claude/v51/body51.py').read()
i=s.index(b[:120]);j=s.index('\ndef frame(t):');h=s[:i].replace("/home/claude/v51","/home/claude/v"+n).replace("1080,1920,30,64.4","1080,1920,30,"+D)
open(f'/home/claude/v{n}/r{n}.py','w').write(h+open(f'/home/claude/v{n}/body{n}.py').read()+'\n'+s[j:])
