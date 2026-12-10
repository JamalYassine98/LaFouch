# ENTONAÇÃO · ELA ESTUDA O GABARITO (dono 07/12 noite: "você não precisa corrigir, é só ajustar o gabarito, assim ela aprende de novo";
# "comece primeiro com pequenas frases, para ver se ela aprende, depois aumenta"). O gabarito mora em ../gabarito_entonacao.json — a
# resposta certa POR PEDAÇO (o professor, os bons professores, o ouvido do dono). Errou? ajusta-se o gabarito e ela roda de novo.
# Cada pedaço = as palavras dele (a hora de cada palavra pelo ouvido de sons); o que ela ouve do pedaço = a melodia NO LUGAR CERTO (da
# sílaba forte dele ao fim — entonacao_lugar.melodia_lugar), sem regra minha. A PROVA: cada frase do gabarito é tirada do estudo e ela
# responde os pedaços dela sem nunca os ter ouvido. Depois, às cegas, o Argus.
#   python3 estuda_gabarito.py
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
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
    pasta = {'cv': casa.pc_escola('entonacao/es/clips'), 'cvpt': casa.pc_escola('entonacao/pt/clips'), 'acervo': casa.pc_escola('acervo/es/clips'), 'argus': cb.PROVA_ARGUS}[k]
    a, _ = librosa.load(os.path.join(pasta, resto + ('.wav' if k == 'argus' else '')), sr=16000); return librosa.effects.trim(a, top_db=35)[0]


def pedacos(frase, a, partes, lingua='es'):
    """[(texto do pedaço, áudio do pedaço)] — cada pedaço pelas horas das palavras dele"""
    P = en.palavras_tempo(frase, a, lingua); ws = [p[0] for p in P]; out, i = [], 0
    for texto, _ in partes:
        alvo = sx.palavras(texto); j = i
        while j < len(ws) and ws[j:j + len(alvo)] != alvo: j += 1
        if j >= len(ws): out.append((texto, None)); continue
        t0, t1 = P[j][1], P[j + len(alvo) - 1][2]; out.append((texto, a[int(max(t0 - 0.03, 0) * 16000):int(min(t1 + 0.12, len(a) / 16000) * 16000)])); i = j + len(alvo)
    return out


X, Y, Q, D, LG, A = [], [], [], [], [], []   # melodia, tipo certo, grupo (o que sai junto na prova), descrição, língua, o áudio do pedaço
for q, it in enumerate(G['itens']):
    lg = it.get('lingua', 'es')
    try: a = ouvir(it['audio'])
    except (FileNotFoundError, OSError) as e:   # 10/12: um clipe do gabarito que não está nesta máquina (o acervo do sotaque ficou no contêiner de 07/12) não derruba a prova inteira
        print('   (sem o áudio nesta máquina, fica fora) %s' % it['audio'], flush=True); continue
    for (texto, tipo), (_, pa) in zip(it['pedacos'], pedacos(it['frase'], a, it['pedacos'], lg)):
        m = el.melodia_lugar(texto, pa, lingua=lg) if pa is not None else None
        if m is None: print('   (sem medida) %s · "%s"' % (it['audio'], texto)); continue
        # na prova sai junto o GRUPO (a mesma frase dita de 2–3 jeitos pela mesma pessoa) ou a frase; um DIÁLOGO sai pedaço por pedaço
        g = it.get('grupo') or ('d%d-%d' % (q, len(X)) if it['audio'].endswith(':todo') and len(it['pedacos']) > 1 else 'f%d' % q)
        X.append(m); Y.append(TIPOS.index(tipo)); Q.append(g); LG.append(lg); A.append(pa); D.append('%s · "%s"' % (it['frase'][:34], texto[:26]))
X, Y, Q, LG = np.array(X), np.array(Y), np.array(Q), np.array(LG)
nova = lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.05, max_iter=4000, class_weight='balanced'))
for lg in sorted(set(LG)):   # cada língua com o SEU professor (dono: "professor de espanhol, e professor de português")
    s = LG == lg
    print('== %s: o gabarito tem %d pedaços (%s)' % (lg, s.sum(), ', '.join('%s %d' % (t, ((Y == k) & s).sum()) for k, t in enumerate(TIPOS))))
    ok = n = trio_ok = trio_n = 0; erros = []
    for g in sorted(set(Q[s])):
        te = s & (Q == g); tr = s & (Q != g)
        if len(set(Y[tr])) < 2: continue
        clf = nova().fit(X[tr], Y[tr]); col = {c: i for i, c in enumerate(clf.classes_)}; P = clf.predict_proba(X[te])
        for i, p in zip(np.where(te)[0], P):
            k = clf.classes_[int(p.argmax())]; ok += k == Y[i]; n += 1
            if k != Y[i]: erros.append('%s (certo: %s · ela: %s)' % (D[i], TIPOS[Y[i]], TIPOS[k]))
        tipos = list(Y[te])
        if str(g).startswith('tat-') and len(set(tipos)) == len(tipos) >= 2 and all(t in col for t in tipos):   # O TRIO/PAR: qual versão é qual
            import itertools
            melhor = max(itertools.permutations(tipos), key=lambda pm: sum(np.log(P[j, col[pm[j]]] + 1e-9) for j in range(len(tipos))))
            trio_n += 1; trio_ok += list(melhor) == tipos
    print('   PROVA %s: %d de %d pedaços (%.0f%%) · a MESMA frase dita de 2–3 jeitos: acertou qual é qual em %d de %d' % (lg, ok, n, 100 * ok / max(n, 1), trio_ok, trio_n))
    for e in erros[:8]: print('      erro: ' + e)
s = LG == 'es'; clf = nova().fit(X[s], Y[s])
F = json.load(open(os.path.join(cb.PROVA_ARGUS, 'frases.json'), encoding='utf-8'))
print('O ARGUS (às cegas; o E já está no gabarito):')
for k in ('9', '9b', '10', '11', '12'):
    a = ouvir('argus:' + k); m = el.melodia_lugar(F[k], a)
    print('   %-4s %-24s %s' % (k, F[k], '—' if m is None else ' · '.join('%s %.2f' % (TIPOS[c], p) for c, p in zip(clf.classes_, clf.predict_proba([m])[0]))))
