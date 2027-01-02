import json,re,wave,numpy as np
from pocketsphinx import Decoder
j=json.load(open('voice/tmpvoice/timing.json'));w=wave.open('v16.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16);SR=16000
D=Decoder(lm=None,loglevel='FATAL');add={'nazi':'N AA T S IY','torgau':'T AO R G AW','remagen':'R EY M AA G AH N','normandy':'N AO R M AH N D IY','soviets':'S OW V IY AH T S','soviet':'S OW V IY AH T',"patton's":'P AE T AH N Z'}
for k,v in add.items():
    if not D.lookup_word(k):D.add_word(k,v,True)
NUM={'1944':'nineteen forty four'};out=[]
for p in j['parts']:
    a=max(0,p['start']-.15);b=p['end']+.25;t=p['text'].lower().replace('1944','nineteen forty-four')
    ws=re.findall(r"[a-z']+",t.replace('-',' '));ok=[q for q in ws if D.lookup_word(q)];miss=set(ws)-set(ok)
    if miss:print('no word',miss)
    D.set_align_text(' '.join(ok));D.start_utt();D.process_raw(x[int(a*SR):int(b*SR)].tobytes(),full_utt=True);D.end_utt()
    for s in D.seg():
        if s.word[0] in '<[':continue
        out.append((re.sub(r'\(\d\)','',s.word),round(a+s.start_frame/100,2),round(a+(s.end_frame+1)/100,2)))
json.dump(out,open('words.json','w'));print(len(out));print(' '.join(f'{w}@{a}' for w,a,b in out))
