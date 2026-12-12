import json
m={29:[0,2,5,8],30:[3,6],31:[2,6],32:[1,9],33:[0,1,3,5,9],34:[2,9],35:[2,4],36:[2,8],37:[2],45:[0,2],47:[3,6],28:[6],27:[2],26:[5],25:[7],24:[7],23:[4]}
L=[json.loads(l) for l in open('tmpc/v4-es.jsonl')]
for k,v in m.items():
    for j in v: print(k,j,L[k]['respostas'][j][:105])
