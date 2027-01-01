"""SOA HUMANO? Uma nota de 1 (robô) a 5 (gente), de um ouvinte treinado com dezenas de milhares de notas que pessoas deram a vozes (o UTMOS). A nota da fala inteira é uma média, e esconde um pedaço
ruim: ele também ouve aos pedaços, e diz qual é o pior.
Pedido: {"natural": {"audios": ["a.wav", …], "pedacos": true}}"""
import os
import numpy as np

MINIMO = 4.0                        # abaixo disto soa robótico, ou sujo: o corte que separa as falas como o dono separou de ouvido
JANELA, PASSO = 1.0, 0.25           # segundos: cada pedaço, e de quanto em quanto
_M = {}


def _ouvinte():
    import torch
    if 'm' not in _M: _M['m'] = torch.hub.load('tarepan/SpeechMOS:v1.2.0', 'utmos22_strong', trust_repo=True).eval()
    return _M['m']


def nota(arq):
    import librosa, torch
    m = _ouvinte(); y, sr = librosa.load(arq, sr=16000, mono=True)
    with torch.no_grad(): return round(float(m(torch.from_numpy(y).unsqueeze(0), sr).mean()), 2)


def pedacos(arq):
    """→ [{de, ate, nota}] em pedaços que se sobrepõem, do começo ao fim da voz (o último acaba onde ela acaba)"""
    import librosa, torch
    m = _ouvinte(); y, sr = librosa.load(arq, sr=16000, mono=True); _, (a, b) = librosa.effects.trim(y, top_db=35); n = int(JANELA * sr)
    inis = [max(0, min(a, len(y) - n))] if b - a <= n else list(range(a, b - n, int(PASSO * sr))) + [b - n]
    with torch.no_grad(): notas = m(torch.from_numpy(np.stack([np.pad(y[i:i + n], (0, n - len(y[i:i + n]))) for i in inis])), sr).view(-1).tolist()
    return [{'de': round(i / sr, 2), 'ate': round((i + n) / sr, 2), 'nota': round(v, 2)} for i, v in zip(inis, notas)]


def julga(r, arq):
    """O JUIZ escreve na ficha da fala (r): a nota reprova; o pior pedaço só se mostra"""
    r['natural'] = nota(arq)
    if r['natural'] < MINIMO: r['problemas'].append('soa robótico/sujo: naturalidade %.2f (mínimo %.2f)' % (r['natural'], MINIMO))
    r['pior_pedaco'] = min(pedacos(arq), key=lambda x: x['nota'])


def pedido(p, saida, base):
    from pedido_de_voz import uma_a_uma
    d, notas = p['natural'], {}

    def uma(a):
        f = os.path.join(base, a); notas[a] = nota(f)
        if not d.get('pedacos'): return {'natural': notas[a]}
        P = pedacos(f); return {'natural': notas[a], 'pedacos': P, 'pior': min(x['nota'] for x in P)}
    return {'notas': notas, 'falas': uma_a_uma(d['audios'], str, uma, 'não mediu', 120)}
