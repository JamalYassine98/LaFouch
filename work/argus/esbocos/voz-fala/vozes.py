"""Passo 2 — vozes de teste (roda no PC do dono, grátis, tudo em casa).
1) Kokoro (Apache-2.0) cria uma voz-base de ~12 s para cada candidata (A/B).
   A Laulinet usa a voz atual da Mochi (refs/laulinet-pt.wav / -es.wav).
2) Chatterbox Multilingual (MIT) copia esse timbre e fala a frase em PT e em ES.
Saída: saida/vozes/<robo>-<cand>-<pt|es>.wav  (ouvir e escolher A ou B)
"""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(AQUI, "refs")
SAIDA = os.path.join(AQUI, "saida", "vozes")
os.makedirs(REFS, exist_ok=True)
os.makedirs(SAIDA, exist_ok=True)
F = json.load(open(os.path.join(AQUI, "frases.json"), encoding="utf-8"))
robos = [r for r in F if not r.startswith("_")]
so = sys.argv[1:]  # opcional: só alguns robôs
if so:
    robos = [r for r in robos if r in so]


def tom(src, dst, fator):
    """Muda o tom sem mudar a velocidade (fator < 1 = mais grave)."""
    if abs(fator - 1.0) < 1e-3:
        if src != dst:
            os.replace(src, dst)
        return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                    f"asetrate={int(24000*fator)},aresample=24000,atempo={1/fator:.4f}",
                    dst], check=True)
    os.remove(src)


# 1) vozes-base com Kokoro
from kokoro import KPipeline
pipes = {}
for r in robos:
    for c, cfg in F[r]["candidatas"].items():
        if cfg.get("mochi"):
            continue
        for lg in ("pt", "es"):
            dst = os.path.join(REFS, f"{r}-{c}-{lg}.wav")
            if os.path.exists(dst):
                continue
            voz = cfg["kokoro"]  # mesma voz-base nas duas línguas = mesmo timbre
            if lg not in pipes:
                pipes[lg] = KPipeline(lang_code="p" if lg == "pt" else "e", repo_id="hexgrad/Kokoro-82M")
            partes = [a for _, _, a in pipes[lg](F["_texto_referencia"][lg], voice=voz, speed=1.0)]
            tmp = dst + ".tmp.wav"
            sf.write(tmp, np.concatenate([np.asarray(p) for p in partes]), 24000)
            tom(tmp, dst, cfg["tom"])
            print("voz-base:", os.path.basename(dst))

# 2) frases com Chatterbox Multilingual
import torch
import torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
dev = "cuda" if torch.cuda.is_available() else "cpu"
print("placa de vídeo:", torch.cuda.get_device_name(0) if dev == "cuda" else "NÃO ACHOU (vai lento, no processador)")
m = ChatterboxMultilingualTTS.from_pretrained(device=dev)
for r in robos:
    for c, cfg in F[r]["candidatas"].items():
        for lg in ("pt", "es"):
            ref = os.path.join(REFS, f"laulinet-{lg}.wav" if cfg.get("mochi") else f"{r}-{c}-{lg}.wav")
            wav = m.generate(F[r][lg], language_id=lg, audio_prompt_path=ref, **F[r]["ritmo"])
            silencio = torch.zeros((wav.shape[0], int(m.sr * 0.35)))  # boca fecha no fim
            out = os.path.join(SAIDA, f"{r}-{c}-{lg}.wav")
            ta.save(out, torch.cat([wav.cpu(), silencio], dim=1), m.sr)
            print("pronto:", os.path.basename(out))
print("\nOUÇA a pasta saida\\vozes e diga ao Claude: semp A ou B, titan A ou B, lulinet A ou B.")
