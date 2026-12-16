"""Passo 7 do LoRA da língua real: a conferência por código dos JSON em passo7 (as frases SEM e COM idênticas, as respostas diferentes,
a nota do programa, o tempo) e se alguma cópia caiu em candidatos\\gemma-4-e4b depois do começo. Só lê."""
import glob, json, os, sys, time
P = '/mnt/d/LaFouch/Stella/escola/intelecto/lora/lingua-real/passo7'
C = '/mnt/d/LaFouch/Stella/escola/intelecto/candidatos/gemma-4-e4b'
INICIO = time.mktime(time.strptime('2026-12-16 17:19', '%Y-%m-%d %H:%M'))
J = sorted(glob.glob(os.path.join(P, 'aula-*-lora-*.json')))
por = {}
for j in J:
    b = os.path.basename(j); modo = 'sem' if '-sem-lora-' in b else 'com'; chave = b.split('-super60-')[0][5:]
    por.setdefault(chave, {})[modo] = j
tot = {'sem': 0, 'com': 0}; seg = {'sem': 0.0, 'com': 0.0}; falha = []
print('aula | SEM % | COM % | respostas diferentes | frases iguais | log')
for k in sorted(por):
    d = {m: json.load(open(por[k][m], encoding='utf-8')) for m in ('sem', 'com')}
    ls, lc = d['sem']['linhas'], d['com']['linhas']
    iguais = [a['frase'] for a in ls] == [b['frase'] for b in lc] and [a['gabarito'] for a in ls] == [b['gabarito'] for b in lc]
    dif = sum(json.dumps(a['resposta'], sort_keys=True, ensure_ascii=False) != json.dumps(b['resposta'], sort_keys=True, ensure_ascii=False) for a, b in zip(ls, lc))
    for m in ('sem', 'com'): tot[m] += len(d[m]['linhas']); seg[m] += sum(r['s'] for r in d[m]['linhas'])
    if not iguais or len(ls) != 60 or len(lc) != 60: falha.append(k)
    print('%s | %s | %s | %d/%d | %s | %s' % (k, d['sem']['tudo_certo_%'], d['com']['tudo_certo_%'], dif, len(ls), 'sim' if iguais else 'NAO',
          os.path.basename(por[k]['sem']).split('-2026')[0].replace('-sem-lora', '-{sem,com}-lora') + '.log'))
print('aulas %d | frases SEM %d, COM %d | soma dos segundos por frase (só o gerador): SEM %.0f s, COM %.0f s' % (len(por), tot['sem'], tot['com'], seg['sem'], seg['com']))
print('falhas (frases diferentes ou != 60):', falha or 'nenhuma')
novos = [os.path.basename(x) for x in glob.glob(os.path.join(C, 'aula-*.json')) if os.path.getmtime(x) >= INICIO]
print('cópias novas em candidatos/gemma-4-e4b desde 17:19:', novos or 'nenhuma')
print('cópias na passo7 (copia-*):', len(glob.glob(os.path.join(P, 'copia-aula-*.json'))))
