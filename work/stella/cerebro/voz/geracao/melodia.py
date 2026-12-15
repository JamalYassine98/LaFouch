"""MELODIA (dono 03/12 19:21): a voz com os fonemas travados fala a pergunta certinha, mas termina CAINDO como afirmação (o Intelecto: cai
22 semitons no fim; a Mochi ES, aprovada, cai uns 3). A voz não aceita "suba aqui" junto com os fonemas, então a melodia é uma etapa
própria, DEPOIS dos fonemas e ANTES da troca de timbre (a troca guarda o contorno): mede o tom da fala e leva o fim da pergunta ao
desenho do ESPELHO da língua (espelho_es.json: quanto sobe e quanto cai na pergunta). Só o tom muda: fonemas, ritmo e timbre ficam.
Como: o tom (Praat, pelo parselmouth) até 60% da fala fica o da voz; dali a voz sobe até o pico do espelho (no fim, onde mora a última
sílaba forte) e cai só o que o espelho cai; o desenho fino da voz (o vaivém de cada sílaba) é mantido em cima da curva nova.
Uso: python3 melodia.py entrada.wav saida.wav <lingua> "texto"   (só pergunta muda; afirmação passa igual)"""
import os, sys, json, subprocess
import sys; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import lugares
AQUI = lugares.VERDADE   # os espelhos moram na verdade/
INICIO, PICO = 0.60, 0.86     # onde começa a subida e onde fica o pico (fração da fala com voz); o fim da pergunta é a última sílaba forte


def _parselmouth():
    try: import parselmouth
    except ImportError:   # o que o Intelecto precisa e não vem no python das vozes: instala uma vez (como o ffmpeg do plantão)
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', 'praat-parselmouth'], check=True)
        import parselmouth
    return parselmouth


def alvo(lingua):
    """o desenho da pergunta no espelho da língua (a mediana: quanto sobe do meio ao pico, quanto cai do pico ao fim)"""
    f = os.path.join(AQUI, 'espelho_%s.json' % lingua)
    if not os.path.exists(f): return None
    P = json.load(open(f, encoding='utf-8')).get('pergunta')
    return {'sobe': P['sobe_st'][1], 'cai': P['cai_st'][1]} if P else None


def ajusta(entrada, saida, lingua, texto):
    import numpy as np
    pm = _parselmouth(); from parselmouth.praat import call
    A = alvo(lingua)
    s = pm.Sound(entrada)
    if not texto.strip().endswith('?') or not A: s.save(saida, 'WAV'); return {'mudou': False}
    man = call(s, 'To Manipulation', 0.01, 65, 450)
    tier = call(man, 'Extract pitch tier')
    n = call(tier, 'Get number of points')
    if n < 10: s.save(saida, 'WAV'); return {'mudou': False, 'motivo': 'pouco tom para medir'}
    T = np.array([call(tier, 'Get time from index', i + 1) for i in range(n)]); F = np.array([call(tier, 'Get value at index', i + 1) for i in range(n)])
    st = 12 * np.log2(F / np.median(F)); u = (T - T[0]) / (T[-1] - T[0])
    meio = float(np.median(st[(u >= 0.3) & (u < INICIO)]))
    # a curva nova: igual até INICIO; sobe em S até o pico (meio + sobe) em PICO; cai até (pico - cai) no fim
    base = np.interp(u, [0, INICIO, PICO, 1], [0, 0, 1, 1])
    liso = lambda x: x * x * (3 - 2 * x)
    sobe = np.where(u < INICIO, 0, np.where(u < PICO, liso((u - INICIO) / (PICO - INICIO)), 1))
    desce = np.where(u < PICO, 0, liso((u - PICO) / (1 - PICO)))
    tom_ini = np.interp(INICIO, u, st)
    curva = np.where(u < INICIO, st, tom_ini + (meio + A['sobe'] - tom_ini) * sobe - A['cai'] * desce)
    # o vaivém fino de cada sílaba fica (só a tendência é trocada), mais fraco onde a curva é nova
    tend = np.convolve(np.pad(st, 7, mode='edge'), np.ones(15) / 15, 'same')[7:-7]
    fino = (st - tend) * np.where(u < INICIO, 0, 0.6)
    novo = np.where(u < INICIO, st, curva + fino)
    call(tier, 'Remove points between', 0, s.duration)
    med = float(np.median(F))
    for t, v in zip(T, novo): call(tier, 'Add point', float(t), float(med * 2 ** (v / 12)))
    call([tier, man], 'Replace pitch tier')
    call(man, 'Get resynthesis (overlap-add)').save(saida, 'WAV')
    return {'mudou': True, 'alvo': A, 'meio_st': round(meio, 1)}


if __name__ == '__main__':
    print(json.dumps(ajusta(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]), ensure_ascii=False))
