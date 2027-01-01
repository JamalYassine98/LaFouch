"""O TIMBRE DE UM ROBÔ. PARADO: fica pronto para quando um robô novo ganhar voz.

    desenha   uma voz que ainda não existe, criada por uma descrição, que nunca cita pessoa real (Qwen3-TTS VoiceDesign) → uma opção por descrição
    tomadas   a voz escolhida fica fixa, e a frase é gravada várias vezes (o modelo Base)
    troca     a fala de uma pessoa, com o timbre do robô por cima (Chatterbox VC): os sons, o ritmo e a melodia ficam os dela. Foi assim que nasceu o áudio-modelo do Argus
Pedidos: {"desenho": {"frase", "lingua": "Portuguese", "vozes": {"nome": "descrição"}, "semente": 7}}
         {"desenho": {"frase", "lingua", "voz_fixa": {"audio": "x.wav", "texto": "o que ele diz"}, "tomadas": 8, "semente": 1}}
         {"troca": {"alvo": "timbre.wav", "fontes": ["a.wav", …]}}        (os áudios na pasta do pedido)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import cache, lugares
from pedido_de_voz import uma_a_uma


def pedido(p, saida, base):
    if p.get('troca'): return {'troca': p['troca'], 'falas': troca(p['troca'], saida, base)}
    d = p['desenho']; fixa = d.get('voz_fixa')
    with cache.modelo('qwen-base' if fixa else 'qwen-design', lambda: _qwen('Base' if fixa else 'VoiceDesign'), troca=False) as m: return {'desenho': d, 'falas': tomadas(m, d, saida, base) if fixa else desenha(m, d, saida)}


def _qwen(qual):
    import torch
    from qwen_tts import Qwen3TTSModel
    return Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-' + qual, device_map='cuda:0', dtype=torch.bfloat16, attn_implementation='sdpa')        # (flash-attn não há no Windows)


def desenha(m, d, saida):
    import soundfile as sf, torch
    torch.manual_seed(int(d.get('semente', 7))); arq = lambda x: 'voz-%s.wav' % x[0]

    def uma(x):
        wavs, sr = m.generate_voice_design(text=d['frase'], language=d.get('lingua', 'Portuguese'), instruct=x[1]); sf.write(os.path.join(saida, arq(x)), wavs[0], sr); return {'descricao': x[1]}
    return uma_a_uma(d['vozes'].items(), arq, uma, 'não gerou')


def tomadas(m, d, saida, base):
    import soundfile as sf, torch
    fixa = d['voz_fixa']; voz = m.create_voice_clone_prompt(ref_audio=os.path.join(base, fixa['audio']), ref_text=fixa['texto'], x_vector_only_mode=False); arq = lambda i: 'tomada-%02d.wav' % (i + 1)

    def uma(i):
        torch.manual_seed(int(d.get('semente', 1)) + i); wavs, sr = m.generate_voice_clone(text=d['frase'], language=d.get('lingua', 'Portuguese'), voice_clone_prompt=voz); sf.write(os.path.join(saida, arq(i)), wavs[0], sr)
    return uma_a_uma(range(int(d.get('tomadas', 8))), arq, uma, 'não gerou')


def troca(d, saida, base):
    import estudio, torch, torchaudio as ta
    from chatterbox.vc import ChatterboxVC
    vc = ChatterboxVC.from_pretrained('cuda' if torch.cuda.is_available() else 'cpu'); arq = lambda f: 'timbre-' + os.path.basename(f)

    def uma(f):
        w = vc.generate(os.path.join(base, f), target_voice_path=os.path.join(base, d['alvo'])); cam = os.path.join(saida, arq(f))
        ta.save(cam, w.cpu() if hasattr(w, 'cpu') else w, vc.sr); estudio.acabamento(cam); return {'fonte': f}
    return uma_a_uma(d['fontes'], arq, uma, 'não trocou')
