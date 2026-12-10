# ENTONAÇÃO · O LIVRO INTEIRO (dono 07/12 noite: "se der MUITOS exemplos para ela praticar, ela vai ter uma melhoria explosiva"; 10/12:
# "terminar a ferramenta de voz… para ver se o Argus pode finalmente falar" — a melodia do livro inteiro foi extraída em 08/12 e este
# estudo nunca rodou). A PROVA é a de sempre (o gabarito: cada frase/grupo tirado do estudo; a mesma frase dita de 2–3 jeitos) — o que
# muda é só o ESTUDO: além do gabarito, ela pratica com os BONS PROFESSORES do livro inteiro (as pessoas cujo "?"/"!" soa diferente da
# própria afirmação, pela MESMA régua do professor — bons_professores.NOTAS), em degraus: 0 · os 8 melhores · 50 · 150 · todos (≥ 0,5).
# Ninguém do gabarito entra como exemplo a mais (a pessoa da prova nunca é ouvida no estudo). Nada é gravado no gabarito.
#   python3 estudo_livro.py <língua: es|pt> [--whisper]     (--whisper: os dois ouvidos; ouve os clipes dos 150 melhores — demora)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, json, itertools
import numpy as np
LG = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ('es', 'pt') else 'es'
COM_WHISPER = '--whisper' in sys.argv
_argv = sys.argv; sys.argv = ['bons_professores.py'] + (['--pt'] if LG == 'pt' else [])
import bons_professores as bp   # a régua do professor e as notas de cada pessoa do livro (sem --grava: o gabarito não muda)
sys.argv = _argv
import estuda_gabarito as eg    # o gabarito: os pedaços, a melodia de cada um, os grupos da prova (ele roda a prova de hoje ao carregar)
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
print('\n===== O LIVRO INTEIRO · %s =====' % LG, flush=True)
M = {x['id'][3:]: x['m'] for x in bp.D if x.get('cv') and x.get('m') is not None}          # o clipe → a melodia inteira dele (a mesma medida do gabarito)
DONO = {x['id'][3:]: x['cid'] for x in bp.D if x.get('cv')}
pref = 'cv:' if LG == 'es' else 'cvpt:'
na_prova = {DONO.get(it['audio'][len(pref):]) for it in eg.G['itens'] if it['audio'].startswith(pref)} - {None}   # as pessoas do gabarito
largura = eg.X.shape[1]


def exemplos(n):
    """os exemplos a mais dos n melhores professores de cada tipo (nota ≥ 0,5): o '?' ou '!' deles + as próprias afirmações → (X, Y, pessoas)"""
    X, Y, vistos, gente = [], [], set(), set()
    for tipo in (1, 2):
        nota = bp.NOTAS.get(tipo) or {}
        bons = [c for c in sorted(nota, key=nota.get, reverse=True) if nota[c] >= 0.5 and c not in na_prova][:n]
        for c in bons:
            for t in (tipo, 0):
                for audio, _ in bp.P[c][t]:
                    m = M.get(audio)
                    if audio in vistos or m is None or len(m) != largura: continue
                    vistos.add(audio); X.append(m); Y.append(t); gente.add(c)
    return np.array(X, dtype=float).reshape(-1, largura), np.array(Y, dtype=int), gente


nova = lambda C: make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=5000, class_weight='balanced'))


def prova(Xg, Xe, Ye, C=0.05):
    """a prova de sempre nesta língua, estudando também os exemplos a mais → (pedaços certos, pedaços, trios certos, trios)"""
    s = eg.LG == LG; ok = n = trio_ok = trio_n = 0
    for g in sorted(set(eg.Q[s])):
        te = s & (eg.Q == g); tr = s & (eg.Q != g)
        if len(set(eg.Y[tr])) < 2: continue
        clf = nova(C).fit(np.vstack([Xg[tr], Xe]) if len(Xe) else Xg[tr], np.concatenate([eg.Y[tr], Ye]) if len(Xe) else eg.Y[tr])
        col = {c: i for i, c in enumerate(clf.classes_)}; P = clf.predict_proba(Xg[te])
        for i, p in zip(np.where(te)[0], P):
            ok += clf.classes_[int(p.argmax())] == eg.Y[i]; n += 1
        tipos = list(eg.Y[te])
        if str(g).startswith('tat-') and len(set(tipos)) == len(tipos) >= 2 and all(t in col for t in tipos):   # a MESMA frase de 2–3 jeitos: qual é qual
            melhor = max(itertools.permutations(tipos), key=lambda pm: sum(np.log(P[j, col[pm[j]]] + 1e-9) for j in range(len(tipos))))
            trio_n += 1; trio_ok += list(melhor) == tipos
    return ok, n, trio_ok, trio_n


