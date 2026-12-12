import json,re,collections
D='work/esbocos/stella-estudo/colheita/conferido/_tmp/'
STOP=set('de da do que um uma pra pro para com o a os as e é em no na me te vc você robo quero preciso faz faça post legenda campanha pode ser por favor mas não tem eu se tá aí dos das ao à ou já só gente tô'.split())
def tk(s): return {w[:5] for w in re.findall(r"[a-záéíóúñãõâêôçü]{4,}",s.lower().replace('{robo}',''))}-{w[:5] for w in STOP}
for v in('v4','v5'):
  for lg in('pt','es'):
    for i,l in enumerate(open(D+v+lg+'.jsonl')):
        d=json.loads(l)
        T=[tk(j) for j in d['jeitos']]
        cnt=collections.Counter(w for t in T for w in t)
        sit=tk(d['situacao'].replace('-',' '))
        for k,t in enumerate(T):
            sc=sum(1 for w in t if cnt[w]>1 or w in sit)
            if len(t)>=1 and sc==0 and not re.search('necesito|preciso|quiero|quero',d['jeitos'][k]): print(v,lg,i,k,d['situacao'],'|',d['jeitos'][k])
