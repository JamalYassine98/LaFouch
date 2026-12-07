# ESCOLA DA VOZ · ENTONAÇÃO PELA CARTILHA (dono 07/12: "trocar o material — na escola ensinam como soa uma pergunta, uma exclamação e
# uma afirmação"). A cartilha (cartilha/, baixada pelo PC: OpenLearn Spanish 1, CC BY-NC-SA; e o "Hace calor." / "¿Hace calor?" /
# "¡Hace calor!" do livro do Jorge, CC BY-NC-ND — este só na PROVA, nunca para aprender).
#   1 · CORTA cada áudio da cartilha nas frases dele (o mesmo alinhamento do "sh": os sons esperados de cada frase × o ouvido de sons).
#   2 · DIAGNÓSTICO: o ouvido aprendido no Common Voice (entonacao-es.pkl) acerta o professor? (se acerta, o livro do CV é que era fraco)
#   3 · A ESCOLA: o ouvido da CARTILHA (aprende com as aulas 1–20) LIMPA o Common Voice — fica só a pergunta que soa pergunta e a afirmação
#       que soa afirmação —, a régua estuda o livro limpo e faz a PROVA nas aulas 21–27 (o par "¿Eres Javier?"/"Eres Javier." e o
#       "Hace calor" × 3, que ela nunca ouviu) e, às cegas, no Argus.
#   python3 cartilha_escola.py
import os, json, csv, pickle, re, collections
import numpy as np, librosa
import sheismo_exame as sx, entonacao as en, entonacao_escola as ee
csv.field_size_limit(10 ** 8)
AQUI = os.path.dirname(os.path.abspath(__file__)); CART = os.path.join(AQUI, '..', 'cartilha'); PROVA_ARGUS = os.path.join(AQUI, '..', 'argus-prova')
TIPO = {'afirmação': 0, 'pergunta': 1, 'exclamação': 2}


def corta(a, frases):
    """[(frase, tipo, pedaço do áudio)] — cada frase pelo primeiro e o último som dela que o ouvido achou"""
    E, onde = [], []
    for k, f in enumerate(frases):
        s = sx.esperados(f['frase']); E += s; onde += [k] * len(s)
    H = en.horas(a); par = sx.alinha(E, [s for s, _ in H]); ini, fim = {}, {}
    for i, j in par: k = onde[i]; ini.setdefault(k, H[j][1]); fim[k] = H[j + 1][1] if j + 1 < len(H) else len(a) / 16000
    out = []
    for k, f in enumerate(frases):
        if k in ini and fim[k] - ini[k] > 0.25:
            out.append((f['frase'], f['tipo'], a[int(max(ini[k] - 0.05, 0) * 16000):int((fim[k] + 0.12) * 16000)]))
    return out


def le(arq):
    """o áudio a 16 kHz; o .m4a (o livro do Jorge, guardado original — sem obra derivada) é lido pelo ffmpeg, sem gravar cópia"""
    if not arq.endswith('.m4a'): return librosa.load(arq, sr=16000)[0]
    import subprocess
    raw = subprocess.run(['ffmpeg', '-v', 'quiet', '-i', arq, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


C = json.load(open(os.path.join(CART, 'cartilha.json'), encoding='utf-8')); AULAS = []
for x in C:
    arq = os.path.join(CART, x['arquivo'])
    a = le(arq); a, _ = librosa.effects.trim(a, top_db=35)
    frases = x.get('frases') or [{'frase': x['frase'], 'tipo': x['tipo']}]
    if x['n'] == 28: continue   # o exercício do Jorge: o texto não está na página (só os tipos)
    for f, t, p in corta(a, frases):
        m = ee.melodia(p)
        if m is not None and t in TIPO: AULAS.append({'n': x['n'], 'frase': f, 'tipo': TIPO[t], 'm': m, 'prova': x['n'] >= 21})
print('a cartilha cortada: %d frases (aprender: %d · prova: %d) · %s' % (len(AULAS), sum(not z['prova'] for z in AULAS), sum(z['prova'] for z in AULAS),
      dict(collections.Counter(z['tipo'] for z in AULAS))), flush=True)
NOMES = ['afirma', 'pergunta', 'exclama']
cv = pickle.load(open('/tmp/cv22/entonacao-es.pkl', 'rb'))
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
R = [r for r in csv.reader(open('/tmp/cv22/entonacao/es.tsv', encoding='utf-8'), delimiter='\t') if ee.tipo(r[2])]
X, Y, G = [], [], []
for r in R:
    try:
        a, _ = librosa.load(os.path.join('/tmp/cv22/entonacao/es/clips', r[1]), sr=16000); a, _ = librosa.effects.trim(a, top_db=35); m = ee.melodia(a)
    except Exception: m = None
    if m is None: continue
    X.append(m); Y.append(ee.TIPOS.index(ee.tipo(r[2]))); G.append(r[0])
X, Y = np.array(X), np.array(Y); P = prof.predict_proba(X)
limpo = P[np.arange(len(Y)), Y] >= 0.5   # o professor reconhece o tipo que a pontuação diz
print('== O LIVRO LIMPO: das %d falas do Common Voice, o professor reconhece %d (%s)' % (len(Y), limpo.sum(),
      ', '.join('%s %d de %d' % (NOMES[k], (limpo & (Y == k)).sum(), (Y == k).sum()) for k in range(3))), flush=True)
reg = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=4000, class_weight='balanced')).fit(
    np.concatenate([X[limpo], Xc]), np.concatenate([Y[limpo], Yc]))
pickle.dump(reg, open('/tmp/cv22/entonacao-es-cartilha.pkl', 'wb'))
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
