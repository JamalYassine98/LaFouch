"""ESTUDAR, E REVER UM ERRO: as aulas que ela pode abrir (as novas, que o senhor aprovou e o professor já leu, e as da escola, com prova feita), e o que ela errou e ainda não reviu.

    uma aula nova: faz a prova de verdade, a mesma da folha · uma da escola: lê o livro dela e refaz VEZ perguntas, com o livro aberto, as erradas primeiro
    Só lê, e se corrige: a nota da aula é a da prova, e nada entra na memória"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re
from . import diario

LIVRO = 6000                    # quanto do livro da aula cabe na leitura dela
VEZ = 6                         # quantas perguntas ela refaz cada vez que abre uma aula
ABRE = {}                       # A AULA QUE ELA ESCOLHEU NA CONVERSA ({'q': o que ela quis}): a primeira coisa que faz quando a conversa acaba


def vai_abrir(): return bool(ABRE.get('q'))


# ── AS AULAS QUE ELA PODE ABRIR ─────────────────────────────────────────────────────────────────────

def novas():
    """→ {o título: {materia, arquivo, aula, nova: o lugar dela na folha, …}}"""
    import folha; A = {}
    for x in folha.esperam(lidas=True):
        n = x['novo']
        if n.get('tipo') != 'aula' or 'espera a escola' not in str(x.get('onde_parou')): continue
        try: a = json.load(open(n['arquivo'], encoding='utf-8'))
        except (OSError, ValueError): continue
        A[n.get('titulo') or a['aula']] = {'materia': n['materia'], 'arquivo': n['nome'], 'aula': a, 'nova': x['id'], 'perguntas': [], 'erros': 0, 'total': len(a.get('prova') or []) + len(a.get('paralela') or [])}
    return A


def aulas(P):
    """as novas e, depois delas, as da escola → {o título: {materia, arquivo, aula, perguntas: as que ainda não refez desde a última prova, erros, total}}; ou None"""
    import provas_feitas; from materias import nome_da_aula
    A, ja = novas(), set()
    for m, arq, _, onde in provas_feitas.da_mais_nova():
        k = (m, nome_da_aula(arq))
        if not provas_feitas.vale(arq) or k in ja: continue
        ja.add(k); a = _da_escola(m, arq); Q = perguntas(a)
        if not Q: continue
        t = a['aula'] if a['aula'] not in A else '%s (%s)' % (a['aula'], k[1].replace('-', ' ')); prova = os.path.getmtime(onde)
        fez = {n for p in P if p.get('aula') == t and diario.hora(p) > prova for n in p.get('perguntas') or []}
        errou = {q['frase'] for q in json.load(open(onde, encoding='utf-8'))['linhas'] if not all(q['certo'].values())}
        F = sorted((n for n in range(len(Q)) if n not in fez), key=lambda n: Q[n]['frase'] not in errou)
        if F: A[t] = {'materia': m, 'arquivo': k[1], 'aula': a, 'perguntas': F, 'erros': len(errou), 'total': len(Q)}
    return A or None


def perguntas(a): return list(a.get('prova') or []) + list(a.get('paralela') or [])
def diz(A): return '. As aulas: ' + ' · '.join('%s (%s)' % (t, 'nova: ainda não abri' if x.get('nova') else 'na prova errei %d de %d' % (x['erros'], x['total'])) for t, x in A.items())      # como ela as lê para escolher


def _da_escola(materia, arquivo):
    """a aula que está na escola, pelo resultado de uma prova dela; {} = ainda não entrou"""
    from materias import nome_da_aula
    return next((json.load(open(f, encoding='utf-8')) for f in glob.glob(casa.escola('intelecto', 'base', str(materia), '*.json')) if nome_da_aula(f) == nome_da_aula(arquivo)), {})


# ── ELA ESTUDA ──────────────────────────────────────────────────────────────────────────────

def estuda(t, x, para, log):
    """→ (o que fica na página, o material para ela escrever), ou None: mandaram parar"""
    a = x['aula']; cabeca = 'A AULA: %s\nO QUE ELA PERGUNTA: %s\nO QUE ELA ENSINA:\n%s\n\n' % (t, a['pedido'].strip().split('\n')[0], a['livro'][:LIVRO]); pagina = lambda N, certas, total: {'sobre': 'estudo: ' + t, 'aula': t, 'materia': x['materia'], 'perguntas': N, 'certas': certas, 'total': total}
    if x.get('nova'):
        import provas_da_folha; p = (provas_da_folha.faz_as_provas(log=log, para=para, so={x['nova']}).get('aulas') or [None])[0]
        if p is None: return None
        errou = '\nO QUE VOCÊ ERROU:\n' + '\n'.join('- "%s"%s' % (e.get('caso'), ' → você respondeu: %s' % e['disse'] if e.get('disse') else '') for e in p['errou'][:VEZ]) if p.get('errou') else ''
        return pagina([], p['certas'], p['total']), cabeca + 'A PROVA QUE VOCÊ FEZ: acertou %d de %d, e a aula %s.%s' % (p['certas'], p['total'], 'entrou na sua escola' if p['passou'] else 'ainda não entrou na escola: precisa acertar mais', errou)
    import treino_aula; Q = perguntas(a); N = x['perguntas'][:VEZ]
    r = treino_aula.prova(x['materia'], log=log, dada={'aula': a, 'arquivo': x['arquivo'] + ' (refeita).json', 'prova': [Q[n] for n in N], 'para': para, 'conta': {'nome': 'Estudando: ' + t}})
    if r is None: return None
    C = [all(q['certo'].values()) for q in r['linhas']]
    return pagina(N, sum(C), len(C)), cabeca + 'AS PERGUNTAS QUE VOCÊ REFEZ:\n' + '\n'.join('- "%s" → você respondeu: %s. %s' % (f, d, 'Certo.' if c else 'O certo: %s.' % g) for c, (f, d, g) in zip(C, map(_corrigida, r['linhas'])))


# ── REVER UM ERRO ────────────────────────────────────────────────────────────────────────────

def erro(P):
    """o que ela errou na última prova e ainda não reviu → (o nome dele no caderno, o material: o que a aula pergunta, o que ela respondeu, o certo, e o que a aula ensina), ou None"""
    import provas_feitas; from pagina import pedido
    for f in sorted(glob.glob(casa.pc_escola('candidatos', '*', 'aula-*.json', materia='intelecto')), key=os.path.getmtime, reverse=True)[:12]:
        try: r = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError): continue
        if not provas_feitas.vale(r.get('arquivo')): continue
        ja = {p.get('sobre') for p in P}; q = next((q for q in r.get('linhas') or [] if not all(q['certo'].values()) and nome_do_erro(q) not in ja), None)
        if q is None: return None
        fala, disse, certo = _corrigida(q); a = _da_escola(r.get('materia'), r.get('arquivo')); livro = a.get('livro') or ''
        return nome_do_erro(q), 'O QUE A PROVA PERGUNTAVA: %s\nA FRASE DA PROVA:\n%s\n\nO QUE VOCÊ ENTENDEU: %s\nO QUE VOCÊ RESPONDEU: %s\n\nO CERTO: %s%s' % (
            r.get('pedido') or pedido(a) or '-', fala, (q.get('resposta') or {}).get('interpretacao') or '-', disse, certo, '\n\nO QUE A AULA ENSINA:\n' + livro if 0 < len(livro) <= LIVRO else '')
    return None


def nome_do_erro(q): return 'erro: ' + _corrigida(q)[0][-120:]      # o mesmo nome, sempre: ela não revê duas vezes o mesmo erro


def _corrigida(q):
    """uma pergunta de prova com a resposta dela, em palavras → (a pergunta, o que ela respondeu, o certo)"""
    R, g = q.get('resposta') or {}, q.get('gabarito') or {}; E = [k for k, v in q['certo'].items() if not v] or list(g)
    return (q['frase'].split('CONVERSA:\n')[-1].split('\n\n')[0].strip(), ' · '.join([_simples(k, R.get(k)) for k in E] + ([R['fala']] if R.get('fala') else [])),
            ' · '.join(_simples(k, g.get(k)) for k in E) + (' — ' + q['o_que_olhar'] if q.get('o_que_olhar') else ''))


TIPOS = {'subir': 'dizer que não tem como fazer ou responder sozinha e passar o pedido ao motor, que pensa e faz', 'pergunta': 'fazer uma pergunta à pessoa', 'resposta': 'dar uma resposta, sem perguntar nada'}


def _simples(campo, v):
    """um campo da prova em palavras simples: lendo "tipo: subir", ela escreveu que subir é "tirar uma foto nova" """
    if campo == 'tipo': return TIPOS.get(v, str(v))
    if campo != 'ferramenta':
        if isinstance(v, list): v = ', '.join(map(str, v)) or 'nenhuma'
        return '%s: %s' % (campo.replace('_', ' '), 'escrever alguma coisa' if v == '*' else v if v not in ('', None) else 'nada')
    if not v: return 'não usar nenhuma ferramenta'
    from fonte.ferramentas import FERRAMENTAS
    serve = re.split(r' — |; | \(|: ', FERRAMENTAS[v][0])[0].strip() if v in FERRAMENTAS else ''
    return 'usar a ferramenta "%s"%s' % (v, ', que serve para: ' + serve if serve else ', que não existe')
