import json,glob,sys,re,os
AQUI=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(AQUI)
RAIZ=os.path.dirname(ROOT)
ent=[]
for f in sorted(glob.glob(AQUI+'/b*.txt')):
    cur=None
    for ln in open(f,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('@'):
            k,p,apt,aes=ln[1:].split('|')
            cur=dict(k=k,p=p,apt=apt,aes=aes); ent.append(cur)
        else:
            t,v=ln.split(':',1)
            cur[t]=[x.strip() for x in v.split(';;') if x.strip()]
old=set(json.loads(l)['situacao'] for l in open(RAIZ+'/juntado/todos/dia-a-dia.jsonl'))
seen=set();bad=0
for e in ent:
    if e['k'] in seen or e['k'] in old: print('REPETIDA',e['k']);bad+=1
    seen.add(e['k'])
    for t,n in (('pj',15),('pr',10),('ej',15),('er',10)):
        l=e.get(t,[])
        if len(l)!=n: print('CONTA',e['k'],t,len(l));bad+=1
        if len(set(l))!=len(l): print('DUP',e['k'],t);bad+=1
        if t in('pr','er'):
            for r in l:
                if re.search(r'\d',r) or len(r.split())>25: print('RESP',e['k'],r);bad+=1
print(len(ent),'situacoes',bad,'problemas')
if bad==0 and '--escrever' in sys.argv:
    for lg,pj,pr,ap,fn in (('pt','pj','pr','apt','todos-dia-a-dia-pt.jsonl'),('es','ej','er','aes','todos-dia-a-dia-es.jsonl')):
        with open(ROOT+'/'+fn,'w',encoding='utf8') as o:
            for e in ent:
                o.write(json.dumps(dict(oficio='todos',categoria='dia a dia',grupo=None,lingua=lg,para=e['p'],situacao=e['k'],assunto=e[ap],jeitos=e[pj],respostas=e[pr],gerou='claude-sonnet-5-5'),ensure_ascii=False)+'\n')
    print('escrito')
