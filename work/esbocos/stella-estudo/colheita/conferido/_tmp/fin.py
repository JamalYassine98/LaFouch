import json
o=json.load(open('work/esbocos/stella-estudo/colheita/conferido/_tmp/out.json'))
with open('work/esbocos/stella-estudo/colheita/conferido/novo-semp-trabalho.jsonl','w') as f:
    for e in o: f.write(json.dumps(e,ensure_ascii=False)+'\n')
print(len(o),sum(len(e['tira']) for e in o),sum(1 for e in o if e.get('ao_dono')))
