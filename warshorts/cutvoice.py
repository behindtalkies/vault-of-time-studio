import re,subprocess,json,numpy as np
f='voice/tmpvoice/audio.mp3';SR=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=noise=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
sil=list(zip(map(float,re.findall(r'silence_start: ([\d.]+)',r)),map(float,re.findall(r'silence_end: ([\d.]+)',r))))
W=json.load(open('words.json'));cap={5.44:.42,15.24:.5,29.52:.45,48.69:.45,57.96:.5,68.61:.5,76.52:.5,99.32:.85,102.99:.5,106.77:.5}
keep=[];p=0.;cuts=[]
for a,b in sil:
    if a>108:continue
    k=next((v for q,v in cap.items() if abs(q-b)<.12),.33)
    if b-a>k:m=(a+b)/2;d=(b-a-k)/2;cuts.append((m-d,m+d))
out=[];T=[]
for a,b in cuts+[(len(x)/SR,None)]:
    s=x[int(p*SR):int(a*SR)].copy();n=int(.006*SR)
    if out:s[:n]*=np.linspace(0,1,n)
    s[-n:]*=np.linspace(1,0,n);T.append((p,sum(map(len,out))/SR));out.append(s);p=b
y=np.concatenate(out);END=W[-1][2]
tm=lambda t:next(o+t-a for a,o in reversed(T) if t>=a-1e-6)
W2=[[w,round(tm(a),3),round(tm(b-.02),3)] for w,a,b in W];last=W2[-1][2];DUR=round((last+1.5)*30)/30;y=y[:int(DUR*SR)]
open('v.raw','wb').write(y.astype(np.float32).tobytes());subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','v.raw','-ar','44100','voice_cut.wav'],check=True);json.dump(dict(dur=DUR,w=W2),open('words2.json','w'));print('length',DUR,'last word',last);print(' '.join(f'{i}:{w}@{a:.2f}' for i,(w,a,b) in enumerate(W2)))
