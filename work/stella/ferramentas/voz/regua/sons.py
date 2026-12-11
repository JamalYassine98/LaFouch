"""Régua da voz — parte 1 (palavra por palavra + sílaba forte).  ESBOCO 30/11
Uso:  python regua.py audio.wav "fonemas esperados (com ˈ na sílaba forte)" [pt|es]
Mostra, para cada palavra: sons esperados × ouvidos, nota, e se a sílaba mais forte
(soma de volume, tom e duração da vogal) caiu onde devia.
Os "ouvidos" (Whisper e wav2vec2 fonético) são IA; o veredito é regra fixa.
"""
import sys, json, itertools, difflib, re, contextlib
import numpy as np, librosa, torch
from transformers import pipeline, Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor
from huggingface_hub import hf_hub_download

FON = "facebook/wav2vec2-xlsr-53-espeak-cv-ft"
VOGAIS = set("aeiouɐɛɔəɪʊɨʌæ")
# símbolos curtos do Kokoro -> IPA
KOK = {"A": "eɪ", "I": "aɪ", "O": "oʊ", "W": "aʊ", "Y": "ɔɪ", "ʧ": "tʃ", "ʤ": "dʒ"}
# sons que contam como iguais (variação normal, não erro)
IGUAL = {"ɾ": "r", "ɹ": "r", "ʊ": "u", "ɪ": "i", "ɐ": "a", "ə": "a", "ʌ": "a", "ɨ": "ɨ", "ː": "", "j": "i", "w": "u", "ŋ": "n", "y": "i", "æ": "a", "ɛ": "ɛ"}
CALIB = {"tʃ": "t", "dʒ": "d", "ʃ": "s", "ʒ": "ʒ", "ɨ": "i", "h": "r", "x": "r"}  # variações regionais (só na calibragem)
MODO = {"calib": False}

_cache = {}


def ouvidos():
    if not _cache:
        torch.set_num_threads(2)
        _cache["asr"] = pipeline("automatic-speech-recognition", model="openai/whisper-small", device=-1)
        _cache["fe"] = Wav2Vec2FeatureExtractor.from_pretrained(FON)
        _cache["m"] = Wav2Vec2ForCTC.from_pretrained(FON).eval()
        _cache["v"] = {v: k for k, v in json.load(open(hf_hub_download(FON, "vocab.json"))).items()}
    return _cache


@contextlib.contextmanager
def na_placa():
    """os dois ouvidos (palavras e sons) NA PLACA enquanto ouvem, de volta à RAM ao sair — o mesmo motor quente dos outros modelos
    (cache.py). São os MESMOS modelos e as MESMAS contas: só o lugar muda (dono 11/12: melhorar o ouvir original para ser mais rápido,
    em vez de um segundo ouvir ao lado). Sem placa, não muda nada. A prova antes × depois: esbocos/voz-qualidade/medir/ouvir_placa.py."""
    import cache
    o = ouvidos()
    with cache.modelo('ouvido-palavras', lambda: o["asr"]), cache.modelo('ouvido-sons', lambda: o["m"]): yield o


def sons(txt):
    """'kɐ̃mpˈɐɲɐ' -> lista de sons, com o índice do som que leva a sílaba forte."""
    for k, v in KOK.items():
        txt = txt.replace(k, v)
    out, forte, i = [], None, 0
    while i < len(txt):
        c = txt[i]
        if c in "ˈ":
            forte = len(out); i += 1; continue
        if c in "ˌ.,?!¿¡;:":
            i += 1; continue
        s = c
        while i + 1 < len(txt) and txt[i + 1] in "̃ː":
            s += txt[i + 1]; i += 1
        if s in ("t", "d") and txt[i + 1:i + 2] in ("ʃ", "ʒ"):
            s += txt[i + 1]; i += 1
        out.append(s); i += 1
    # a forte é a primeira vogal depois do ˈ
    if forte is not None:
        while forte < len(out) and out[forte][0] not in VOGAIS:
            forte += 1
    return out, forte


def base(s):
    s = s.replace("̃", "")
    return "".join(IGUAL.get(c, c) for c in s)


def lingua_das_feicoes(modelo, feicoes):
    """a língua em que a fala SOOU (pt × es) e a FOLGA entre as duas, sem ninguém dizer — a conta num lugar só."""
    tok = ouvidos()["asr"].tokenizer
    with torch.no_grad():
        lg = modelo(feicoes, decoder_input_ids=torch.tensor([[modelo.config.decoder_start_token_id]], device=feicoes.device)).logits[0, -1].float()
    nota = {l: lg[tok.convert_tokens_to_ids("<|%s|>" % l)].item() for l in ("pt", "es")}
    return max(nota, key=nota.get), abs(nota["pt"] - nota["es"])


def lingua_da_fala(y):
    """(a língua em que a fala SOOU, a folga entre as duas) do som já carregado a 16 kHz — para quem precisa também da folga: abaixo
    de um ponto a resposta certa é "dúvida" (confere.entende)."""
    p = ouvidos()["asr"]
    return lingua_das_feicoes(p.model, p.feature_extractor(y, sampling_rate=16000, return_tensors="pt").input_features)


def lingua_ouvida(wav):
    """em que língua a fala gerada SOOU, para o estúdio conferir (medido: 120/120 nos professores, 10/12; 27/27 nas falas do Argus,
    11/12 — o espanhol lido como português soa português)."""
    return lingua_da_fala(librosa.load(wav, sr=16000)[0])[0]


