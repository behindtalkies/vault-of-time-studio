import numpy as np,subprocess,wave,json
exec(open('fix60v.py').read().split("if not os.path")[0])
o=rd('v61/voice.wav');a=rd('voice/612.mp3');sh=.13;i0,i1=int(3.50*SR),int(6.24*SR);seg=o[i0:i1].copy();d=int(sh*SR);tail=o[i1:i1+d].copy();o[i0:i1+d]=0;o[i0+d:i1+d]=seg
def ed(x,t0,t1,th=.015):
    H=SR//200;q=x[int(t0*SR):int(t1*SR)];e=np.abs(q[:len(q)//H*H]).reshape(-1,H).max(1);i=np.where(e>th)[0];return t0+i[0]/200,t0+(i[-1]+1)/200
P=[ed(a,0,3.8),ed(a,3.9,6.95)];O=ed(o,3.3,3.9);nx=ed(o,3.5,5)[0];print(P,'next old speech',nx)
tot=sum(e-s for s,e in P);room=nx-.10-.12-.02;k=tot/room;print('tempo',k);r=lambda q:np.sqrt((q[np.abs(q)>.02]**2).mean());g=r(o[int(5*SR):int(15*SR)])/r(a)
v=o.copy();v[:int((nx-.03)*SR)]=0;c=.02;st=[]
for s,e in P:
    q=a[max(0,int((s-.01)*SR)):int((e+.09)*SR)];q.astype('<f4').tofile('/tmp/q.f32');x=np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','/tmp/q.f32','-af',f'atempo={k}','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()*g;n=int(.008*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);p=int(c*SR);v[p:p+len(x)]+=x;st.append(c);c+=len(x)/SR+.05
print(st,c)
w=wave.open('v61/voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((v.clip(-1,1)*32767).astype(np.int16).tobytes());w.close()
