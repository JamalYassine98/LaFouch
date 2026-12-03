"""DESENHO DE VOZ (dono 03/12 16:42): voz nova, que ainda não existe, criada por DESCRIÇÃO com o Qwen3-TTS VoiceDesign
(Apache 2.0, roda no PC do dono, grátis). Este passo só gera as opções para o dono ouvir e escolher o timbre do Argus;
depois o timbre escolhido recebe a fala travada em fonemas do Kokoro (fonemas.py). Descrição nunca cita pessoa real.
Pedido: {"setor": "voz", "id": "...", "desenho": {"frase": "...", "lingua": "Portuguese",
         "vozes": {"nome": "descrição", ...}, "semente": 7}}"""
import os, json, time

def roda(pedido, saida):
    import torch, soundfile as sf
    from qwen_tts import Qwen3TTSModel
    d = pedido['desenho']; os.makedirs(saida, exist_ok=True); t = time.time()
    torch.manual_seed(int(d.get('semente', 7)))
    m = Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign', device_map='cuda:0',
                                      dtype=torch.bfloat16, attn_implementation='sdpa')   # sem flash-attn (Windows)
    res = {'setor': 'voz', 'desenho': d, 'falas': []}
    for nome, desc in d['vozes'].items():
        arq = 'voz-%s.wav' % nome
        try:
            wavs, sr = m.generate_voice_design(text=d['frase'], language=d.get('lingua', 'Portuguese'), instruct=desc)
            sf.write(os.path.join(saida, arq), wavs[0], sr)
            res['falas'].append({'arquivo': arq, 'ok': True, 'problemas': [], 'descricao': desc})
        except Exception as e:
            res['falas'].append({'arquivo': arq, 'ok': False, 'problemas': ['não gerou: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
