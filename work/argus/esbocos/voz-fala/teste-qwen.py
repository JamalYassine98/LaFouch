import torch, soundfile as sf, time
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(2)
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cpu", dtype=torch.float32)
ref = "/mnt/user-data/uploads/Downloads/LaFouch-voz/refs2/semp-A-pt.wav"
reft = "Bom dia. Hoje o tempo está bonito, a loja abriu cedo e as novas armações chegaram. Vamos conferir tudo com calma, uma coisa de cada vez, para que nada fique de fora."
T = {"Portuguese": ("pt","Boa noite, senhor. Já preparei três ideias para a campanha do fim de semana. Quer que eu mostre a primeira?"),
     "Spanish": ("es","Buenas noches, señor. Ya preparé tres ideas para la campaña del fin de semana. ¿Quiere que le muestre la primera?")}
for lang,(lg,txt) in T.items():
    t=time.time()
    torch.manual_seed(7)
    w, sr = m.generate_voice_clone(text=txt, language=lang, ref_audio=ref, ref_text=reft)
    sf.write(f"semp-qwen-{lg}.wav", w[0], sr); print(lg, round(time.time()-t), "s", sr)
