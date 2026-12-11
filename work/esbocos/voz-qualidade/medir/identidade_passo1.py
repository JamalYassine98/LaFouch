# ESCOLA DA VOZ · MATÉRIA IDENTIDADE (C) · PASSO 1 — v2 (11/12): em frases CURTAS, a impressão da voz reconhece a PESSOA entre outras que o
# ouvido nunca ouviu? Quantos segundos de fala bastam para ELA se cadastrar, e onde fica a "dúvida"?
# v1 (07/12) media o ouvido de timbre com falas inteiras e 40 pessoas por língua; esta versão MELHORA a mesma peça: gente de verdade do livro
# do Common Voice (<escola>/entonacao/{pt,es}.tsv + clips/), centenas de pessoas, e a variável nova = os SEGUNDOS de fala do cadastro.
# Pista: ECAPA (speechbrain, VoxCeleb — treinado para dizer QUEM fala; nunca ouviu estas pessoas). Cadastro = T segundos de fala da pessoa
# (frases dela coladas, silêncio cortado); prova = UMA frase curta dela, OUTRA (nunca a do cadastro), inteira (mediana ~4 s) e cortada em 2 s.
# Cortes ("é a mesma" / "não é" / entre = dúvida) escolhidos na metade A das pessoas e examinados na metade B, que o corte nunca viu.
# Só números: nenhum áudio é copiado nem guardado (as impressões ficam só na memória). Só lê.
#   python3 identidade_passo1.py [pessoas por língua=300]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
import csv, os, random, collections, time
import numpy as np, torch, librosa
csv.field_size_limit(10 ** 8)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
TS = (1, 2, 3, 5, 8, 15)            # segundos de fala no cadastro
CLIPS = 8                           # frases por pessoa que se carregam
from speechbrain.inference.speaker import EncoderClassifier
dev = 'cuda' if torch.cuda.is_available() else 'cpu'
if dev == 'cpu': torch.set_num_threads(2)
M = EncoderClassifier.from_hparams(source='speechbrain/spkrec-ecapa-voxceleb', savedir=casa.pc_escola('spkrec'), run_opts={'device': dev})


def timbre(a):
    with torch.no_grad(): e = M.encode_batch(torch.tensor(a)[None].to(dev))[0, 0].cpu().numpy()
    return e / np.linalg.norm(e)


def carrega(lg):
    """pessoas com frases suficientes: {pessoa: [áudio de cada frase, com o silêncio cortado]}"""
    por = collections.defaultdict(list)
    for r in csv.reader(open(casa.pc_escola('entonacao/%s.tsv' % lg), encoding='utf-8'), delimiter='\t', quotechar=None): por[r[0]].append(r[1])
    gente = sorted(c for c, v in por.items() if len(v) >= 4); random.Random(11).shuffle(gente); G = {}
    for c in gente:
        fs = []
        for p in random.Random(c).sample(por[c], min(CLIPS, len(por[c]))):
            try: a, _ = librosa.load(os.path.join(casa.pc_escola('entonacao/%s/clips' % lg), p), sr=16000)
            except Exception: continue
            a, _ = librosa.effects.trim(a, top_db=30)
            if len(a) >= 16000 * 0.8: fs.append(a)
        if len(fs) >= 4: G[c] = fs
        if len(G) >= N: break
    return G


def cadastro(fs, T):
    """T segundos de fala: as frases coladas (da 2ª em diante; a 1ª é a prova), cortadas em T s; None se a pessoa não tem tanto"""
    a = np.concatenate(fs[1:])
    return timbre(a[:16000 * T]) if len(a) >= 16000 * T * 0.98 else None


def blocos(x): return ' '.join('%.2f' % v for v in x)


t0 = time.time(); P = {}                 # P[(lg, pessoa)] = {'prova': impressão, 'prova2s': impressão, 'seg': segundos da prova, T: impressão do cadastro}
for lg in ('pt', 'es'):
    G = carrega(lg); print(lg, 'pessoas com frases:', len(G), '· %.0fs' % (time.time() - t0), flush=True)
    for c, fs in G.items():
        p = fs[0]; d = {'prova': timbre(p), 'seg': len(p) / 16000}
        d['prova2s'] = timbre(p[:32000]) if len(p) >= 32000 * 0.98 else None
        for T in TS: d[T] = cadastro(fs, T)
        P[(lg, c)] = d
    print(lg, 'impressões prontas · %.0fs' % (time.time() - t0), flush=True)
