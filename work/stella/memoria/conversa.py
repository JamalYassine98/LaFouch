import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path[:0] = [casa.memoria(), casa.cerebro()]   # a memória mora em memoria/ (12/12, a casa arrumada); o cérebro ao lado
# A MEMÓRIA DA STELLA (dono 07/12 04:45: "se lembre da Stella, o cérebro é dela, o Argus é só um pedaço"; 04:21: "é um Argus só").
# Cada conversa do dono com um robô fica AQUI, no cérebro da Stella — não no código do robô nem num lugar: o que o dono disse ao Argus
# na Reunião ele sabe no escritório, e o contrário. Uma linha por fala {em, robo, lugar, de, texto}. MORA NA NUVEM (stellaMemoria/<robô>,
# guarda.py; dono 07/12 04:47); a máquina onde ela está guarda a cópia em <central>/memoria. A prova troca a PASTA por uma de mentira. Prova: work/stella/provas/prova_plantao.py (21) e prova_argus_obedece.py.
import json, os

PASTA = None
LUGARES = {'reuniao': 'na Reunião', 'sala': 'no escritório', 'mesa': 'na Mesa da Stella'}


def _arq(robo):
    p = PASTA or casa.pc_central('memoria'); os.makedirs(p, exist_ok=True); return os.path.join(p, robo + '.jsonl')


def _velhas(robo):
    """a 1ª vez: a memória nasce das conversas que a ponte guardava por lugar (conversa/<robô>/sala.jsonl, mesa.jsonl, diario.jsonl)"""
    base = os.path.join(os.path.dirname(PASTA or casa.pc_central('memoria')), 'conversa', robo); L = []
    for nome, lg in (('sala.jsonl', 'sala'), ('mesa.jsonl', 'mesa'), ('diario.jsonl', None)):
        try: L += [dict(x, lugar=x.get('lugar') or lg) for x in (json.loads(l) for l in open(os.path.join(base, nome), encoding='utf-8') if l.strip())]
        except FileNotFoundError: pass
    return sorted(L, key=lambda x: x.get('em', ''))


def _todas(robo):   # a memória mora na NUVEM (guarda.py; dono 07/12 04:47) — o arquivo é a cópia desta máquina
    import guarda
    L = guarda.le('stellaMemoria', robo, _arq(robo))
    if not L:   # a primeira vez: a memória nasce das conversas que a ponte guardava por lugar (nada se perde na mudança)
        V = [dict(x, robo=robo) for x in _velhas(robo)]
        if V: guarda.grava('stellaMemoria', robo, _arq(robo), V); L = V
    return L


def recente(robo, lugar, n=12):
    """as últimas falas do robô com o dono, de TODOS os lugares (as de outro lugar vêm marcadas: "[no escritório] …"), no formato da sala"""
    out = []
    for x in _todas(robo)[-n:]:
        tx = x.get('texto') or ''
        if x.get('lugar') != lugar: tx = '[%s] %s' % (LUGARES.get(x.get('lugar'), x.get('lugar') or '?'), tx)
        out.append({'em': x.get('em', ''), 'de': 'dono' if x.get('de') == 'dono' else 'claude', 'sessao': None if x.get('de') == 'dono' else robo.upper(), 'texto': tx})
    return out


def lembra(robo, lugar, em, texto, fala):
    import guarda
    novas = [{'em': em, 'robo': robo, 'lugar': lugar, 'de': 'dono', 'texto': texto}] + ([{'em': em, 'robo': robo, 'lugar': lugar, 'de': robo, 'texto': fala}] if fala else [])
    guarda.grava('stellaMemoria', robo, _arq(robo), _todas(robo) + novas)
