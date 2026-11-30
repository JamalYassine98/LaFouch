"""Passo 2 — vozes de teste v2 (roda no PC do dono, grátis, tudo em casa).
1) Voz-base de cada candidata em refs2/ (Kokoro para Semp/Titan; voz da Mochi, com o tom
   ajustado, para Lulinet e Laulinet).
2) Chatterbox V3: PT com o modelo pt-br, ES com o modelo latino (es-mx-latam). As duas
   línguas copiam a MESMA voz-base (a do PT), para o timbre ficar igual; a Laulinet e a
   Lulinet usam a Mochi em espanhol no ES.
3) Conferência: o Whisper (grátis, no PC) escuta cada áudio e compara com o texto.
   Errou palavra? refaz só aquele (até 3 vezes) e guarda o melhor. O que passou vai para o
   banco (saida/banco.json) e nunca é gerado de novo. Relatório: saida/conferencia.txt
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
DIC = json.load(open(os.path.join(AQUI, "dicionario.json"), encoding="utf-8"))
BANCO_F = os.path.join(AQUI, "saida", "banco.json")
banco = json.load(open(BANCO_F, encoding="utf-8")) if os.path.exists(BANCO_F) else {}
rel = []
import hashlib, unicodedata, re, difflib
from transformers import pipeline


def falado(t, lg):
    for k, v in DIC[lg].items():
        t = t.replace(k, v)
    return t


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(ch for ch in t if unicodedata.category(ch) != "Mn")
    t = t.replace("ou", "u").replace("ph", "f")  # grafias que soam igual
    return re.sub(r"[^a-z0-9]", "", t)


ouvido = pipeline("automatic-speech-recognition", model="openai/whisper-small",
                  device=0 if dev == "cuda" else -1,
                  torch_dtype=torch.float16 if dev == "cuda" else torch.float32)
LINGUA = {"pt": "portuguese", "es": "spanish"}

for lg, pk in (("pt", "pk_pt"), ("es", "pk_es")):
    refs = {(r, c): ref(r, c, lg) for r in robos for c in F[r]["candidatas"]}
    m = None
    for (r, c), rf in refs.items():
        texto = falado(F[r][lg], lg)
        chave = hashlib.sha1(json.dumps([r, c, lg, texto, F[r]["ritmo"], F[r]["candidatas"][c]], sort_keys=True).encode()).hexdigest()[:12]
        out = os.path.join(SAIDA, f"{r}-{c}-{lg}.wav")
        if banco.get(chave, {}).get("ok") and os.path.exists(out):
            print("já no banco:", os.path.basename(out))
            continue
        if m is None:
            TTS = importlib.import_module(pk + ".chatterbox.src.chatterbox.tts").ChatterboxTTS
            m = TTS.from_pretrained(dev)
            print("modelo", lg, "carregado")
        melhor = None
        for tentativa, semente in enumerate((7, 21, 42), 1):
            torch.manual_seed(semente)
            wav = m.generate(texto, language_id=lg, audio_prompt_path=rf, **F[r]["ritmo"])
            wav = torch.as_tensor(wav).reshape(1, -1).cpu()
            wav = torch.cat([wav, torch.zeros((1, int(m.sr * 0.35)))], dim=1)  # boca fecha no fim
            tmp = out + f".t{tentativa}.wav"
            ta.save(tmp, wav, m.sr)
            ouviu = ouvido(tmp, generate_kwargs={"language": LINGUA[lg], "task": "transcribe"})["text"].strip()
            nota = difflib.SequenceMatcher(None, norm(texto), norm(ouviu)).ratio()
            print(f"  {r}-{c}-{lg} tentativa {tentativa}: {nota:.0%} — ouviu: {ouviu}")
            if melhor is None or nota > melhor[0]:
                if melhor:
                    os.remove(melhor[1])
                melhor = (nota, tmp, ouviu, tentativa)
            else:
                os.remove(tmp)
            if nota >= 0.93:
                break
        os.replace(melhor[1], out)
        ok = melhor[0] >= 0.93
        banco[chave] = {"arquivo": os.path.basename(out), "ok": ok, "nota": round(melhor[0], 3), "ouviu": melhor[2]}
        rel.append(f"{'OK ' if ok else 'REVER'} {os.path.basename(out):22s} {melhor[0]:.0%} em {melhor[3]} tentativa(s) — ouviu: {melhor[2]}")
        print("pronto:" if ok else "REVER:", os.path.basename(out))
        json.dump(banco, open(BANCO_F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if m is not None:
        del m
        gc.collect()
        torch.cuda.empty_cache()
open(os.path.join(AQUI, "saida", "conferencia.txt"), "w", encoding="utf-8").write("\n".join(rel) + "\n")
print("\n".join(rel))
print("\nOUÇA a pasta saida\\vozes e diga ao Claude: semp A ou B, titan A ou B, lulinet A ou B.")
