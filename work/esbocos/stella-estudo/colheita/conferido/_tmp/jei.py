import json,re
D='work/esbocos/stella-estudo/colheita/conferido/_tmp/'
ES={'quiero','necesito','tengo','cómo','qué','hay','hacemos','haz','pon','cambia','ayudame','sugerís','queria','tienda','una','los','las','del','el','mi','un','nuestro','la','y','tu','nos','para','campaña','cuente','publiquen','sencilla','barata'}
PT={'pro','pra','vc','não','preciso','quero','tenho','bora','aí','você','faz','monta','escreve','uma','um','os','as','loja','do','da','dos','das','campanha','ideia','ideias','óculos','dar','obrigado','descansar','vista','título','capa','pareça','propaganda','escritório','viagem','sol','quem','trabalha','muita','gente','só','olha','compra','duas','sei','qual','escolher','tempo','fazer','mas','explicar','o','a','que','de'}
def toks(s): return re.findall(r"[a-záéíóúñãõâêôçü]+",s.lower().replace('{robo}',''))
for v in('v4','v5'):
  for lg in('pt','es'):
    for i,l in enumerate(open(D+v+lg+'.jsonl')):
        d=json.loads(l)
        for k,j in enumerate(d['jeitos']):
            t=set(toks(j))
            e=len(t&ES); p=len(t&(PT-{'o','a','que','de'}))
            if lg=='pt' and e>=1 and p==0: print(v,lg,i,k,'FULL-ES',j)
            if lg=='es' and p>=1 and e==0: print(v,lg,i,k,'FULL-PT',j)
