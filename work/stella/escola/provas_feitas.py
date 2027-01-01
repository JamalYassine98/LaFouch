"""AS PROVAS QUE ELA FEZ: um arquivo por prova, na escola do PC (quem o escreve é a prova: treino_aula.guarda, estuda_voz). O boletim, a biblioteca, o tempo livre
dela e a nota pedida na conversa leem todos daqui, e só as que contam como nota (vale)."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re, time

ENSAIO = 10                     # com menos perguntas do que isto é ensaio: não conta
_LIDO = {}                      # (o que se tirou, o arquivo) → (a hora dele, o que se tirou)


def todas(): return [f for onde in casa.MATERIAS for f in glob.glob(casa.pc_escola('candidatos', '*', 'aula-*.json', materia=onde))]


def _quando(f):
    """a hora em que ela acabou, para pôr em ordem: o nome já a traz. (Perguntar ao disco a de cada uma das 2.000 custava uns 3 segundos em toda fala do dono.)"""
    m = re.search(r'-(\d{8}-\d{4})(\d\d)?\.json$', f)
    return m[1] + (m[2] or '00') if m else time.strftime('%Y%m%d-%H%M%S', time.localtime(os.path.getmtime(f)))


def hora(f):
    """a hora do arquivo. A prova feita não muda mais: pergunta-se ao disco uma vez, e de novo só enquanto é nova (pode estar sendo escrita)"""
    if ('hora', f) not in _LIDO or _quando(f) >= time.strftime('%Y%m%d-%H%M%S', time.localtime(time.time() - 600)): _LIDO['hora', f] = os.path.getmtime(f)
    return _LIDO['hora', f]


def uma_vez(que, f, le, hora=hora):
    """O QUE SE TIRA DE UM ARQUIVO, TIRADO UMA VEZ SÓ, e de novo só se ele mudar → le(f); o que não deu para ler não fica guardado"""
    h, v = hora(f), _LIDO.get((que, f))
    if not v or v[0] != h: v = _LIDO[que, f] = (h, le(f))
    return v[1]


def _cabeca(f):
    """o cabeçalho do resultado; as respostas vêm depois, e não são lidas"""
    c = open(f, encoding='utf-8').read(3000)
    return {k: json.loads((re.search(r'"%s": ("[^"]*"|[\d.]+)' % re.escape(k), c) or [None, 'null'])[1]) for k in ('materia', 'arquivo', 'marca', 'perguntas', 'tudo_certo_%')}


def da_mais_nova(minimo=50):
    """as que contam, da mais nova para a mais velha → (a matéria, o arquivo da aula, a nota, o resultado): só as de `minimo` perguntas ou mais"""
    for f in sorted(todas(), key=_quando, reverse=True):
        try: p = uma_vez('cabeça', f, _cabeca)
        except (OSError, ValueError): continue
        if vale(p['arquivo']) and isinstance(p['tudo_certo_%'], (int, float)) and (p['perguntas'] or 0) >= minimo: yield p['materia'], p['arquivo'], p['tudo_certo_%'], f


def vale(arquivo):
    """conta como nota dela? Não: a rodada com o livro de antes e a sem o livro, que só comparam; a de um livro que não passou; e a que ela refez no tempo livre"""
    return not re.search(r'\((antes|sem o livro|não passou|refeita)\)', str(arquivo or ''))


def e_deste_livro(f, aula, arquivo):
    """◇ a prova f foi feita com este livro, como ele está hoje? O resultado de antes da marca (01/01/2027) não a traz: vale se é mais novo do que o arquivo"""
    import materias; m = uma_vez('cabeça', f, _cabeca).get('marca')
    return m == materias.marca(aula) if m else hora(f) > os.path.getmtime(arquivo)


DELA = ('resposta', 'certo', 's', 'pedacos_escritos', 'ms_ler', 'ms_escrever')      # o que a prova acrescenta a cada pergunta: o que ela respondeu, e como foi corrigida


def as_perguntas(nome):
    """as perguntas de uma prova que ela fez, como lhe foram feitas, para fazê-la de novo igual → elas; [] = o resultado já não está nesta máquina"""
    f = next((f for f in todas() if os.path.basename(f) == nome), None)
    try: return [{k: v for k, v in q.items() if k not in DELA} for q in json.load(open(f, encoding='utf-8'))['linhas']] if f else []
    except (OSError, ValueError, KeyError): return []
