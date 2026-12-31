import json,sys
from scr3 import S
R="/home/claude/vault-of-time-studio/"
b=open('/home/claude/voice39.sh').read()
for n,(t,g,L,F) in S.items():
    open(R+f'zoomedmap/short{n}-{g}-script.md','w').write(f"# The Zoomed Map: Short {n}\n## {t}\nStatus: reviewed by ChatGPT 6.3 with web fact check, its fixes made, 31 Dec 2026.\n\n## 1. Narration\n"+"\n".join(f"{i+1}. {x}" for i,x in enumerate(L))+"\n\n## 2. Facts and sources\n"+"\n".join('- '+f for f in F)+"\n")
    x="\n".join(L)
    k=min(i for i in(x.find('. '),x.find('? ')) if i>0)+1
    json.dump(dict(title=f"Zoomed Map {n} "+t.replace("'","").replace("?","").replace(".",""),channel="fullarc",series="THE ZOOMED MAP",voice_tempo=1.05,hook=x[:k],chapters=[dict(title="Short",text=x[k:].strip())],note=f"Map Short {n}. Production script and sources: zoomedmap/short{n}-{g}-script.md"),open(R+f'scripts/zoomedmap-{n}-{g}.json','w'),ensure_ascii=False,indent=1)
    s=b.replace("Zoomed Map 39 Why the US Drops Flies From Planes Over Panama",f"Zoomed Map {n} {t}").replace('zoomedmap-39-panama-flies',f'zoomedmap-{n}-{g}').replace('39',str(n)).replace('"16"/"%d"'%n,'"16"/"%d"'%n)
    open(f'/home/claude/voice{n}.sh','w').write(s)
