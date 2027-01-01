"""VAI À MEMÓRIA, pelo que ela disse que isso a faz lembrar: o histórico da conversa (os momentos, como foram ditos), as aulas, e o que ela aprendeu com quem pensa mais fundo. "Nada": ninguém procura.
As aulas e o que aprendeu são dela: os outros robôs vão só ao histórico."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
from . import diario

QUER = {}                       # o que ela quis por último: o Intelecto presta atenção nisto quando o senhor fala


def busca(quis, ela=True, robo=casa.STELLA):
    """→ [uma frase por lembrança]"""
    import bibliotecaria
    if ela: QUER.update({k: quis.get(k) for k in ('quero', 'importa')})
    t = str(quis.get('lembrar') or '').strip(' ."')
    return bibliotecaria.foi_dito(t, robo=robo) + (bibliotecaria.estudou(t) + diario.aprendido(t) if ela else []) if t and t.lower() != 'nada' else []


def para_entender(): return '\n\n### O que a Stella queria até agora\n%s' % QUER['quero'] if QUER.get('quero') else ''        # vai na ficha dela, à leitura da fala
