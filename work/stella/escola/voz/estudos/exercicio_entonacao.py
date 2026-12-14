# ENTONAÇÃO · O EXERCÍCIO EM POUCAS FRASES (dono 07/12 noite: "vamos aplicar em poucas frases para ver se ela aprende"; a didática do
# dono: o SENTIDO antes do som, o CONTRASTE da mesma frase, o CONTEXTO, a REGRA com as palavras dela — como no sotaque, onde ela teve um
# ouvido estudado, um gabarito verdadeiro e um professor dizendo ONDE olhar).
# As aulas: o professor (OpenLearn) dizendo a MESMA frase como pergunta e como afirmação — "¿Eres Javier?"/"Eres Javier.", Clark,
# Angelines — e o livro do Jorge: "Hace calor." ×2 · "¿Hace calor?" ×2 · "¡Hace calor!" ×2. Cada áudio começa com o NÚMERO da aula
# ("uno", "dos"…): não é a frase — fica só o pedaço da frase (o dono: cuidado com o que não é a aula, como o inglês do diálogo C).
# 1 · O SENTIDO vem do texto ("¿…?" = quer saber; "." = informa) — o gabarito é verdadeiro porque é o PROFESSOR, não um leitor.
# 2 · O CONTRASTE, NO LUGAR CERTO: a melodia da última sílaba forte até o fim (entonacao_lugar.melodia_lugar), pergunta − afirmação.
# 3 · A REGRA com as palavras dela: a média do contraste das aulas ("quando quer saber, a melodia faz ___ a partir da sílaba forte").
# 4 · A PROVA: tira UM par, aprende a regra com os outros e diz, nas duas versões do par tirado, qual é a pergunta (ela nunca o ouviu).
# 5 · O ARGUS, às cegas: das versões do "Buenos días", qual soa pergunta — e se tão clara quanto a do professor.
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, json
import numpy as np, librosa
import cartilha_escola_base as cb, entonacao_lugar as el

FRASES = {21: '¿Eres Javier?', 22: 'Eres Javier.', 23: 'Es el señor Clark.', 24: '¿Es el señor Clark?', 25: '¿Es Angelines Segarra?', 26: 'Es Angelines Segarra.'}


def pedacos(a, minimo=0.25):
    return [a[s:e] for s, e in librosa.effects.split(a, top_db=30) if (e - s) / 16000 >= minimo]


aulas = []   # (par, tipo, frase, melodia)
for n, f in FRASES.items():
    p = pedacos(cb.le(os.path.join(cb.CART, '%d.mp3' % n)))[-1]   # o último pedaço = a frase (o 1º é o número da aula)
    aulas.append(('Javier' if n in (21, 22) else 'Clark' if n in (23, 24) else 'Angelines', '?' if f.startswith('¿') else '.', f, el.melodia_lugar(f, p)))
P27 = pedacos(cb.le(os.path.join(cb.CART, '27.m4a')))   # uno · H · H · dos · H · H · tres · H · H
for k, (t, f) in zip((1, 2, 4, 5, 7, 8), [('.', 'Hace calor.')] * 2 + [('?', '¿Hace calor?')] * 2 + [('!', '¡Hace calor!')] * 2):
    aulas.append(('Hace calor', t, f, el.melodia_lugar(f, P27[k])))
for par, t, f, m in aulas: print('aula %-11s %-2s %-24s %s' % (par, t, f, 'ok' if m is not None else 'SEM sílaba forte'))
CURVA = slice(0, 20)   # a melodia da sílaba forte ao fim (20 pontos, em semitons da própria sílaba forte)


def regra(sem=None):
    """o contraste médio pergunta − afirmação das aulas (sem o par 'sem', para a prova)"""
    d = []
    for par in {a[0] for a in aulas}:
        if par == sem: continue
        q = [a[3][CURVA] for a in aulas if a[0] == par and a[1] == '?' and a[3] is not None]
        s = [a[3][CURVA] for a in aulas if a[0] == par and a[1] == '.' and a[3] is not None]
        if q and s: d.append(np.mean(q, 0) - np.mean(s, 0))
    return np.mean(d, 0) if d else None


R = regra()
if R is not None: np.save(casa.pc_escola('regra_pergunta.npy'), R)   # a regra do professor, para achar os bons professores do livro
if R is not None:
    print('A REGRA, com as palavras dela: quando a pessoa quer saber, a melodia, da sílaba forte até o fim, fica %+.1f semitons em relação '
          'à afirmação no começo, %+.1f no meio e %+.1f no fim.' % (R[:5].mean(), R[8:12].mean(), R[-5:].mean()))
print('A PROVA (tira um par, aprende com os outros, diz qual é a pergunta):')
ok = n = 0
for par in sorted({a[0] for a in aulas}):
    r = regra(sem=par); q = [a for a in aulas if a[0] == par and a[1] == '?' and a[3] is not None]; s = [a for a in aulas if a[0] == par and a[1] == '.' and a[3] is not None]
    if r is None or not q or not s: print('   %-11s sem como provar' % par); continue
    for x in q:
        for y in s:
            acerta = float((x[3][CURVA] - y[3][CURVA]) @ r) > 0; ok += acerta; n += 1
            print('   %-11s "%s" × "%s": ela diz que a pergunta é "%s" — %s' % (par, x[2], y[2], x[2] if acerta else y[2], 'CERTO' if acerta else 'ERRADO'))
print('PROVA: %d de %d' % (ok, n))
print('O ARGUS (às cegas): o quanto cada versão se parece com a pergunta do professor (0 = como a afirmação; 1 = tão clara quanto o professor)')
PA = os.path.join(cb.PROVA_ARGUS); F = json.load(open(os.path.join(PA, 'frases.json'), encoding='utf-8'))
base = {}
for k in ('9', '9b', '10', '10b', '11'):
    a, _ = librosa.load(os.path.join(PA, k + '.wav'), sr=16000); a, _ = librosa.effects.trim(a, top_db=35); base[k] = el.melodia_lugar(F[k], a)
af = [base[k][CURVA] for k in ('9', '9b') if base[k] is not None]
for k in ('10', '10b', '11'):
    if base[k] is None or not af: print('   %-4s sem sílaba forte' % k); continue
    v = float((base[k][CURVA] - np.mean(af, 0)) @ R) / float(R @ R)
    print('   %-4s %-16s %.2f' % (k, F[k], v))
