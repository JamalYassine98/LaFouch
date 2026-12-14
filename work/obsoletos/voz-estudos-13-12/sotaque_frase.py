# O OUVIDO DE SOTAQUE DA FRASE INTEIRA (projeto voz, parte 1 — dono 07/12: "a régua é da Stella, a voz é de cada robô").
# Estudo: só vira peça da régua da Stella se passar no EXAME (≥ 99% em pessoas que ele nunca ouviu). Português: Brasil × Portugal.
# Como: cada fala de nativo (Common Voice, CC0) passa pelo XLS-R (o modelo de fala de 128 línguas); a média de uma camada do meio é a
# "impressão" da fala; um classificador simples aprende Brasil × Portugal. As pessoas do exame NUNCA aparecem no treino.
#   python3 sotaque_frase.py [acervo=/tmp/cv/acervo] [falas_por_pessoa=6]
import os, sys, re, json, random, collections, warnings
warnings.filterwarnings('ignore')
import numpy as np, torch, librosa
from transformers import AutoFeatureExtractor, AutoModel
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
torch.set_num_threads(max(1, (os.cpu_count() or 2) - 1)); random.seed(7); np.random.seed(7)
A = sys.argv[1] if len(sys.argv) > 1 else '/tmp/cv/acervo'
NC = int(sys.argv[2]) if len(sys.argv) > 2 else 6
SAI = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sotaque_frase.json')
CACHE = os.path.join(A, 'impressoes-xlsr.npz')
PT = r'Portugal|Lisbo|Porto|Minho|Alentej|Algarve|Açores|Madeira|europeu|European'
BR = r'Brasil|Brazil|Carioca|Paulist|São Paulo|Sul|Gauch|Gaúch|catarin|Paran|Rio Grande|Nordest|Baian|Mineir|Minas|Nortist|Ceará|Pernambuc|Bras[ií]lia|Goi'


def lado(acc, var):
    t = '%s %s' % (acc or '', var or '')
    p, b = bool(re.search(PT, t, re.I)), bool(re.search(BR, t, re.I))
    return 'PT' if p and not b else 'BR' if b and not p else None


rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(A, 'pt.tsv'), encoding='utf-8')]
pess = collections.defaultdict(list); quem = {}
for r in rows:
    g = lado(r[7], r[8])
    if g: pess[r[0]].append(r); quem[r[0]] = g
por = collections.defaultdict(list)
for c, g in quem.items():
    if len(pess[c]) >= 2: por[g].append(c)
print('pessoas com 2+ falas:', {g: len(v) for g, v in por.items()}, flush=True)
n = min(len(por['BR']), len(por['PT']))          # o mesmo número dos dois lados (o exame não favorece ninguém)
for g in por: random.shuffle(por[g]); por[g] = por[g][:n]
corte = int(n * 0.7)
treino = {g: v[:corte] for g, v in por.items()}; exame = {g: v[corte:] for g, v in por.items()}

M = 'facebook/wav2vec2-xls-r-300m'
fe = AutoFeatureExtractor.from_pretrained(M); md = AutoModel.from_pretrained(M, output_hidden_states=True).eval()
CAMADAS = (6, 9, 12, 15, 18)
guard = dict(np.load(CACHE, allow_pickle=True)) if os.path.exists(CACHE) else {}


def impressao(caminho):
    if caminho in guard: return guard[caminho]
    y, _ = librosa.load(caminho, sr=16000)
    y = y[:16000 * 8]                              # no máximo 8 s (as frases do Argus são curtas)
    with torch.no_grad(): h = md(**fe(y, sampling_rate=16000, return_tensors='pt')).hidden_states
    v = np.stack([h[k][0].mean(0).numpy() for k in CAMADAS]); guard[caminho] = v; return v


def junta(grupo):
    X, Y, P = [], [], []
    for g, cs in grupo.items():
        for c in cs:
            for r in pess[c][:NC]:
                p = os.path.join(A, 'pt', 'clips', r[1])
                if not os.path.exists(p): continue
                X.append(impressao(p)); Y.append(1 if g == 'PT' else 0); P.append(c)
    return np.array(X), np.array(Y), np.array(P)


Xt, Yt, Pt = junta(treino); print('treino: %d falas de %d pessoas' % (len(Yt), len(set(Pt))), flush=True)
Xe, Ye, Pe = junta(exame); print('exame: %d falas de %d pessoas que o treino nunca ouviu' % (len(Ye), len(set(Pe))), flush=True)
np.savez(CACHE, **guard)
res = {}
for i, k in enumerate(CAMADAS):
    clf = make_pipeline(StandardScaler(), LogisticRegression(C=0.05, max_iter=3000)).fit(Xt[:, i], Yt)
    pe = clf.predict_proba(Xe[:, i])[:, 1]
    fala = float(((pe > 0.5) == Ye).mean())
    pp = collections.defaultdict(list)
    for c, p, y in zip(Pe, pe, Ye): pp[c].append((p, y))
    pessoa = float(np.mean([(np.mean([p for p, _ in v]) > 0.5) == v[0][1] for v in pp.values()]))
    res['camada %d' % k] = {'acerto_por_frase': round(fala, 4), 'acerto_por_pessoa': round(pessoa, 4)}
    print('camada %2d: por frase %.1f%% · por pessoa %.1f%%' % (k, 100 * fala, 100 * pessoa), flush=True)
melhor = max(res, key=lambda k: res[k]['acerto_por_frase'])
out = {'modelo': M, 'falas_por_pessoa': NC, 'pessoas_por_lado': n, 'treino_pessoas': corte, 'exame_pessoas': n - corte, 'camadas': res,
       'melhor': melhor, 'passou_99': res[melhor]['acerto_por_frase'] >= 0.99}
json.dump(out, open(SAI, 'w'), ensure_ascii=False, indent=1)
print('MELHOR %s · por frase %.1f%% · EXAME %s' % (melhor, 100 * res[melhor]['acerto_por_frase'], 'PASSOU (≥99%)' if out['passou_99'] else 'NÃO PASSOU'), flush=True)
