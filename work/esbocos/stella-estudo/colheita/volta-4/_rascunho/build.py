import json,re,sys,glob
base='work/esbocos/stella-estudo/colheita/volta-4/'
R=base+'_rascunho/'
chaves=set(l.split('\t')[0] for l in open(R+'chaves.txt',encoding='utf8') if l.strip())
def lf(s): return s[0].lower()+s[1:]
def strip(s): return re.sub(r'[\s.!?¡¿,]+$','',s)
def norm(s): return re.sub(r'[¿?¡!.,]','',s).lower()
def derive(b):
    d=[ '{robo}, '+lf(b[0]), strip(b[2])+', {robo}', '{robo} '+lf(strip(b[4])), strip(b[6])+' {robo}', norm(b[1]), norm(b[3])]
    return b+d
sits={}
for f in sorted(glob.glob(R+'f*.txt'))+sorted(glob.glob('/tmp/f*.txt')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        if l.startswith('@'):
            k,a,p=l[1:].split('|')
            if k in sits: continue
            cur=sits.setdefault(k,{'a':a,'p':p,'P-':[],'P+':[],'E-':[],'E+':[]})
        else: cur[l[:2]].append(l[2:])
out={'pt':[],'es':[]}
bad=0
for k,s in sits.items():
    if k in chaves: print('CHAVE EXISTE',k); bad+=1
    for lg,L in (('pt','P'),('es','E')):
        if len(s[L+'-'])!=9 or len(s[L+'+'])!=10: print('contagem',k,lg,len(s[L+'-']),len(s[L+'+'])); bad+=1; continue
        j=derive(s[L+'-']); r=s[L+'+']
        if len(set(j))!=15: print('jeitos repetidos',k,lg); bad+=1
        if len(set(r))!=10: print('resp repetidas',k,lg); bad+=1
        for x in r:
            if re.search(r'\d',x) or len(x.split())>25: print('resp ruim',k,x); bad+=1
        out[lg].append({"oficio":"todos","categoria":"ordem geral","lingua":lg,"para":s['p'],"situacao":k,"assunto":s['a'],"jeitos":j,"respostas":r,"gerou":"claude-sonnet-5-5"})
print(len(sits),'situacoes; problemas',bad)
if bad==0 and len(sys.argv)>1:
    for lg in out:
        with open(base+'todos-ordem-geral-%s.jsonl'%lg,'w',encoding='utf8') as fo:
            for o in out[lg]: fo.write(json.dumps(o,ensure_ascii=False)+'\n')
    print('escrito')
