# ARGUS NOVO · Fase A5: o que o PLANTÃO (work/stella/central/) e a fila combinam. O ícone ao lado do relógio do Windows (Pausar ·
# Pausar por 1 hora · Continuar) só escreve/apaga o arquivo de pausa; a fila (motor/fila.py) olha esse arquivo entre um item e outro:
# o olho termina o item que está fazendo e para — continuar retoma de onde parou (nada se perde).
import os, json, time
from fila import ESTADO
PAUSA = os.environ.get('ARGUS_PAUSA') or os.path.join(ESTADO, '..', 'pausa.json')   # no PC: a pausa mora na caixa (o ícone escreve lá)
def pausado(setor=None, arq=None):
    """A pausa da caixa. so_conferir (dono 03/12 15:36: conferências depois, a placa do PC para os gestos e as vozes) = só as
    conferências (app/site) esperam; os pedidos de voz e de gesto seguem — e as provas da Stella (dono 05/12 07:49: leves,
    sem placa, e o teste no PC não pode ficar preso na pausa) — e os ESTUDOS das sessões (dono 08/12: a placa de forma livre)."""
    arq = arq or PAUSA   # arq = outra pausa, lida do mesmo jeito (a do Estuda sozinho: central/plantao.py)
    try: p = json.load(open(arq, encoding='utf-8-sig'))
    except Exception: return False
    if p.get('ate') and time.time() > p['ate']: os.remove(arq); return False   # "Pausar por 1 hora" acabou
    if p.get('so_conferir') and setor in ('voz', 'gesto', 'stella', 'estudo', 'trabalho'): return False   # o trabalho das sessões não usa a placa
    return True
def pausa(horas=None):
    os.makedirs(os.path.dirname(os.path.abspath(PAUSA)), exist_ok=True)
    json.dump({'desde': time.time(), 'ate': time.time() + horas * 3600 if horas else None}, open(PAUSA, 'w'))
def continua():
    if os.path.exists(PAUSA): os.remove(PAUSA)
