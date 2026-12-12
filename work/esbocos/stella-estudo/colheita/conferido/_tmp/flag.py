import json
D='work/esbocos/stella-estudo/colheita/conferido/_tmp/'
F={'v4':{0:[2],2:[4],3:[9],7:[0,5],18:[0],25:[0],31:[0],37:[4],38:[0,4],41:[7],45:[3],47:[6],53:[3]},
   'v5':{1:[7,8],3:[8],37:[7],39:[2,4],61:[2],65:[7],66:[1,3],80:[7],82:[7],89:[0],90:[4],91:[0,2,4,7],93:[8],99:[9],113:[8]}}
for v,d in F.items():
    P=[json.loads(l) for l in open(D+v+'pt.jsonl')]
    E=[json.loads(l) for l in open(D+v+'es.jsonl')]
    for i,ks in d.items():
        for k in ks:
            print(v,i,k,'PT:',P[i]['respostas'][k][:70])
            print('        ES:',E[i]['respostas'][k][:90])
