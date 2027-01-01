"""A SÍLABA FORTE: caiu onde devia? O ouvido diz onde cada palavra começa e acaba; dentro dela, os picos de volume são as sílabas. Não bateu o número de sílabas: não julga (melhor calar do que
dar um alarme falso)."""
import difflib, re, unicodedata
import librosa, numpy as np
from scipy.signal import find_peaks

VOGAIS = "aeiouɐɛɔəɪʊɨʌæAIOWYy"
PONTOS = ".,?!¿¡;:"


def medir(y, sr, ts, texto, fonemas):
    """ts = [(palavra, começo, fim)] do ouvido; texto e fonemas = as palavras esperadas, e os sons delas → {a ordem da palavra: caiu onde devia? (None: não dá para dizer)}"""
    esp, fon = [w for w in texto.split() if _letras(w)], [w for w in fonemas.split() if w.strip(PONTOS)]
    if len(esp) != len(fon): return {}
    R = {}
    for a, b, n in difflib.SequenceMatcher(None, [_letras(w) for w in esp], [_letras(w) for w, _, _ in ts], autojunk=False).get_matching_blocks():
        for i, (_, ini, fim) in zip(range(a, a + n), ts[b:b + n]):
            n_silabas, forte = silabas(fon[i]); seg = y[int(ini * sr):int(fim * sr)]
            if n_silabas >= 2 and forte is not None and len(seg) >= int(sr * 0.01) * 6: R[i] = _a_mais_forte(seg, int(sr * 0.01), n_silabas, forte)
    return R


def _a_mais_forte(seg, hop, n_silabas, forte):
    """a força de cada sílaba é a altura do pico e a largura dele"""
    e = np.convolve(librosa.feature.rms(y=seg, frame_length=hop * 3, hop_length=hop)[0], np.ones(5) / 5, mode="same"); db = 20 * np.log10(e + 1e-6); picos, como = find_peaks(db, distance=8, prominence=2.0)
    return None if len(picos) != n_silabas else int(np.argmax(db[picos] + 0.5 * como["prominences"])) == forte


def silabas(fon):
    """os sons de uma palavra → (quantas sílabas, qual é a forte); um ditongo conta como uma"""
    f = fon.strip(PONTOS); n, forte, marca = 0, None, False
    for i, c in enumerate(f):
        if c == "ˈ": marca = True
        elif c in VOGAIS and not (i > 0 and f[i - 1] in VOGAIS):
            if marca and forte is None: forte = n
            n += 1
    return n, forte


def _letras(t): return re.sub(r"[^a-z]", "", "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn"))
