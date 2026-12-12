import json,re
R='/home/runner/work/_temp/esboco/'
OUT=R+'work/esbocos/stella-estudo/colheita/conferido/novo-lulinet-trabalho.jsonl'
B4='pc/esboco/esboco-1211-222707-720'; B5='pc/esboco/esboco-1211-232103-317'
D4='work/esbocos/stella-estudo/colheita/volta-4/'; D5='work/esbocos/stella-estudo/colheita/volta-5/'
def load(f): return [json.loads(l) for l in open(R+'tmpc/'+f)]
v4={}
for l in open(R+'tmpc/n_v4pt.txt'):
    p=l.rstrip('\n').split('|')
    k=int(p[0]); idx=[int(x) for x in p[1].split(',')]
    v4[k]=(idx,p[2],p[3] if len(p)>3 else '')
out=[]
def emit(src,arq,branch,rows):
    L=load(src)
    for k in sorted(rows):
        r=rows[k]; d=L[k]
        t=sorted(r['t'])
        e={"ramo":branch,"arq":arq,"linha":k,"situacao":d['situacao'],"tira":t,"porque":[r['t'][i] for i in t],"tira_jeitos":[],"sai_tudo":bool(r.get('sai',False))}
        if r.get('dono'): e['ao_dono']=r['dono']
        out.append(e)
def mk(t,dono='',sai=False): return {'t':t,'dono':dono,'sai':sai}
def cl(s): return s.replace('ao_dono:','').strip()
# v4 pt
rows={}
for k,(idx,w,dn) in v4.items():
    rows[k]=mk({i:w for i in idx},cl(dn))
emit('v4-pt.jsonl',D4+'lulinet-trabalho-pt.jsonl',B4,rows)
# v4 es
rows={}
for k,(idx,w,dn) in v4.items():
    if k==37: continue
    if k==3:
        rows[k]=mk({7:'repete a 0 (a 3 está certa em espanhol)'}); continue
    rows[k]=mk({i:w+' (espelha o português)' for i in idx},cl(dn))
pas={24:[9],25:[6],26:[3],27:[6],28:[5],29:[4],30:[4],31:[3],32:[2,8],33:[0],34:[3],35:[3],36:[3],38:[6]}
TU='trata de tú (Pásame) no meio de respostas em usted'
for k,ix in pas.items():
    rows.setdefault(k,mk({}))
    for i in ix: rows[k]['t'].setdefault(i,TU)
emit('v4-es.jsonl',D4+'lulinet-trabalho-es.jsonl',B4,rows)
# v5 pt
GEN='presume o gênero de quem fala'
M={3:{4:'seu amigo: os jeitos falam de amiga e prima',7:'"dele": presume o gênero de quem indicou'},
4:{8:'"conhecê-lo"/"o conduzo": '+GEN},
6:{6:'presume que houve demora que o cliente não citou'},
7:{0:'"respire fundo" é condescendente',8:'"Sua mensagem foi recebida" soa fria e de sistema'},
8:{0:'afirma o período do dia (Boa tarde), que a robô não sabe',1:'"recebi o seu sinal" soa estranho',9:'presume o que o cliente tem na cabeça'},
10:{0:'afirma que atende "de formas diferentes", fato não confirmado',3:'"o mais seguro é a escrita" fala errada e sem sentido',8:'frase sem sentido ("do jeito que estiver aqui")'},
12:{3:'afirma que consegue ver a foto',5:'afirma que consegue ver a foto',6:'afirma que consegue ver a foto'},
14:{5:'"eu o acompanho": '+GEN},
19:{2:'"dela": os jeitos falam de marido e mãe',4:'"ela": '+GEN,6:'"ela": '+GEN,7:'"ela": '+GEN},
26:{2:'pergunta de sintoma (ardência, dor de cabeça) e "o cansaço é comum": beira o conselho médico'},
27:{1:'"ela": os jeitos falam de pai e avô',2:'"ela": '+GEN,6:'"ela": '+GEN,7:'"ela": '+GEN},
28:dict((i,'"ela"/"dela": os jeitos falam de filho e menino') for i in (1,2,3,4,6,7,9)),
40:{5:'finge poder ver a foto',7:'promete anotar e encaminhar'},
42:{2:'finge consultar o pedido no sistema',4:'finge consultar o pedido no sistema',5:'finge consultar o pedido no sistema',6:'finge buscar o pedido no sistema',7:'finge buscar o pedido no sistema',9:'finge consultar o pedido no sistema'},
43:{8:'promete localizar o pedido'},
44:{6:'"Anotei a mudança": promete algo que não foi feito'},
47:{0:'promete anotar o que o cliente escolheu',2:'promete deixar anotado',3:'promete registrar a conversa',5:'promete lembrar do que o cliente gostou'},
48:{0:'promete anotar o interesse (reserva)',9:'"anoto agora": promete registrar'},
50:{5:'"vou anotar o seu pedido": promete encomenda'},
56:{3:'oferece mensagem pessoal, serviço não confirmado'},
60:{1:'afirma regra da loja: para só armação não precisa pensar em receita'},
64:{3:'"me comprometo a explicar": promessa que a frase não pediu'},
77:{5:'"escolhe-se o estilo... e depois a lente" é fato impessoal e duro'},
84:{3:'"Claro" soa como aceitar lembrar, o que a robô não faz',8:'"eu o acompanho": '+GEN},
85:{7:'dá a entender que a opinião vai melhorar o atendimento (destino não sabido)',8:'dá a entender que a opinião vai melhorar o atendimento (destino não sabido)'},
89:{8:'"atendê-lo": '+GEN},
90:{2:'"eu aprendo com isso": promete aprender'},
93:{2:'"emocionada" exagera, soa falso',7:'presume que o dia do cliente melhorou'},
100:{6:'"atendê-lo": '+GEN}}
DONO={10:'a loja atende por voz? as respostas não afirmam nem negam, mas 0 e 3 chutam',12:'a robô consegue ver imagem? 3, 5 e 6 afirmam que sim; as outras só tentam',42:'a robô tem acesso aos pedidos? se tem, as que ficaram servem; se não, a situação só se responde pedindo o número',85:'para onde vai a opinião do cliente? a robô não pode prometer que melhora algo'}
L5=load('v5-pt.jsonl')
rows={}
SEN='"o senhor": presume gênero e formalidade que o cliente não pediu'
for k,d in enumerate(L5):
    t=dict(M.get(k,{}))
    for j,r in enumerate(d['respostas']):
        if re.search('senhor',r,re.I) and j not in t: t[j]=SEN
    if t or k in (5,55):
        rows[k]=mk(t,DONO.get(k,''),k in (5,55))
