import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# SAEM AS 19 REGRAS PENDENTES DA MEMÓRIA (TRACO, 19/12; dono: "pronto, continue" — a parte 1 do estudo da memória, memoria/LEIA.md §5b):
# resto de duas lógicas que já saíram do código — 14 "a sessão ensina" (08–13/12) e 5 "o Argus rascunha a lição do próprio erro" (até
# 18/12). Nunca valeram e o dono nunca as viu. A cópia: aprendizado/copias/licoes-antes-tirar-pendentes-2026-12-19.jsonl.
#   python3 tira_pendentes.py [ver|faz]
import os, json, collections
sys.path.insert(0, casa.memoria()); import aprende
sai = lambda l: l.get('estado') == 'pendente' and l.get('de') in ('sessão', 'argus') and not l.get('resposta')
L = aprende._le('licoes.jsonl'); S = [l for l in L if sai(l)]
print('as lições: %d · saem: %d %s' % (len(L), len(S), dict(collections.Counter(l.get('de') for l in S))))
if len(S) != 19: print('NÃO SÃO AS 19 QUE EU LI: não mexo.'); sys.exit(1)
if sys.argv[1:] == ['faz']:
    copia = os.path.join(aprende.pasta('copias'), 'licoes-antes-tirar-pendentes-2026-12-19.jsonl'); os.makedirs(os.path.dirname(copia), exist_ok=True)
    with open(copia, 'w', encoding='utf-8') as f: f.writelines(json.dumps(l, ensure_ascii=False) + '\n' for l in L)
    N = aprende._muda('licoes.jsonl', lambda A: [l for l in A if not sai(l)])
    print('a cópia: %s (%d linhas) · depois: %d lições · pendentes que restam: %d' % (copia, len(L), len(N), sum(1 for l in N if l.get('estado') == 'pendente')))
