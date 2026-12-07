# ENTONAÇÃO · ELA ESTUDA O GABARITO (dono 07/12 noite: "você não precisa corrigir, é só ajustar o gabarito, assim ela aprende de novo";
# "comece primeiro com pequenas frases, para ver se ela aprende, depois aumenta"). O gabarito mora em ../gabarito_entonacao.json — a
# resposta certa POR PEDAÇO (o professor, os bons professores, o ouvido do dono). Errou? ajusta-se o gabarito e ela roda de novo.
# Cada pedaço = as palavras dele (a hora de cada palavra pelo ouvido de sons); o que ela ouve do pedaço = a melodia NO LUGAR CERTO (da
# sílaba forte dele ao fim — entonacao_lugar.melodia_lugar), sem regra minha. A PROVA: cada frase do gabarito é tirada do estudo e ela
# responde os pedaços dela sem nunca os ter ouvido. Depois, às cegas, o Argus.
#   python3 estuda_gabarito.py
import os, json
import numpy as np, librosa
import sheismo_exame as sx, entonacao as en, entonacao_lugar as el, cartilha_escola_base as cb
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
AQUI = os.path.dirname(os.path.abspath(__file__)); G = json.load(open(os.path.join(AQUI, '..', 'gabarito_entonacao.json'), encoding='utf-8'))
TIPOS = G['tipos']


def ouvir(ref):
    k, _, resto = ref.partition(':')
    if k == 'cartilha':
        n, _, i = resto.partition(':'); a = cb.le(os.path.join(cb.CART, n + ('.m4a' if n == '27' else '.mp3')))
        ch = [a[s:e] for s, e in librosa.effects.split(a, top_db=30) if (e - s) / 16000 >= 0.25]
        if i == 'todo': return librosa.effects.trim(a, top_db=35)[0]   # a aula inteira (um diálogo com várias frases)
        return ch[int(i)] if i else ch[-1]   # sem índice: o último pedaço (o 1º é o número da aula)
    pasta = {'cv': '/tmp/cv22/entonacao/es/clips', 'acervo': '/tmp/cv22/acervo/es/clips', 'argus': cb.PROVA_ARGUS}[k]
    a, _ = librosa.load(os.path.join(pasta, resto + ('.wav' if k == 'argus' else '')), sr=16000); return librosa.effects.trim(a, top_db=35)[0]


def pedacos(frase, a, partes):
    """[(texto do pedaço, áudio do pedaço)] — cada pedaço pelas horas das palavras dele"""
    P = en.palavras_tempo(frase, a); ws = [p[0] for p in P]; out, i = [], 0
    for texto, _ in partes:
        alvo = sx.palavras(texto); j = i
        while j < len(ws) and ws[j:j + len(alvo)] != alvo: j += 1
        if j >= len(ws): out.append((texto, None)); continue
        t0, t1 = P[j][1], P[j + len(alvo) - 1][2]; out.append((texto, a[int(max(t0 - 0.03, 0) * 16000):int(min(t1 + 0.12, len(a) / 16000) * 16000)])); i = j + len(alvo)
    return out


X, Y, Q, D = [], [], [], []   # melodia, tipo certo, de qual frase, descrição
for q, it in enumerate(G['itens']):
    a = ouvir(it['audio'])
    for (texto, tipo), (_, pa) in zip(it['pedacos'], pedacos(it['frase'], a, it['pedacos'])):
        m = el.melodia_lugar(texto, pa) if pa is not None else None
        if m is None: print('   (sem medida) %s · "%s"' % (it['audio'], texto)); continue
        # na prova, cada frase sai inteira do estudo; um DIÁLOGO (a aula inteira, muitas frases) sai pedaço por pedaço — senão a prova
        # tira de uma vez todas as despedidas (07/12: 20 de 36)
        X.append(m); Y.append(TIPOS.index(tipo)); Q.append(q * 100 + len(X) if it['audio'].endswith(':todo') else q * 100); D.append('%s · "%s"' % (it['frase'][:34], texto[:26]))
X, Y, Q = np.array(X), np.array(Y), np.array(Q)
print('o gabarito: %d pedaços de %d frases (%s)' % (len(Y), len(set(Q)), ', '.join('%s %d' % (t, (Y == k).sum()) for k, t in enumerate(TIPOS))))
ok = 0
print('A PROVA (cada frase tirada do estudo):')
for q in sorted(set(Q)):
    tr = Q != q
    if len(set(Y[tr])) < 2: continue
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.05, max_iter=4000, class_weight='balanced')).fit(X[tr], Y[tr])
    for i in np.where(Q == q)[0]:
        p = clf.predict_proba([X[i]])[0]; k = clf.classes_[int(p.argmax())]; ok += k == Y[i]
        print('   %-64s certo: %-8s · ela: %-8s %s' % (D[i], TIPOS[Y[i]], TIPOS[k], '' if k == Y[i] else '← ERRO'))
print('PROVA: %d de %d pedaços' % (ok, len(Y)))
clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.05, max_iter=4000, class_weight='balanced')).fit(X, Y)
F = json.load(open(os.path.join(cb.PROVA_ARGUS, 'frases.json'), encoding='utf-8'))
print('O ARGUS (às cegas; o E já está no gabarito):')
for k in ('9', '9b', '10', '11', '12'):
    a = ouvir('argus:' + k); m = el.melodia_lugar(F[k], a)
    print('   %-4s %-24s %s' % (k, F[k], '—' if m is None else ' · '.join('%s %.2f' % (TIPOS[c], p) for c, p in zip(clf.classes_, clf.predict_proba([m])[0]))))
