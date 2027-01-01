"""▤ AS FICHAS: uma por assunto. O nome da coisa, de quem ela é (o ofício), para quem foi escrita, os jeitos de dizê-la, os fatos dela e o que a resolve.

    a de situação, do atendimento, tem os jeitos de dizer, e as respostas dela são lições · a de um livro é a capa dele · a do que foi contado (VIVEU) guarda informação: mora neste mesmo caderno, e a
    porta dela é outra (informacao)

Quem procura pela palavra pergunta ao mapa: ele é feito uma vez, e refeito só quando o caderno muda."""
import re, time
import casa, cadernos
from intelecto import chave, palavras

CADERNO = 'assuntos.jsonl'
VIVEU = 'viveu'     # a marca (de) da ficha que nasceu do que foi contado numa conversa
JEITO = 200         # o maior jeito de dizer: uma frase inteira. A que passa disso não entra: frase nunca é cortada ao meio


# ── ler e mudar ─────────────────────────────────────────────────────────────────────────────────

def _so_fichas(L): return [a for a in L if isinstance(a, dict) and a.get('assunto')]
def todas(): return _so_fichas(cadernos.le(CADERNO))
def do_atendimento(): return [a for a in todas() if a.get('de') != VIVEU]      # as de situação, as da loja e as capas dos livros: o que o dono contou nunca se acha por aqui, nem responde a um cliente
def muda(mudanca): return cadernos.muda(CADERNO, lambda L: mudanca(_so_fichas(L)))      # mudanca(as fichas de agora) → as novas, ou None
def acha(A, nome): k = chave(nome); return next((a for a in A if a.get('de') != VIVEU and chave(a['assunto']) == k), None)      # (a do que foi contado pode ter o mesmo nome: não é ela)


def nasce(A, nome, oficio=casa.TODOS, fonte=''):
    """uma ficha nova, já dentro de A"""
    if not chave(nome): raise ValueError('o assunto precisa de um nome')
    A.append({'assunto': nome, 'oficio': oficio, 'nomes': [], 'muda': False, 'fonte': fonte, 'fatos': {}, 'em': time.strftime('%Y-%m-%dT%H:%M:%S')}); return A[-1]


def completa(nome, oficio=None, nomes=(), endereco=None):
    """a ficha do assunto: nasce, ou ganha o que faltava (os outros nomes se somam; o que não foi dito fica como estava). endereco = (a categoria, o
    grupo): a estante que a bibliotecária deu à que nasceu do uso; fica dito que foi ela, para se poder rever → a ficha"""
    feita = {}
    def poe(A):
        f = acha(A, nome) or nasce(A, nome.strip()[:60])
        if oficio is not None: f['oficio'] = oficio
        if endereco: f['categoria'], f['grupo'], f['estante_de'] = endereco[0], endereco[1], 'bibliotecaria'
        poe_jeitos(f, nomes); feita['f'] = f; return A
    muda(poe); return feita['f']


_MAPA = {}          # o último mapa, e a versão do caderno de que ele foi feito


def mapa():
    """as do atendimento, prontas para quem procura pela palavra → {'A': elas · 'nomes': os nomes de cada uma, em palavras · 'por': palavra → as fichas que a têm num nome · 'V5': as
    palavras de 5 letras ou mais, e 'tam': as mesmas, por tamanho (o erro de digitação) · 'chave': chave do nome → ficha}"""
    A = do_atendimento(); v = cadernos.versao(CADERNO)
    if _MAPA.get('v') == v and v[1] is not None: return _MAPA['M']
    nomes, por, V5, tam = [], {}, set(), {}
    for i, a in enumerate(A):
        N = [w for w in (palavras(n) for n in [a['assunto']] + list(a.get('nomes') or [])) if w]; nomes.append(N)
        for w in set().union(*N):
            por.setdefault(w, []).append(i)
            if len(w) >= 5: V5.add(w)
    for w in sorted(V5): tam.setdefault(len(w), []).append(w)
    _MAPA.update(v=v, M={'A': A, 'nomes': nomes, 'por': por, 'V5': V5, 'tam': tam, 'chave': {chave(a['assunto']): a for a in A}})
    return _MAPA['M']


# ── de quem é, e para quem ──────────────────────────────────────────────────────────────────────

def do_robo(x, robo):
    """a ficha (ou a lição) é deste robô? É a do ofício dele, a que o toca, e a de todos. robo = um nome, ou a mesa inteira"""
    D = casa.donos(robo); return (x.get('robo') or x.get('oficio')) in D or any(r in (x.get('toca') or []) for r in D[:-1])


def para_quem(x, quem): return x.get('para') in casa.ve(quem)       # quem fala só recebe o que foi escrito para ele, ou para todos


def gemea(f, oficio, M=None):
    """a ficha da MESMA situação noutro ofício, ou None. A de todos serve a qualquer um; a de quem é só do dono é para ele"""
    C = (M or mapa())['chave']
    for p in dict.fromkeys((f.get('para'), 'dono', casa.TODOS)) if f.get('situacao') else ():
        g = C.get(chave(nome_da_situacao(dict(f, area=oficio, para=p))))
        if g and g.get('oficio') == oficio: return g


