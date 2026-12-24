import json,sys,re,glob
NEW=json.load(open(sys.argv[1]))
Q={q['id']:q for q in json.load(open('data/questions.json'))['questions']}
files={f:open(f).read() for f in glob.glob('tools/*.py')}
for qid,newd in NEW.items():
    q=Q[qid]; key=q['question'][:18]
    hits=[(f,t.find(key)) for f,t in files.items() if key in t]
    if len(hits)!=1 and not all(h[0]==hits[0][0] for h in hits): print('AMBIG',qid,[h[0] for h in hits]); continue
    f,pos=hits[0]; t=files[f]
    if t.count(key)>1: print('MULTI',qid,f,t.count(key))
    olds=[c for i,c in enumerate(q['choices']) if i!=q['answer']]
    assert len(olds)==len(newd),qid
    end=pos+1500
    seg=t[pos:end]
    for o,n in zip(olds,newd):
        for qt in ("'","\""):
            if qt+o+qt in seg: seg=seg.replace(qt+o+qt,qt+n+qt,1); break
        else: print('NOTFOUND',qid,o)
    files[f]=t[:pos]+seg+t[end:]
for f,t in files.items(): open(f,'w').write(t)