def ouvir(wav, lingua="pt"):
    o = ouvidos()
    y, _ = librosa.load(wav, sr=16000)
    r = o["asr"](y.copy(), return_timestamps="word", generate_kwargs={"language": {"pt": "portuguese", "es": "spanish"}[lingua], "task": "transcribe"})
    palavras = r["text"].strip()
    _cache["ts"] = [(c["text"].strip(), c["timestamp"][0], c["timestamp"][1] or c["timestamp"][0] + 0.3) for c in r["chunks"]]
    with torch.no_grad():
        ids = o["m"](o["fe"](y, sampling_rate=16000, return_tensors="pt").input_values.to(next(o["m"].parameters()).device)).logits.argmax(-1)[0].tolist()
    seq, t = [], 0
    for k, g in itertools.groupby(ids):
        n = len(list(g))
        tok = o["v"][k]
        if tok not in ("<pad>", "<s>", "</s>", "<unk>"):
            for parte in tok.split():
                # ditongos do reconhecedor (oɪ, eɪ...) viram sons separados, como no esperado
                pedacos = [parte] if parte in ("tʃ", "dʒ") else [c for c in parte if c not in "ː"] or [parte]
                for c in pedacos:
                    seq.append((c, t * 0.02, (t + n) * 0.02))
        t += n
    # CTC marca cada som num "pico" curto: a duração real vai do início deste som ao início do próximo
    seq = [(c, a, (seq[i + 1][1] if i + 1 < len(seq) and seq[i + 1][1] > a else b)) for i, (c, a, b) in enumerate(seq)]
    return y, palavras, seq


def forca_vogal(y, ini, fim):
    a, b = int(ini * 16000), max(int(fim * 16000), int(ini * 16000) + 160)
    seg = y[a:b]
    rms = float(np.sqrt(np.mean(seg ** 2)) + 1e-9)
    try:
        f0 = librosa.yin(seg, fmin=70, fmax=350, sr=16000, frame_length=min(1024, len(seg) // 2 * 2 or 2))
        f0 = float(np.median(f0))
    except Exception:
        f0 = 0.0
    return rms, f0, fim - ini


def medir(wav, esperado, lingua="pt", texto=None, ouvido=None):
    """ouvido = o que ouvir() já devolveu para ESTA fala (quem já ouviu não ouve de novo); sem ele, ouve aqui, como sempre."""
    y, palavras, seq = ouvido or ouvir(wav, lingua)
    import regua_forte  # mesma pasta
    fortes2 = regua_forte.medir(y, 16000, _cache["ts"], texto or palavras, esperado)
    ouv = [s for s, _, _ in seq]
    blocos = [w for w in re.split(r"\s+", esperado) if w.strip(".,?!¿¡")]
    exp_all, mapa, fortes = [], [], []
    for i, w in enumerate(blocos):
        s, f = sons(w)
        fortes.append(len(exp_all) + f if f is not None and f < len(s) else None)
        exp_all += s; mapa += [i] * len(s)
    sm = difflib.SequenceMatcher(None, [base(x) for x in exp_all], [base(x) for x in ouv], autojunk=False)
    par = {}  # índice esperado -> índice ouvido
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            par[a + k] = b + k
    rel = []
    for i, w in enumerate(blocos):
        idx = [k for k, m in enumerate(mapa) if m == i]
        e = [exp_all[k] for k in idx]
        hit = [par[k] for k in idx if k in par]
        if hit:
            o_ = ouv[min(hit):max(hit) + 1]
        else:
            o_ = []
        nota = difflib.SequenceMatcher(None, [base(x) for x in e], [base(x) for x in o_]).ratio() if o_ else 0.0
        # sílaba forte: entre as vogais ouvidas desta palavra, qual tem mais força
        forte_ok = None
        if hit and fortes[i] is not None:
            vog = [(par[k], k) for k in idx if k in par and exp_all[k][0] in VOGAIS]
            if len(vog) >= 2:
                medidas = []
                for oi, ei in vog:
                    _, ini, fim = seq[oi]
                    r, f0, d = forca_vogal(y, ini, fim)
                    medidas.append((ei, r, f0, d))
                r = np.array([m[1] for m in medidas]); f = np.array([m[2] for m in medidas]); d = np.array([m[3] for m in medidas])
                z = lambda x: (x - x.mean()) / (x.std() + 1e-9)
                score = 1.0 * z(d) + 1.0 * z(r) + 0.5 * z(f)  # PT: a forte é mais longa e mais forte; o tom pesa menos
                forte_ok = medidas[int(score.argmax())][0] == fortes[i]
        forte_ok = fortes2.get(i, None)  # jeito 2 (Whisper + picos de volume) substitui o jeito 1
        rel.append({"palavra": w, "esperado": " ".join(e), "ouvido": " ".join(o_), "nota": round(nota, 2), "forte_ok": forte_ok})
    return palavras, rel


if __name__ == "__main__":
    wav, esp = sys.argv[1], sys.argv[2]
    lg = sys.argv[3] if len(sys.argv) > 3 else "pt"
    palavras, rel = medir(wav, esp, lg)
    print("PALAVRAS:", palavras)
    for r in rel:
        marca = "OK " if r["nota"] >= 0.75 else "ERRO"
        f = {True: "forte ✓", False: "forte ✗", None: ""}[r["forte_ok"]]
        print(f"{marca} {r['nota']:.0%} {r['palavra']:16s} esperado [{r['esperado']}]  ouvido [{r['ouvido']}]  {f}")
