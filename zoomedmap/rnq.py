# one queue of pieces for all videos, two workers, nothing waits for a slow neighbour
import sys,re,subprocess,glob,os,shutil,time,threading
from concurrent.futures import ThreadPoolExecutor
PID=int(sys.argv[1]);J=[];left={};info={};lk=threading.Lock()
for arg in sys.argv[2:]:
    n=int(arg.split(':')[0]);only=[int(x) for x in arg.split(':')[1].split(',')] if ':' in arg else None;d=f'/home/claude/v{n}'
    old=[f for f in sorted(glob.glob(f'{d}/Short {n:02d} - *.mp4'))][0];F=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',old],capture_output=True,text=True).stdout.strip());P=[(a,min(a+300,F)) for a in range(0,F,300)]
    if only is None:shutil.rmtree(f'{d}/nseg',ignore_errors=True)
    os.makedirs(f'{d}/nseg',exist_ok=True);Q=[p for p in P if only is None or p[0] in only];left[n]=len(Q);info[n]=(d,old,F,P);J+=[(n,p) for p in Q]
def fin(n):
    d,old,F,P=info[n];open(f'{d}/nl.txt','w').write(''.join(f"file '{d}/nseg/{a:04d}.mp4'\n" for a,_ in P));out='/home/claude/new/'+os.path.basename(old)[:-4]+' - new.mp4'
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-safe','0','-i',f'{d}/nl.txt','-i',old,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',out])
    c=subprocess.run(['ffmpeg','-nostdin','-i',out,'-vf','freezedetect=n=0.0006:d=0.5,blackdetect=d=0.05','-an','-f','null','-'],capture_output=True,text=True).stderr
    g=subprocess.run(['ffprobe','-v','error','-show_entries','stream=nb_frames,duration','-of','csv=p=0',out],capture_output=True,text=True).stdout.split()
    print(time.strftime('%H:%M'),n,'DONE',F,g,re.findall(r'freeze_(?:start|duration): [\d.]+|black_start:[\d.]+',c),round(os.path.getsize(out)/1e6),'MB',flush=True)
def work(j):
    n,p=j
    if n==11:
        while os.path.exists(f'/proc/{PID}'):time.sleep(2)
    else:
        x=subprocess.run(['python3','-W','ignore',f'n{n}.py','run',str(p[0]),str(p[1]),f'nseg/{p[0]:04d}.mp4'],cwd=info[n][0],capture_output=True,text=True)
        if x.returncode:print(n,p,'FAIL',x.stderr[-300:],flush=True)
    with lk:left[n]-=1;z=left[n]==0
    if z:fin(n)
with ThreadPoolExecutor(2) as ex:list(ex.map(work,J))
print('ALLDONE',flush=True)
