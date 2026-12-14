# ENTONAÇÃO · OS DOIS OUVIDOS NA PROVA DIFÍCIL (08/12, depois do "prática ou ouvido?": era o ouvido — o Whisper + a escola deu 80% es /
# 78–81% pt no pedaço sozinho). Agora a MESMA frase dita de 2–3 jeitos (o trio/par do Tatoeba): ela acerta qual é qual? Antes, só com a
# melodia: 80% es / 86% pt. E o Argus às cegas com os dois ouvidos. O ouvido do Whisper fica guardado em <escola>/whisper_W.npy
# (o contêiner reinicia: não ouvir tudo de novo).
#   python3 estudo_dois_ouvidos.py
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, itertools, collections
import numpy as np
import estuda_gabarito as eg
from estudo_ouvidos_base import whisper, nova
CACHE = casa.pc_escola('whisper_W.npy')
if os.path.exists(CACHE) and len(np.load(CACHE)) == len(eg.A): W = np.load(CACHE)
else:
    W = np.array([whisper(a, lg)[0] for a, lg in zip(eg.A, eg.LG)]); np.save(CACHE, W)
print('os dois ouvidos: %d pedaços' % len(W), flush=True)
DOIS = np.hstack([eg.X, W])


def prova(X, C):
    """(pedaços certos, pedaços, trios/pares certos, trios/pares) por língua — cada grupo tirado do estudo"""
    r = collections.defaultdict(lambda: [0, 0, 0, 0])
    for lg in sorted(set(eg.LG)):
        s = eg.LG == lg
        for g in sorted(set(eg.Q[s])):
            te = s & (eg.Q == g); tr = s & (eg.Q != g)
            if len(set(eg.Y[tr])) < 2: continue
            clf = nova(C).fit(X[tr], eg.Y[tr]); col = {c: i for i, c in enumerate(clf.classes_)}; P = clf.predict_proba(X[te])
            for i, p in zip(np.where(te)[0], P): r[lg][0] += clf.classes_[int(p.argmax())] == eg.Y[i]; r[lg][1] += 1
            tipos = list(eg.Y[te])
            if str(g).startswith('tat-') and len(set(tipos)) == len(tipos) >= 2 and all(t in col for t in tipos):
                m = max(itertools.permutations(tipos), key=lambda pm: sum(np.log(P[j, col[pm[j]]] + 1e-9) for j in range(len(tipos))))
                r[lg][3] += 1; r[lg][2] += list(m) == tipos
    return r


for nome, X, C in (('só a melodia (hoje)', eg.X, 0.05), ('só o ouvido do Whisper', W, 0.01), ('os DOIS ouvidos', DOIS, 0.01)):
    r = prova(X, C)
    print('%-26s %s' % (nome, ' · '.join('%s: pedaço %d%% · a mesma frase %d de %d (%d%%)' % (lg, 100 * a / b, c, d, 100 * c / max(d, 1)) for lg, (a, b, c, d) in sorted(r.items()))), flush=True)
s = eg.LG == 'es'; clf = nova(0.01).fit(DOIS[s], eg.Y[s])
F = eg.json.load(open(os.path.join(eg.cb.PROVA_ARGUS, 'frases.json'), encoding='utf-8'))
print('O ARGUS às cegas, com os dois ouvidos:')
for k in ('9', '9b', '10', '11', '12'):
    a = eg.ouvir('argus:' + k); m = eg.el.melodia_lugar(F[k], a)
    if m is None: print('   %-4s %-24s —' % (k, F[k])); continue
    x = np.concatenate([m, whisper(a, 'es')[0]])
    print('   %-4s %-24s %s' % (k, F[k], ' · '.join('%s %.2f' % (eg.TIPOS[c], p) for c, p in zip(clf.classes_, clf.predict_proba([x])[0]))), flush=True)
