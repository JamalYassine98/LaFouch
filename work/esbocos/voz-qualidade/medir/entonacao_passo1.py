# ENTONAÇÃO · PASSO 1 (pequeno, dono 07/12: "ir aos poucos antes de fazer um mega estudo"): o MEDIDOR DE TOM presta?
# 10 pessoas do espanhol que leram uma pergunta de sim/não E uma afirmação (20 falas). Dois medidores diferentes (praat e o pyin do
# librosa) medem o tom de cada fala; o controle: eles têm de concordar (mesma nota, sem pular oitava). Onde concordam, a fala vale.
# De brinde, a olhada crua: o fim da pergunta sobe mais que o fim da afirmação da MESMA pessoa? (sem o lugar certo ainda — é o passo 2)
#   python3 entonacao_passo1.py [acervo=/tmp/cv22/acervo] [pessoas=10] [semente=3]
import csv, os, re, sys, random, collections
import numpy as np, librosa, parselmouth
csv.field_size_limit(10 ** 8)
AC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/cv22/acervo'
N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
SEM = int(sys.argv[3]) if len(sys.argv) > 3 else 3   # outra semente = outras pessoas (a prova de que o conserto não foi feito sob medida)
QW = r'^(qu[eé]|c[oó]mo|d[oó]nde|cu[aá]nd|cu[aá]l|qui[eé]n|por qu[eé]|cu[aá]nt|ad[oó]nde)\b'
R = list(csv.reader(open(os.path.join(AC, 'es.tsv'), encoding='utf-8'), delimiter='\t'))
sim, afi = collections.defaultdict(list), collections.defaultdict(list)
for r in R:
    s = r[2].strip(); w = len(s.split())
    if s.endswith('?') and not re.search(QW, s.lower().lstrip('¿¡ ')) and 3 <= w <= 12: sim[r[0]].append(r)
    elif s.endswith('.') and 3 <= w <= 12: afi[r[0]].append(r)
gente = sorted(set(sim) & set(afi)); random.seed(SEM); gente = random.sample(gente, N)


def tons(arq):
    a, sr = librosa.load(arq, sr=16000); a, _ = librosa.effects.trim(a, top_db=30)
    snd = parselmouth.Sound(a.astype(np.float64), sr)
    p = snd.to_pitch(time_step=0.01, pitch_floor=70, pitch_ceiling=450)
    tp, fp = p.xs(), limpa(p.selected_array['frequency'])
    f0, voz, _ = librosa.pyin(a, fmin=70, fmax=450, sr=sr, frame_length=1024, hop_length=160)
    tl = librosa.times_like(f0, sr=sr, hop_length=160)
    fl = np.interp(tp, tl, np.nan_to_num(f0, nan=0.0))
    ok = (fp > 0) & (fl > 0)
    st = 12 * np.log2(fp[ok] / fl[ok]) if ok.any() else np.array([])
    conc = float(np.mean(np.abs(st) < 1.0)) if len(st) else 0.0      # quantos pedaços os dois dão a mesma nota (± 1 semitom)
    oit = float(np.mean(np.abs(st) > 9)) if len(st) else 0.0          # quantos pulam oitava (um dá o dobro/metade do outro)
    return tp, fp, conc, oit, len(a) / sr


def limpa(fp):
    """o tom que uma voz humana pode ter (dono 07/12: no áudio 3 "ele não sobe" — o medidor pegou 400 Hz num estalo do "te" de uma voz
    de 105 Hz): fica só o pedaço com voz de ≥ 40 ms seguidos e dentro de uma oitava da nota do meio da própria fala"""
    f = fp.copy(); v = f > 0
    if v.sum() < 5: return f
    med = np.median(f[v]); f[v & (np.abs(12 * np.log2(np.where(v, f, 1) / med)) > 12)] = 0
    i = 0
    while i < len(f):
        if f[i] > 0:
            j = i
            while j < len(f) and f[j] > 0: j += 1
            if j - i < 4: f[i:j] = 0
            i = j
        else: i += 1
    return f


def fim(tp, fp, dur, mediana):   # o fim cru: o tom do último 30% da fala menos o do meio, em semitons da pessoa
    v = fp > 0; t, f = tp[v], 12 * np.log2(fp[v] / mediana)
    if len(f) < 10: return None
    ult = f[t > t[-1] - max(0.3, 0.3 * (t[-1] - t[0]))]; meio = f[(t > t[0] + 0.3 * (t[-1] - t[0])) & (t < t[0] + 0.7 * (t[-1] - t[0]))]
    return float(np.percentile(ult, 90) - np.median(meio)) if len(ult) and len(meio) else None


print('%-9s %-6s %-5s %-5s %-7s %s' % ('pessoa', 'tipo', 'conc', 'oitav', 'fim(st)', 'frase'))
contr = []; pares = []
for cid in gente:
    r1, r2 = sim[cid][0], afi[cid][0]; res = {}
    for tipo, r in (('pergunta', r1), ('afirma', r2)):
        tp, fp, c, o, d = tons(os.path.join(AC, 'es', 'clips', r[1])); contr.append(c)
        res[tipo] = (tp, fp, d, c, o, r)
    med = np.median(np.concatenate([x[1][x[1] > 0] for x in res.values()]))
    fins = {}
    for tipo, (tp, fp, d, c, o, r) in res.items():
        fins[tipo] = fim(tp, fp, d, med)
        print('%-9s %-6s %4.0f%% %4.0f%% %7s %s' % (cid[:8], tipo[:6], 100 * c, 100 * o, '%.1f' % fins[tipo] if fins[tipo] is not None else '—', r[2][:60]))
    if None not in fins.values(): pares.append(fins['pergunta'] - fins['afirma'])
print('CONTROLE: os dois medidores concordam em %.0f%% dos pedaços (mediana das falas); falas com < 80%%: %d de %d'
      % (100 * np.median(contr), sum(c < .8 for c in contr), len(contr)))
print('OLHADA CRUA: a pergunta sobe mais que a afirmação da mesma pessoa em %d de %d pares (diferença mediana %.1f semitons)'
      % (sum(p > 0 for p in pares), len(pares), np.median(pares) if pares else 0))
