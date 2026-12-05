"""Passo 3 — boca falando (MuseTalk 1.5, código MIT; roda no PC, ~4 GB da placa).
Usa o vídeo "parado" de cada robô (ida e volta, sem emenda) + a voz escolhida.
Uso: python fala.py            (todas as candidatas A)
     python fala.py semp=B titan=A
Saída: saida\\fala\\<robo>-<pt|es>.mp4
"""
import glob, json, os, shutil, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
MT = os.path.join(AQUI, "MuseTalk")
F = json.load(open(os.path.join(AQUI, "frases.json"), encoding="utf-8"))
escolha = {r: "A" for r in F if not r.startswith("_")}
for a in sys.argv[1:]:
    r, c = a.split("=")
    escolha[r] = c.upper()

ff = shutil.which("ffmpeg")
if not ff:
    sys.exit("ffmpeg não encontrado — rode 1-instalar.bat de novo")
saida = os.path.join(AQUI, "saida", "fala")
tmp = os.path.join(AQUI, "saida", "fala-tmp")
os.makedirs(saida, exist_ok=True)

linhas = []
n = 0
pares = []
for r, c in escolha.items():
    for lg in ("pt", "es"):
        aud = os.path.join(AQUI, "saida", "vozes", f"{r}-{c}-{lg}.wav")
        if not os.path.exists(aud):
            print("falta a voz", aud, "— rode 2-vozes.bat antes")
            continue
        vid = os.path.join(AQUI, "videos", f"{r}.mp4")
        linhas += [f"task_{n}:", f'  video_path: "{vid.replace(os.sep, "/")}"',
                   f'  audio_path: "{aud.replace(os.sep, "/")}"', "  bbox_shift: 0"]
        pares.append((n, r, lg))
        n += 1
cfg = os.path.join(AQUI, "saida", "fala.yaml")
open(cfg, "w", encoding="utf-8").write("\n".join(linhas) + "\n")

subprocess.run([sys.executable, "-m", "scripts.inference",
                "--inference_config", cfg, "--result_dir", tmp,
                "--unet_model_path", "models/musetalkV15/unet.pth",
                "--unet_config", "models/musetalkV15/musetalk.json",
                "--version", "v15", "--use_float16", "--fps", "24", "--ffmpeg_path", os.path.dirname(ff)],
               cwd=MT, check=True)

# junta: o MuseTalk dá nomes "<video>_<audio>.mp4"
for _, r, lg in pares:
    achou = [p for p in glob.glob(os.path.join(tmp, "**", "*.mp4"), recursive=True)
             if os.path.basename(p).startswith(r) and f"-{lg}" in os.path.basename(p)]
    if achou:
        shutil.copy(achou[0], os.path.join(saida, f"{r}-{lg}.mp4"))
        print("pronto:", f"{r}-{lg}.mp4")
    else:
        print("NÃO saiu:", r, lg)
print("\nAbra saida\\fala e veja se a boca acompanha a voz.")
