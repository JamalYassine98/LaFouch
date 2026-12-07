# ESCOLA DA VOZ · MATÉRIA PRONÚNCIA — as pistas físicas de cada som, medidas NO LUGAR CERTO (o mesmo alinhamento do "sh").
# 1ª pista (dono 07/12, no "Buenos días." do Argus: "ele fala buenos díaX — leve, mas fala"; o ouvido de sons escreveu "s" e não pegou):
#   o BRILHO do "s" no fim da sílaba ("díaS", "buenoS", "eStá"). O "s" chia alto (~6–8 kHz); o "x/ʃ" (carioca, Portugal) chia mais baixo
#   (~3–4 kHz). Mede-se o centro do chiado (2–8 kHz) só no pedaço do "s", na hora que o ouvido de sons deu a ele.
# 2ª pista: o "o" fechado em "u" ("buenʊs") que o espanhol nunca faz — contado no "o" átono, pelo que o ouvido de sons escreveu ali.
#   import pronuncia as pr; pr.coda_s(frase, a) → [centro em Hz de cada "s" no fim de sílaba]; pr.o_fechado(frase, a) → (quantos, fechados)
import re
import numpy as np, librosa
import sheismo_exame as sx, entonacao as en

SR = 16000
CONS = set('bcdfgjklmnpqrstvwxzñ')


def _alvos(frase):
    """os índices (nos sons esperados da frase) dos "s" no FIM DE SÍLABA: antes de consoante ou no fim da palavra; e dos "o" átonos"""
    S, O, base = [], [], 0
    for w in sx.palavras(frase):
        sons = sx.sons(w); n, forte = en.silaba_forte(w); vogal = 0
        for i, s in enumerate(sons):
            if s == 's' and (i == len(sons) - 1 or sons[i + 1] not in 'aeiouY'): S.append(base + i)
            if s in 'aeiou':
                if s == 'o' and vogal != forte: O.append(base + i)
                if not (i > 0 and sons[i - 1] in 'aeiou' and not (sons[i - 1] in 'aeo' and s in 'aeo')): vogal += 1
        base += len(sons)
    return S, O


def _par(frase, a):
    E = sx.esperados(frase); H = en.horas(a, SR); Ob = [s for s, _ in H]
    return E, H, dict(sx.alinha(E, Ob))


TOPO = 11000   # o "s" chia até ~10 kHz: a 16 kHz (o que o ouvido de sons usa) ele é CORTADO em 8 kHz — o brilho se mede no som inteiro


def coda_s(frase, a, cheio=None, sr_cheio=SR):
    """o centro do chiado (2 kHz até TOPO) de cada "s" no fim de sílaba. a = a fala a 16 kHz (para a hora de cada som); cheio = a mesma
    fala na taxa original (24/32/48 kHz) — sem ela, mede-se a 16 kHz (cortado em 8 kHz, o brilho sai mais baixo do que é)"""
    S, _ = _alvos(frase); E, H, par = _par(frase, a)
    if cheio is None: cheio, sr_cheio = a, SR
    hop = int(sr_cheio * 0.005); nfft = 1 << int(np.ceil(np.log2(sr_cheio * 0.032)))
    X = np.abs(librosa.stft(cheio, n_fft=nfft, hop_length=hop)) ** 2; fr = librosa.fft_frequencies(sr=sr_cheio, n_fft=nfft)
    banda = (fr >= 2000) & (fr <= min(TOPO, sr_cheio / 2))
    out = []
    for i in S:
        j = par.get(i)
        if j is None or H[j][0] not in ('s', 'z', 'ʃ', 'ʒ', 'θ', 'h', 'x', 'ç', 'ɕ'): continue   # onde o ouvido ouviu um chiado
        t0 = H[j][1]; t1 = H[j + 1][1] if j + 1 < len(H) else t0 + 0.10
        q = X[:, int(t0 / 0.005):max(int(t1 / 0.005), int(t0 / 0.005) + 2)][banda]
        if q.size == 0 or q.sum() <= 0: continue
        cent = (fr[banda][:, None] * q).sum(0) / (q.sum(0) + 1e-12)
        out.append(float(np.median(cent)))
    return out


def o_fechado(frase, a):
    _, O = _alvos(frase); E, H, par = _par(frase, a)
    vistos = [H[par[i]][0] for i in O if i in par]
    return len(vistos), sum(v in ('u', 'ʊ') for v in vistos)
