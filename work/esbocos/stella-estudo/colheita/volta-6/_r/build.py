import json,re,sys,glob,os
lang=sys.argv[1]
base='work/esbocos/stella-estudo/colheita/volta-6/'
exist={json.loads(l)['situacao'] for l in open('work/esbocos/stella-estudo/colheita/juntado/lulinet/trabalho.jsonl')}
D=[]
GEN=r'bem-vindo\b|tranquilo\b|atendido\b|sozinho\b|cansado\b|animado\b|obrigado\b|sozinha\b|senhor' if lang=='pt' else r'c[óo]modo\b|tranquilo\b|bienvenido\b|contento\b|agradecido\b|se[ñn]or|atendido\b|emocionado\b|cansado\b'
def S(k,g,a,j,r): D.append((k,g,a,j,r))
for f in sorted(glob.glob(base+'_r/%s*.py'%lang)):
    exec(open(f).read())
FIX=[("Seja bem-vindo à loja","Boas-vindas à loja"),("Seja bem-vindo outra vez","Boas-vindas outra vez"),("Seja bem-vindo.","Boas-vindas."),("Bem-vindo de volta","Que bom ter você de volta"),("Bem-vindo.","Boas-vindas."),("Fique tranquilo,","Calma,"),("Pode ir tranquilo.","Pode ir em paz."),("Tranquilo, no seu tempo","Sem pressa, no seu tempo"),("que tenha ficado bem atendido","que o atendimento tenha agradado"),
("Bem-vinda de volta","Que bom ter você de volta"),("Seja bem-vinda","Boas-vindas")]
FIXES={'es':[]}
out=[];seen=set()
ok=True
for k,g,a,j,r in D:
    if lang=='pt':
        r=[reduce_ for reduce_ in r]
        for i,x in enumerate(r):
            for a1,b1 in FIX: x=x.replace(a1,b1)
            r[i]=x
    if k in exist or k in seen: print('CHAVE REPETIDA',k); ok=False
    seen.add(k)
    if len(j)!=15 or len(r)!=10: print('CONTAGEM',k,len(j),len(r)); ok=False
    if len(set(j))!=15 or len(set(r))!=10: print('DUPLICADO',k); ok=False
    for x in r:
        if re.search(r'\d',x): print('DIGITO',k,x); ok=False
        if len(x.split())>25: print('LONGA',k,x); ok=False
        if re.search(r'bem-vindo\b|tranquilo\b|atendido\b|sozinho\b|cansado\b|animado\b|obrigado\b|sozinha\b|bem-vinda\b|señor|senhor',x,re.I): print('GENERO',k,x); ok=False
    out.append({"oficio":"lulinet","categoria":"trabalho","grupo":g,"lingua":lang,"para":"cliente","situacao":k,"assunto":a,"jeitos":j,"respostas":r,"gerou":"claude-sonnet-5-5"})
print(len(out),'situacoes',ok)
if ok or '--force' in sys.argv:
    with open(base+'lulinet-trabalho-%s.jsonl'%lang,'w') as f:
        for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
