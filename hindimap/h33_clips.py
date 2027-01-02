import subprocess,sys,shutil,os
# name: clip, start, speed, duration out, cx start, cx end, grade
NRM='eq=saturation=1.22:contrast=1.06:gamma=1.02,unsharp=5:5:.5'
DRK="eq=saturation=.35:contrast=1.25:brightness=-.26:gamma=.82,colorbalance=rs=-.06:bs=.10:rm=-.05:bm=.07"
PAL='eq=saturation=.42:contrast=1.02:brightness=.0:gamma=.95,colorbalance=rm=.02:bm=-.03'
OLD='eq=saturation=.62:contrast=1.06:gamma=.96,colorbalance=rm=.07:gm=.02:bm=-.09:rh=.04:bh=-.07,unsharp=5:5:.4'
S={'k':('18560013',24,1.0,7.5,.84,.74,OLD),'a':('18560009',4,2.2,3.6,.49,.50,NRM),'b':('18560011',1,1.5,3.4,.51,.50,NRM),
'd':('18560013',0,1.6,4.0,.80,.72,DRK),'e':('18347614',14,1.6,3.0,.80,.66,DRK),
'f':('18560013',24,1.3,5.8,.84,.74,PAL),'g':('18347614',0,1.5,5.4,.70,.74,NRM),'h':('18560013',0,1.5,4.6,.34,.42,NRM),
'j':('18560013',20,2.5,7.8,.56,.50,NRM)}
for k in (sys.argv[1:] or S):
    c,t,sp,d,x0,x1,g=S[k];shutil.rmtree('seg/'+k,ignore_errors=True);os.makedirs('seg/'+k)
    w=1440*9/16 if c=='18347614' else 1215
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(t),'-t',str(d*sp+.5),'-i',f'clips/{c}.mp4','-vf',f"setpts=(PTS-STARTPTS)/{sp},fps=30,crop={int(w)//2*2}:ih:x='iw*({x0}+({x1}-{x0})*min(1,t/{d}))-ow/2':y=0,scale=1080:1920:flags=lanczos,{g}",'-t',str(d),'-q:v','2',f'seg/{k}/%04d.jpg'],check=True);print(k,len(os.listdir('seg/'+k)))
