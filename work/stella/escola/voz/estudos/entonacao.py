# O OUVIDO DA MELODIA do Intelecto (parte 3, entonação) — as peças num lugar só, usadas pelos passos (entonacao_passo1/2.py):
#   limpa(f)            o tom que voz humana pode ter (o estalo de 400 Hz, dono 07/12)
#   tom(a, sr)          o tom (praat) já limpo, de 10 em 10 ms
#   silaba_forte(w)     qual vogal da palavra é a forte (regra fixa do espanhol)
#   horas(a)            o ouvido de sons com a HORA de cada som (o mesmo do "sh": wav2vec2 xlsr-53 espeak)
#   nucleo(frase, a)    a hora em que começa a última sílaba forte da frase (onde mora a melodia)
import re, unicodedata
import numpy as np, parselmouth
import sheismo_exame as sx

VOGAIS, FORTES = 'aeiouáéíóúâêôãõà', 'aeoáéíóúâêôãõà'


def limpa(fp):
    """fica só o pedaço com voz de ≥ 60 ms seguidos e dentro de uma oitava da nota do meio da própria fala. Os dois erros que o ouvido do
    dono pegou (07/12, "não sobe"): um estalo de 400 Hz no "te" de "fuerte" (voz de 105 Hz) e um pingo de 40 ms a 252 Hz no "e" final de
    "Árabe" (voz de 160 Hz) — voz de verdade não dura só 40 ms."""
    f = fp.copy(); v = f > 0
    if v.sum() < 5: return f
    med = np.median(f[v]); f[v & (np.abs(12 * np.log2(np.where(v, f, 1) / med)) > 12)] = 0
    i = 0
    while i < len(f):
        if f[i] > 0:
            j = i
            while j < len(f) and f[j] > 0: j += 1
            if j - i < 6: f[i:j] = 0
            i = j
        else: i += 1
    return f


def tom(a, sr=16000):
    p = parselmouth.Sound(a.astype(np.float64), sr).to_pitch(time_step=0.01, pitch_floor=70, pitch_ceiling=450)
    return p.xs(), limpa(p.selected_array['frequency'])


def silaba_forte(w, lingua='es'):
    """(nº de núcleos, qual núcleo é o forte, contando do começo) — o acento gráfico manda; sem ele: espanhol — termina em vogal, n ou s =
    a penúltima, senão a última; português — termina em a/e/o (+s), am/em/ens = a penúltima, senão (i, u, r, l, z, im, um…) a última;
    o til (ã/õ) marca a forte quando não há outro acento. Núcleo = grupo de vogais (duas fortes juntas, como "ea", são dois)."""
    nuc = []
    for i, c in enumerate(w):
        if c not in VOGAIS: continue
        if nuc and nuc[-1][1] == i - 1 and not (w[i - 1] in FORTES and c in FORTES): nuc[-1] = (nuc[-1][0] + c, i)
        else: nuc.append((c, i))
    nuc = [n for n, _ in nuc]
    if not nuc: return 0, -1
    for k, n in enumerate(nuc):
        if re.search('[áéíóúâêô]', n): return len(nuc), k
    if lingua == 'pt':
        for k, n in enumerate(nuc):
            if re.search('[ãõ]', n): return len(nuc), k
    if len(nuc) == 1: return 1, 0
    if lingua == 'pt': return len(nuc), (len(nuc) - 2 if re.search(r'([aeo]s?|am|em|ens)$', w) else len(nuc) - 1)
    return len(nuc), (len(nuc) - 2 if w[-1] in 'aeiouns' else len(nuc) - 1)


_M = {}


