import json,re,sys
pat=re.compile(r'\d|\$|€|\bhoras?\b|\bminutos?\b|\bstock\b|\bprecio',re.I)
for n in sys.argv[1:]:
    S=[json.loads(l) for l in open('sep-%s.jsonl'%n)];F=[json.loads(l) for l in open('f-%s.jsonl'%n)]
    assert len(S)==len(F)
    for s,f in zip(S,F):
        for i,r in enumerate(f['respostas']):
            if pat.search(r): print(n,s['linha'],i,r)
