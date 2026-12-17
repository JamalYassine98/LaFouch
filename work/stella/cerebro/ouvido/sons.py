"""O OUVIDO ESCUTA (o circuito, dono 16/12 20:29–21:22: "um que entende o que escutou"): o áudio vira PALAVRAS (Whisper, com a hora de cada
uma), SONS (wav2vec2 fonético, com a hora de cada um) e a LÍNGUA em que soou. Só escuta: comparar o que ouviu com o que a voz devia dizer é
da VOZ (cerebro/voz/conferencia/dito.py); julgar como soou é do INTELECTO (cerebro/intelecto/voz). TRACO 30/11 (era a "régua da voz, parte 1").
Os "ouvidos" (Whisper e wav2vec2 fonético) são IA."""
import json, itertools, contextlib
import librosa, torch
from transformers import pipeline, Wav2Vec2ForCTC, Wav2Vec2FeatureExtractor
from huggingface_hub import hf_hub_download

FON = "facebook/wav2vec2-xlsr-53-espeak-cv-ft"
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
    em vez de um segundo ouvir ao lado). Sem placa, não muda nada. A prova antes × depois: escola/voz/estudos/ouvir_placa.py."""
    import cache
    o = ouvidos()
    with cache.modelo('ouvido-palavras', lambda: o["asr"]), cache.modelo('ouvido-sons', lambda: o["m"]): yield o


def lingua_das_feicoes(modelo, feicoes):
    """a língua em que a fala SOOU (pt × es) e a FOLGA entre as duas, sem ninguém dizer — a conta num lugar só."""
    tok = ouvidos()["asr"].tokenizer
    with torch.no_grad():
        lg = modelo(feicoes, decoder_input_ids=torch.tensor([[modelo.config.decoder_start_token_id]], device=feicoes.device)).logits[0, -1].float()
    nota = {l: lg[tok.convert_tokens_to_ids("<|%s|>" % l)].item() for l in ("pt", "es")}
    return max(nota, key=nota.get), abs(nota["pt"] - nota["es"])


def lingua_ouvida(wav):
    """em que língua a fala gerada SOOU, para o estúdio conferir (medido: 120/120 nos professores, 10/12; 27/27 nas falas do Argus,
    11/12 — o espanhol lido como português soa português)."""
    p = ouvidos()["asr"]; y, _ = librosa.load(wav, sr=16000)
    return lingua_das_feicoes(p.model, p.feature_extractor(y, sampling_rate=16000, return_tensors="pt").input_features)[0]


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
