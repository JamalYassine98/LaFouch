"""MODELOS NA RAM (motor quente, dono 04/12 02:24–02:26: "pq não usam processador e memória RAM?", PC com 64 GB).
Um lugar só para todo modelo grande da ferramenta: carregado UMA vez por processo e guardado na RAM; durante o uso vai à
placa de vídeo (1–2 s) e, ao terminar o pedido, volta à RAM — a placa fica livre para o dono entre os pedidos.
Num processo de uma vez só (o caminho antigo) funciona igual: carrega, usa e o processo acaba.
Uso:  with cache.modelo('qwen-base', fabrica) as m: ...   (fabrica() devolve o modelo já na RAM)"""
import contextlib, time
_M = {}   # nome -> modelo (na RAM entre os pedidos)

def _rede(m):
    """a parte torch do modelo (o Qwen3TTSModel embrulha a rede em .model); None se não dá para mover"""
    for x in (m, getattr(m, 'model', None)):
        if x is not None and hasattr(x, 'to') and hasattr(x, 'parameters'): return x
    return None

def _move(m, para):
    r = _rede(m)
    if r is None: return False
    import torch
    r.to(para)
    if r is not m and hasattr(m, 'device'):   # o embrulho lembra onde a rede está, para mandar a entrada ao mesmo lugar
        try: m.device = torch.device(para)
        except AttributeError: pass
    return True

@contextlib.contextmanager
def modelo(nome, fabrica, troca=True):
    """troca=False: o modelo já nasce na placa e fica lá (o Qwen: a troca RAM↔placa dele não pegou — medido 04/12, 32 min na CPU)"""
    import torch
    gpu = 'cuda:0' if torch.cuda.is_available() else None
    if nome not in _M: t = time.time(); _M[nome] = fabrica(); print('cache: %s carregado na RAM em %.0f s' % (nome, time.time() - t), flush=True)
    m = _M[nome]; foi = troca and bool(gpu) and _move(m, gpu)
    try: yield m
    finally:
        if foi: _move(m, 'cpu'); torch.cuda.empty_cache()

def carregados(): return sorted(_M)
