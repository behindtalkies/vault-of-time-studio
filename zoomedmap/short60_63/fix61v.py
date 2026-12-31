import json,numpy as np,subprocess,wave
SR=44100;rd=lambda f,x=[]:np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,*x,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
import os,shutil
if not os.path.exists('v61/voice_old.wav'):shutil.copy('v61/voice.wav','v61/voice_old.wav');shutil.copy('v61/w.json','v61/w_old.json')
K=1.15;a=rd('voice/611.mp3',['-af',f'atempo={K}']);o=rd('v61/voice_old.wav')
# speech parts from the sound itself
H=SR//100;e=np.abs(a[:len(a)//H*H]).reshape(-1,H).max(1);on=np.where(e>.014)[0]/100.;P=[];s=on[0];p=on[0]
for t in on[1:]:
    if t-p>.22:P.append((s,p+.01));s=t
    p=t
P.append((s,p+.01));print([(round(x,2),round(y,2)) for x,y in P])
rms=lambda q:np.sqrt((q[np.abs(q)>.02]**2).mean());g=rms(o[int(40*SR):int(57*SR)])/rms(a);print('gain',g)
W=[(w,t/K) for w,t in json.load(open('voice/611-words2.json'))];ow=json.load(open('v61/w_old.json'))
T=57.92;out=[o[:int(57.85*SR)]];cur=57.85;nw=[x for x in ow['words'] if x[1]<57.9];gaps=[]
for i,(s,p) in enumerate(P):
    gap=.26 if i==0 else (.22 if s-P[i-1][1]>.3 else .15);out.append(np.zeros(int(gap*SR),np.float32));gaps.append([cur,cur+gap]);cur+=gap;x=a[max(0,int((s-.02)*SR)):int((p+.05)*SR)]*g;n=int(.008*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    lo=P[i-1][1] if i else -1
    for w,t in W:
        if lo-.12<=t<p-.12 and (i==0 or t>=(P[i-1][1]-.12)):nw.append([w,round(cur+max(0,t-s)+.02,2)])
    out.append(x);cur+=len(x)/SR
v=np.concatenate(out+[np.zeros(int(.05*SR),np.float32)]);w=wave.open('v61/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((v.clip(-1,1)*32767).astype(np.int16).tobytes());w.close()
json.dump(dict(words=nw,gaps=[q for q in ow['gaps'] if q[0]<57.7]+gaps),open('v61/w.json','w'));print(cur,nw[-34:])
