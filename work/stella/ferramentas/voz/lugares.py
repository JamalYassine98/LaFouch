"""ONDE FICA CADA DIVISÃO da ferramenta de voz (desenho aprovado 03/12 22:30): um lugar só para os caminhos.
  verdade/  como humanos falam (espelhos, dicionários, vozes aprovadas, o preparo deles)
  geracao/  texto → voz do Guardião
  regua/    só mede (confere.py = a régua inteira) — AS PEÇAS que ouvem; servem às duas funções (dono 11/12: "'ouvido' é o que ele faz")
  ouvido/   a função ENTENDER GENTE (entende.py): as palavras, a língua, quem foi chamado — com as peças de regua/, sem peça própria
  provas/   os casos julgados pelo ouvido do dono"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, sys, importlib.util
RAIZ = os.path.dirname(os.path.abspath(__file__)); ARGUS = casa.robo('argus')
VERDADE, GERACAO, REGUA, PROVAS, OUVIDO = (os.path.join(RAIZ, d) for d in ('verdade', 'geracao', 'regua', 'provas', 'ouvido'))
# a CAIXA do plantão no PC do dono e o BANCO DE ERROS dele (fora do repositório: a atualização do plantão nunca apaga o que o dono ensinou)
CAIXA = next((c for c in (os.environ.get('ARGUS_CAIXA'), casa.pc_central()) if c and os.path.isdir(c)), None)   # a Central do PC (casa.py)
BANCO_PC = casa.pc_aprendizado_voz() if os.path.isdir(casa.pc_raiz()) else os.path.join(RAIZ, 'regua', 'erros_local')   # o que o dono ensinou
def prepara():
    """as divisões na frente do caminho de import (a raiz por último: uma cópia velha solta na raiz nunca vence a da divisão)"""
    for d in (RAIZ, VERDADE, REGUA, OUVIDO, GERACAO):
        if d in sys.path: sys.path.remove(d)
        sys.path.insert(0, d)
def regua():
    """a régua da VOZ (regua/confere.py), carregada pelo caminho: há outras porta.py/réguas no Argus e "import" podia achar a errada"""
    if 'confere_voz' not in sys.modules:
        sp = importlib.util.spec_from_file_location('confere_voz', os.path.join(REGUA, 'confere.py')); mod = importlib.util.module_from_spec(sp)
        sys.modules['confere_voz'] = mod; sp.loader.exec_module(mod)
    return sys.modules['confere_voz']
prepara()
