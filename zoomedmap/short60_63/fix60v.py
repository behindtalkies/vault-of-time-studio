import numpy as np,subprocess,wave,shutil,os
SR=44100;rd=lambda f,x=[]:np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,*x,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
if not os.path.exists('v60/voice_old.wav'):shutil.copy('v60/voice.wav','v60/voice_old.wav')
o=rd('v60/voice_old.wav');a=rd('voice/601.mp3')
def edges(x,t0,t1,th):
    H=SR//200;q=x[int(t0*SR):int(t1*SR)];e=np.abs(q[:len(q)//H*H]).reshape(-1,H).max(1);i=np.where(e>th)[0];return t0+i[0]/200,t0+(i[-1]+1)/200
def quiet(x,t0,t1):                         # quietest 40 ms
    H=SR//200;q=x[int(t0*SR):int(t1*SR)];e=np.convolve(np.abs(q[:len(q)//H*H]).reshape(-1,H).max(1),np.ones(8)/8,'valid');i=e.argmin();return t0+(i+4)/200,e.min()
os_,oe=quiet(o,7.5,7.9),quiet(o,9.55,9.85);print('old slot',os_,oe)
ns_,ne=quiet(a,3.4,4.1),quiet(a,6.25,6.65);print('new cut',ns_,ne)
s,e=edges(a,ns_[0],ne[0],.015);S,E=edges(o,os_[0],oe[0],.015);k=(e-s)/(E-S);print('speech',s,e,S,E,'tempo',k)
q=a[int((s-.02)*SR):int((e+.03)*SR)];q.astype('<f4').tofile('/tmp/q.f32');x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/q.f32','-af',f'atempo={k}','-f','f32le','-'],capture_output=True).stdout,np.float32).copy();r=lambda q:np.sqrt((q[np.abs(q)>.02]**2).mean());g=r(o[int(S*SR):int(E*SR)])/r(x);x*=g;n=int(.01*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
v=o.copy();A,B=int(os_[0]*SR),int(oe[0]*SR);v[A:B]=0;p=int((S-.02/k)*SR);m=min(len(x),B-p);v[p:p+m]+=x[:m];print('gain',g,'rest',B-p-len(x))
w=wave.open('v60/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((v.clip(-1,1)*32767).astype(np.int16).tobytes());w.close()
