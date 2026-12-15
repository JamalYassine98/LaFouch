"""SOA HUMANO? (dono 03/12 21:27–21:30, aprovado): a nota de NATURALIDADE de cada fala, de 1 (robô) a 5 (humano), pelo UTMOS — um
"ouvinte" treinado com dezenas de milhares de notas que PESSOAS deram para vozes (UTokyo-SaruLab, licença MIT; aqui pela reimplementação
SpeechMOS, MIT, torch.hub 'utmos22_strong'). Roda no PC, grátis. Só entra no Intelecto se ordenar as falas como o dono ordenou de ouvido
(es-5 mais natural que o es-8; as vozes paraguaias reais no topo).
Pedido: {"setor": "voz", "id": "...", "natural": {"audios": ["a.wav", "b.mp3", ...], "pedacos": true}}  (pedacos: também o pior pedaço)"""
import os, json, time
import numpy as np

_M = {}
def nota(arq):
    import torch, librosa
    if 'm' not in _M: _M['m'] = torch.hub.load('tarepan/SpeechMOS:v1.2.0', 'utmos22_strong', trust_repo=True).eval()
    y, sr = librosa.load(arq, sr=16000, mono=True)
    with torch.no_grad(): return round(float(_M['m'](torch.from_numpy(y).unsqueeze(0), sr).mean()), 2)


# NATURALIDADE POR PEDAÇO (dono 03/12 22:03, "sim"): a nota da frase inteira é uma MÉDIA — um pedaço robótico (o "esfuerzo" rangido
# da escolhe-3 A) se esconde nela. O mesmo ouvinte (UTMOS) ouve a fala em pedaços curtos sobrepostos, do começo ao fim da voz (o último
# pedaço termina onde a voz termina); o Intelecto olha o PIOR pedaço. Uma lógica só para qualquer frase e qualquer defeito (rangido, chiado,
# corte) — não é regra de um lugar. O mínimo do pior pedaço sai de vozes humanas limpas (regua/confere.py NATURAL_PEDACO_MIN), não do ouvido.
JANELA, PASSO = 1.0, 0.25   # s
def pedacos(arq):
    import torch, librosa
    if 'm' not in _M: _M['m'] = torch.hub.load('tarepan/SpeechMOS:v1.2.0', 'utmos22_strong', trust_repo=True).eval()
    y, sr = librosa.load(arq, sr=16000, mono=True)
    _, (a, b) = librosa.effects.trim(y, top_db=35)            # onde a voz começa e termina
    n, p = int(JANELA * sr), int(PASSO * sr)
    if b - a <= n: inis = [max(0, min(a, len(y) - n))]
    else:
        inis = list(range(a, b - n, p)); inis.append(b - n)       # o último pedaço acaba no fim da voz
    pc = [y[i:i + n] for i in inis]; pc = [np.pad(x, (0, n - len(x))) for x in pc]
    with torch.no_grad(): ns = _M['m'](torch.from_numpy(np.stack(pc)), sr).view(-1).tolist()
    return [{'de': round(i / sr, 2), 'ate': round((i + n) / sr, 2), 'nota': round(v, 2)} for i, v in zip(inis, ns)]


def roda(pedido, saida, base='.'):
    os.makedirs(saida, exist_ok=True); t = time.time(); res = {'setor': 'voz', 'notas': {}, 'falas': []}
    for a in pedido['natural']['audios']:
        try:
            f = os.path.join(base, a); n = nota(f); res['notas'][a] = n; fl = {'arquivo': a, 'ok': True, 'problemas': [], 'natural': n}
            if pedido['natural'].get('pedacos'): fl['pedacos'] = pedacos(f); fl['pior'] = min(x['nota'] for x in fl['pedacos'])
            res['falas'].append(fl)
        except Exception as e: res['falas'].append({'arquivo': a, 'ok': False, 'problemas': ['não mediu: %s: %s' % (type(e).__name__, str(e)[:120])]})
    res['selo'] = False; res['estado'] = 'TESTE'; res['minutos'] = round((time.time() - t) / 60, 1)
    json.dump(res, open(os.path.join(saida, 'resultado.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return res
