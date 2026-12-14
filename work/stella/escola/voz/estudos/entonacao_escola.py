# ESCOLA DA VOZ · ENTONAÇÃO (dono 07/12: "a régua está APRENDENDO"; nada de "pergunta sobe" — o dono ouviu perguntas que DESCEM).
# Os LIVROS: perguntas, exclamações e afirmações de nativos (baixa_cv22.py --entonacao; as afirmações das MESMAS pessoas).
# O que ela recebe de cada fala é a MELODIA COMO SE OUVE, sem regra: o tom limpo (entonacao.tom: sem estalo nem pingo) em semitons da
# própria fala, a frase inteira em 30 pontos + o último 0,6 s em 20 pontos, a força (volume) em 20 pontos e a duração. Quem descobre o
# que faz uma pergunta soar pergunta é o separador (aprende dos exemplos), não eu.
# PROVA: pessoas que ela nunca ouviu (5 grupos de pessoas separadas); ela só responde com certeza; no resto, "dúvida".
#   python3 entonacao_escola.py [língua=pt] [acervo=<escola>/entonacao]   → guarda o ouvido em <escola>/entonacao-<língua>.pkl
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, os, sys, re, pickle, collections
import numpy as np, librosa
import entonacao as en
csv.field_size_limit(10 ** 8)
ARGS = sys.argv[1:] if __name__ == '__main__' else []   # importado por outro estudo: os padrões
LG = ARGS[0] if len(ARGS) > 0 else 'pt'
AC = ARGS[1] if len(ARGS) > 1 else casa.pc_escola('entonacao')
QW = {'pt': r'^(o que|que|como|onde|quando|qual|quais|quem|por que|porque|quanto|quantos|quantas|cadê|aonde)\b',
      'es': r'^(qu[eé]|c[oó]mo|d[oó]nde|cu[aá]nd|cu[aá]l|qui[eé]n|por qu[eé]|cu[aá]nt|ad[oó]nde)\b'}[LG]
TIPOS = ['afirma', 'pergunta', 'exclama']


def tipo(frase):
    s = frase.strip()
    if re.search(r'["“”«»]', s) or s.count('?') + s.count('!') > 1: return None
    if s.endswith('?'): return 'pergunta'
    if s.endswith('!'): return 'exclama'
    if s.endswith('.') and not re.search(r'[?!¿¡…]', s): return 'afirma'
    return None


def _pontos(x, n):
    if len(x) < 2: return np.zeros(n)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)


def melodia(a, sr=16000):
    """o que ela ouve da melodia (sem regra): o tom em semitons da própria fala + a força + a duração"""
    tp, fp = en.tom(a, sr); v = fp > 0
    if v.sum() < 10: return None
    st = np.full(len(fp), np.nan); st[v] = 12 * np.log2(fp[v] / np.median(fp[v]))
    idx = np.where(v)[0]; st = np.interp(np.arange(len(fp)), idx, st[idx])[idx[0]:idx[-1] + 1]   # liga os buracos (consoantes)
    fim = st[-60:]
    E = librosa.feature.rms(y=a, frame_length=400, hop_length=160)[0]; E = 20 * np.log10(E + 1e-6); E = E - E.max()
    return np.concatenate([_pontos(st, 30), _pontos(fim, 20), _pontos(E, 20), [len(a) / sr, np.std(st), st.max() - st.min()]])


if __name__ == '__main__':
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    R = [r for r in csv.reader(open(os.path.join(AC, LG + '.tsv'), encoding='utf-8'), delimiter='\t') if tipo(r[2])]
    X, Y, G, Q = [], [], [], []
    for i, r in enumerate(R):
        try:
            a, _ = librosa.load(os.path.join(AC, LG, 'clips', r[1]), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
            m = melodia(a)
        except Exception: m = None
        if m is None: continue
        X.append(m); Y.append(TIPOS.index(tipo(r[2]))); G.append(r[0]); Q.append(bool(re.search(QW, r[2].strip().lstrip('¿¡ ').lower())))
        if i % 1000 == 0: print(i, len(R), flush=True)
    X, Y, G, Q = np.array(X), np.array(Y), np.array(G), np.array(Q)
    print('livros:', ' · '.join('%s %d' % (t, (Y == k).sum()) for k, t in enumerate(TIPOS)), '· pessoas', len(set(G)), flush=True)
    gente = sorted(set(G)); rng = np.random.default_rng(3); rng.shuffle(gente); grupo = {g: k % 5 for k, g in enumerate(gente)}
    F = np.array([grupo[g] for g in G]); P = np.zeros((len(Y), 3))
    pesos = {k: len(Y) / (3 * max((Y == k).sum(), 1)) for k in range(3)}
    for f in range(5):
        tr, te = F != f, F == f
        clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=4000, class_weight=pesos)).fit(X[tr], Y[tr])
        P[te] = clf.predict_proba(X[te])
    for corte in (0.0, 0.6, 0.8):
        resp = P.max(1) >= corte; acerto = (P.argmax(1) == Y)
        linha = ' · '.join('%s %d%% (de %d)' % (t, 100 * acerto[resp & (Y == k)].mean() if (resp & (Y == k)).any() else 0, (resp & (Y == k)).sum())
                           for k, t in enumerate(TIPOS))
        print('PROVA (pessoas nunca ouvidas) certeza ≥ %.1f: responde %d%% · acerta %d%% — %s' % (corte, 100 * resp.mean(), 100 * acerto[resp].mean(), linha))
    pq = Y == 1
    print('  perguntas com palavra (que, onde…): acerta %d%% de %d · de sim/não: %d%% de %d' % (
        100 * (P[pq & Q].argmax(1) == 1).mean(), (pq & Q).sum(), 100 * (P[pq & ~Q].argmax(1) == 1).mean(), (pq & ~Q).sum()))
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=4000, class_weight=pesos)).fit(X, Y)
    pickle.dump(clf, open(casa.pc_escola('entonacao-%s.pkl' % LG), 'wb')); print('PRONTO entonação', LG, flush=True)
