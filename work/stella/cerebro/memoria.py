import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A MEMÓRIA DA STELLA (dono 07/12 04:45: "se lembre da Stella, o cérebro é dela, o Argus é só um pedaço"; 04:21: "é um Argus só").
# Cada conversa do dono com um robô fica AQUI, no cérebro da Stella — não no código do robô nem num lugar: o que o dono disse ao Argus
# na Reunião ele sabe no escritório, e o contrário. Uma linha por fala {em, robo, lugar, de, texto}. Mora junto do aprendizado
# (D:\Stella\central\memoria); a prova troca a PASTA por uma de mentira. Prova: work/stella/provas/prova_plantao.py (21) e prova_argus_obedece.py.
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


def recente(robo, lugar, n=12):
    """as últimas falas do robô com o dono, de TODOS os lugares (as de outro lugar vêm marcadas: "[no escritório] …"), no formato da sala"""
    try: linhas = [json.loads(l) for l in open(_arq(robo), encoding='utf-8').read().splitlines() if l.strip()]
    except FileNotFoundError: linhas = _velhas(robo)
    out = []
    for x in linhas[-n:]:
        tx = x.get('texto') or ''
        if x.get('lugar') != lugar: tx = '[%s] %s' % (LUGARES.get(x.get('lugar'), x.get('lugar') or '?'), tx)
        out.append({'em': x.get('em', ''), 'de': 'dono' if x.get('de') == 'dono' else 'claude', 'sessao': None if x.get('de') == 'dono' else robo.upper(), 'texto': tx})
    return out


def lembra(robo, lugar, em, texto, fala):
    f = _arq(robo)
    if not os.path.exists(f):   # a memória velha entra antes da primeira linha nova (nada se perde na mudança)
        with open(f, 'a', encoding='utf-8') as o:
            for x in _velhas(robo): o.write(json.dumps(dict(x, robo=robo), ensure_ascii=False) + '\n')
    with open(f, 'a', encoding='utf-8') as o:
        o.write(json.dumps({'em': em, 'robo': robo, 'lugar': lugar, 'de': 'dono', 'texto': texto}, ensure_ascii=False) + '\n')
        if fala: o.write(json.dumps({'em': em, 'robo': robo, 'lugar': lugar, 'de': robo, 'texto': fala}, ensure_ascii=False) + '\n')
