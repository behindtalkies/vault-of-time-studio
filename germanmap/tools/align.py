import json,re,difflib
w=json.load(open('data/words.json'));o={}
n=lambda x:re.sub(r'[^a-zäöüß0-9]','',x.lower())
for i in '12345':
    j=json.load(open(f'/home/claude/vault-of-time-studio/scripts/germanmap-0{i}.json'));s=(j['hook']+' '+j['chapters'][0]['text']).split();a=[n(x) for x in s];b=[n(x[2]) for x in w[i]];r=[]
    for t,x0,x1,y0,y1 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        A,B=w[i][y0][0],w[i][y1-1][1]
        for k in range(x0,x1):
            if t=='equal':q=w[i][y0+k-x0];r.append((q[0],q[1],s[k]))
            else:m=x1-x0;r.append((round(A+(B-A)*(k-x0)/m,2),round(A+(B-A)*(k-x0+1)/m,2),s[k]))
    o[i]=r
json.dump(o,open('data/words.json','w'),ensure_ascii=False)
