import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path.insert(0, casa.memoria())   # a memória (aprende…) mora em memoria/; a porta da nuvem (guarda) na base comum
# O PLACAR DA ESCOLA — UM SÓ (13/12, a arrumação pelo circuito, parte 5: "ensina" é UMA função; os três placares viram um). Um caderno na
# nuvem (stellaAprendizado/placar), uma linha por resultado, e o campo 'de' diz de onde a nota veio:
#   'prova'     a prova de raciocínio, por habilidade (abaixo, B6) — as linhas antigas, sem 'de', são desta;
#   'exercicio' o exercício do bug do Argus (escola/exercicio.py): achou ou não o defeito escondido;
#   'escada'    o que a escada aprende por tipo de pergunta: o Groq conferido pelo Claude, as subidas de cada degrau e a amostra
#               conferida pelo de cima (cerebro/escada.py: placar, chance). Até 13/12 eram stellaAprendizado/roteador e um arquivo só da
#               máquina (exercicios.jsonl); o que estava lá entrou aqui uma vez (o pedido ao PC da parte 5).
# Quem anota: anota(de, robo, linha); quem lê: linhas(de). O caderno morto do caderno.py saiu na parte 3.
# B6 · O PLACAR POR HABILIDADE (aprovado 06/12, PLANO B6): cada caso da prova de raciocínio é de uma HABILIDADE (o 'erro' que ele vigia);
# a cada prova com o cérebro de verdade (prova_raciocinio.py --grava) o resultado de cada caso fica no cérebro (stellaAprendizado/placar).
# O placar diz, por robô e por habilidade, quanto ela acerta; a habilidade MAIS FRACA vira EXERCÍCIO no estudo (o caso que falhou, para
# ela treinar até passar) — e o dono vê a nota subir. Só MEDE: não muda o jeito de responder.
import os, time
sys.path.insert(0, casa.cerebro())
MINIMO = 0.8   # abaixo disto a habilidade vira exercício prioridade 1


def _arq():
    p = casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'placar.jsonl')


ARQ = None
def _a(): return ARQ or _arq()


def linhas(de=None):
    """as linhas do placar (as de um 'de' só, se dito; as antigas sem 'de' são da 'prova')."""
    import guarda
    L = [x for x in guarda.le('stellaAprendizado', 'placar', _a()) if isinstance(x, dict)]
    return L if de is None else [x for x in L if x.get('de', 'prova') == de]


def anota(de, robo, linha):
    """uma nota no placar: a linha do resultado + de onde veio + o robô + a hora."""
    import guarda
    guarda.acrescenta('stellaAprendizado', 'placar', _a(), dict(linha, de=de, robo=robo, em=linha.get('em') or time.strftime('%Y-%m-%dT%H:%M:%S')))


def grava(robo, resultados):
    """resultados = [(id do caso, habilidade, passou?, o que disse)] de UMA prova: vira uma rodada do placar."""
    import guarda
    em = time.strftime('%Y-%m-%dT%H:%M:%S')
    L = guarda.le('stellaAprendizado', 'placar', _a())
    guarda.grava('stellaAprendizado', 'placar', _a(), L + [{'de': 'prova', 'em': em, 'robo': robo, 'caso': c, 'habilidade': h, 'ok': bool(ok), 'disse': (d or '')[:200]}
                                                          for c, h, ok, d in resultados])


def placar(robo, rodadas=1):
    """{habilidade: (casos, acerto)} das últimas `rodadas` provas do robô — e o histórico por rodada para ver subir."""
    L = [x for x in linhas('prova') if x.get('robo') == robo]
    ems = sorted({x['em'] for x in L})[-rodadas:]
    P = {}
    for x in L:
        if x['em'] in ems: n, ok = P.get(x['habilidade'], (0, 0)); P[x['habilidade']] = (n + 1, ok + x['ok'])
    return {h: (n, ok / n) for h, (n, ok) in P.items()}


def exercicios(fila, robo):
    """as habilidades abaixo do mínimo viram EXERCÍCIO no estudo: os casos que falharam na última prova (o mesmo caso não entra duas vezes)."""
    sys.path.insert(0, casa.memoria()); import estudo   # o estudo da memória (memoria/, 13/12)
    L = [x for x in linhas('prova') if x.get('robo') == robo]
    if not L: return 0
    ult = max(x['em'] for x in L); P = placar(robo); n = 0
    for x in L:
        if x['em'] == ult and not x['ok'] and P.get(x['habilidade'], (0, 1))[1] < MINIMO:
            it = estudo.poe(fila, robo, 'Exercício de "%s": no caso %s eu disse "%s" e errei. Qual era a resposta certa e por quê?'
                            % (x['habilidade'], x['caso'], x['disse'][:140]), 'medio', 1, 'placar:%s' % x['caso'])
            n += bool(it)
    return n
