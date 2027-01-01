"""OS MODELOS NA MEMÓRIA: cada modelo grande é carregado uma vez por programa, e fica na RAM. Durante o uso vai à placa de vídeo; ao terminar, volta: a placa fica livre
entre um pedido e outro. Num programa que roda uma vez só funciona igual.

    with cache.modelo('chatterbox-mtl', fabrica) as m: …        (fabrica() → o modelo, já na RAM)"""
import contextlib, time

_M = {}        # o nome → o modelo


def _rede(m):
    """a parte do modelo que se muda de lugar (alguns a guardam em .model), ou None"""
    for x in (m, getattr(m, 'model', None)):
        if x is not None and hasattr(x, 'to') and hasattr(x, 'parameters'): return x
    return None


def _move(m, para):
    r = _rede(m)
    if r is None: return False
    import torch; r.to(para)
    if r is not m and hasattr(m, 'device'):                  # quem embrulha a rede lembra onde ela está, para mandar a entrada ao mesmo lugar
        try: m.device = torch.device(para)
        except AttributeError: pass
    return True


@contextlib.contextmanager
def modelo(nome, fabrica, troca=True):
    """o modelo, aberto. troca=False: ele fica onde nasceu (o estúdio no processador; o Qwen na placa: mudar de lugar o deixava no processador)"""
    import torch
    gpu = 'cuda:0' if torch.cuda.is_available() else None
    if nome not in _M: t = time.time(); _M[nome] = fabrica(); print('cache: %s carregado na RAM em %.0f s' % (nome, time.time() - t), flush=True)
    m = _M[nome]; foi = troca and bool(gpu) and _move(m, gpu)
    try: yield m
    finally:
        if foi: _move(m, 'cpu'); torch.cuda.empty_cache()
