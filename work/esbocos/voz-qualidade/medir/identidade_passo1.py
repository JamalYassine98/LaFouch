# ESCOLA DA VOZ · MATÉRIA IDENTIDADE · PASSO 1 (aprovada pelo dono 07/12; a metodologia do sotaque): o ouvido de TIMBRE presta?
# Livros: nativos do Common Voice (es + pt), cada um com 4 falas. Pista: a "impressão do timbre" de cada fala (ECAPA de VoxCeleb,
# speechbrain — treinado para dizer QUEM fala, não a língua). Controle: duas falas da MESMA pessoa têm de se parecer; de pessoas
# DIFERENTES, não. Prova: o corte é escolhido com metade das pessoas e examinado na outra metade (quem ela nunca viu), com "dúvida"
# entre os dois cortes. Depois (passo 2): as tomadas do Argus × a voz aprovada dele, e o ouvido do dono ("esse não é o Argus").
#   python3 identidade_passo1.py [acervo=<escola>/acervo] [pessoas por língua=40] [--refaz]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, os, sys, random, collections, itertools
import numpy as np, torch, librosa
csv.field_size_limit(10 ** 8)
AC = sys.argv[1] if len(sys.argv) > 1 else casa.pc_escola('acervo')
N = int(sys.argv[2]) if len(sys.argv) > 2 else 40
from speechbrain.inference.speaker import EncoderClassifier
torch.set_num_threads(2)
M = EncoderClassifier.from_hparams(source='speechbrain/spkrec-ecapa-voxceleb', savedir=casa.pc_escola('spkrec'))


def timbre(arq):
    a, _ = librosa.load(arq, sr=16000); a, _ = librosa.effects.trim(a, top_db=30)
    with torch.no_grad(): e = M.encode_batch(torch.tensor(a)[None])[0, 0].numpy()
    return e / np.linalg.norm(e)


GUARDA = casa.pc_escola('timbres.npz')
random.seed(5); E = {}
if os.path.exists(GUARDA) and '--refaz' not in sys.argv:   # as impressões já tiradas (o modelo não precisa rodar de novo)
    d = np.load(GUARDA)
    for k in d.files:
        lg, c, i = k.split('|'); E.setdefault((lg, c), []).append(d[k])
else:
    for lg in ('es', 'pt'):
        por = collections.defaultdict(list)
        for r in csv.reader(open(os.path.join(AC, lg + '.tsv'), encoding='utf-8'), delimiter='\t'): por[r[0]].append(r[1])
        gente = random.sample([c for c, v in por.items() if len(v) >= 4], N)
        for c in gente: E[(lg, c)] = [timbre(os.path.join(AC, lg, 'clips', p)) for p in random.sample(por[c], 4)]
        print(lg, 'pronto', flush=True)
    np.savez(GUARDA, **{'%s|%s|%d' % (k[0], k[1], i): e for k, v in E.items() for i, e in enumerate(v)})


def duas_vozes(es):
    """a conta tem DUAS pessoas? (o ouvido do dono 07/12: "são duas pessoas" na pt 39ab5350) — as 4 falas se dividem em 2 + 2 que se
    parecem por dentro (≥ 0,5) e não se parecem entre si (≤ 0,2)"""
    for g in ((0, 1), (0, 2), (0, 3)):
        h = tuple(i for i in range(4) if i not in g)
        dentro = min(float(es[g[0]] @ es[g[1]]), float(es[h[0]] @ es[h[1]]))
        fora = max(float(es[i] @ es[j]) for i in g for j in h)
        if dentro >= 0.5 and fora <= 0.2: return True
    return False


tiradas = [k for k in E if duas_vozes(E[k])]
print('contas com DUAS vozes (saem do gabarito):', ', '.join('%s %s' % (k[0], k[1][:8]) for k in tiradas) or 'nenhuma')
for k in tiradas: del E[k]


def pares(quem):
    mesma = [float(a @ b) for k in quem for a, b in itertools.combinations(E[k], 2)]
    outra = [float(E[k1][0] @ E[k2][1]) for k1, k2 in itertools.combinations(quem, 2)]
    return np.array(mesma), np.array(outra)


chaves = sorted(E); random.shuffle(chaves); A, B = chaves[:len(chaves) // 2], chaves[len(chaves) // 2:]
ma, oa = pares(A)
alto = float(np.percentile(oa, 99.9)) if len(oa) else 1   # acima disto: "é a mesma pessoa" (quase nenhuma dupla diferente passa)
baixo = float(np.percentile(ma, 0.5))                       # abaixo disto: "não é" (quase nenhuma fala da mesma pessoa cai)
mb, ob = pares(B)
print('cortes escolhidos na metade A: "é a mesma" ≥ %.2f · "não é" ≤ %.2f · entre: dúvida' % (alto, baixo))
for nome, v, certo in (('mesma pessoa', mb, lambda x: x >= alto), ('pessoas diferentes', ob, lambda x: x <= baixo)):
    acerta = sum(certo(x) for x in v); erra = sum((x <= baixo) if nome == 'mesma pessoa' else (x >= alto) for x in v)
    print('PROVA (metade B, nunca vista) · %-18s %4d pares · acerta %5.1f%% · ERRA %4.1f%% · dúvida %4.1f%%   (parecença mediana %.2f)'
          % (nome, len(v), 100 * acerta / len(v), 100 * erra / len(v), 100 * (len(v) - acerta - erra) / len(v), np.median(v)))

# o ponto de cruzamento (o erro igual dos dois lados) e quem, na MESMA pessoa, não se parece com ela mesma (a conta do Common Voice pode
# ter mais de uma voz, ou uma fala ruim)
tud = np.concatenate([ma, mb]); tod = np.concatenate([oa, ob]); ts = np.linspace(-0.2, 0.9, 221)
eer = min(ts, key=lambda x: abs(np.mean(tud < x) - np.mean(tod >= x)))
print('cruzamento: corte %.2f · erra a mesma pessoa %.1f%% · aceita outra %.1f%%' % (eer, 100 * np.mean(tud < eer), 100 * np.mean(tod >= eer)))
for k in sorted(E):
    s = [float(a @ b) for a, b in itertools.combinations(E[k], 2)]
    if min(s) < 0.2: print('  falas da mesma conta que não se parecem:', k[0], k[1][:8], ' '.join('%.2f' % x for x in s))
