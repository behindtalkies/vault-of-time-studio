# python3 rn.py N ... : render vN/nN.py in pieces (2 at a time), join, add the old sound, check
import sys,re,subprocess,glob,os,shutil
from concurrent.futures import ThreadPoolExecutor
os.makedirs('/home/claude/new',exist_ok=True)
for arg in sys.argv[1:]:
    n=int(arg.split(':')[0]);only=[int(x) for x in arg.split(':')[1].split(',')] if ':' in arg else None
    d=f'/home/claude/v{n}';s=open(f'{d}/n{n}.py').read();F=round(float(re.findall(r'DUR=[\d,]+,30,([\d.]+)',s)[0])*30)
    old=sorted(glob.glob(f'{d}/Short {n:02d} - *.mp4'))[0];nf=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',old],capture_output=True,text=True).stdout.strip();F=int(nf or F)
    only is None and shutil.rmtree(f'{d}/nseg',ignore_errors=True);os.makedirs(f'{d}/nseg',exist_ok=True);P=[(a,min(a+300,F)) for a in range(0,F,300)]
    with ThreadPoolExecutor(2) as ex:r=list(ex.map(lambda q:subprocess.run(['python3','-W','ignore',f'n{n}.py','run',str(q[0]),str(q[1]),f'nseg/{q[0]:04d}.mp4'],cwd=d,capture_output=True,text=True),[p for p in P if only is None or p[0] in only]))
    for x in r:
        if x.returncode:print(n,'FAIL',x.stderr[-400:],flush=True)
    open(f'{d}/nl.txt','w').write(''.join(f"file '{d}/nseg/{a:04d}.mp4'\n" for a,_ in P));out='/home/claude/new/'+os.path.basename(old)[:-4]+' - new.mp4'
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-safe','0','-i',f'{d}/nl.txt','-i',old,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',out])
    c=subprocess.run(['ffmpeg','-nostdin','-i',out,'-vf','freezedetect=n=0.0006:d=0.5,blackdetect=d=0.05','-an','-f','null','-'],capture_output=True,text=True).stderr
    g=subprocess.run(['ffprobe','-v','error','-show_entries','stream=nb_frames,duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.split()
    print(n,'DONE',F,g,re.findall(r'freeze_(?:start|duration): [\d.]+|black_start:[\d.]+',c),round(os.path.getsize(out)/1e6),'MB',flush=True)
