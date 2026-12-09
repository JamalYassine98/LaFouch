import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O DONO ESTÁ TRABALHANDO? (o estudo sozinho, cerebro-final §5, dono 08/12: "a sobra só quando o dono NÃO está trabalhando"). UM lugar só:
# cada vez que o dono escreve na casa — na MESA (o vigia vê toda mensagem dele, para quem for), no CHAT do app ou um botão da CENTRAL
# (a ponte) — quem viu chama falou(); o ciclo do cérebro pergunta ocupado(). A última mensagem guardada na memória da Stella (as falas com
# o Argus, de todos os lugares) também vale: o plantão que religou ainda sabe. Prova: work/stella/provas/prova_plantao.py (o ciclo).
import os, json, time, glob, datetime

JANELA = 30 * 60   # o dono escreveu nos últimos 30 min = está trabalhando (o estudo espera)


def _arq(CX): return os.path.join(CX, 'dono.json')


def falou(CX, onde):
    """o dono escreveu agora (onde: 'mesa' · 'chat' · 'central')."""
    try:
        os.makedirs(CX, exist_ok=True); json.dump({'em': time.time(), 'onde': onde}, open(_arq(CX), 'w', encoding='utf-8'))
    except Exception: pass   # nunca derruba quem atende o dono


def _da_memoria(CX):
    """a hora (epoch) da última fala do dono guardada na memória desta máquina (<caixa>/memoria/<robô>.jsonl), ou 0."""
    ult = ''
    for f in glob.glob(os.path.join(CX, 'memoria', '*.jsonl')):
        try:
            for l in open(f, encoding='utf-8'):
                if '"dono"' in l:
                    x = json.loads(l)
                    if x.get('de') == 'dono' and x.get('em', '') > ult: ult = x['em']
        except Exception: continue
    try: return datetime.datetime.fromisoformat(ult.replace('Z', '+00:00')).timestamp() if ult else 0.0
    except ValueError: return 0.0


def ultima(CX):
    """(epoch, onde) da última mensagem do dono na casa."""
    try: d = json.load(open(_arq(CX), encoding='utf-8')); m = (float(d.get('em') or 0), d.get('onde'))
    except Exception: m = (0.0, None)
    mem = _da_memoria(CX)
    return m if m[0] >= mem else (mem, 'memória')


def ocupado(CX, agora=None):
    return (agora or time.time()) - ultima(CX)[0] < JANELA
