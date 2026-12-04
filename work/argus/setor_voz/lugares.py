"""ONDE FICA CADA DIVISÃO da ferramenta de voz (desenho aprovado 03/12 22:30): um lugar só para os caminhos.
  verdade/  como humanos falam (espelhos, dicionários, vozes aprovadas, o preparo deles)
  geracao/  texto → voz do Guardião
  regua/    só mede (confere.py = a régua inteira)
  provas/   os casos julgados pelo ouvido do dono"""
import os, sys, importlib.util
RAIZ = os.path.dirname(os.path.abspath(__file__)); ARGUS = os.path.dirname(RAIZ)
VERDADE, GERACAO, REGUA, PROVAS = (os.path.join(RAIZ, d) for d in ('verdade', 'geracao', 'regua', 'provas'))
def prepara():
    """as divisões na frente do caminho de import (a raiz por último: uma cópia velha solta na raiz nunca vence a da divisão)"""
    for d in (RAIZ, VERDADE, REGUA, GERACAO):
        if d in sys.path: sys.path.remove(d)
        sys.path.insert(0, d)
def regua():
    """a régua da VOZ (regua/confere.py), carregada pelo caminho: há outras porta.py/réguas no Argus e "import" podia achar a errada"""
    if 'confere_voz' not in sys.modules:
        sp = importlib.util.spec_from_file_location('confere_voz', os.path.join(REGUA, 'confere.py')); mod = importlib.util.module_from_spec(sp)
        sys.modules['confere_voz'] = mod; sp.loader.exec_module(mod)
    return sys.modules['confere_voz']
prepara()
