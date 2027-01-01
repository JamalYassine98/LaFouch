"""OS CÔMODOS DA VOZ: onde fica cada parte dela, e o caminho de import de todas. Quem roda no Python das vozes (no Windows do PC) chega por aqui.

    verdade/               como gente fala: os espelhos, os dicionários, as vozes aprovadas
    geracao/               do texto à voz do robô (o estúdio)
    conferencia/           a Voz confere o que foi dito
    cerebro/ouvido/        o Ouvido escuta: as palavras, os sons, a língua
    cerebro/intelecto/voz/ o Intelecto julga como soou"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import importlib, os, subprocess

RAIZ = os.path.dirname(os.path.abspath(__file__))
VERDADE, GERACAO, CONFERENCIA = (os.path.join(RAIZ, d) for d in ('verdade', 'geracao', 'conferencia'))
JULGA, OUVIDO = casa.cerebro('intelecto', 'voz'), casa.cerebro('ouvido')
CAIXA = next((c for c in (os.environ.get('ARGUS_CAIXA'), casa.pc_central()) if c and os.path.isdir(c)), None)        # a caixa do PC
BANCO_PC = casa.pc_aprendizado_voz() if os.path.isdir(casa.pc_raiz()) else os.path.join(JULGA, 'erros_local')       # o que o dono ensinou pelo ouvido: fora do projeto, a atualização nunca o apaga

for _d in (RAIZ, VERDADE, JULGA, OUVIDO, CONFERENCIA, GERACAO):
    if _d in sys.path: sys.path.remove(_d)
    sys.path.insert(0, _d)


def biblioteca(nome, pacote):
    """uma biblioteca que o Python das vozes não traz: instala uma vez → ela"""
    try: return importlib.import_module(nome)
    except ImportError: subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', pacote], check=True)
    importlib.invalidate_caches(); return importlib.import_module(nome)


def praat(): return biblioteca('parselmouth', 'praat-parselmouth')        # quem mede o tom e o volume de uma fala