def linha(nome, r, Ye):
    ok, n, to, tn = r
    print('%-40s cada pedaço %3d de %3d (%2.0f%%) · a mesma frase de 2–3 jeitos %2d de %2d (%2.0f%%) · exemplos a mais: %d (afirma %d · pergunta %d · exclama %d)'
          % (nome, ok, n, 100 * ok / max(n, 1), to, tn, 100 * to / max(tn, 1), len(Ye), (Ye == 0).sum(), (Ye == 1).sum(), (Ye == 2).sum()), flush=True)


print('pessoas com nota ≥ 0,5 fora da prova: pergunta %d · exclama %d · pessoas do gabarito (ficam fora do estudo a mais): %d'
      % (sum(v >= .5 and c not in na_prova for c, v in (bp.NOTAS.get(1) or {}).items()), sum(v >= .5 and c not in na_prova for c, v in (bp.NOTAS.get(2) or {}).items()), len(na_prova)), flush=True)
print('-- SÓ A MELODIA (o ouvido de hoje) --', flush=True)
melhor = None
for nome, n in (('0 · só o gabarito (hoje)', 0), ('os 8 melhores professores de cada tipo', 8), ('os 50 melhores', 50), ('os 150 melhores', 150), ('TODOS os bons professores (≥ 0,5)', 10 ** 6)):
    Xe, Ye, gente = exemplos(n) if n else (np.zeros((0, largura)), np.zeros(0, dtype=int), set())
    r = prova(eg.X, Xe, Ye); linha(nome, r, Ye)
    if melhor is None or r[0] > melhor[0]: melhor = (r[0], nome, n)
print('o melhor degrau da melodia: %s' % melhor[1], flush=True)

if COM_WHISPER:   # OS DOIS OUVIDOS (08/12: "era o ouvido, não a prática") — agora com a prática do livro: o Whisper ouve os clipes dos 150 melhores
    import librosa
    from estudo_ouvidos_base import whisper
    arq = casa.pc_escola('whisper_W.npy')
    Wg = np.load(arq) if os.path.exists(arq) else None
    if Wg is None or len(Wg) != len(eg.A):
        Wg = np.array([whisper(a, lg)[0] for a, lg in zip(eg.A, eg.LG)]); np.save(arq, Wg)
    print('-- OS DOIS OUVIDOS (a melodia + o Whisper) --', flush=True)
    cache = casa.pc_escola('whisper_livro_%s.npz' % LG); ja = {}
    if os.path.exists(cache):
        z = np.load(cache, allow_pickle=True); ja = dict(zip(z['ids'].tolist(), z['W']))
    for nome, n in (('0 · só o gabarito', 0), ('os 50 melhores', 50), ('os 150 melhores', 150)):
        Xe, Ye, We = [], [], []
        if n:
            vistos = set()
            for tipo in (1, 2):
                nota = bp.NOTAS.get(tipo) or {}
                for c in [c for c in sorted(nota, key=nota.get, reverse=True) if nota[c] >= 0.5 and c not in na_prova][:n]:
                    for t in (tipo, 0):
                        for audio, _ in bp.P[c][t]:
                            m = M.get(audio)
                            if audio in vistos or m is None or len(m) != largura: continue
                            vistos.add(audio)
                            if audio not in ja:
                                try:
                                    a, _ = librosa.load(os.path.join(casa.pc_escola('entonacao'), LG, 'clips', audio), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
                                    ja[audio] = whisper(a, LG)[0]
                                except Exception as e: print('   (não ouvi %s: %s)' % (audio, str(e)[:80]), flush=True); continue
                                if len(ja) % 50 == 0:
                                    np.savez(cache, ids=np.array(list(ja)), W=np.array(list(ja.values()))); print('   o Whisper já ouviu %d clipes do livro' % len(ja), flush=True)
                            Xe.append(m); Ye.append(t); We.append(ja[audio])
            np.savez(cache, ids=np.array(list(ja)), W=np.array(list(ja.values())))
        Ye = np.array(Ye, dtype=int)
        Xg2 = np.hstack([eg.X, Wg]); Xe2 = np.hstack([np.array(Xe, dtype=float).reshape(-1, largura), np.array(We, dtype=float).reshape(len(Xe), -1)]) if len(Xe) else np.zeros((0, Xg2.shape[1]))
        linha(nome, prova(Xg2, Xe2, Ye, C=0.01), Ye)
print('PRONTO estudo do livro inteiro', LG, flush=True)
