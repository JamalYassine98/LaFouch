# A CARTILHA DA ENTONAÇÃO (o material do professor, baixado pelo PC — dono 07/12: "na escola ensinam como soa uma pergunta, uma
# exclamação e uma afirmação"): ler, cortar cada áudio nas frases dele e devolver as aulas. Usada por cartilha_escola.py e entonacao_lugar.py.
import os, json
import numpy as np, librosa
import sheismo_exame as sx, entonacao as en
AQUI = os.path.dirname(os.path.abspath(__file__)); CART = os.path.join(AQUI, '..', 'cartilha'); PROVA_ARGUS = os.path.join(AQUI, '..', 'argus-prova')
TIPO = {'afirmação': 0, 'pergunta': 1, 'exclamação': 2}


def corta(a, frases):
    """[(frase, tipo, pedaço do áudio)] — cada frase pelo primeiro e o último som dela que o ouvido achou"""
    E, onde = [], []
    for k, f in enumerate(frases):
        s = sx.esperados(f['frase']); E += s; onde += [k] * len(s)
    H = en.horas(a); par = sx.alinha(E, [s for s, _ in H]); ini, fim = {}, {}
    for i, j in par: k = onde[i]; ini.setdefault(k, H[j][1]); fim[k] = H[j + 1][1] if j + 1 < len(H) else len(a) / 16000
    out = []
    for k, f in enumerate(frases):
        if k in ini and fim[k] - ini[k] > 0.25:
            out.append((f['frase'], f['tipo'], a[int(max(ini[k] - 0.05, 0) * 16000):int((fim[k] + 0.12) * 16000)]))
    return out


def le(arq):
    """o áudio a 16 kHz; o .m4a (o livro do Jorge, guardado original — sem obra derivada) é lido pelo ffmpeg, sem gravar cópia"""
    if not arq.endswith('.m4a'): return librosa.load(arq, sr=16000)[0]
    import subprocess
    raw = subprocess.run(['ffmpeg', '-v', 'quiet', '-i', arq, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def aulas():
    """[{n, frase, tipo (0 afirma · 1 pergunta · 2 exclama), a (o pedaço a 16 kHz)}] — a 28 fica fora (o texto não está na página)"""
    out = []
    for x in json.load(open(os.path.join(CART, 'cartilha.json'), encoding='utf-8')):
        if x['n'] == 28: continue
        a = le(os.path.join(CART, x['arquivo'])); a, _ = librosa.effects.trim(a, top_db=35)
        for f, t, p in corta(a, x.get('frases') or [{'frase': x['frase'], 'tipo': x['tipo']}]):
            if t in TIPO: out.append({'n': x['n'], 'frase': f, 'tipo': TIPO[t], 'a': p})
    return out
