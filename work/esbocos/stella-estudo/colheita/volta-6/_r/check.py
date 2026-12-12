import json,re
b='work/esbocos/stella-estudo/colheita/volta-6/'
ex={json.loads(l)['situacao'] for l in open('work/esbocos/stella-estudo/colheita/juntado/lulinet/trabalho.jsonl')}
R={}
for l in 'pt','es':
    R[l]=[json.loads(x) for x in open(b+'lulinet-trabalho-%s.jsonl'%l)]
    for o in R[l]:
        assert len(o['jeitos'])==15 and len(o['respostas'])==10 and o['lingua']==l and o['situacao'] not in ex
        assert not any(re.search(r'\d',x) for x in o['respostas'])
    ks=[o['situacao'] for o in R[l]]; assert len(ks)==len(set(ks)); print(l,len(ks))
assert [o['situacao'] for o in R['pt']]==[o['situacao'] for o in R['es']]
print('ok')
