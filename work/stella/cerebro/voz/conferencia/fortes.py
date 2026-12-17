"""Sílaba forte, jeito 2 (30/11): o Whisper dá onde cada palavra começa e termina;
dentro dela acho os 'picos' de voz (núcleos das sílabas) pelo volume. Se o número de
picos = número de sílabas esperado, a sílaba mais forte (volume x duração) deve ser a
esperada. Se não bater o número, o Intelecto NÃO julga (evita alarme falso)."""
import re, numpy as np, librosa, difflib, unicodedata
from scipy.signal import find_peaks

VOG = "aeiouɐɛɔəɪʊɨʌæAIOWYy"

def silabas(fon):
    """conta núcleos e acha qual é o forte, pelos fonemas do Kokoro (ˈ antes da forte)."""
    f = fon.strip(".,?!¿¡;:")
    nuc, forte, prox_forte = 0, None, False
    i = 0
    while i < len(f):
        c = f[i]
        if c == "ˈ": prox_forte = True
        elif c in VOG:
            # ditongo conta como um núcleo
            if not (i > 0 and f[i-1] in VOG):
                if prox_forte and forte is None: forte = nuc
                nuc += 1
        i += 1
    return nuc, forte

def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    return re.sub(r"[^a-z]", "", "".join(c for c in t if unicodedata.category(c) != "Mn"))

def medir(y, sr, palavras_ts, texto, fonemas):
    """palavras_ts: [(palavra, ini, fim)] do Whisper; texto e fonemas: palavras esperadas."""
    esp = [w for w in texto.split() if norm(w)]
    fon = [w for w in fonemas.split() if w.strip(".,?!¿¡;:")]
    if len(esp) != len(fon):
        return {}
    sm = difflib.SequenceMatcher(None, [norm(w) for w in esp], [norm(w) for w, _, _ in palavras_ts], autojunk=False)
    res = {}
    hop = int(sr * 0.01)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            i, j = a + k, b + k
            nuc, forte = silabas(fon[i])
            if nuc < 2 or forte is None:
                continue
            _, ini, fim = palavras_ts[j]
            seg = y[int(ini * sr):int(fim * sr)]
            if len(seg) < hop * 6:
                continue
            e = librosa.feature.rms(y=seg, frame_length=hop * 3, hop_length=hop)[0]
            e = np.convolve(e, np.ones(5) / 5, mode="same")
            db = 20 * np.log10(e + 1e-6)
            pk, pr = find_peaks(db, distance=8, prominence=2.0)
            if len(pk) != nuc:
                res[i] = None          # não tenho certeza: não julgo
                continue
            # força de cada sílaba = altura do pico + largura (duração)
            w = pr["prominences"] + 0.0
            forca = db[pk] + 0.5 * w
            res[i] = int(np.argmax(forca)) == forte
    return res
