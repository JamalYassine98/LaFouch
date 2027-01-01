"""AS PALAVRAS DA FRASE: frases novas montadas por molde, em português e em espanhol; ela acha as palavras de uma classe (os nomes, os artigos, os adjetivos…). O programa escolhe cada palavra, e
por isso a resposta certa vem pronta.

    começa uma língua → sorteia um molde → põe as palavras no molde → ◇ é nova? → acha a resposta certa → guarda → ◇ já tem a parte da língua? → embaralha

É a página "MONTA A FRASE POR MOLDE" do circuito. As palavras moram em perguntas_vocabulario.py."""
import random, re
from perguntas_novas import PERDIDAS, pedacos, sem_marcas
from perguntas_vocabulario import ARTIGOS, COMO_FICOU, CONJUNCOES, DE, DIA, DO_MODO, DO_SISTEMA, FICOU, GRUPOS, HORA, LIGA, NOMES, NOS, NUMEROS, ORDINAIS, PREPOSICOES, PRONOMES, QUERO, SISTEMAS

REPETIDAS = 400                                                  # quantas repetidas um molde pode dar, até sair do sorteio
VAZIAS = .25                                                     # a parte das frases que pode não ter a classe pedida: ela também aprende a dizer "nenhum"
CLASSES = ('substantivos', 'artigos', 'adjetivos', 'numerais', 'adverbios', 'preposicoes', 'conjuncoes')      # o que uma prova pode pedir
NAO_EXISTE = re.compile(r'\b(de|em) (o|a|os|as)\b|\bde el\b')    # "de o estoque": ninguém fala assim, e a frase não entra


def gerar(n, livros, provas, semente=15, lg_lista=('pt', 'es'), chave='substantivos'):
    """n frases novas, em partes iguais de cada língua → as perguntas. livros = {a língua: o livro aberto} · provas = as frases já escritas · chave = a classe que a prova pede"""
    R = random.Random(semente); visto = {sem_marcas(p) for p in provas}; P = []; parte = n // len(lg_lista)
    for lg in lg_lista:
        livro = sem_marcas(livros[lg]); tem = vazias = perdidas = 0; vivos = list(MOLDES); repetidas = dict.fromkeys(MOLDES, 0)
        while tem < parte and vivos and perdidas < PERDIDAS:
            molde = R.choice(vivos); frase, nomes, tipos = MOLDES[molde](R, lg); perdidas += 1
            if NAO_EXISTE.search(frase): continue
            k = sem_marcas(frase)
            if k in visto or any(p in livro for p in pedacos(frase)):
                repetidas[molde] += 1
                if repetidas[molde] > REPETIDAS: vivos.remove(molde)
                continue
            certa = da_classe(lg, chave, frase, nomes)
            if not certa:
                if vazias >= max(1, int(parte * VAZIAS)): continue
                vazias += 1
            visto.add(k); tem += 1; perdidas = 0
            P.append({'frase': frase, 'lingua': lg, 'gabarito': {chave: certa}, 'molde': molde, 'classes': tipos, 'no_livro': all(re.search(r'\b%s\b' % re.escape(sem_marcas(x)), livro) for x in nomes)})
    R.shuffle(P); return P


def da_classe(lg, chave, frase, nomes):
    """a resposta certa: as palavras da frase que são da classe pedida, na ordem em que aparecem"""
    if chave == 'substantivos': return nomes
    junta = lambda L: {x for grupo in L for x in grupo}
    desta = {'artigos': junta(a.values() for a in ARTIGOS[lg].values()), 'adjetivos': junta([a for g in GRUPOS[lg].values() for a in g.get('como') or []] + COMO_FICOU[lg]), 'numerais': junta(NUMEROS[lg]) | junta(ORDINAIS[lg]),
             'adverbios': {*junta(DIA[lg].values()), *HORA[lg], *junta(m for _, _, m in DO_MODO[lg])}, 'preposicoes': {*PREPOSICOES[lg], 'de'}, 'conjuncoes': {*CONJUNCOES[lg]}}[chave]
    fora = {x.lower() for x in nomes}
    return [t for t in re.findall(r'\w+', frase) if t.lower() in desta and t.lower() not in fora]


# ── AS PALAVRAS, COMBINANDO ───

def _os_que(lg, tem): return [g for g, x in GRUPOS[lg].items() if x.get(tem)]      # os grupos que têm isto ("fiz", "manda", "quero"…)


def _nome(R, lg, grupo, n=None, fora=''):
    """um nome deste grupo → (a palavra, o gênero, s ou p). n = None: sorteia; o que só se diz de um jeito fica nele, e com n = 's' não entra · fora = a coisa que já está na frase"""
    e = R.choice([e for e in GRUPOS[lg][grupo]['nomes'] if fora not in e and not (n == 's' and not e[0] or n == 'p' and not e[1])]); g = R.choice('mf') if e[2] == 'mf' else e[2]
    n = n or ('p' if not e[0] else 's' if not e[1] else 'p' if R.random() < .4 else 's'); return e[n == 'p'], g, n