def a_dele(f, robo):
    """o Intelecto leu a ficha de todos, e quem responde tem a mesma situação nas palavras dele? Vale a dele"""
    return (f.get('oficio') == casa.TODOS and gemea(f, robo) or f) if f else f


LINGUAS = {'pt': 'português', 'es': 'espanhol'}


def nome_da_situacao(x):
    """o nome da ficha de uma situação leva o ofício, a língua e o para quem, por extenso ("pt" e "es", de duas letras, a memória não lê)"""
    return '%s (%s · %s · para %s)' % (x.get('situacao') or x.get('assunto'), x['area'], LINGUAS.get(x.get('lingua'), x.get('lingua') or '?'), x.get('para') or casa.TODOS)


def candidata(f):
    """a ficha como o Intelecto a lê na mesa, a mesma que a escola mostra: (o nome, o assunto em palavras). A que o dono ensinou não tem o assunto em palavras: mostra dois jeitos"""
    return f.get('situacao') or f['assunto'], f.get('em_palavras') or ' · '.join(list(f.get('nomes') or [])[:2])


def escolhas(nomes):
    """as opções de uma dúvida do Intelecto, numeradas para quem responde → (o texto, as fichas na ordem), ou (None, []) se alguma já não existe"""
    A = todas(); F = [acha(A, n) for n in nomes]
    if not F or not all(F): return None, []
    return '\n'.join('%d) %s — como dizem: %s' % (k + 1, f['assunto'], '; '.join(f.get('nomes', [])[:4]) or '—') for k, f in enumerate(F)), F


# ── os jeitos de dizer, e as aulas ──────────────────────────────────────────────────────────────

def jeito(t):
    """um jeito de dizer como a ficha o guarda: sem o lugar do nome do robô ({robo}, com a vírgula dele), os espaços arrumados, em minúsculas. None = não serve (vazio, só o nome do robô, ou comprido demais)"""
    t = re.sub(r'\s+', ' ', re.sub(r'\s*\{robo\}\s*[,:]?\s*', ' ', t or '')).strip(' ,.').lower()
    return t if chave(t) and len(t) <= JEITO else None


def poe_jeitos(f, jeitos):
    """põe jeitos de dizer na ficha → quantos entraram. Não entra o que ela já tem, nem o que é o próprio nome dela"""
    tem = {chave(n) for n in f['nomes']} | {chave(f['assunto'])}; novos = []
    for j in map(jeito, jeitos):
        if j and chave(j) not in tem: tem.add(chave(j)); novos.append(j)
    if novos: f['nomes'] = sorted({*f['nomes'], *novos})
    return len(novos)


def sem_nome(robo, texto):
    """a frase sem o nome do robô no começo ("Argus, confere a tela" → "confere a tela"): é ela que vira jeito de dizer"""
    t = texto or ''; return (re.sub(r'^\s*%s[\s,:]+' % re.escape(robo), '', t.strip(), flags=re.I) if robo else t).strip(' ?!.')


def ensina(frase, certa=None, nao=(), *, de):
    """O CAMINHO ÚNICO QUE ENSINA AS FICHAS: a frase É da ficha certa (mais um jeito de dizê-la), e NÃO É das que estão em nao (parece, e não é). O
    Intelecto as lê no próximo estudo. de = quem ensinou: 'dono' (o que ele achou) · 'stella' (o estudo) · 'motor' (quem pensou a resposta) → quantas mudaram"""
    fr = (frase or '').strip()[:120]; n = [0]
    if not fr: return 0
    def nas_fichas(A):
        f = acha(A, certa) if certa else None; n[0] = 0
        if f and poe_jeitos(f, [fr]): n[0] += 1; _aula(f, de)
        for g in nao:
            f = acha(A, g)
            if f and fr not in (f.get('nao_e') or []): f['nao_e'] = ((f.get('nao_e') or []) + [fr])[-30:]; n[0] += 1; _aula(f, de)
        return A if n[0] else None
    muda(nas_fichas); return n[0]


def _aula(f, de):
    """a ficha conta as aulas que recebeu, e de quem; a da escola do Intelecto conta também as que ele ainda não estudou"""
    f['aulas_de'] = dict(f.get('aulas_de') or {}, **{de: (f.get('aulas_de') or {}).get(de, 0) + 1})
    if na_escola(f): f['aulas'] = f.get('aulas', 0) + 1


def na_escola(f): return bool(f.get('de') == 'colheita' and f.get('situacao'))      # as que o Intelecto estuda: as de situação, da colheita
def aulas_pendentes(): return sum(f.get('aulas', 0) for f in todas())
def aulas_estudadas(): muda(lambda A: A if [f.pop('aulas') for f in A if f.get('aulas')] else None)      # o estudo terminou: a conta zera