segs = sorted(d['seg'] for d in P.values())
print('PESSOAS: %d (%s) · frase de prova: mediana %.1f s (10%% %.1f · 90%% %.1f)' % (
    len(P), ' '.join('%s %d' % (lg, sum(k[0] == lg for k in P)) for lg in ('pt', 'es')), segs[len(segs) // 2], segs[len(segs) // 10], segs[9 * len(segs) // 10]))
chaves = sorted(P); random.Random(5).shuffle(chaves); A, B = chaves[:len(chaves) // 2], chaves[len(chaves) // 2:]


def pares(quem, T, prova):
    """(mesma pessoa, pessoas diferentes): parecença da prova com o cadastro dela × com o de cada uma das outras (todas)"""
    q = [k for k in quem if P[k][T] is not None and P[k][prova] is not None]
    mesma = np.array([float(P[k][prova] @ P[k][T]) for k in q])
    E = np.array([P[k][T] for k in q]); X = np.array([P[k][prova] for k in q]); S = X @ E.T
    outra = S[~np.eye(len(q), dtype=bool)]
    return mesma, outra, S


for prova, nome in (('prova', 'frase curta inteira (~%.0f s)' % segs[len(segs) // 2]), ('prova2s', 'frase cortada em 2 s')):
    print('\n=== PROVA: %s ===' % nome)
    print('segundos de cadastro T · pessoas A/B · cortes da metade A ("é a mesma" ≥ · "não é" ≤) · PROVA NA METADE B (nunca vista): mesma pessoa [acerta/erra/dúvida %] · '
          'pessoas diferentes [acerta/erra/dúvida %] · cruzamento (erro igual) · quem acha a pessoa entre 20 e 100 outras (1º lugar %)')
    for T in TS:
        ma, oa, _ = pares(A, T, prova); mb, ob, Sb = pares(B, T, prova)
        if len(ma) < 20 or len(mb) < 20: print(' T=%-2d poucas pessoas com tanta fala/prova (%d/%d)' % (T, len(ma), len(mb))); continue
        alto = float(np.percentile(oa, 99.9)); baixo = float(np.percentile(ma, 0.5))
        r = lambda v, f, g: (100 * np.mean(f(v)), 100 * np.mean(g(v)), 100 * (1 - np.mean(f(v)) - np.mean(g(v))))
        ra = r(mb, lambda x: x >= alto, lambda x: x <= baixo); rd = r(ob, lambda x: x <= baixo, lambda x: x >= alto)
        tud = np.concatenate([ma, mb]); tod = np.concatenate([oa, ob]); ts = np.linspace(-0.2, 0.95, 231)
        eer = min(ts, key=lambda x: abs(np.mean(tud < x) - np.mean(tod >= x)))
        # quem acha a pessoa entre n outras: a prova de cada pessoa da B contra o cadastro dela + n sorteadas da B (3 sorteios)
        rk = {}
        for n in (20, 100):
            ac = tt = 0; rg = random.Random(9)
            for i in range(len(Sb)):
                for _ in range(3):
                    out = rg.sample([j for j in range(len(Sb)) if j != i], min(n, len(Sb) - 1))
                    ac += Sb[i, i] > max(Sb[i, j] for j in out); tt += 1
            rk[n] = 100 * ac / tt
        print(' T=%-2d · %d/%d pessoas · ≥%.2f ≤%.2f · MESMA acerta %5.1f erra %4.1f dúvida %4.1f · DIFERENTES acerta %5.1f erra %4.1f dúvida %4.1f · cruzamento %.2f (erra a mesma %.1f%%, aceita outra %.1f%%) · 1º lugar entre 20: %.1f%% entre 100: %.1f%%' % (
            T, len(ma), len(mb), alto, baixo, *ra, *rd, eer, 100 * np.mean(tud < eer), 100 * np.mean(tod >= eer), rk[20], rk[100]))
print('\nLEITURA: o limite = o menor T em que (acerta + dúvida) deixa o ERRO ≤ 1% nos dois lados (trava T1 pede ≥ 99% em quem nunca ouviu).')
print('acabou em %.0fs · dispositivo %s · nenhum áudio guardado' % (time.time() - t0, dev))
