# ENTONAÇÃO · O EXERCÍCIO DO ÚLTIMO PEDAÇO (dono 07/12 noite: na "Pessoa 1" — "¿vosotros no hubierais partido?" — "ela afirma do início,
# e só quando fala PARTIDO é onde vem a pergunta"; na 3, "só na parte do ¿VALE? vem a intenção de pergunta"; "ambos chapados, péssimos
# professores, mas um bom exercício"). O contraste mais limpo: DENTRO da mesma fala, o último pedaço (onde a intenção muda) × o começo
# (que afirma) — a mesma voz, a mesma gravação, só a intenção muda.
# O que ela ouve de cada PALAVRA (sem regra minha): o tom do meio dela, a subida dentro dela e o ponto mais alto (em semitons da própria
# fala) e o quanto a vogal forte se alonga (em relação às vogais da própria fala). O CONTRASTE = a última palavra − a média das outras.
# A REGRA vem do professor (a cartilha: a mesma frase como pergunta e como afirmação): o contraste da pergunta − o da afirmação.
# PROVA: o professor (tirando um par), as 4 pessoas que o dono ouviu (1 e 3: a pergunta SÓ no fim) e o Argus, às cegas.
import os, json
import numpy as np, librosa
import sheismo_exame as sx, entonacao as en, cartilha_escola_base as cb
import exercicio_entonacao as ex   # as aulas do professor já cortadas (o número da aula fora)


def palavras_tempo(frase, a):
    """[(palavra, início, fim, início da vogal forte, fim dela)] pela hora que o ouvido de sons dá a cada som"""
    ws = sx.palavras(frase); E = sx.esperados(frase); H = en.horas(a); par = dict(sx.alinha(E, [s for s, _ in H])); fim_fala = H[-1][1] + 0.12 if H else len(a) / 16000
    out, i = [], 0
    for w in ws:
        S = sx.sons(w); idx = [k for k in range(i, i + len(S)) if k in par]
        if idx:
            t0 = H[par[idx[0]]][1]; nxt = next((H[par[k]][1] for k in range(i + len(S), len(E)) if k in par), fim_fala)
            n, forte = en.silaba_forte(w); vog = [k for k in range(i, i + len(S)) if S[k - i] in 'aeiou' and k in par]
            v0 = H[par[vog[min(forte, len(vog) - 1)]]][1] if vog and forte >= 0 else t0
            pj = par[vog[min(forte, len(vog) - 1)]] if vog and forte >= 0 else None
            v1 = H[pj + 1][1] if pj is not None and pj + 1 < len(H) else nxt
            out.append((w, t0, nxt, v0, v1))
        i += len(S)
    return out


def contraste(frase, a):
    """a última palavra − a média das outras (tom do meio, subida, ponto alto, alongamento da vogal forte)"""
    P = palavras_tempo(frase, a)
    if len(P) < 2: return None
    tp, fp = en.tom(a); v = fp > 0
    if v.sum() < 10: return None
    med = np.median(fp[v]); st = np.where(v, 12 * np.log2(np.where(v, fp, 1) / med), np.nan)
    durs = [p[4] - p[3] for p in P]; dm = np.mean(durs) if durs else 1
    F = []
    for w, t0, t1, v0, v1 in P:
        q = st[(tp >= t0) & (tp < t1)]; q = q[~np.isnan(q)]
        if len(q) < 3: F.append(None); continue
        n3 = max(len(q) // 3, 1)
        F.append([np.median(q), np.median(q[-n3:]) - np.median(q[:n3]), q.max(), (v1 - v0) / dm])
    if F[-1] is None or not any(f is not None for f in F[:-1]): return None
    return np.array(F[-1]) - np.mean([f for f in F[:-1] if f is not None], 0)


# as aulas do professor (a mesma frase como pergunta e como afirmação)
AULA = []
for n, f in ex.FRASES.items():
    p = ex.pedacos(cb.le(os.path.join(cb.CART, '%d.mp3' % n)))[-1]
    AULA.append(('Javier' if n in (21, 22) else 'Clark' if n in (23, 24) else 'Angelines', '?' if f.startswith('¿') else '.', f, contraste(f, p)))
for k, (t, f) in zip((1, 2, 4, 5), [('.', 'Hace calor.')] * 2 + [('?', '¿Hace calor?')] * 2):
    AULA.append(('Hace calor', t, f, contraste(f, ex.P27[k])))


def regra(sem=None):
    d = []
    for par in {a[0] for a in AULA}:
        if par == sem: continue
        q = [a[3] for a in AULA if a[0] == par and a[1] == '?' and a[3] is not None]; s = [a[3] for a in AULA if a[0] == par and a[1] == '.' and a[3] is not None]
        if q and s: d.append((np.mean(q, 0), np.mean(s, 0)))
    if not d: return None, None
    return np.mean([q - s for q, s in d], 0), np.mean([s for q, s in d], 0)


def nota(c, R, S0): return float((c - S0) @ R / (R @ R))   # 0 = como a afirmação do professor · 1 = tão pergunta quanto a dele


R, S0 = regra()
print('A REGRA do último pedaço (pergunta − afirmação, nas aulas): tom do meio %+.1f st · subida dentro da palavra %+.1f st · ponto alto %+.1f st · alongamento %+.2f'
      % tuple(R))
print('A PROVA no professor (tira um par):')
for par in sorted({a[0] for a in AULA}):
    r, s0 = regra(sem=par)
    for a in AULA:
        if a[0] == par and a[3] is not None and r is not None: print('   %-26s certo: %s · nota %.2f → %s' % (a[2], a[1], nota(a[3], r, s0), 'pergunta' if nota(a[3], r, s0) >= 0.5 else 'afirma'))
CH = json.load(open('/tmp/cv22/professores_cego.json', encoding='utf-8'))
import csv
csv.field_size_limit(10 ** 8)
T = {r[2]: r[1] for r in csv.reader(open('/tmp/cv22/entonacao/es.tsv', encoding='utf-8'), delimiter='\t')}
print('AS 4 PESSOAS que o dono ouviu (1 e 3: "a pergunta só no fim"):')
for k, v in CH.items():
    for tipo in ('pergunta', 'afirmacao'):
        f = v[tipo]; a, _ = librosa.load(os.path.join('/tmp/cv22/entonacao/es/clips', T[f]), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
        c = contraste(f, a)
        print('   pessoa %s %-9s %-48s %s' % (k, tipo, f[:48], '—' if c is None else 'nota %.2f → %s' % (nota(c, R, S0), 'pergunta no fim' if nota(c, R, S0) >= 0.5 else 'afirma')))
print('O ARGUS (às cegas):')
F = json.load(open(os.path.join(cb.PROVA_ARGUS, 'frases.json'), encoding='utf-8'))
for k in ('9', '9b', '10', '10b', '11', '12'):
    a, _ = librosa.load(os.path.join(cb.PROVA_ARGUS, k + '.wav'), sr=16000); a, _ = librosa.effects.trim(a, top_db=35); c = contraste(F[k], a)
    print('   %-4s %-24s %s' % (k, F[k], '—' if c is None else 'nota %.2f' % nota(c, R, S0)))
