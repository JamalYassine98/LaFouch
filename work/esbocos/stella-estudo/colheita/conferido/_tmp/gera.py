import json
BASE = 'work/esbocos/stella-estudo/colheita/conferido/_tmp/'
OUT = 'work/esbocos/stella-estudo/colheita/conferido/novo-todos-sobre-o-robo.jsonl'
TOT = dict(lidas=0, linhas=0, tira=0, sai=0, cat=0, dono=0)


def emit(src, ramo, arq, dec, mode='a'):
    L = [json.loads(l) for l in open(BASE + src + '.jsonl')]
    with open(OUT, mode) as f:
        for i in sorted(dec):
            e = dec[i]
            x = L[i]
            row = {"ramo": ramo, "arq": arq, "linha": i, "situacao": x['situacao'],
                   "tira": e.get('tira', []), "porque": e.get('porque', []),
                   "tira_jeitos": e.get('tj', []), "sai_tudo": e.get('sai', False)}
            assert len(row['tira']) == len(row['porque']), (src, i)
            assert all(0 <= k < len(x['respostas']) for k in row['tira'])
            if 'cat' in e:
                row['categoria'] = e['cat']
                TOT['cat'] += 1
            if 'dono' in e:
                row['ao_dono'] = e['dono']
                TOT['dono'] += 1
            f.write(json.dumps(row, ensure_ascii=False) + '\n')
            TOT['linhas'] += 1
            TOT['tira'] += len(row['tira'])
            TOT['sai'] += int(row['sai_tudo'])
    TOT['lidas'] += len(L)
    print(src, len(L), 'lidas;', TOT)
