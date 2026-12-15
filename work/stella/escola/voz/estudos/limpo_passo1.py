# ESCOLA DA VOZ · MATÉRIA SOM LIMPO · PASSO 1 (aprovada pelo dono 07/12; a metodologia do sotaque): as PISTAS FÍSICAS do som sujo
# pegam o que devem e não acusam o que está limpo?
# Gabarito escondido FEITO À MÃO (sabemos exatamente o que estragamos): 30 falas de nativos, cada uma em 6 versões — a original e 5
# estragos que a voz gerada costuma ter: RUÍDO (chiado ao fundo) · ESTALO (cliques curtos) · CORTE (buracos de silêncio digital no meio)
# · ESTOURO (o volume que passa do teto) · METAL (a voz refeita sem a fase — o som "de lata" de robô).
# Cada pista mede UMA coisa; o controle: na original ela fica quieta; no estrago dela ela acusa. (O "soar humano" — o UTMOS — mora no
# PC: natural.py; aqui não baixa.)
#   python3 limpo_passo1.py [acervo=<escola>/acervo] [falas=30]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, os, sys, random
ARGS = [x for x in sys.argv[1:] if not x.startswith('--')] if __name__ == '__main__' else []   # importado por outro estudo: os padrões
import numpy as np, librosa, parselmouth
csv.field_size_limit(10 ** 8)
AC = ARGS[0] if len(ARGS) > 0 else casa.pc_escola('acervo')
N = int(ARGS[1]) if len(ARGS) > 1 else 30
SR = 16000; HOP = 80   # 5 ms


def estraga(a, como, rng):
    a = a / (np.max(np.abs(a)) + 1e-9) * 0.7
    if como == 'ruído':
        r = rng.standard_normal(len(a)); return a + r * np.sqrt(np.mean(a ** 2) / 10 ** (15 / 10)) / np.std(r)   # 15 dB abaixo da voz
    if como == 'estalo':
        b = a.copy()
        for p in rng.integers(SR // 4, len(a) - SR // 4, 4): b[p:p + 8] = rng.choice([-0.9, 0.9]) * np.hanning(8)
        return b
    if como == 'corte':
        b = a.copy(); v = np.where(np.abs(a) > 0.05)[0]
        for p in rng.choice(v[(v > SR // 4) & (v < len(a) - SR // 4)], 2): b[p:p + int(0.04 * SR)] = 0   # 40 ms
        return b
    if como == 'estouro': return np.clip(a * 4, -0.99, 0.99)
    if como == 'metal':
        S = np.abs(librosa.stft(a, n_fft=512, hop_length=128)); return librosa.griffinlim(S, n_iter=4, hop_length=128, n_fft=512)
    return a


def pistas(a):
    """os números de cada sujeira — cada um com o seu lugar"""
    a = a / (np.max(np.abs(a)) + 1e-9)
    E = librosa.feature.rms(y=a, frame_length=2 * HOP, hop_length=HOP)[0]; db = 20 * np.log10(E + 1e-9)
    fala = db > np.max(db) - 30
    # RUÍDO: o fundo nas pausas (quadros fora da fala) em relação à voz — dB abaixo da voz (quanto MENOR, mais sujo)
    fundo = np.percentile(db, 10); voz = np.percentile(db[fala], 50) if fala.any() else np.max(db)
    # ESTALO: um pico de AGUDO de < 1 ms muito acima do agudo em volta (±20 ms) — a consoante ("s", "t") tem agudo, mas dura dezenas de ms
    h = np.abs(np.diff(a, 2)); w = int(0.04 * SR)
    viz = np.convolve(h, np.ones(w) / w, mode='same') + 1e-6
    pico = (h / viz) > 25
    estalo = int(np.sum(pico[1:] & ~pico[:-1]))
    # CORTE: silêncio DIGITAL (zero exato, ≥ 10 ms) com fala dos dois lados — uma pessoa nunca fica em zero no meio da frase
    z = np.abs(a) < 1e-6; corte = 0; i = 0; dentro = np.where(fala)[0]
    lo, hi = (dentro[0] * HOP, dentro[-1] * HOP) if len(dentro) else (0, 0)
    while i < len(z):
        if z[i]:
            j = i
            while j < len(z) and z[j]: j += 1
            corte += (j - i) >= SR // 100 and lo < i and j < hi; i = j
        else: i += 1
    # ESTOURO: amostras coladas no teto (planalto de ≥ 3 amostras iguais no máximo)
    t = np.abs(a) > 0.98; estouro = float(np.mean(t[1:-1] & t[:-2] & t[2:]))
    # METAL: a voz perde os harmônicos limpos (HNR das partes com voz, praat)
    try: hnr = parselmouth.Sound(a.astype(np.float64), SR).to_harmonicity_cc(0.01, 70, 0.1, 1.0).values; hnr = float(np.mean(hnr[hnr > -100]))
    except Exception: hnr = float('nan')
    return {'ruído': voz - fundo, 'estalo': estalo, 'corte': corte, 'estouro': estouro, 'metal': hnr}


# O CORTE DE CADA PISTA vem dos LIVROS (metade das falas limpas, os nativos): o pior que um nativo limpo faz. A PROVA é na outra metade
# e nos estragos dela (quem o Intelecto nunca viu). Sem comparar com a original: na voz gerada não existe original.
ESTRAGOS = ['ruído', 'estalo', 'corte', 'estouro', 'metal']
PIOR = {'ruído': min, 'metal': min, 'estalo': max, 'corte': max, 'estouro': max}   # para que lado é sujo
def carrega(lg, r):
    a, _ = librosa.load(os.path.join(AC, lg, 'clips', r[1]), sr=SR); a, _ = librosa.effects.trim(a, top_db=35); return a


if __name__ == '__main__':
    rng = np.random.default_rng(4); random.seed(4)
    R = []
    for lg in ('es', 'pt'): R += [(lg, r) for r in csv.reader(open(os.path.join(AC, lg + '.tsv'), encoding='utf-8'), delimiter='\t')]
    amostra = random.sample(R, 2 * N); livros, prova = amostra[:N], amostra[N:]


    L = [pistas(estraga(carrega(*x), None, rng)) for x in livros]
    corte = {p: PIOR[p](v[p] for v in L) for p in ESTRAGOS}
    folga = {'ruído': -3, 'metal': -3, 'estalo': 1, 'corte': 0, 'estouro': 0.001}   # um passo além do pior nativo
    acusa = lambda p, v: v < corte[p] + folga[p] if PIOR[p] is min else v > corte[p] + folga[p]
    print('cortes (o pior nativo limpo + folga):', ', '.join('%s %.3g' % (p, corte[p] + folga[p]) for p in ESTRAGOS))
    pega = {e: 0 for e in ESTRAGOS}; falso = {e: 0 for e in ESTRAGOS}; outra = {e: 0 for e in ESTRAGOS}
    for x in prova:
        a = carrega(*x); o = pistas(estraga(a, None, rng))
        for p in ESTRAGOS: falso[p] += acusa(p, o[p])
        for e in ESTRAGOS:
            v = pistas(estraga(a, e, rng)); pega[e] += acusa(e, v[e]); outra[e] += any(acusa(p, v[p]) for p in ESTRAGOS if p != e)
    print('PROVA em %d falas nunca vistas:' % N)
    for e in ESTRAGOS:
        print('%-8s pega o estrago dele em %2d de %d · acusa a fala LIMPA: %d de %d · no estrago dele, acusa também outra pista: %d'
              % (e, pega[e], N, falso[e], N, outra[e]))
