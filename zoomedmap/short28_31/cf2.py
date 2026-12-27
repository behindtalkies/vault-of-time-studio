import sys,cv2,os                                      # clean frame without words for a thumbnail (Shorts 28 and later): cf2.py N t
NTH_=int(sys.argv[1]);os.chdir(f'/home/claude/v{NTH_}');src=open(f'r{NTH_}.py').read();exec(src[:src.index("if __name__=='__main__'")])
def glow(*a,**k):pass
lay=year=note=cross=glow
for t in sys.argv[2:]:cv2.imwrite(f'/home/claude/th2/c{NTH_:02d}_{t}.png',frame(float(t))[...,:3])
