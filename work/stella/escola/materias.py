"""AS MATÉRIAS DA ESCOLA: cada uma é uma pasta, com as aulas dela, um cartão (MATERIA.txt) e, quando a prova é da matéria inteira, o banco de perguntas (PROVA.jsonl).

    o cartão, uma linha para cada coisa: o nome · o lugar no boletim · "sem prova" (não tem certo nem errado, e fica fora do boletim)
    · "de pensar": é com este livro que ela ouve, pensa ou escreve. A conversa o abre sozinha, e só o mais novo vale. Sem isto, é um ASSUNTO: cada aula é um livro,
      e o que ela estudou vai à conversa quando se fala daquilo
    · "caderno:" em que caderno da biblioteca ela fica (sem isto, num com o nome dela) · "faz:" a cena do quarto enquanto ela a estuda

Matéria nova entra sozinha: a pasta nasceu, ela aparece. As que ela lê moram em escola/intelecto/base; as que ela escuta, em escola/voz/base."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re, zlib


def todas():
    """a pasta de cada uma, em ordem"""
    return sorted(d for onde in casa.MATERIAS for d in glob.glob(casa.escola(onde, 'base', '*')) if os.path.isdir(d))


def pasta(materia): return next((d for d in (casa.escola(onde, 'base', str(materia)) for onde in casa.MATERIAS) if os.path.isdir(d)), casa.escola('intelecto', 'base', str(materia)))


def texto(materia, arquivo=''):
    """o cartão, como está escrito. A matéria que ainda não nasceu: o que a aula dela traz ("_materia"), ou o que traz outra aula dela que espera na folha"""
    try: return open(os.path.join(pasta(materia), 'MATERIA.txt'), encoding='utf-8').read()
    except OSError: pass
    for f in [arquivo] * bool(arquivo) + sorted(glob.glob(casa.escola('intelecto', 'folha', '*', str(materia), '*.json'))):
        try: escrito = json.load(open(f, encoding='utf-8')).get('_materia')
        except (OSError, ValueError): continue
        if escrito: return escrito
    return str(materia).replace('-', ' ').capitalize() + '\n'


def cartao(materia, arquivo=''):
    """→ {nome, lugar, sem_prova, de_pensar, caderno, faz}"""
    L = [l.strip() for l in texto(materia, arquivo).split('\n') if l.strip()] or [str(materia)]; diz = lambda o_que: next((l.split(':', 1)[1].strip() for l in L if l.startswith(o_que + ':')), '')
    return {'nome': L[0][:40], 'lugar': int(L[1]) if L[1:] and L[1].isdigit() else 999, 'sem_prova': 'sem prova' in L[2:], 'de_pensar': 'de pensar' in L[2:], 'caderno': (diz('caderno') or L[0])[:40], 'faz': diz('faz')}


# ── AS AULAS DE UMA MATÉRIA ─────────────────────────────────────────────────────────────────────

def aulas(materia):
    """as das que ela lê, em ordem"""
    return sorted(glob.glob(casa.escola('intelecto', 'base', materia, '*.json')))


def a_de_agora(materia, nome=''):
    """→ (o nome do arquivo, a aula) que ela tem hoje no lugar da que se chama assim; ('', {}) = nenhuma. Num livro de pensar é a mais nova, seja qual for o nome; num
    assunto é ela mesma, se já está lá: comparada com a aula de outra coisa, qualquer uma pareceria boa"""
    A = aulas(materia) if cartao(materia)['de_pensar'] else [f for f in aulas(materia) if nome_da_aula(f) == nome]
    return (os.path.basename(A[-1])[:-5], json.load(open(A[-1], encoding='utf-8'))) if A else ('', {})


FOLHAS = ('prova', 'paralela')      # as duas folhas de perguntas de uma aula, com frases diferentes


def perguntas(aula, materia=''):
    """as das duas folhas dela, e as do banco da matéria, que valem para toda aula de lá (os livros com que ela pensa não trazem prova: sem o banco, um novo entraria sem
    ninguém saber se é melhor). Cada uma diz a folha em que está"""
    return [dict(q, folha=k) for k in FOLHAS for q in aula.get(k) or []] + do_banco(materia)


def do_banco(materia):
    """PROVA.jsonl: uma linha por pergunta {folha, frase, gabarito, o_que_olhar}; [] = a matéria não tem"""
    try: return [json.loads(l) for l in open(os.path.join(pasta(materia), 'PROVA.jsonl'), encoding='utf-8') if l.strip()] if materia else []
    except OSError: return []


def marca(aula): return '%08x' % zlib.crc32(('%s\n%s' % (aula.get('livro'), aula.get('pedido'))).encode('utf-8'))      # de que livro é uma nota: mudou uma letra, é outro


def nome_da_aula(arquivo):
    """o nome de uma aula, sem o número: a prova da folha grava "o-que-foi-mandado.json", e na escola a mesma aula é "10-o-que-foi-mandado.json" """
    return re.sub(r'^\d+-', '', re.sub(r'\.json$', '', os.path.basename(str(arquivo or ''))))
