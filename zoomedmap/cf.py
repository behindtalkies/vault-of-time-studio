import sys,cv2,os
N_=int(sys.argv[1]);TS=sys.argv[2:];os.chdir(f'/home/claude/v{N_}');sys.path[:0]=[f'/home/claude/v{N_}','/home/claude/v5','/home/claude/vault-of-time-studio/zoomedmap'];f_=f'n{N_}.py' if N_!=26 else 'r26.py';src=open(f_).read();exec(src[:src.index("if __name__=='__main__'")])
put_=lambda *a,**k:None
def pill(*a,**k):pass
if N_==26:
    def big(*a,**k):pass
for t in TS:cv2.imwrite(f'/home/claude/th2/c{N_:02d}_{t}.png',frame(float(t))[...,:3])
