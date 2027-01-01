# ARGUS NOVO · Fase A4 (aprovada 02/12 00:59): a ESCOLHA INTELIGENTE do que conferir primeiro e do que a rápida confere.
#   · completa: TUDO, mas as telas que mais quebraram nas últimas rodadas vão NA FRENTE — a falha aparece nos primeiros minutos.
#   · rápida: no app, o mapa diz as telas que o código alcança (setor_app/mapa_do_app.py). Onde não há mapa (o site): as telas que o
#     comparador achou diferentes + as que mais quebraram + 3 que giram por dia (todas passam em ~9 dias).
import os, re, json, time
from fila import ESTADO
def _hist(setor): return os.path.join(ESTADO, '..', 'historico-%s.json' % setor)
def _le(setor):
    try: return json.load(open(_hist(setor)))
    except Exception: return {}
def ordena(setor, telas):
    """As telas com mais quebras recentes primeiro (empate: a ordem de sempre)."""
    h = _le(setor); return sorted(telas, key=lambda pl: -h.get(pl['id'], 0))
def rapida(setor, telas, difs):
    h = _le(setor); dia = int(time.time() // 86400)
    giro = [pl for k, pl in enumerate(telas) if (k - dia * 3) % len(telas) < 3] if telas else []
    quer = {i for i, _ in difs} | {i for i, n in h.items() if n > 0}
    return [pl for pl in telas if pl['id'] in quer] + [pl for pl in giro if pl['id'] not in quer]
def anota(setor, commit, telas, difs):
    """Guarda quantas vezes cada tela quebrou (vai diminuindo: uma tela que passou 3 rodadas seguidas sai da frente)."""
    h = _le(setor); ruins = {i for i, _ in difs}
    for pl in telas: h[pl['id']] = (h.get(pl['id'], 0) + 1) if pl['id'] in ruins else max(0, h.get(pl['id'], 0) - 1)
    os.makedirs(os.path.dirname(os.path.abspath(_hist(setor))), exist_ok=True); json.dump(h, open(_hist(setor), 'w'))


def telas_do_pedido(item, fila_dir=None):
    """a linha 'Telas: A, B' do item da Fila (docs/status/fila/<item>.md); [] se não disser."""
    import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
    d = fila_dir or os.path.join(casa.raiz(), 'docs', 'status', 'fila')
    try: t = open(os.path.join(d, item + '.md'), encoding='utf-8').read()
    except OSError: return []
    m = re.search(r'^\s*telas\s*:\s*(.+)$', t, re.I | re.M)
    return [x.strip() for x in re.split(r'[,;·]', m.group(1)) if x.strip()] if m else []

