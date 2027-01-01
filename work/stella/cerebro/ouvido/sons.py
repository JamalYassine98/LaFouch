"""O OUVIDO ESCUTA: o som vira PALAVRAS (com a hora de cada uma), SONS (com a hora de cada um), e a LÍNGUA em que soou. Só escuta: comparar o que ouviu com o que a voz devia dizer é da Voz
(voz/conferencia/dito); julgar como soou é do Intelecto (intelecto/voz). São dois modelos, abertos uma vez por programa: o Whisper (palavras e língua) e o wav2vec2 (sons)."""
import contextlib, itertools, json
import librosa, torch
from huggingface_hub import hf_hub_download
from transformers import pipeline, Wav2Vec2FeatureExtractor, Wav2Vec2ForCTC

FON = "facebook/wav2vec2-xlsr-53-espeak-cv-ft"
_cache = {}        # os dois ouvidos abertos; e em "ts", a hora de cada palavra da última escuta


def ouvidos():
    """os dois ouvidos abertos → {asr: palavras, m: sons, fe: o que prepara o som, v: o número → o som}"""
    if not _cache:
        torch.set_num_threads(2)
        _cache["asr"] = pipeline("automatic-speech-recognition", model="openai/whisper-small", device=-1)
        _cache["fe"] = Wav2Vec2FeatureExtractor.from_pretrained(FON); _cache["m"] = Wav2Vec2ForCTC.from_pretrained(FON).eval()
        _cache["v"] = {v: k for k, v in json.load(open(hf_hub_download(FON, "vocab.json"))).items()}
    return _cache


@contextlib.contextmanager
def na_placa():
    """os dois ouvidos na placa de vídeo enquanto escutam, e de volta à memória ao sair. Sem placa, não muda nada"""
    import cache
    o = ouvidos()
    with cache.modelo('ouvido-palavras', lambda: o["asr"]), cache.modelo('ouvido-sons', lambda: o["m"]): yield o


def escuta(wav):
    """uma gravação, sem ninguém dizer a língua → (a língua em que soou, as palavras)"""
    lingua = lingua_ouvida(wav); return lingua, ouvir(wav, lingua)[1]


def lingua_ouvida(wav):
    """em que língua a fala soou: português ou espanhol; outra sai como a mais parecida das duas"""
    p = ouvidos()["asr"]; y, _ = librosa.load(wav, sr=16000); feicoes = p.feature_extractor(y, sampling_rate=16000, return_tensors="pt").input_features
    with torch.no_grad(): lg = p.model(feicoes, decoder_input_ids=torch.tensor([[p.model.config.decoder_start_token_id]], device=feicoes.device)).logits[0, -1].float()
    return max(("pt", "es"), key=lambda l: lg[p.tokenizer.convert_tokens_to_ids("<|%s|>" % l)].item())


def ouvir(wav, lingua="pt"):
    """→ (o som, as palavras, [(som, começo, fim)]); a hora de cada palavra fica em horas()"""
    o = ouvidos(); y, _ = librosa.load(wav, sr=16000)
    r = o["asr"](y.copy(), return_timestamps="word", generate_kwargs={"language": {"pt": "portuguese", "es": "spanish"}[lingua], "task": "transcribe"})
    _cache["ts"] = [(c["text"].strip(), c["timestamp"][0], c["timestamp"][1] or c["timestamp"][0] + 0.3) for c in r["chunks"]]
    seq = [(c, a * 0.02, b * 0.02) for som, a, b in tocados(y) for p in som.split() for c in _um_a_um(p)]
    return y, r["text"].strip(), [(c, a, seq[i + 1][1] if i + 1 < len(seq) and seq[i + 1][1] > a else b) for i, (c, a, b) in enumerate(seq)]        # o ouvido só marca o pico: um som vai até o começo do próximo


def horas(): return list(_cache.get("ts") or [])        # [(palavra, começo, fim)] da última escuta


def tocados(y):
    """os sons de uma gravação, na ordem → [(som, o passo em que começa, o passo em que acaba)], de 0,02 em 0,02 segundo"""
    o = ouvidos(); S, t = [], 0
    with torch.no_grad(): ids = o["m"](o["fe"](y, sampling_rate=16000, return_tensors="pt").input_values.to(next(o["m"].parameters()).device)).logits.argmax(-1)[0].tolist()
    for k, g in itertools.groupby(ids):
        n = len(list(g))
        if o["v"][k] not in ("<pad>", "<s>", "</s>", "<unk>"): S.append((o["v"][k], t, t + n))
        t += n
    return S


def _um_a_um(p): return [p] if p in ("tʃ", "dʒ") else [c for c in p if c not in "ː"] or [p]        # os ditongos do ouvido viram sons separados, como no esperado
