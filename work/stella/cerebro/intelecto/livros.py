"""OS LIVROS: cada trabalho do Intelecto tem o seu (escola/intelecto/base/<matéria>), e o mais novo da pasta é o que vale. O que a escola aprova é o que ele usa na conversa: o mesmo arquivo.

    aula(matéria) → o livro, com o pedido no fim, e o formulário · capitulo(nome) → a página do tempo livre que se lê à parte (o caderno, o aviso) · da_fala() → os livros da fala
    inteiro(o que ele preencheu, o formulário) → o mesmo, sem frase cortada no meio
    O LIVRO MESTRE vai na frente de todo livro com que alguém pensa, escolhe ou escreve (dono 30/12: proteger as pessoas). Quem o põe é aula(), aqui, e mais ninguém: o livro que é só para ler vai
    sem ele"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import contextlib, glob, json, os, re

CONVERSA, LINHAS = 'fala-em-conversa', 'fala-em-linhas'
DA_FALA = (LINHAS, CONVERSA)     # o da conversa ensina a ouvir, decidir e falar, e é um só (dono 02/01: lê uma vez, guarda, e faz tudo já sabendo) · o de entregar uma lista é curto, e só disso
QUEM_FALA = ('tempo-livre', 'montar-frase', *DA_FALA)      # os que vão com o livro mestre na frente: deles sai uma escolha, ou uma fala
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


def _abre(materia, livro, pedido): return '\n\n'.join(([_le('livro-mestre')['livro'].strip()] if materia in QUEM_FALA else []) + [livro, pedido])
def aula(materia): a = _le(materia); return _abre(materia, a['livro'], a['pedido']), a['formulario']
def capitulo(nome, de='tempo-livre'): a = _le(de); return _abre(de, a['livro_' + nome], a.get('pedido_' + nome, a['pedido'])), a['formulario_' + nome]
def da_fala(): return {m: a for m, a in ((m, _le(m)) for m in DA_FALA) if a}           # os que já passaram na escola


def inteiro(v, x):
    """o que ele escreveu em v, um campo do formulário (x), ou o formulário inteiro. O que encheu o campo até a última letra foi cortado no meio: fica até onde a frase acaba (o rabo ficava guardado,
    e voltava dias depois como se fosse pensamento)"""
    if isinstance(v, dict): return {k: inteiro(i, (x.get('properties') or {}).get(k) or {}) for k, i in v.items()}
    if isinstance(v, list): return [inteiro(i, x.get('items') or {}) for i in v]
    if not isinstance(v, str) or len(v) <= x.get('maxLength', len(v) + 12) - 12 or v[-1:] in '.!?…': return v
    ate = re.match(r'.*[.!?;]', v, re.S); return ate[0] if ate else v.rsplit(' ', 1)[0]


@contextlib.contextmanager
def com_o_livro(materia, a):
    """A ESCOLA PROVA UM LIVRO PELA CONVERSA DE VERDADE: enquanto dura, quem abre esta matéria lê esta aula, e não a de hoje. Só neste programa: a conversa, no plantão, segue com a dela"""
    _NA_PROVA[materia] = a
    try: yield
    finally: _NA_PROVA.pop(materia, None)
