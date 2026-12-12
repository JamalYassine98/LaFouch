import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
sys.path.insert(0, casa.memoria())   # a memória (guarda, aprende…) mora em memoria/ (12/12)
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


def grava(robo, resultados):
    """resultados = [(id do caso, habilidade, passou?, o que disse)] de UMA prova: vira uma rodada do placar."""
    import guarda
    em = time.strftime('%Y-%m-%dT%H:%M:%S')
    L = guarda.le('stellaAprendizado', 'placar', _a())
    guarda.grava('stellaAprendizado', 'placar', _a(), L + [{'em': em, 'robo': robo, 'caso': c, 'habilidade': h, 'ok': bool(ok), 'disse': (d or '')[:200]}
                                                          for c, h, ok, d in resultados])


def placar(robo, rodadas=1):
    """{habilidade: (casos, acerto)} das últimas `rodadas` provas do robô — e o histórico por rodada para ver subir."""
    import guarda
    L = [x for x in guarda.le('stellaAprendizado', 'placar', _a()) if isinstance(x, dict) and x.get('robo') == robo]
    ems = sorted({x['em'] for x in L})[-rodadas:]
    P = {}
    for x in L:
        if x['em'] in ems: n, ok = P.get(x['habilidade'], (0, 0)); P[x['habilidade']] = (n + 1, ok + x['ok'])
    return {h: (n, ok / n) for h, (n, ok) in P.items()}


def exercicios(fila, robo):
    """as habilidades abaixo do mínimo viram EXERCÍCIO no estudo: os casos que falharam na última prova (o mesmo caso não entra duas vezes)."""
    sys.path.insert(0, casa.escola()); import guarda, estudo   # o estudo mora em escola/ (12/12)
    L = [x for x in guarda.le('stellaAprendizado', 'placar', _a()) if isinstance(x, dict) and x.get('robo') == robo]
    if not L: return 0
    ult = max(x['em'] for x in L); P = placar(robo); n = 0
    for x in L:
        if x['em'] == ult and not x['ok'] and P.get(x['habilidade'], (0, 1))[1] < MINIMO:
            it = estudo.poe(fila, robo, 'Exercício de "%s": no caso %s eu disse "%s" e errei. Qual era a resposta certa e por quê?'
                            % (x['habilidade'], x['caso'], x['disse'][:140]), 'medio', 1, 'placar:%s' % x['caso'])
            n += bool(it)
    return n
