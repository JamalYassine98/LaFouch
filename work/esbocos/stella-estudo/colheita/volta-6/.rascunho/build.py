import json,re,glob,sys,os
exec(open('/tmp/v6/lib.py').read())
for f in ['/tmp/v6/b1.py']+sorted(glob.glob('/tmp/v6/argus_b*.py')):
    exec(open(f).read())
BASE='/home/jamal/.stella/sessoes/esboco-2/work/esbocos/stella-estudo/colheita/'
PROP=('Teste','Stella','Argus','Mesa','Fênix','WhatsApp')
def low(t):
    m=re.match(r'^([¿¡"]*)(\w+)(.*)$',t,re.S)
    if not m: return t
    if m.group(2) in PROP: return t
    return m.group(1)+m.group(2)[0].lower()+m.group(2)[1:]+m.group(3)
def nop(t): return re.sub(r'[?.!]+$','',t).strip()
def jeitos(cores,lang):
    pre='oi' if lang=='pt' else 'oye'
    out=[]
    for i,c0 in enumerate(cores):
        out.append(c0 if i%2==0 else nop(low(c0)))
    for c0 in cores:
        if '{robo}' in c0: continue
        out.append('{robo}, '+low(c0))
    for i,c0 in enumerate(cores):
        if '{robo}' in c0 or i%2==0: continue
        out.append(nop(c0)+', {robo}')
    for c0 in cores:
        if '{robo}' in c0: continue
        out.append(nop(c0)+', {robo}')
        out.append(pre+' {robo}, '+low(nop(c0)))
        out.append(nop(low(c0))+' {robo}')
    seen=[]
    for j in out:
        if j not in seen: seen.append(j)
    return seen[:15]
def make(lang):
    rows=[];keys=set()
    for (key,g,apt,aes,jpt,rpt,jes,res) in D:
        assert key not in keys,key; keys.add(key)
        j,r=(jpt,rpt) if lang=='pt' else (jes,res)
        js=jeitos(j,lang)
        assert len(js)==15,(key,len(js))
        assert len(r)==10 and len(set(r))==10,(key,len(r))
        for x in r:
            assert not re.search(r'\d',x),(key,x)
            assert len(x.split())<=25,(key,x)
        rows.append({"oficio":"argus","categoria":"trabalho","grupo":g,"lingua":lang,"para":"dono","situacao":key,"assunto":apt if lang=='pt' else aes,"jeitos":js,"respostas":r,"gerou":"claude-sonnet-5-5"})
    return rows
if __name__=='__main__':
    lang=sys.argv[1]
    out=BASE+'volta-6/argus-trabalho-%s.jsonl'%lang
    rows=make(lang)
    old=set(json.loads(l)['situacao'] for l in open(BASE+'juntado/argus/trabalho.jsonl'))
    dup=[r['situacao'] for r in rows if r['situacao'] in old]
    assert not dup,dup
    open(out,'w').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
    print(lang,len(rows))