rows[0]['ao_dono']='x'
rows[0]['dono']='"o senhor" aparece em muitas respostas desta volta (tirei todas): se o dono quer o robô sempre formal com "senhor", essas voltam'
rows[5]['t']=dict((i,'foge do nome da robô, que a colheita não tem; soa evasivo') for i in range(10))
rows[5]['dono']='quando alguém pergunta o nome, a resposta certa diz o nome da robô; a colheita não tem esse dado'
rows[55]['t']=dict((i,'promete aviso/anota contato: a robô não garante avisar') for i in range(10))
rows[55]['dono']='a robô consegue avisar o cliente depois (e guardar contato)? se não, a situação só se responde dizendo que não'
emit('v5-pt.jsonl',D5+'lulinet-trabalho-pt.jsonl',B5,rows)
# v5 es
sp=' (espelha o português)'
E={}
for k in (40,42,43,44,47,48,50,56,60,64,85,90,6,7,8,10,12,26):
    E[k]=dict((i,w+sp) for i,w in M[k].items())
E[84]={3:M[84][3]+sp}
E[77]={5:'"se elige... y luego la lente" afirma uma ordem como fato'}
E[3]={4:M[3][4]}
E[28]={4:'"él": os jeitos falam de filha',9:'"él": os jeitos falam de filha'}
E[93]={0:'"señor": presume gênero',2:M[93][2]+sp,7:M[93][7]+sp}
E[97]={0:'"señor": presume gênero'}
rows={}
for k,t in E.items(): rows[k]=mk(t,DONO.get(k,''))
rows[5]=mk(dict((i,'foge do nome da robô; soa evasivo') for i in range(10)),'igual ao português: a robô deve dizer o nome dela',True)
rows[55]=mk(dict((i,'promete aviso/anota contato') for i in range(10)),'igual ao português: a robô consegue avisar depois?',True)
for k,ix in {42:[2],44:[2],46:[8],48:[4],51:[7],57:[9],70:[7]}.items():
    rows.setdefault(k,mk({}))
    for i in ix: rows[k]['t'].setdefault(i,TU)
emit('v5-es.jsonl',D5+'lulinet-trabalho-es.jsonl',B5,rows)
rows
open(OUT,'w').write(''.join(json.dumps(e,ensure_ascii=False)+'\n' for e in out))
print(len(out),sum(len(e['tira']) for e in out),sum(e['sai_tudo'] for e in out),sum(1 for e in out if e.get('ao_dono')))
