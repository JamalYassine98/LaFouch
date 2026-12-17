"""ONDE FICA CADA DIVISÃO da VOZ (desenho aprovado 03/12 22:30; os nomes do circuito, dono 14/12 16:20): um lugar só para os caminhos.
  verdade/              como humanos falam (espelhos, dicionários, vozes aprovadas, o preparo deles)
  geracao/              texto → a voz do robô
  conferencia/          a VOZ confere O QUE FOI DITO (dito.py: as palavras, os sons de cada palavra; fortes.py: a sílaba forte) — dono 16/12
  cerebro/intelecto/voz/  o INTELECTO julga COMO SOOU (confere.py: natural ou robótica? ritmo, melodia…) — até 14/12 "a régua" (voz/regua)
  cerebro/ouvido/       o OUVIDO escuta (sons.py: Whisper + wav2vec2 → palavras, sons, língua) — até 14/12 dentro do Intelecto
  provas/               os casos julgados pelo ouvido do dono"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, sys, importlib.util
RAIZ = os.path.dirname(os.path.abspath(__file__)); ARGUS = casa.robo('argus')
VERDADE, GERACAO, CONFERENCIA, PROVAS = (os.path.join(RAIZ, d) for d in ('verdade', 'geracao', 'conferencia', 'provas'))
JULGA, OUVIDO = casa.cerebro('intelecto', 'voz'), casa.cerebro('ouvido')   # o Intelecto julga como soou · o Ouvido escuta
# a CAIXA do plantão no PC do dono e o BANCO DE ERROS dele (fora do repositório: a atualização do plantão nunca apaga o que o dono ensinou)
CAIXA = next((c for c in (os.environ.get('ARGUS_CAIXA'), casa.pc_central()) if c and os.path.isdir(c)), None)   # a Central do PC (casa.py)
BANCO_PC = casa.pc_aprendizado_voz() if os.path.isdir(casa.pc_raiz()) else os.path.join(JULGA, 'erros_local')   # o que o dono ensinou
def prepara():
    """as divisões na frente do caminho de import (a raiz por último: uma cópia velha solta na raiz nunca vence a da divisão)"""
    for d in (RAIZ, VERDADE, JULGA, OUVIDO, CONFERENCIA, GERACAO):
        if d in sys.path: sys.path.remove(d)
        sys.path.insert(0, d)
def julga():
    """o INTELECTO julga a VOZ (cerebro/intelecto/voz/confere.py), carregado pelo caminho: há outras porta.py no Argus e "import" podia achar a errada"""
    if 'confere_voz' not in sys.modules:
        sp = importlib.util.spec_from_file_location('confere_voz', os.path.join(JULGA, 'confere.py')); mod = importlib.util.module_from_spec(sp)
        sys.modules['confere_voz'] = mod; sp.loader.exec_module(mod)
    return sys.modules['confere_voz']
prepara()
