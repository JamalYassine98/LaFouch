import torch, torchaudio as ta
import perth
if perth.PerthImplicitWatermarker is None: perth.PerthImplicitWatermarker = perth.DummyWatermarker
from chatterbox.vc import ChatterboxVC
torch.set_num_threads(2)
vc = ChatterboxVC.from_pretrained("cpu")
alvo = "/mnt/user-data/uploads/Downloads/LaFouch-voz/refs2/semp-A-pt.wav"
for v in ("voz1","voz2"):
    w = vc.generate(f"/tmp/fonte-{v}.wav", target_voice_path=alvo)
    ta.save(f"/mnt/user-data/outputs/semp-teste/semp-timbre-original-sotaque-{v}.wav", w, vc.sr); print(v,"ok")
