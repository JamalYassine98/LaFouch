import json,sys,os
B=os.path.dirname(os.path.abspath(__file__)); S=os.path.dirname(B)
CAT={'cu':'cumprimento','se':'sentimento','ne':'nao entendi','dd':'dia a dia','da':'datas','og':'ordem geral','sr':'sobre o robo','re':'reclamacao e elogio ao robo','jr':'jeito de responder','md':'momentos delicados','fl':'fora do limite','tr':'trabalho','ou':'outra'}
G={'procura':'o que procura','pedido':'o pedido','duv':'duvidas','rec':'receber e encerrar','preco':'precos e descontos','contas':'contas e gastos','decis':'decisoes da loja','posts':'posts e legendas','camp':'campanhas','ideias':'ideias e publico','app':'app e conferencias','pub':'publicar','avisos':'avisos'}
def um(arq):
  src=[json.loads(l) for l in open(os.path.join(S,'_fonte',arq)) if l.strip()]
  rot=[l.rstrip('\n') for l in open(os.path.join(B,arq.replace('.jsonl','.txt'))) if l.strip() and not l.startswith('#')]
  assert len(rot)==len(src),(arq,len(rot),len(src))
  ch={}
  cp=os.path.join(S,'chaves.txt')
  if os.path.exists(cp):
    for l in open(cp):
      k,c=l.rstrip('\n').split('\t'); ch[k]=c
  out=[];novas=[]
  for i,(d,r) in enumerate(zip(src,rot)):
    p=(r.split(';',4)+['']*5)[:5]
    c,sit,g,f,pq=[x.strip() for x in p]
    cat=CAT[c]
    assert sit and sit==sit.lower() and ' ' not in sit,(i,sit)
    o={'arq':arq,'linha':i,'assunto':d['assunto'],'categoria':cat,'de':d['oficio'] if c=='tr' else 'todos'}
    if c=='tr':
      assert g,(i,r); o['grupo']=G.get(g,g)
    o['situacao']=sit; o['fato']=(f=='f'); o['duvida']=bool(pq) or c=='ou'
    if o['duvida']:
      assert pq,(i,r); o['porque']=pq
    if sit in ch and ch[sit]!=cat: print('AVISO chave com outra categoria',i,sit,ch[sit],cat)
    if sit not in ch: ch[sit]=cat; novas.append(sit)
    out.append(o)
  with open(os.path.join(S,arq),'w') as w:
    for o in out: w.write(json.dumps(o,ensure_ascii=False)+'\n')
  with open(cp,'a') as w:
    for k in novas: w.write(k+'\t'+ch[k]+'\n')
  L=[json.loads(l) for l in open(os.path.join(S,arq))]
  assert len(L)==len(src) and all(L[i]['linha']==i and L[i]['assunto']==src[i]['assunto'] and L[i]['categoria'] in CAT.values() for i in range(len(L)))
  print('OK',arq,len(L),'novas',len(novas))
def ver(arq):
  for i,l in enumerate(open(os.path.join(S,'_fonte',arq))):
    d=json.loads(l); print(i,d['para'][0],'|',d['assunto'],'|',' / '.join(d['jeitos'][:2])[:110])
if __name__=='__main__':
  (ver if sys.argv[1]=='ver' else um)(sys.argv[-1])
