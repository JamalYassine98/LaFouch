# ENTONAÇÃO · A PROVA DIFÍCIL (dono 07/12 noite: "dificultar algumas perguntas: a MESMA frase com entonações diferentes — pergunta,
# exclamação e afirmação"). Duas provas que ela nunca estudou:
#   1 · O TRIO: as três versões da mesma frase (o "Hace calor" do Jorge: . ? ! — as palavras iguais, a voz igual, só a intenção muda).
#       Ela estuda o gabarito SEM o "Hace calor" e tem de dizer qual versão é qual (a melhor combinação das três).
#   2 · O EXERCÍCIO DO JORGE (cartilha 28): 10 frases diferentes, os tipos da resposta certa do exercício — licença "sem obra
#       derivada": só PROVA, nunca estudo. O número de cada frase é dito em inglês no áudio ("one", "two"…) e fica fora (o dono: inglês não).
#       O texto não está na página: quem escreve é o Whisper (só para saber as palavras; a melodia é medida pela régua).
import os, json, itertools
import numpy as np, librosa, torch
import entonacao_lugar as el, cartilha_escola_base as cb
import estuda_gabarito as eg   # o gabarito e o jeito de ouvir num lugar só (roda a prova pequena ao importar)
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
nova = lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.05, max_iter=4000, class_weight='balanced'))
T = eg.TIPOS
# 1 · O TRIO
sem_hc = np.array(['Hace calor' not in d for d in eg.D]) & (eg.LG == 'es')
clf = nova().fit(eg.X[sem_hc], eg.Y[sem_hc])
V = {t: [] for t in range(3)}
for d, x, y in zip(eg.D, eg.X, eg.Y):
    if 'Hace calor' in d: V[y].append(x)
print('== O TRIO "Hace calor" (ela nunca estudou estas):')
ok = n = 0
for trio in itertools.product(V[0], V[1], V[2]):   # uma de cada (2 × 2 × 2 = 8 trios)
    P = clf.predict_proba(np.array(trio)); col = {c: i for i, c in enumerate(clf.classes_)}
    melhor = max(itertools.permutations(range(3)), key=lambda pm: sum(np.log(P[i, col[pm[i]]] + 1e-9) for i in range(3)))
    n += 1; ok += melhor == (0, 1, 2)
print('   acertou as 3 versões em %d de %d trios' % (ok, n))
# 2 · O EXERCÍCIO DO JORGE
from transformers import WhisperProcessor, WhisperForConditionalGeneration
torch.set_num_threads(2)
WP = WhisperProcessor.from_pretrained('openai/whisper-small'); WM = WhisperForConditionalGeneration.from_pretrained('openai/whisper-small').eval()


def escreve(a):
    with torch.no_grad(): ids = WM.generate(WP(a, sampling_rate=16000, return_tensors='pt').input_features, language='es', task='transcribe', max_new_tokens=40)
    return WP.batch_decode(ids, skip_special_tokens=True)[0].strip()


clf = nova().fit(eg.X[eg.LG == 'es'], eg.Y[eg.LG == 'es'])
C28 = {x['n']: x for x in json.load(open(os.path.join(cb.CART, 'cartilha.json'), encoding='utf-8'))}[28]
certos = [{'afirmação': 0, 'pergunta': 1, 'exclamação': 2}[f['tipo']] for f in C28['frases']]
a = cb.le(os.path.join(cb.CART, '28.m4a'))
ch = [a[s:e] for s, e in librosa.effects.split(a, top_db=30) if (e - s) / 16000 >= 0.25][1::2]   # o número (inglês) e a frase se alternam
print('== O EXERCÍCIO DO JORGE (10 frases que ela nunca estudou):')
ok = 0
for i, (p, c) in enumerate(zip(ch, certos)):
    txt = escreve(p); m = el.melodia_lugar(txt, p)
    if m is None: print('   %2d %-38s certo: %-8s · sem medida' % (i + 1, txt[:38], T[c])); continue
    k = clf.classes_[int(clf.predict_proba([m])[0].argmax())]; ok += k == c
    print('   %2d %-38s certo: %-8s · ela: %-8s %s' % (i + 1, txt[:38], T[c], T[k], '' if k == c else '← ERRO'))
print('   EXERCÍCIO DO JORGE: %d de %d' % (ok, len(certos)))
