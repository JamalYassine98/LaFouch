# ENTONAÇÃO · PASSO 2 (dono 07/12: "Sim"): a melodia medida NO LUGAR CERTO — da última sílaba forte até o fim (em "¿Viste las SEñas?"
# é do "se" ao fim). Pergunta de sim/não: o fim fica ACIMA da sílaba forte; afirmação: o fim pousa (abaixo ou igual).
# As mesmas pessoas do passo 1 (semente 3) e as 10 novas (semente 11), com a escolha certa das falas: pergunta = a fala COMEÇA com ¿ e
# tem uma pergunta só, sem aspas; afirmação = termina em "." sem ?, !, … nem aspas.
#   python3 entonacao_passo2.py [acervo=<escola>/acervo] [pessoas=10] [sementes=3,11]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, os, re, sys, random, collections
import numpy as np, librosa
import entonacao as en
csv.field_size_limit(10 ** 8)
AC = sys.argv[1] if len(sys.argv) > 1 else casa.pc_escola('acervo')
N = int(sys.argv[2]) if len(sys.argv) > 2 else 10
SEMS = [int(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '3,11').split(',')]
QW = r'^(qu[eé]|c[oó]mo|d[oó]nde|cu[aá]nd|cu[aá]l|qui[eé]n|por qu[eé]|cu[aá]nt|ad[oó]nde)\b'
R = list(csv.reader(open(os.path.join(AC, 'es.tsv'), encoding='utf-8'), delimiter='\t'))
sim, afi = collections.defaultdict(list), collections.defaultdict(list)
for r in R:
    s = r[2].strip(); w = len(s.split())
    if not 3 <= w <= 12 or re.search(r'["“”«»]', s): continue
    if s.startswith('¿') and s.endswith('?') and s.count('?') == 1 and s.count('¿') == 1 and not re.search(QW, s.lstrip('¿ ').lower()): sim[r[0]].append(r)
    elif s.endswith('.') and not re.search(r'[?!¿¡…]|\.\.\.', s): afi[r[0]].append(r)
todos = sorted(set(sim) & set(afi))


def mede(r):
    """(subida em semitons da sílaba forte ao fim, hora da sílaba forte, duração) — None onde não deu para medir"""
    a, sr = librosa.load(os.path.join(AC, 'es', 'clips', r[1]), sr=16000); a, _ = librosa.effects.trim(a, top_db=30)
    t0, acaba = en.nucleo(r[2], a, sr)
    if t0 is None: return None, None, len(a) / sr
    tp, fp = en.tom(a, sr); v = fp > 0
    nuc = fp[v & (tp >= t0) & (tp < t0 + 0.08)]; dep = fp[v & (tp >= t0) & (tp <= acaba)]
    if len(nuc) < 3 or len(dep) < 5: return None, t0, len(a) / sr
    # a SUBIDA = o ponto mais alto depois da sílaba forte − o tom da sílaba forte. Não "o último pedaço": em "¿no se encuentra bien?" o
    # tom sobe 118 → 158 Hz no "bien" e cai a 87 Hz no "n" final (voz rouca no fim da fala) — o último pedaço escondia a subida.
    return float(12 * np.log2(np.percentile(dep, 95) / np.median(nuc))), t0, len(a) / sr


LIMIAR = 2.0   # semitons: uma afirmação pode subir um pouco logo depois da sílaba forte; pergunta sobe mais que isso
for sem in SEMS:
    random.seed(sem); gente = random.sample(todos, N); acerto = medidos = par = 0
    print('== semente %d' % sem)
    for cid in gente:
        q, f = mede(sim[cid][0]), mede(afi[cid][0])
        for tipo, (sub, t0, d), r in (('pergunta', q, sim[cid][0]), ('afirma', f, afi[cid][0])):
            print('%-9s %-6s forte %5s / %.1fs  subida %6s  %s' % (cid[:8], tipo[:6], '%.2f' % t0 if t0 is not None else '—', d,
                                                              '%+.1f' % sub if sub is not None else '—', r[2][:60]))
        if q[0] is not None and f[0] is not None:
            medidos += 1; acerto += q[0] > LIMIAR >= f[0]; par += q[0] > f[0]
    print('PASSO 2 · semente %d: cada uma por si (pergunta > %.0f st ≥ afirmação) em %d de %d pessoas · o par (pergunta sobe mais que a afirmação da mesma pessoa) em %d de %d' % (sem, LIMIAR, acerto, medidos, par, medidos), flush=True)
