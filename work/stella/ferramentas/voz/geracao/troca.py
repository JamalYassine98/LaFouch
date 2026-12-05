"""TROCA DE TIMBRE (dono 03/12 17:57: "a tomada 1 está muito boa mas soa como português de Portugal"): o Qwen acerta o timbre do
Guardião, mas lê o texto com sotaque e melodia de Portugal. Aqui a FALA vem de quem já fala o português do Brasil certo (o Kokoro com os
fonemas travados, ou uma fala aprovada da Mochi como régua) e o Chatterbox VC (MIT, roda no PC) troca SÓ o timbre para o do Guardião —
os fonemas, o ritmo e a melodia ficam os da fonte.
Pedido: {"setor": "voz", "id": "...", "troca": {"alvo": "guardiao.wav", "fontes": ["mochi.wav", "kokoro.wav"]}} (arquivos na pasta do pedido)"""
import os, json, time

def roda(pedido, saida, base='.'):
    import torch, torchaudio as ta
    from chatterbox.vc import ChatterboxVC
    d = pedido['troca']; os.makedirs(saida, exist_ok=True); t = time.time()
    vc = ChatterboxVC.from_pretrained('cuda' if torch.cuda.is_available() else 'cpu')
    res = {'setor': 'voz', 'troca': d, 'falas': []}
    for f in d['fontes']:
        arq = 'timbre-' + os.path.basename(f)
        try:
            w = vc.generate(os.path.join(base, f), target_voice_path=os.path.join(base, d['alvo']))
            ta.save(os.path.join(saida, arq), w.cpu() if hasattr(w, 'cpu') else w, vc.sr)
            import prosodia; prosodia.acabamento(os.path.join(saida, arq))   # as pontas, o volume e o pico do perfil (sem estouro)
            res['falas'].append({'arquivo': arq, 'ok': True, 'problemas': [], 'fonte': f})
        except Exception as e:
            res['falas'].append({'arquivo': arq, 'ok': False, 'problemas': ['não trocou: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
