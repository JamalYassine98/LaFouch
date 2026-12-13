from .porta import *   # o leitor da frase: a porta única (porta.py) — a ENTRADA do sistema de comunicação
from .porta import _ABREV, _CURTAS, VAZIAS   # as listas, para quem precisa ler o que o leitor considera
from .juncao import junta   # a SAÍDA: a junção monta a resposta (juncao.py)
from .entende import unidades, Perfis, forma, sentidos   # o leitor ENTENDE (a matéria 1 da escola: as formas e os sentidos)
from .regua import peso, ficha, mandou_mexer, TOQUE, ANUNCIA, PRE_CONSULTAS, _MUITO, _PESADO, _SIMPLES, _LEVE, _MEXE, _ORDEM, _palavras as palavras_toque   # A RÉGUA DA FRASE (13/12): o que a frase É
