# ENTONAÇÃO · A PROVA DE SEMPRE COM EXEMPLOS A MAIS (um lugar só, para os estudos que dão prática nova a ela: o livro inteiro,
# os professores de fora). A prova é a do gabarito (cada frase/grupo tirado do estudo; a mesma frase dita de 2–3 jeitos: qual é qual);
# os exemplos a mais só entram no ESTUDO — nunca na prova.
import itertools
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

DOIS = 0.01   # os dois ouvidos (a melodia + o Whisper) estudam com este freio (estudo dos dois ouvidos, 08/12)
nova = lambda C: make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=5000, class_weight='balanced'))


def prova(eg, LG, Xg, Xe, Ye, C=0.05, cada=None):
    """a prova de sempre na língua LG, estudando também os exemplos a mais → (pedaços certos, pedaços, trios certos, trios). cada = uma lista: recebe
    (o pedaço, o que ela disse, a certeza de cada tipo) de todas as respostas"""
    s = eg.LG == LG; ok = n = trio_ok = trio_n = 0
    for g in sorted(set(eg.Q[s])):
        te = s & (eg.Q == g); tr = s & (eg.Q != g)
        if len(set(eg.Y[tr])) < 2: continue
        clf = nova(C).fit(np.vstack([Xg[tr], Xe]) if len(Xe) else Xg[tr], np.concatenate([eg.Y[tr], Ye]) if len(Xe) else eg.Y[tr])
        col = {c: i for i, c in enumerate(clf.classes_)}; P = clf.predict_proba(Xg[te])
        for i, p in zip(np.where(te)[0], P):
            ok += clf.classes_[int(p.argmax())] == eg.Y[i]; n += 1
            if cada is not None: cada.append((int(i), int(clf.classes_[int(p.argmax())]), p))
        tipos = list(eg.Y[te])
        if str(g).startswith('tat-') and len(set(tipos)) == len(tipos) >= 2 and all(t in col for t in tipos):   # a MESMA frase de 2–3 jeitos: qual é qual
            melhor = max(itertools.permutations(tipos), key=lambda pm: sum(np.log(P[j, col[pm[j]]] + 1e-9) for j in range(len(tipos))))
            trio_n += 1; trio_ok += list(melhor) == tipos
    return ok, n, trio_ok, trio_n


def linha(nome, r, Ye):
    ok, n, to, tn = r; Ye = np.asarray(Ye, dtype=int)
    print('%-44s cada pedaço %3d de %3d (%2.0f%%) · a mesma frase de 2–3 jeitos %2d de %2d (%2.0f%%) · exemplos a mais: %d (afirma %d · pergunta %d · exclama %d)'
          % (nome, ok, n, 100 * ok / max(n, 1), to, tn, 100 * to / max(tn, 1), len(Ye), (Ye == 0).sum(), (Ye == 1).sum(), (Ye == 2).sum()), flush=True)