def horas(a, sr=16000):
    """[(som, hora em segundos)] — o ouvido de sons, com a hora em que cada som começa (cada passo do modelo = 20 ms)"""
    import torch
    from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
    if not _M:
        torch.set_num_threads(2); n = 'facebook/wav2vec2-xlsr-53-espeak-cv-ft'
        d = 'cuda' if torch.cuda.is_available() else 'cpu'   # a placa do PC quando há (o pedido 'estuda'); sem ela, o processador
        p = Wav2Vec2Processor.from_pretrained(n)   # o tokenizador deste modelo precisa do espeak (phonemizer) instalado
        _M.update(p=p, m=Wav2Vec2ForCTC.from_pretrained(n).eval().to(d), d=d); print('ouvido de sons em', d, flush=True)
    p, m = _M['p'], _M['m']
    with torch.no_grad(): ids = m(p(a, sampling_rate=sr, return_tensors='pt').input_values.to(_M['d'])).logits.argmax(-1)[0].tolist()
    passo = len(a) / sr / len(ids); out = []; antes = None
    for k, i in enumerate(ids):
        if i != antes and i != p.tokenizer.pad_token_id: out.append((p.tokenizer.convert_ids_to_tokens(i), k * passo))
        antes = i
    return out


def nucleo(frase, a, sr=16000, lingua='es'):
    """(a hora em que começa a vogal forte da ÚLTIMA palavra, a hora em que a fala ACABA) — None onde o alinhamento não achou. A fala acaba
    no último som que o ouvido escreveu + 0,15 s: o que vem depois (respiro, estalo — o "Niña Chole." tinha um pingo de tom 0,7 s depois
    da última palavra) não é melodia."""
    ws = sx.palavras(frase)
    if not ws: return None, None
    ult = ws[-1]; n, k = silaba_forte(ult, lingua)
    if k < 0: return None, None
    S = sx.sons(ult, lingua); vog = [i for i, s in enumerate(S) if s in 'aeiou']   # as vogais da última palavra nos sons esperados
    grupos = []                                                             # vogais seguidas = um núcleo
    for i in vog:
        if grupos and grupos[-1][-1] == i - 1 and not (S[i - 1] in 'aeo' and S[i] in 'aeo'): grupos[-1].append(i)
        else: grupos.append([i])
    if k >= len(grupos): return None, None
    E = sx.esperados(frase, lingua); inicio = len(E) - len(S); alvo = [inicio + g for g in grupos[k]]   # o núcleo INTEIRO ("ie" de "Javier")
    H = horas(a, sr); O = [s for s, _ in H]; acaba = H[-1][1] + 0.15 if H else None
    par = dict(sx.alinha(E, O))
    for i in alvo:   # a 1ª vogal do núcleo que o ouvido achou (ele pode juntar "ie" num "eː" só)
        if i in par: return H[par[i]][1], acaba
    return None, acaba


def palavras_tempo(frase, a, lingua='es'):
    """[(palavra, início, fim, início da vogal forte, fim dela)] pela hora que o ouvido de sons dá a cada som"""
    ws = sx.palavras(frase); E = sx.esperados(frase, lingua); H = horas(a); par = dict(sx.alinha(E, [s for s, _ in H])); fim_fala = H[-1][1] + 0.12 if H else len(a) / 16000
    out, i = [], 0
    for w in ws:
        S = sx.sons(w, lingua); idx = [k for k in range(i, i + len(S)) if k in par]
        if idx:
            t0 = H[par[idx[0]]][1]; nxt = next((H[par[k]][1] for k in range(i + len(S), len(E)) if k in par), fim_fala)
            n, forte = silaba_forte(w, lingua); vog = [k for k in range(i, i + len(S)) if S[k - i] in 'aeiou' and k in par]
            v0 = H[par[vog[min(forte, len(vog) - 1)]]][1] if vog and forte >= 0 else t0
            pj = par[vog[min(forte, len(vog) - 1)]] if vog and forte >= 0 else None
            v1 = H[pj + 1][1] if pj is not None and pj + 1 < len(H) else nxt
            out.append((w, t0, nxt, v0, v1))
        i += len(S)
    return out
