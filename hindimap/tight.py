import subprocess,re,json,numpy as np,wave
SR=44100
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','audio.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
o=subprocess.run(['ffmpeg','-i','audio.mp3','-af','silencedetect=n=-36dB:d=0.16','-f','null','-'],capture_output=True,text=True).stderr
s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)];e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
seg=[];p=0
for i,j in zip(s,e):seg.append((p,i));p=j
if p<len(a)/SR-.2:seg.append((p,len(a)/SR))
seg=[q for q in seg if q[1]-q[0]>.08]
L=json.load(open('lines.json'));ph=[]
for i,l in enumerate(L):
    for w in re.findall(r'[^,।?!]+[,।?!]',l.replace('.','।')):ph.append((i,w.strip()))
# match phrases to segments: each segment holds 1..n phrases (or a phrase spans up to 2 segments), monotone DP on length
C=[len(x[1]) for x in ph];rate=sum(b-a_ for a_,b in seg)/sum(C);n,m=len(ph),len(seg);INF=1e9;D=np.full((n+1,m+1),INF);D[0,0]=0;B={}
for i in range(n+1):
    for j in range(m+1):
        if D[i,j]>=INF:continue
        for x in range(1,4):
            for y in range(1,3):
                if (x>1 and y>1) or i+x>n or j+y>m:continue
                c=(sum(C[i:i+x])*rate-(seg[j+y-1][1]-seg[j][0]))**2+.15*(x-1)+.15*(y-1)
                if D[i,j]+c<D[i+x,j+y]:D[i+x,j+y]=D[i,j]+c;B[i+x,j+y]=(i,j)
out=[];k=(n,m)
while k!=(0,0):q=B[k];out.append((q,k));k=q
out=out[::-1]
# build the tight voice
GAP={',':.17,'।':.30,'?':.34,'!':.34};y=[np.zeros(int(.12*SR))];t=.12;T=[];pad=.05
for (i0,j0),(i1,j1) in out:
    st=t
    for j in range(j0,j1):
        x=a[max(0,int((seg[j][0]-pad)*SR)):int((seg[j][1]+pad+.04)*SR)].copy();f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);y.append(x);t+=len(x)/SR
        if j<j1-1:y.append(np.zeros(int(.12*SR)));t+=.12
    T.append([round(st,2),round(t,2),ph[i0][0],' '.join(p[1] for p in ph[i0:i1])])
    last=i1==n or ph[i1][0]!=ph[i1-1][0];g=GAP[ph[i1-1][1][-1]]+(.12 if last else 0);y.append(np.zeros(int(g*SR)));t+=g
v=np.concatenate(y);w=wave.open('tight.wav','wb');w.setparams((1,2,SR,0,'NONE',''));w.writeframes((v.clip(-1,1)*32767).astype(np.int16).tobytes());w.close()
json.dump(T,open('T.json','w'),ensure_ascii=False)
for q in T:print(*q)
print('len',t,len(ph),len(seg))
