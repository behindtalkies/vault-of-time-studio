#!/usr/bin/env python3
"""python3 render.py scenes/corsica.py out.mp4            whole video with sound (uses every processor core)
python3 render.py scenes/corsica.py test.jpg 3 12.5 40   check sheet: the pictures at these seconds"""
import sys,os,subprocess,runpy,time
KIT=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,KIT+'/engine');sys.dont_write_bytecode=True
def scene(p):
    G=runpy.run_path(p,run_name='scene');return G
def frame(G,t):
    import engine as e,cv2,numpy as np
    CUT=G.get('CUT',[]);f,c=G['SCN'][sum(t>=k-1e-6 for k in CUT)](t);c.set_source_surface(e.VG);c.paint()   # soft dark edge
    for k in CUT:                                    # small push and flash on a hard cut
        d=t-k
        if 0<=d<.2:
            z=1+.07*(1-d/.2)**2;c._s.flush();f=cv2.warpAffine(f,np.float32([[z,0,e.W/2*(1-z)],[0,z,e.H/2*(1-z)]]),(e.W,e.H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);f[...,3]=255;c=e.ctx(f)
            if d<.067:c.set_source_rgba(1,1,1,.14);c.paint()
    c._s.flush();return f
def sheet(p,out,ts):
    import cv2,numpy as np;G=scene(p);import size
    co=3 if size.W>size.H else 6;w=640 if co==3 else 320;h=w*size.H//size.W;n=len(ts);co=min(co,n);o=np.zeros((-(-n//co)*h,co*w,3),np.uint8)
    for i,t in enumerate(ts):o[i//co*h:i//co*h+h,i%co*w:i%co*w+w]=cv2.resize(frame(G,t)[...,:3],(w,h),interpolation=cv2.INTER_AREA)
    cv2.imwrite(out,o,[cv2.IMWRITE_JPEG_QUALITY,90]);print('saved',out)
def piece(p,a,b,out):
    G=scene(p);import size
    q=subprocess.Popen(['ffmpeg','-nostdin','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{size.W}x{size.H}','-r',str(size.FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',out],stdin=subprocess.PIPE)
    for i in range(a,b):q.stdin.write(frame(G,i/size.FPS).tobytes())
    q.stdin.close();sys.exit(q.wait())
def full(p,out):
    import re,shutil
    t0=time.time();m=re.search(r'size\.(wide|tall)\(([\d.]+)(?:,(?:fps=)?(\d+))?\)',open(p).read());fps=int(m[3] or 30);n=round(float(m[2])*fps);T=out+'.parts';os.makedirs(T,exist_ok=True)
    import engine                                      # makes the globe pictures once, before the workers start
    J=[(a,min(n,a+110)) for a in range(0,n,110)];
    def ok(a,b):
        f=f'{T}/{a:06d}.mp4'
        if not os.path.exists(f):return False
        q=subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip().strip(',');return q==str(b-a)
    Q=[j for j in J if not ok(*j)];print('to do',len(Q),'of',len(J),flush=True);R=[];bad=0;cores=max(1,int(os.environ.get('CORES',os.cpu_count() or 2)))
    while Q or R:
        while Q and len(R)<cores:a,b=Q.pop(0);R.append(((a,b),subprocess.Popen([sys.executable,'-W','ignore',KIT+'/render.py','--piece',p,str(a),str(b),f'{T}/{a:06d}.mp4'])))
        time.sleep(.3)
        for r in list(R):
            if r[1].poll() is not None:R.remove(r);bad+=r[1].returncode!=0;print('frames',*r[0],'done' if r[1].returncode==0 else 'FAILED',flush=True)
    if bad:sys.exit('some pieces failed')
    open(T+'/l.txt','w').write(''.join(f"file '{a:06d}.mp4'\n" for a,b in J));s=p[:-3]+'_sound.py';A=[]
    if os.path.exists(s):
        E=dict(os.environ,PYTHONPATH=KIT+'/engine');subprocess.run([sys.executable,'-W','ignore',s,T+'/sound.wav'],check=True,env=E);A=['-i',T+'/sound.wav','-map','0:v','-map','1:a','-c:a','aac','-b:a','320k','-ar','48000']
    subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-safe','0','-i',T+'/l.txt',*A,'-c:v','copy','-t',str(n/fps),'-movflags','+faststart',out],check=True)
    k=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip().strip(','));print('LENGTH OK' if k==n else 'WRONG LENGTH',k,'frames of',n,'| %.0f seconds of work'%(time.time()-t0));shutil.rmtree(T)
if __name__=='__main__':
    a=sys.argv
    if len(a)<3:sys.exit(__doc__)
    if a[1]=='--piece':piece(a[2],int(a[3]),int(a[4]),a[5])
    elif a[2].endswith(('.jpg','.png')):sheet(a[1],a[2],[float(q) for q in a[3:]] or [1.])
    else:full(a[1],a[2])
