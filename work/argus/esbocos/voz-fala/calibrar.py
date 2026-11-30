import sys, json, re
sys.path.insert(0, "/home/claude/lafouch/work/argus/esbocos/voz-fala")
import regua; regua.MODO["calib"]=True
from kokoro import KPipeline
p = KPipeline(lang_code="p", repo_id="hexgrad/Kokoro-82M")
info = json.load(open("/mnt/user-data/outputs/semp-teste/humanas/info.json"))
casos = [(f"/mnt/user-data/outputs/semp-teste/humanas/{k}-pt.wav", v["texto"]) for k, v in info.items()]
mochi = "/home/claude/lafouch/work/argus/esbocos/voz-fala/refs/laulinet-pt.wav"
y, txt, _ = regua.ouvir(mochi)
casos.append((mochi, txt))
tot = {"palavras": 0, "som_erro": 0, "forte_med": 0, "forte_erro": 0}
for wav, texto in casos:
    ps, _ = p.g2p(texto)
    _, rel = regua.medir(wav, ps, texto=texto)
    for r in rel:
        tot["palavras"] += 1
        tot["som_erro"] += r["nota"] < 0.75
        if r["forte_ok"] is not None:
            tot["forte_med"] += 1; tot["forte_erro"] += r["forte_ok"] is False
    print(wav.split("/")[-1], "ok")
print(tot, "falso alarme sílaba forte:", round(100*tot["forte_erro"]/max(1,tot["forte_med"])), "%",
      "falso alarme som:", round(100*tot["som_erro"]/tot["palavras"]), "%")
