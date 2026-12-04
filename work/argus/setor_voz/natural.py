"""SOA HUMANO? (dono 03/12 21:27–21:30, aprovado): a nota de NATURALIDADE de cada fala, de 1 (robô) a 5 (humano), pelo UTMOS — um
"ouvinte" treinado com dezenas de milhares de notas que PESSOAS deram para vozes (UTokyo-SaruLab, licença MIT; aqui pela reimplementação
SpeechMOS, MIT, torch.hub 'utmos22_strong'). Roda no PC, grátis. Só entra na régua se ordenar as falas como o dono ordenou de ouvido
(es-5 mais natural que o es-8; as vozes paraguaias reais no topo).
Pedido: {"setor": "voz", "id": "...", "natural": {"audios": ["a.wav", "b.mp3", ...]}}"""
import os, json, time

_M = {}
def nota(arq):
    import torch, librosa
    if 'm' not in _M: _M['m'] = torch.hub.load('tarepan/SpeechMOS:v1.2.0', 'utmos22_strong', trust_repo=True).eval()
    y, sr = librosa.load(arq, sr=16000, mono=True)
    with torch.no_grad(): return round(float(_M['m'](torch.from_numpy(y).unsqueeze(0), sr).mean()), 2)


def roda(pedido, saida, base='.'):
    os.makedirs(saida, exist_ok=True); t = time.time(); res = {'setor': 'voz', 'notas': {}, 'falas': []}
    for a in pedido['natural']['audios']:
        try: n = nota(os.path.join(base, a)); res['notas'][a] = n; res['falas'].append({'arquivo': a, 'ok': True, 'problemas': [], 'natural': n})
        except Exception as e: res['falas'].append({'arquivo': a, 'ok': False, 'problemas': ['não mediu: %s: %s' % (type(e).__name__, str(e)[:120])]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
