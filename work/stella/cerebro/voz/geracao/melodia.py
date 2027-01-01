"""A PERGUNTA SOBE NO FIM. PARADO, com a fala a partir dos sons (fonemas). O tom da fala fica como está até 60% dela; dali sobe até o pico, onde mora a última sílaba forte, e cai só
o que gente de verdade cai (o espelho da língua). Só o tom muda: os sons, o ritmo, o timbre e o vaivém de cada sílaba ficam."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares

INICIO, PICO = 0.60, 0.86        # onde a subida começa, e onde fica o pico (a parte da fala que tem voz)


def alvo(lingua):
    """quanto gente de verdade sobe e cai numa pergunta, nesta língua (a mediana do espelho), ou None"""
    f = os.path.join(lugares.VERDADE, 'espelho_%s.json' % lingua)
    P = json.load(open(f, encoding='utf-8')).get('pergunta') if os.path.exists(f) else None
    return {'sobe': P['sobe_st'][1], 'cai': P['cai_st'][1]} if P else None


def ajusta(entrada, saida, lingua, texto):
    """→ {mudou, …}. Não é pergunta, a língua não tem espelho, ou há pouco tom para medir: o som passa igual"""
    import numpy as np
    pm = lugares.praat(); call = pm.praat.call; A = alvo(lingua); s = pm.Sound(entrada)
    if not texto.strip().endswith('?') or not A: s.save(saida, 'WAV'); return {'mudou': False}
    man = call(s, 'To Manipulation', 0.01, 65, 450); tier = call(man, 'Extract pitch tier'); n = call(tier, 'Get number of points')
    if n < 10: s.save(saida, 'WAV'); return {'mudou': False, 'motivo': 'pouco tom para medir'}
    T = np.array([call(tier, 'Get time from index', i + 1) for i in range(n)]); F = np.array([call(tier, 'Get value at index', i + 1) for i in range(n)])
    med = float(np.median(F)); st = 12 * np.log2(F / np.median(F)); u = (T - T[0]) / (T[-1] - T[0]); meio = float(np.median(st[(u >= 0.3) & (u < INICIO)]))
    call(tier, 'Remove points between', 0, s.duration)
    for t, v in zip(T, _a_curva(st, u, meio, A)): call(tier, 'Add point', float(t), float(med * 2 ** (v / 12)))
    call([tier, man], 'Replace pitch tier'); call(man, 'Get resynthesis (overlap-add)').save(saida, 'WAV')
    return {'mudou': True, 'alvo': A, 'meio_st': round(meio, 1)}


def _a_curva(st, u, meio, A):
    """o tom novo, em semitons: igual até INICIO, sobe em S até o pico, cai até o fim"""
    import numpy as np
    liso = lambda x: x * x * (3 - 2 * x); antes = u < INICIO
    sobe = np.where(antes, 0, np.where(u < PICO, liso((u - INICIO) / (PICO - INICIO)), 1)); desce = np.where(u < PICO, 0, liso((u - PICO) / (1 - PICO))); tom = np.interp(INICIO, u, st)
    curva = np.where(antes, st, tom + (meio + A['sobe'] - tom) * sobe - A['cai'] * desce)
    fino = (st - np.convolve(np.pad(st, 7, mode='edge'), np.ones(15) / 15, 'same')[7:-7]) * np.where(antes, 0, 0.6)        # o vaivém de cada sílaba, mais fraco onde a curva é nova
    return np.where(antes, st, curva + fino)
