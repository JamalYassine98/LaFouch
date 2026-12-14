# ESCOLA DA VOZ · PRONÚNCIA POR PALAVRA · O EXAME (dono 07/12: "não é díax, é días — como na escola"). Nenhuma regra: para cada palavra,
# a régua só sabe como os NATIVOS a dizem (as impressões de palavras_nativos.py). Uma palavra nova "cabe" se fica tão perto dos nativos
# quanto os próprios nativos ficam uns dos outros.
#   · CONTROLE 1: cada nativo, tirado da turma (ela nunca o ouviu), tem de caber.
#   · CONTROLE 2 (às avessas): o nativo de PORTUGUÊS dizendo a palavra escrita igual ("lado", "frente", "dias"→"días", "sem"→"sin")
#     tem de NÃO caber — e, perguntada "isso soa mais à turma do espanhol ou à do português?", tem de dizer português.
#   · O ARGUS (às cegas: o que o dono ouviu não entra): cada palavra das falas dele, e o exemplo do nativo mais parecido ("é assim").
#   python3 palavras_exame.py [--sons]
import json, os, collections
import numpy as np, librosa
import palavras_nativos as pn
AQUI = os.path.dirname(os.path.abspath(__file__)); PROVA = os.path.join(AQUI, '..', 'argus-prova')
K = 3
L = [json.loads(l) for l in open(pn.OUT, encoding='utf-8')]   # o mesmo ouvido dos livros (--sons ou o do sotaque)
V = collections.defaultdict(list)
for x in L: V[(x['lg'], x['w'])].append((x['cid'], np.array(x['v'])))
norm = lambda v: v / (np.linalg.norm(v) + 1e-9)


def dist(v, turma, fora=None):
    """distância média aos K nativos mais perto (1 − parecença), sem contar a mesma pessoa"""
    d = sorted(1 - float(norm(v) @ norm(u)) for c, u in turma if c != fora)
    return float(np.mean(d[:K])) if d else None


def faixa(turma):
    """o quanto os próprios nativos ficam longe da turma (cada um tirado dela)"""
    return np.array([dist(u, turma, fora=c) for c, u in turma])


PAR = {'lado': 'lado', 'frente': 'frente', 'dias': 'días', 'sem': 'sin'}   # a palavra do português → a mesma do espanhol
F = {}
for (lg, w), turma in V.items():
    if lg == 'es' and len(turma) >= 5: F[w] = faixa(turma)
print('palavras com turma (≥ 5 nativos): %d' % len(F))
cabe = lambda w, d: 'cabe' if d <= np.percentile(F[w], 90) else ('NÃO CABE' if d > F[w].max() else 'dúvida')
c1 = collections.Counter()
for w, f in F.items():
    p90, mx = np.percentile(f, 90), f.max()
    for d in f: c1['cabe' if d <= p90 else ('dúvida' if d <= mx else 'NÃO CABE')] += 1
print('CONTROLE 1 (cada nativo tirado da turma): %s' % dict(c1))
print('CONTROLE 2 (português dizendo a palavra escrita igual):')
for wp, we in PAR.items():
    if we not in F: continue
    pt = V[('pt', wp)]
    for c, u in pt:
        d_es = dist(u, V[('es', we)]); d_pt = dist(u, pt, fora=c)
        print('   %-6s → %-6s %-8s · mais perto de: %s' % (wp, we, cabe(we, d_es), 'português' if d_pt < d_es else 'espanhol'))
print('O ARGUS (às cegas):')
F_A = json.load(open(os.path.join(PROVA, 'frases.json'), encoding='utf-8'))
for k in sorted(F_A, key=lambda x: (int(x.rstrip('b')), x)):
    a, _ = librosa.load(os.path.join(PROVA, k + '.wav'), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
    imp = pn.impressoes(F_A[k], a); linha = []
    for w, v in imp.items():
        if w not in F: linha.append('%s (sem turma)' % w); continue
        d = dist(v, V[('es', w)]); r = cabe(w, d)
        extra = ''
        if w in PAR.values() and ('pt', [p for p, e in PAR.items() if e == w][0]) in V:
            dp = dist(v, V[('pt', [p for p, e in PAR.items() if e == w][0])]); extra = ' (mais perto do %s)' % ('PORTUGUÊS' if dp < d else 'espanhol')
        linha.append('%s %s%s' % (w, r, extra))
    print('  %-4s %s' % (k, ' · '.join(linha)), flush=True)
