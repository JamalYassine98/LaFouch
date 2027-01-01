"""O PLACAR DA ESCOLA, um só: um caderno na nuvem (stellaAprendizado/placar), uma linha por resultado. O campo `de` diz de onde a nota veio:

    'prova'      a prova de raciocínio, caso a caso, cada um de uma HABILIDADE (provas/prova_raciocinio.py --grava); a linha sem `de` é desta
    'exercicio'  o exercício do bug: o Argus achou o defeito escondido? (exercicio)
    'escada'     o que cada motor já mostrou que dá conta (cerebro/escada/o_que_deu_certo)
    'entrada'    as respostas guardadas da prova da regra (prova_da_regra)   ·   'voz'  as notas da voz (cerebro/intelecto/voz/aprende)

Quem anota: anota(de, robo, …). Quem lê: linhas(de). A habilidade mais fraca vira exercício no estudo (exercicios). Só mede: não muda o jeito de responder."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, time

MINIMO = 0.8                    # abaixo disto, a habilidade vira exercício
ARQ = None                      # a cópia desta máquina, se for outra (uma prova usa uma de mentira)


def _arq():
    if ARQ: return ARQ
    p = casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'placar.jsonl')


def linhas(de=None):
    """as linhas do placar; de = só as desta origem"""
    import guarda
    return [x for x in guarda.le('stellaAprendizado', 'placar', _arq()) if isinstance(x, dict) and (de is None or x.get('de', 'prova') == de)]


def anota(de, robo, *notas):
    """uma ou várias notas, numa gravação só: cada uma ganha de onde veio, o robô e a hora"""
    import guarda; agora = time.strftime('%Y-%m-%dT%H:%M:%S')
    if notas: guarda.acrescenta('stellaAprendizado', 'placar', _arq(), *[dict(n, de=de, robo=robo, em=n.get('em') or agora) for n in notas])


def grava(robo, resultados):
    """UMA prova de raciocínio: [(id do caso, habilidade, passou?, o que disse)] → uma rodada do placar, toda com a mesma hora"""
    em = time.strftime('%Y-%m-%dT%H:%M:%S')
    anota('prova', robo, *[{'em': em, 'caso': c, 'habilidade': h, 'ok': bool(ok), 'disse': (d or '')[:200]} for c, h, ok, d in resultados])


def _a_ultima(robo):
    """as linhas da última prova de raciocínio dele"""
    L = [x for x in linhas('prova') if x.get('robo') == robo]; ultima = max((x['em'] for x in L), default=None); return [x for x in L if x['em'] == ultima]


def por_habilidade(robo):
    """a última prova dele → {a habilidade: (quantos casos, a parte que acertou)}"""
    P = {}
    for x in _a_ultima(robo): n, ok = P.get(x['habilidade'], (0, 0)); P[x['habilidade']] = (n + 1, ok + x['ok'])
    return {h: (n, ok / n) for h, (n, ok) in P.items()}


def exercicios(fila, robo):
    """as habilidades abaixo do mínimo viram EXERCÍCIO no estudo: os casos que falharam na última prova (o mesmo caso não entra duas vezes) → quantos entraram"""
    import folha; P = por_habilidade(robo)
    return sum(bool(folha.poe(fila, robo, 'Exercício de "%s": no caso %s eu disse "%s" e errei. Qual era a resposta certa e por quê?' % (x['habilidade'], x['caso'], x['disse'][:140]), 'medio', 1, 'placar:%s' % x['caso']))
               for x in _a_ultima(robo) if not x['ok'] and P[x['habilidade']][1] < MINIMO)
