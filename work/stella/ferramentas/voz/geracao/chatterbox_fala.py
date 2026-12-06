"""FALA PELO CHATTERBOX MULTILÍNGUE (dono 06/12 15:00: "Chatterbox vamos testar"). Mesmo papel do clone do Qwen (desenho.py
com voz_fixa): a frase nova sai na voz e no jeito de um MODELO (um áudio aprovado de ouvido — o br1 com o timbre do Argus),
em várias tomadas, para a régua escolher. O que muda é só a ferramenta: o Qwen puxa o português para Portugal (dono 06/12
14:46: frases 2 e 3); o Chatterbox (Resemble AI, MIT, 23 línguas, roda no PC) é o candidato a acertar o Brasil.
Venv próprio no PC (plantão: VENVS), para não mexer no da régua nem no da troca de timbre.
Pedido: {"setor": "voz", "id": "...", "chatterbox": {"frase": "...", "lingua": "pt", "modelo": "br1-argus.wav",
         "tomadas": 3, "semente": 1, "exagero": 0.5, "cfg": 0.5}}   (o áudio-modelo fica na pasta do pedido)"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import cache   # modelo na RAM (motor quente)


def _modelo():
    import torch
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    return ChatterboxMultilingualTTS.from_pretrained(device='cuda' if torch.cuda.is_available() else 'cpu')


def roda(pedido, saida, base='.'):
    import torch, torchaudio as ta
    d = pedido['chatterbox']; os.makedirs(saida, exist_ok=True); t = time.time()
    res = {'setor': 'voz', 'chatterbox': d, 'falas': []}
    with cache.modelo('chatterbox-mtl', _modelo, troca=False) as m:
        for i in range(int(d.get('tomadas', 3))):
            arq = 'tomada-%02d.wav' % (i + 1); torch.manual_seed(int(d.get('semente', 1)) + i)
            try:
                w = m.generate(d['frase'], language_id=d.get('lingua', 'pt'), audio_prompt_path=os.path.join(base, d['modelo']),
                               exaggeration=float(d.get('exagero', 0.5)), cfg_weight=float(d.get('cfg', 0.5)))
                ta.save(os.path.join(saida, arq), w.cpu() if hasattr(w, 'cpu') else w, m.sr)
                res['falas'].append({'arquivo': arq, 'ok': True, 'problemas': []})
            except Exception as e:
                res['falas'].append({'arquivo': arq, 'ok': False, 'problemas': ['não gerou: %s: %s' % (type(e).__name__, e)]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
