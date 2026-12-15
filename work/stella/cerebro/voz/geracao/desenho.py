"""DESENHO DE VOZ (dono 03/12 16:42): voz nova, que ainda não existe, criada por DESCRIÇÃO com o Qwen3-TTS VoiceDesign
(Apache 2.0, roda no PC do dono, grátis). Este passo só gera as opções para o dono ouvir e escolher o timbre do Argus;
depois o timbre escolhido recebe a fala travada em fonemas do Kokoro (fonemas.py). Descrição nunca cita pessoa real.
Pedido: {"setor": "voz", "id": "...", "desenho": {"frase": "...", "lingua": "Portuguese",
         "vozes": {"nome": "descrição", ...}, "semente": 7}}
TOMADAS (dono 03/12 16:57, "o Guardião está bom"): a voz escolhida fica FIXA — o áudio dela vira a referência do modelo Base
(desenhar → clonar, o caminho do próprio Qwen3-TTS) — e a frase é gravada em várias tomadas, mesma voz, para o Intelecto escolher a
melhor. Pedido: {"desenho": {"frase": "...", "voz_fixa": {"audio": "voz-1-guardiao.wav", "texto": "frase do áudio"},
         "tomadas": 8, "semente": 1}}  (o áudio fica na pasta do pedido)"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import cache   # modelos na RAM (motor quente)

def _qwen(qual):
    """o Qwen3-TTS carregado UMA vez, direto na placa, e mantido lá pelo motor (a troca RAM↔placa do embrulho do Qwen deixou a
    geração na CPU: 32 min por pedido, 04/12 12:48 — fica na placa até a troca ser provada)"""
    import torch
    from qwen_tts import Qwen3TTSModel
    return Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-' + qual, device_map='cuda:0',
                                         dtype=torch.bfloat16, attn_implementation='sdpa')   # sem flash-attn (Windows)

def roda(pedido, saida, base='.'):
    d = pedido['desenho']; os.makedirs(saida, exist_ok=True); t = time.time()
    if d.get('voz_fixa'):
        with cache.modelo('qwen-base', lambda: _qwen('Base'), troca=False) as m: return tomadas(m, d, saida, base, t)
    with cache.modelo('qwen-design', lambda: _qwen('VoiceDesign'), troca=False) as m: return desenha(m, d, saida, t)


def desenha(m, d, saida, t):
    import torch, soundfile as sf
    torch.manual_seed(int(d.get('semente', 7)))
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


def tomadas(m, d, saida, base, t):
    import torch, soundfile as sf
    vf = d['voz_fixa']
    voz = m.create_voice_clone_prompt(ref_audio=os.path.join(base, vf['audio']), ref_text=vf['texto'], x_vector_only_mode=False)
    res = {'setor': 'voz', 'desenho': d, 'falas': []}
    for i in range(int(d.get('tomadas', 8))):
        arq = 'tomada-%02d.wav' % (i + 1); torch.manual_seed(int(d.get('semente', 1)) + i)
        try:
            wavs, sr = m.generate_voice_clone(text=d['frase'], language=d.get('lingua', 'Portuguese'), voice_clone_prompt=voz)
            sf.write(os.path.join(saida, arq), wavs[0], sr)
            res['falas'].append({'arquivo': arq, 'ok': True, 'problemas': []})
        except Exception as e:
            res['falas'].append({'arquivo': arq, 'ok': False, 'problemas': ['não gerou: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
