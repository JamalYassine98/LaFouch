"""A PAUSA DO PC: o que o escudinho, a Central e a fila combinam. Pausar e continuar só escrevem e apagam um arquivo na caixa; quem trabalha olha esse arquivo
entre um item e outro, termina o que está fazendo, e para. Continuar retoma de onde parou."""
import json, os, time
from fila import ESTADO

PAUSA = os.environ.get('ARGUS_PAUSA') or os.path.join(ESTADO, '..', 'pausa.json')   # no PC, mora na caixa


def pausado(setor=None, arq=None):
    """está pausado? so_conferir = só as conferências do app e do site esperam: a voz, o gesto, os estudos e o trabalho da cabeça seguem (dono 03 e 08/12)
    · arq = outra pausa, lida do mesmo jeito (a do estudo da lista: ciclo)"""
    arq = arq or PAUSA
    try: p = json.load(open(arq, encoding='utf-8-sig'))
    except Exception: return False
    if p.get('ate') and time.time() > p['ate']: os.remove(arq); return False            # "pausar por 1 hora" acabou
    return not (p.get('so_conferir') and setor in ('voz', 'gesto', 'estudo', 'trabalho'))


def pausa(horas=None):
    os.makedirs(os.path.dirname(os.path.abspath(PAUSA)), exist_ok=True)
    json.dump({'desde': time.time(), 'ate': time.time() + horas * 3600 if horas else None}, open(PAUSA, 'w'))


def continua():
    if os.path.exists(PAUSA): os.remove(PAUSA)
