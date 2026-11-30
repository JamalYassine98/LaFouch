"""Passo 2 — vozes de teste v2 (roda no PC do dono, grátis, tudo em casa).
1) Voz-base de cada candidata em refs2/ (Kokoro para Semp/Titan; voz da Mochi, com o tom
   ajustado, para Lulinet e Laulinet).
2) Chatterbox V3: PT com o modelo pt-br, ES com o modelo latino (es-mx-latam). As duas
   línguas copiam a MESMA voz-base (a do PT), para o timbre ficar igual; a Laulinet e a
   Lulinet usam a Mochi em espanhol no ES.
Saída: saida/vozes/<robo>-<cand>-<pt|es>.wav
"""
import gc, importlib, json, os, subprocess, sys
import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
if not os.path.exists(os.path.join(AQUI, "pk_pt")):
    import zipfile
    zipfile.ZipFile(os.path.join(AQUI, "pacotes.zip")).extractall(AQUI)
REFS, BASE = os.path.join(AQUI, "refs2"), os.path.join(AQUI, "refs")
SAIDA = os.path.join(AQUI, "saida", "vozes")
os.makedirs(REFS, exist_ok=True)
os.makedirs(SAIDA, exist_ok=True)
F = json.load(open(os.path.join(AQUI, "frases.json"), encoding="utf-8"))
robos = [r for r in F if not r.startswith("_")]
if sys.argv[1:]:
    robos = [r for r in robos if r in sys.argv[1:]]


def tom(src, dst, fator):
    af = "anull" if abs(fator - 1) < 1e-3 else f"asetrate={int(24000*fator)},aresample=24000,atempo={1/fator:.4f}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", "24000", "-af", af, dst], check=True)


def ref(r, c, lg):
    cfg = F[r]["candidatas"][c]
    if cfg.get("mochi"):
        dst = os.path.join(REFS, f"{r}-{c}-{lg}.wav")
        if not os.path.exists(dst):
            tom(os.path.join(BASE, f"laulinet-{lg}.wav"), dst, cfg["tom"])
        return dst
    dst = os.path.join(REFS, f"{r}-{c}-pt.wav")  # a do PT vale para as duas línguas
    if not os.path.exists(dst):
        from kokoro import KPipeline
        p = KPipeline(lang_code="p", repo_id="hexgrad/Kokoro-82M")
        partes = [np.asarray(a) for _, _, a in p(F["_texto_referencia"]["pt"], voice=cfg["kokoro"], speed=1.0)]
        tmp = dst + ".tmp.wav"
        sf.write(tmp, np.concatenate(partes), 24000)
        tom(tmp, dst, cfg["tom"])
        os.remove(tmp)
    return dst


import torch
import torchaudio as ta
dev = "cuda" if torch.cuda.is_available() else "cpu"
print("placa de vídeo:", torch.cuda.get_device_name(0) if dev == "cuda" else "NÃO ACHOU (vai lento)")
for lg, pk in (("pt", "pk_pt"), ("es", "pk_es")):
    refs = {(r, c): ref(r, c, lg) for r in robos for c in F[r]["candidatas"]}
    TTS = importlib.import_module(pk + ".chatterbox.src.chatterbox.tts").ChatterboxTTS
    m = TTS.from_pretrained(dev)
    print("modelo", lg, "carregado")
    for (r, c), rf in refs.items():
        torch.manual_seed(7)
        wav = m.generate(F[r][lg], language_id=lg, audio_prompt_path=rf, **F[r]["ritmo"])
        wav = torch.as_tensor(wav).reshape(1, -1).cpu()
        wav = torch.cat([wav, torch.zeros((1, int(m.sr * 0.35)))], dim=1)  # boca fecha no fim
        ta.save(os.path.join(SAIDA, f"{r}-{c}-{lg}.wav"), wav, m.sr)
        print("pronto:", f"{r}-{c}-{lg}.wav")
    del m
    gc.collect()
    torch.cuda.empty_cache()
print("\nOUÇA a pasta saida\\vozes e diga ao Claude: semp A ou B, titan A ou B, lulinet A ou B.")