def _artigo(R, lg, g, n, qual=''): return ARTIGOS[lg][qual or R.choice('di')][g, n]                       # o, ou um
def _deste(a, g, n): return a[2 * (n == 'p') + (g == 'f')]                                               # o adjetivo, combinando
def _adjetivo(R, lg, grupo, g, n): return _deste(R.choice(GRUPOS[lg][grupo]['como']), g, n)
def _faz(R, lg, grupo, n, fora=''): return R.choice([v for v in GRUPOS[lg][grupo]['faz'] if fora not in v])[n == 'p']


def _quando(R, lg, tempo='foi', sempre=True):
    """quando: o dia, a hora, ou os dois ("ontem cedo"), no tempo do verbo. sempre = False: metade das vezes, nada"""
    if not sempre and R.random() < .5: return ''
    dia, hora = R.choice(DIA[lg][tempo]), R.choice(HORA[lg]); cedo = '%s %s' % (dia, HORA[lg][0]); return ' ' + R.choice([dia, dia, hora, cedo] if tempo == 'foi' else [dia, cedo])


# ── OS MOLDES: cada um faz UMA frase → (a frase, os nomes que há nela, o tipo de cada um) ───

def _o_cliente_chegou_hoje(R, lg):
    c = R.choice(list(GRUPOS[lg])); w, g, n = _nome(R, lg, c)
    return '%s %s %s%s' % (_artigo(R, lg, g, n, 'd' if c in ('sentimento', 'tempo') else ''), w, _faz(R, lg, c, n), _quando(R, lg)), [w], [c]


def _marta_confere_o_preco(R, lg):
    quem = R.choice(NOMES); c = R.choice(_os_que(lg, 'manda')); w, g, n = _nome(R, lg, c)
    return '%s, %s %s %s' % (quem, R.choice(GRUPOS[lg][c]['manda']), _artigo(R, lg, g, n, 'd'), w), [quem, w], ['nome', c]


def _quero_uma_lente_nova(R, lg):
    c = R.choice(_os_que(lg, 'quero')); w, g, n = _nome(R, lg, c); adj = _adjetivo(R, lg, c, g, n)
    return '%s %s%s %s' % (R.choice(QUERO[lg]), '' if n == 'p' and R.random() < .5 else _artigo(R, lg, g, n) + ' ', w, adj), [w], [c]


def _comprei_duas_lentes(R, lg):
    c = R.choice(_os_que(lg, 'fiz')); w, g, _ = _nome(R, lg, c, 'p')
    return '%s %s %s' % (R.choice(GRUPOS[lg][c]['fiz']), R.choice(NUMEROS[lg])[g == 'f'], w), [w], [c]


def _marta_chegou_ontem(R, lg):
    quem, faz, c = (R.choice(NOMES), _faz(R, lg, 'pessoa', 's'), 'nome') if R.random() < .5 else (R.choice(SISTEMAS), R.choice(DO_SISTEMA[lg]), 'sistema')
    return '%s %s%s' % (quem, faz, _quando(R, lg)), [quem], [c]


def _a_armacao_de_metal_chegou(R, lg):
    coisa = R.choice(list(DE[lg])); e = next(e for e in GRUPOS[lg]['objeto']['nomes'] if coisa in e); n = 'p' if not e[0] or R.random() < .4 else 's'; de = R.choice(DE[lg][coisa]); w = e[n == 'p']
    return '%s %s de %s %s' % (_artigo(R, lg, e[2], n), w, de, _faz(R, lg, 'objeto', n)), [w, de], ['objeto', 'de+nome']


def _preciso_de_ajuda(R, lg):
    c = R.choice(_os_que(lg, 'quero')); w, g, n = _nome(R, lg, c)
    return '%s %s%s' % (R.choice(QUERO[lg]), '' if n == 'p' and R.random() < .5 else _artigo(R, lg, g, n) + ' ', w), [w], [c]


def _o_preco_e_o_prazo_mudaram(R, lg):
    """duas coisas do mesmo grupo: fizeram ("… e …"), ou pede-se uma delas ("… ou …")"""
    escolhe = R.random() < .3; c = R.choice(_os_que(lg, 'quero') if escolhe else list(GRUPOS[lg])); a = _nome(R, lg, c, 's'); b = _nome(R, lg, c, 's', fora=a[0])
    qual = 'd' if c in ('sentimento', 'tempo') else R.choice('di'); A, B = ('%s %s' % (_artigo(R, lg, x[1], 's', qual), x[0]) for x in (a, b))
    return ('%s %s %s %s' % (QUERO[lg][0], A, CONJUNCOES[lg][2], B) if escolhe else '%s %s %s %s' % (A, CONJUNCOES[lg][0], B, _faz(R, lg, c, 'p'))), [a[0], b[0]], [c, c]


