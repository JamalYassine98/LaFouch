"""OS LIVROS: cada trabalho do Intelecto tem o seu (escola/intelecto/base/<matéria>), e o mais novo da pasta é o que vale. O que a escola aprova é o que ele usa na conversa: o mesmo arquivo.

    aula(matéria) → o livro, com o pedido no fim, e o formulário · o livro mestre vai na frente de todo livro com que alguém pensa, escolhe ou escreve (dono 30/12: proteger as pessoas)"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import contextlib, glob, json, os

CONVERSA = 'fala-em-conversa'
DA_FALA = ('fala-em-linhas', CONVERSA)     # os livros curtos da fala, um para cada forma (dono 29/12: quanto mais específico, menor a chance de erro)
_ABERTOS = {}                   # a matéria → (o arquivo e a hora dele, a aula)
_NA_PROVA = {}                  # a aula que a escola está provando, no lugar da de hoje: só no programa da escola


def _le(materia):
    """a aula que vale, ou None (não há). Relida se o arquivo mudou"""
    if materia in _NA_PROVA: return _NA_PROVA[materia]
    arq = max(glob.glob(casa.escola('intelecto', 'base', materia, '*.json')), default=None)
    if arq is None: return None
    marca = (arq, os.path.getmtime(arq))
    if _ABERTOS.get(materia, (None,))[0] != marca: _ABERTOS[materia] = (marca, json.load(open(arq, encoding='utf-8')))
    return _ABERTOS[materia][1]


def aula(materia): a = _le(materia); return a['livro'] + '\n\n' + a['pedido'], a['formulario']
def mestre(): return aula('livro-mestre')[0].strip()
def capitulo(nome): a = _le('tempo-livre'); return a['livro_' + nome] + '\n\n' + a['pedido'], a['formulario_' + nome]      # o do tempo livre que tem página própria (o caderno)
def da_fala(): return {m: a for m, a in ((m, _le(m)) for m in DA_FALA) if a}           # os que já passaram na escola


@contextlib.contextmanager
def com_o_livro(materia, a):
    """A ESCOLA PROVA UM LIVRO PELA CONVERSA DE VERDADE: enquanto dura, quem abre esta matéria lê esta aula, e não a de hoje. Só neste programa: a conversa, no plantão, segue com a dela"""
    _NA_PROVA[materia] = a
    try: yield
    finally: _NA_PROVA.pop(materia, None)
