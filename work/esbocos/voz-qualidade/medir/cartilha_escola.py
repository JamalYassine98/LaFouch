# ESCOLA DA VOZ · ENTONAÇÃO PELA CARTILHA (dono 07/12: "trocar o material — na escola ensinam como soa uma pergunta, uma exclamação e
# uma afirmação"). A cartilha (cartilha/, baixada pelo PC: OpenLearn Spanish 1, CC BY-NC-SA; e o "Hace calor." / "¿Hace calor?" /
# "¡Hace calor!" do livro do Jorge, CC BY-NC-ND — este só na PROVA, nunca para aprender).
#   1 · CORTA cada áudio da cartilha nas frases dele (o mesmo alinhamento do "sh": os sons esperados de cada frase × o ouvido de sons).
#   2 · DIAGNÓSTICO: o ouvido aprendido no Common Voice (entonacao-es.pkl) acerta o professor? (se acerta, o livro do CV é que era fraco)
#   3 · A ESCOLA: o ouvido da CARTILHA (aprende com as aulas 1–20) LIMPA o Common Voice — fica só a pergunta que soa pergunta e a afirmação
#       que soa afirmação —, a régua estuda o livro limpo e faz a PROVA nas aulas 21–27 (o par "¿Eres Javier?"/"Eres Javier." e o
#       "Hace calor" × 3, que ela nunca ouviu) e, às cegas, no Argus.
#   python3 cartilha_escola.py
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, json, csv, pickle, re, collections
import numpy as np, librosa
import entonacao_escola as ee
from cartilha_escola_base import TIPO, aulas, PROVA_ARGUS   # a cartilha num lugar só
csv.field_size_limit(10 ** 8)
AULAS = []
for z in aulas():
    m = ee.melodia(z['a'])
    if m is not None: AULAS.append({'n': z['n'], 'frase': z['frase'], 'tipo': z['tipo'], 'm': m, 'prova': z['n'] >= 21})
print('a cartilha cortada: %d frases (aprender: %d · prova: %d) · %s' % (len(AULAS), sum(not z['prova'] for z in AULAS), sum(z['prova'] for z in AULAS),
      dict(collections.Counter(z['tipo'] for z in AULAS))), flush=True)
NOMES = ['afirma', 'pergunta', 'exclama']
cv = pickle.load(open(casa.pc_escola('entonacao-es.pkl'), 'rb'))
print('== DIAGNÓSTICO: o ouvido do Common Voice ouvindo o PROFESSOR')
ok = sum(int(cv.predict([z['m']])[0]) == z['tipo'] for z in AULAS); print('  acerta %d de %d frases da cartilha' % (ok, len(AULAS)))
for z in AULAS:
    if z['prova']: print('   %-28s certo: %-8s · o ouvido do CV: %s' % (z['frase'][:28], NOMES[z['tipo']], NOMES[int(cv.predict([z['m']])[0])]))
# 3 · A ESCOLA: o ouvido da cartilha limpa o Common Voice
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
Xc = np.array([z['m'] for z in AULAS if not z['prova']]); Yc = np.array([z['tipo'] for z in AULAS if not z['prova']])
prof = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=4000, class_weight='balanced')).fit(Xc, Yc)
R = [r for r in csv.reader(open(casa.pc_escola('entonacao/es.tsv'), encoding='utf-8'), delimiter='\t') if ee.tipo(r[2])]
X, Y, G = [], [], []
for r in R:
    try:
        a, _ = librosa.load(os.path.join(casa.pc_escola('entonacao/es/clips'), r[1]), sr=16000); a, _ = librosa.effects.trim(a, top_db=35); m = ee.melodia(a)
    except Exception: m = None
    if m is None: continue
    X.append(m); Y.append(ee.TIPOS.index(ee.tipo(r[2]))); G.append(r[0])
X, Y = np.array(X), np.array(Y); P = prof.predict_proba(X)
limpo = P[np.arange(len(Y)), Y] >= 0.5   # o professor reconhece o tipo que a pontuação diz
print('== O LIVRO LIMPO: das %d falas do Common Voice, o professor reconhece %d (%s)' % (len(Y), limpo.sum(),
      ', '.join('%s %d de %d' % (NOMES[k], (limpo & (Y == k)).sum(), (Y == k).sum()) for k in range(3))), flush=True)
reg = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=4000, class_weight='balanced')).fit(
    np.concatenate([X[limpo], Xc]), np.concatenate([Y[limpo], Yc]))
pickle.dump(reg, open(casa.pc_escola('entonacao-es-cartilha.pkl'), 'wb'))
print('== A PROVA (aulas 21–27, que ela nunca ouviu)')
ok = 0; n = 0
for z in AULAS:
    if not z['prova']: continue
    p = reg.predict_proba([z['m']])[0]; k = int(p.argmax()); ok += k == z['tipo']; n += 1
    print('   %-28s certo: %-8s · ela: %-8s (%.2f)' % (z['frase'][:28], NOMES[z['tipo']], NOMES[k], p.max()))
print('  PROVA: %d de %d' % (ok, n))
print('== O ARGUS (às cegas)')
F = json.load(open(os.path.join(PROVA_ARGUS, 'frases.json'), encoding='utf-8'))
for k in ('9', '9b', '10', '10b', '11', '12', '2', '8'):
    a, _ = librosa.load(os.path.join(PROVA_ARGUS, k + '.wav'), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
    p = reg.predict_proba([ee.melodia(a)])[0]
    print('   %-4s %-44s afirma %.2f · pergunta %.2f · exclama %.2f' % (k, F[k], *p))
