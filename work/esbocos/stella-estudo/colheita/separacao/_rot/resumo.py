import json, os, collections
B = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(B)
CATS = {'cumprimento', 'sentimento', 'nao entendi', 'dia a dia', 'datas', 'ordem geral', 'sobre o robo',
        'reclamacao e elogio ao robo', 'jeito de responder', 'momentos delicados', 'fora do limite', 'trabalho', 'outra'}
ordem = [l.strip() for l in open(os.path.join(B, 'ordem.lst')) if l.strip()]
cat = collections.Counter(); duv = fato = tot = 0; falta = []; erros = []
ch = {}
for a in ordem:
    p = os.path.join(S, a)
    if not os.path.exists(p):
        falta.append(a); continue
    src = [json.loads(l) for l in open(os.path.join(S, '_fonte', a))]
    L = [json.loads(l) for l in open(p)]
    if len(L) != len(src): erros.append((a, 'linhas', len(L), len(src)))
    for i, (o, d) in enumerate(zip(L, src)):
        if o['linha'] != i or o['assunto'] != d['assunto'] or o['categoria'] not in CATS or o['arq'] != a:
            erros.append((a, i))
        if o['categoria'] == 'trabalho' and (o['de'] != d['oficio'] or not o.get('grupo')): erros.append((a, i, 'de/grupo'))
        if o['duvida'] and not o.get('porque'): erros.append((a, i, 'porque'))
        ch.setdefault(o['situacao'], set()).add(o['categoria'])
        cat[o['categoria']] += 1; duv += o['duvida']; fato += o['fato']; tot += 1
print('arquivos', len(ordem) - len(falta), 'situacoes', tot, 'duvida', duv, 'fato', fato, 'chaves', len(ch))
for k, v in cat.most_common(): print(' ', v, k)
print('faltam', falta, 'erros', erros[:10])
print('chaves com mais de uma categoria', [k for k, v in ch.items() if len(v) > 1])