def _ele_chegou_cedo(R, lg):
    p = R.choice(PRONOMES[lg]); return '%s %s%s' % (p[0], _faz(R, lg, 'pessoa', p[2]), _quando(R, lg)), [], ['-']


def _voltamos_amanha(R, lg):
    tempo = R.choice(['foi', 'vai']); return R.choice(NOS[lg][tempo]) + _quando(R, lg, tempo), [], ['-']


def _ela_respondeu_bem(R, lg):
    p = R.choice(PRONOMES[lg]); um, varios, modos = R.choice(DO_MODO[lg]); dia = ' ' + R.choice(DIA[lg]['foi']) if R.random() < .5 else ''
    return '%s %s %s%s' % (p[0], varios if p[2] == 'p' else um, R.choice(modos), dia), [], ['-']


def _ela_ficou_contente(R, lg):
    p = R.choice(PRONOMES[lg]); dia = ' ' + R.choice(DIA[lg]['foi']) if R.random() < .5 else ''
    return '%s %s %s%s' % (p[0], FICOU[lg][p[2] == 'p'], _deste(R.choice(COMO_FICOU[lg]), p[1], p[2]), dia), [], ['-']


def _quero_o_estojo_com_a_lente(R, lg):
    c1, k, c2 = R.choice(LIGA); a = _nome(R, lg, c1); b = _nome(R, lg, c2, None if k == 1 else 's', fora=a[0])
    comeco = R.choice(QUERO[lg][:1] + GRUPOS[lg][c1]['fiz'])
    return '%s %s %s %s %s %s' % (comeco, _artigo(R, lg, *a[1:]), a[0], PREPOSICOES[lg][k], _artigo(R, lg, *b[1:], 'd'), b[0]), [a[0], b[0]], [c1, c2]


def _a_lente_chegou_mas_o_estojo_sumiu(R, lg):
    c = R.choice(list(GRUPOS[lg])); a = _nome(R, lg, c); b = _nome(R, lg, c, fora=a[0]); fa = _faz(R, lg, c, a[2]); fb = _faz(R, lg, c, b[2], fora=fa)
    return '%s %s %s %s %s %s %s' % (_artigo(R, lg, *a[1:], 'd'), a[0], fa, R.choice(CONJUNCOES[lg][:2]), _artigo(R, lg, *b[1:], 'd'), b[0], fb), [a[0], b[0]], [c, c]


def _o_primeiro_cliente_chegou(R, lg):
    c = R.choice(['pessoa', 'objeto', 'papel', 'servico', 'lugar']); w, g, _ = _nome(R, lg, c, 's')
    return '%s %s %s %s' % (_artigo(R, lg, g, 's', 'd'), R.choice(ORDINAIS[lg])[g == 'f'], w, _faz(R, lg, c, 's')), [w], [c]


def _a_lente_nova_chegou(R, lg):
    c = R.choice(_os_que(lg, 'como')); w, g, n = _nome(R, lg, c)
    return '%s %s %s %s' % (_artigo(R, lg, g, n), w, _adjetivo(R, lg, c, g, n), _faz(R, lg, c, n)), [w], [c]


MOLDES = {'sujeito+verbo+tempo': _o_cliente_chegou_hoje, 'nome+ordem+coisa': _marta_confere_o_preco, 'quero+coisa+adjetivo': _quero_uma_lente_nova, 'verbo+número+coisa': _comprei_duas_lentes,
          'nome+verbo+tempo': _marta_chegou_ontem, 'coisa de coisa+verbo': _a_armacao_de_metal_chegou, 'preciso de+coisa': _preciso_de_ajuda, 'duas coisas+verbo': _o_preco_e_o_prazo_mudaram,
          'sem nome: pronome+verbo+tempo': _ele_chegou_cedo, 'sem nome: verbo+tempo': _voltamos_amanha, 'sem nome: pronome+verbo+como': _ela_respondeu_bem, 'sem nome: pronome+ficou+adjetivo': _ela_ficou_contente,
          'coisa+prep+coisa': _quero_o_estojo_com_a_lente, 'duas orações com conjunção': _a_lente_chegou_mas_o_estojo_sumiu, 'ordinal+coisa+verbo': _o_primeiro_cliente_chegou,
          'coisa+adjetivo+verbo': _a_lente_nova_chegou}      # o nome sai no boletim da prova (a nota de cada molde)
