"""◉ OUVIR A FALA: o que a pessoa quis dizer, e o que se faz com isso. Uma leitura só, e duas curtas em volta.

    COM QUEM ELE FALA (com_quem, só com mais de um à mesa) → A LEITURA DA FALA (gaveta) → DE QUEM É O FATO que ela conta (de_quem, ao lado)

    DOIS LIVROS, e quem escolhe é o login (LIVRO_DE): o de ouvir o dono, dos robôs que trabalham com ele, e o de quem compra, que é o do atendimento
    a página que ele lê (pagina): quem está à mesa · quem responde (a ficha) · as situações (só quem compra) · o que anotar a mais · a conversa, e nela, por último, a fala de agora
    o que ele preenche, nesta ordem: 1 o que a pessoa quis dizer, e o que achou da última resposta · o que mais anota · 2 o assunto, e se contou, perguntou ou mandou · 3 o que se faz com isso
        · 4 qual situação é esta (só quem compra) → ◇ teve certeza? acabou · a dúvida é dele: pede mais da fila

O que ele disse de cada fala fica à mão para quem vem depois: entendeu · julgou · assunto · mandou · decidiu · anotou · hesitou · para_quem. O que fica com ela no histórico é pouco (o_que_fica), e
volta à mão se a fala esperou (volta). É a página "O INTELECTO · ele ouve" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import functools, re, threading
from . import livros, modelo, o_que_leu

LIVRO_DE = {'dono': 'ouvir-o-dono', 'cliente': 'situacao'}      # quem fala → o livro com que é ouvido
CANDIDATAS = 6                  # quantas situações o formulário de uma aula traz
DO_CATALOGO = 14                # quantas ele lê de cada vez, na conversa
LEVAS = 3                       # quantas vezes: 14 + 14 + 14, e um fim claro, "não achei"
DUVIDA = .5                     # a metade: com menos que isso, ele achou outra saída mais provável do que a que escreveu
DO_FAZER = ('ele', 'acao', 'que_acao', 'a_linha', 'o_que_fazer')            # as linhas do formulário em que ele diz o que se faz: só com as ferramentas de quem responde na mesa
DA_FICHA = ('mais_proxima', 'assunto_da_candidata', 'mesmo_assunto', 'bate')      # e as em que diz qual situação é esta: só quando a memória trouxe alguma
QUIS_DIZER = 'interpretacao'    # como se pede "logo depois do que ele quis dizer", a primeira linha de qualquer formulário de ouvir
ACHOU = {'está boa': {'veredito': 'bom'}, 'está errada': {'veredito': 'ruim'}, 'não entendeu o que ele disse': {'veredito': 'ruim', 'erro': 'entendeu'}, 'ajudou só em parte': {'veredito': 'misto'},
         'a voz está boa': {'da_voz': 'bom'}, 'a voz está ruim': {'da_voz': 'ruim'}}      # o que o dono achou da última resposta → o que a memória faz com isso (casos_da_conversa)


def _o_que_fazer(): from fonte import o_que_fazer; return o_que_fazer
def livro_de(quem): return LIVRO_DE.get(quem, LIVRO_DE['cliente'])      # ninguém vira dono por esquecimento


# ── A PÁGINA QUE ELE LÊ ─────────────────────────────────────────────────────────────────────────

def na_mesa(ficha): return 'QUEM RESPONDE:\n%s\n\n' % ficha if ficha else ''         # QUEM RESPONDE vem na frente, na leitura e na montagem


def a_conversa(frase, fio, quem):
    """O FIO DA CONVERSA e, por último, a fala a responder, cada uma com quem a disse. quem = 'dono' ou 'cliente', dito pela porta: ele só lê isto, e nunca decide quem é o dono"""
    return 'CONVERSA:\n' + ''.join('%s: %s\n' % (q, t) for q, t in fio) + (quem.capitalize() if quem in casa.ROBOS + (casa.STELLA,) else 'dono' if quem == 'dono' else 'cliente') + ': ' + frase


def pagina(frase, *, quem, ficha='', fio=(), mesa=(), situacoes=(), anota=''):
    """A PÁGINA INTEIRA, a mesma na conversa e na escola. A FALA VAI POR ÚLTIMO: é o que ele acabou de ler quando começa a escrever, e não o texto de uma ficha; e o que não muda de uma fala para a outra
    fica na frente, já lido"""
    return ('NA MESA: %s\n\n' % ', '.join(mesa) if mesa else '') + na_mesa(ficha) + ('SITUAÇÕES CANDIDATAS:\n%s\n\n' % '\n'.join('[%d] %s — %s' % (i, *c) for i, c in enumerate(situacoes, 1)) if situacoes else '') + anota + a_conversa(frase, fio, quem)


def _ditas(fio, quantas=4):
    """do fio, só o que foi dito em voz alta, as últimas (o que um robô pensou, ou fez, ninguém disse) → [(quem, o texto)]"""
    return [(q, ' '.join(str(t).split())[:300]) for q, t in fio if str(q).lower() in ('dono', 'robô', *casa.oficios())][-quantas:]


# ── COM QUEM ELE FALA ───────────────────────────────────────────────────────────────────────────

def com_quem(frase, mesa, falava='', fio=(), porta=modelo.PORTA):
    """→ os nomes da mesa a quem a fala é dita, na ordem da mesa; () = ninguém em especial: a conversa segue com quem falava. Falar SOBRE um robô não é chamá-lo. Que nomes estão ESCRITOS na
    fala, quem olha é o programa (ele "achava" nomes que não estavam lá); se cada um é chamado ou só citado, e se a fala é para todos, quem entende é ele"""
    livro, forma = livros.aula('com-quem-fala'); M = [str(m).capitalize() for m in mesa]; eu = str(falava).capitalize(); diz = ' '.join(str(frase or '').split()); dita = casa.sem_acento(diz).lower()
    escritos = [m for m in M if re.search(r'(?<![^\W_])%s(?![^\W_])' % re.escape(casa.sem_acento(m).lower()), dita)]
    falas = [(eu if q == 'robô' else q, t) for q, t in _ditas(fio)]
    forma = dict(forma, properties={**{m: {'type': 'string', 'enum': ['chamado', 'citado']} for m in escritos}, **forma['properties']}, required=[*escritos, *forma['required']])
    r = com_quem.leu = modelo.usa(porta)(livro, 'NA MESA: %s\nELE FALAVA COM: %s\nCONVERSA:\n%sdono: %s\nNOMES ESCRITOS NA FALA: %s' % (', '.join(M), eu or 'ninguém', ''.join('%s: %s\n' % x for x in falas), diz[:600], ', '.join(escritos) or 'nenhum'), forma, 80)[0]
    return tuple(M) if r.get('a_todos') == 'sim' else tuple(m for m in escritos if r.get(m) == 'chamado')


def _falou(mesa, nomes): return tuple(p for p in mesa if p in (nomes or []))


# ── A LEITURA DA FALA, UMA SÓ ────────────────────────────────────────────────────────────────────

def _onde(anota, faz, forma):
    """O QUE MAIS ELE ANOTA, e depois de qual linha do formulário: a que o pedido diz, ou a do que fazer → [(o campo, as saídas, o que é, a linha)]"""
    lugar = lambda l: l if l in forma['properties'] else next(iter(forma['properties']))
    return [(n, E, t, lugar((mais or ('o_que_fazer' if faz else 'assunto_do_pedido',))[0])) for n, E, t, *mais in anota]


def forma_da_leitura(forma, candidatas, faz=(), anota=()):
    """O FORMULÁRIO com o que ESTA fala permite, e nada mais: os números das situações que estão na mesa, as saídas de quem responde, e o que anotar a mais (as saídas, ou até quantas letras).
    É o mesmo na conversa e na escola"""
    P = {}; anota = _onde(anota, faz, forma)
    for c, x in forma['properties'].items():
        if c in DO_FAZER and not faz or c in DA_FICHA and not candidatas: continue
        P[c] = {'type': 'string', 'enum': [str(i + 1) for i in range(candidatas)]} if c == 'mais_proxima' else {'type': 'string', 'enum': list(faz)} if c == 'o_que_fazer' else x
        P.update((n, {'type': 'string', **({'enum': list(E)} if isinstance(E, tuple) else {'maxLength': E or 24})}) for n, E, _, onde in anota if onde == c)
    return dict(forma, properties=P, required=[k for k in P if k in forma['required'] or k in [x[0] for x in anota]])


def _le(porta, quem, forma, teto, **P):
    """uma leitura, com o livro de quem fala → (o formulário preenchido, os segundos, onde eles foram)"""
    f, seg, _, t = modelo.usa(porta, prazo=modelo.da_conversa())(livros.aula(livro_de(quem))[0], pagina(quem=quem, **P), forma, teto, **({'forcas': {'mais_proxima': r'\d'}} if P['situacoes'] else {}))
    return f, seg, ' · '.join('%s %.1f s (%s pedaços)' % (nome, t[c + '_ms'] / 1000, t.get(c + '_n', '?')) for nome, c in (('ler o pedido', 'prompt'), ('escrever a ficha', 'predicted')) if t.get(c + '_ms') is not None)


@functools.lru_cache(maxsize=256)
def _entende(frase, cands, ficha, fio, porta, mesa, quem, faz, anota, pensada, para):
    """→ (o formulário preenchido, os segundos, onde eles foram). A mesma fala com a mesma mesa não é lida duas vezes"""
    de_hoje = livros.aula(livro_de(quem))[1]; forma = forma_da_leitura(de_hoje, len(cands), faz, anota); linha = [*forma['properties']].index
    a_mais = ''.join('ANOTE TAMBÉM "%s" (logo depois de "%s"): %s\n\n' % (n, onde, t) for n, _, t, onde in sorted(_onde(anota, faz, de_hoje), key=lambda x: linha(x[0])))
    f, seg, tempos = _le(porta, quem, forma, 360 + sum(E // 2 for _, E, *_ in anota if isinstance(E, int)), frase=frase, ficha=ficha, fio=fio, mesa=mesa, situacoes=cands, anota=a_mais)
    f = _o_que_fazer().conclui(f, pensada); o_que_leu.guarda('ler', frase, dict(f, para=list(para)) if mesa else f, cands, ficha, quem); return f, seg, tempos


@functools.lru_cache(maxsize=256)
def _pede_mais(frase, cands, ficha, fio, porta, mesa, quem):
    """A DÚVIDA PEDE MAIS: as seguintes da fila, só com as linhas da situação. O que a pessoa quis dizer já está lido, e o livro e a página já estão na vaga dele: custa uma fração da leitura inteira"""
    forma = forma_da_leitura(livros.aula(livro_de(quem))[1], len(cands)); P = {c: x for c, x in forma['properties'].items() if c in DA_FICHA}
    f, seg, _ = _le(porta, quem, dict(forma, properties=P, required=list(P)), 120, frase=frase, ficha=ficha, fio=fio, mesa=mesa, situacoes=cands); o_que_leu.guarda('pedir mais', frase, f, cands, ficha, quem); return f, seg


def gaveta(frase, candidatas=(), quem_responde='', porta=modelo.PORTA, teto=CANDIDATAS, fio=(), mesa=(), faz=(), anota=(), pensada='', para=(), *, quem):
    """→ a posição da situação que é a desta fala · False: leu, e não é nenhuma, ou ficou em dúvida (a fala sobe) · None: NÃO LEU (desligado, ou não respondeu a tempo), ou não havia
    situação na mesa: com o dono, nunca há.

    candidatas = [(o nome da situação, do que ela trata)], a fila inteira, a mais perto na frente: ele lê `teto` de cada vez · quem_responde = a ficha dele · fio = a conversa até aqui · mesa = os nomes de
    quem está nela · para = a quem a fala é dita (com_quem) · faz = o que quem responde pode fazer · anota = ((o campo, as saídas, o que é), …) · pensada = a última fala do robô, se foi a cabeça que a fez ·
    quem = quem fala"""
    fila = tuple(tuple(c) for c in candidatas); mesa = tuple(mesa); fio = _com_o_nome(fio, quem_responde, mesa); u = _nova(frase)
    if mesa: u['para'] = _falou(mesa, para)      # dito antes de ler: não se perde se esta leitura falhar
    if not fila and not faz: u['ultima'] = 'o Intelecto não leu: a memória não tem candidata'; return None
    if not modelo.vivo(porta, prazo=2): u['ultima'] = 'o Intelecto não está ligado'; return None
    P = (str(quem_responde or ''), fio, porta, mesa, quem)
    try: f, seg, u['medida'] = _entende(frase or '', fila[:teto], *P, tuple(faz), tuple(anota), pensada, _falou(mesa, para))
    except Exception as e: u['ultima'] = 'o Intelecto não leu (%s: %s)' % (type(e).__name__, str(e)[:80]); return None
    _anota_o_que_disse(u, f, faz, anota); disse = u['entendeu'][:80]
    if not fila: u['ultima'] = 'o Intelecto leu em %.1f s ("%s")' % (seg, disse); return None
    L = [_desta_leva(f, fila[:teto])]
    while not _teve_certeza(L[-1]) and len(L) < LEVAS and fila[len(L) * teto:]:
        k = len(L) * teto
        try: f, s = _pede_mais(frase or '', fila[k:k + teto], *P)
        except Exception: break                  # não veio: vale o que já se leu
        L.append(_desta_leva(f, fila[k:k + teto], k)); seg += s
    return _qual_situacao(u, fila[:len(L) * teto], L, seg, disse)


def _com_o_nome(fio, ficha, mesa):
    """numa mesa, as falas de quem responde também levam o nome dele: sem isso, tudo parecia dito ao único nome da conversa"""
    eu = next((m for m in mesa if m.lower() == str(ficha).split('\n')[0].strip().lower()), 'robô'); return tuple((eu if q == 'robô' else q, t) for q, t in fio)


def _anota_o_que_disse(u, f, faz, anota):
    """1 O QUE ELE QUIS DIZER, e o que achou da última resposta · 2 CONTOU, PERGUNTOU OU MANDOU, e o assunto · 3 O QUE SE FAZ · O QUE MAIS ELE ANOTA"""
    pediu, acao = f.get('ele') in ('mandou', 'respondeu'), f.get('que_acao')
    u.update(leu=f, entendeu=quis_dizer(f), julgou=ACHOU.get(f.get('o_que_ele_achou'), {}), decidiu=f.get('o_que_fazer') if faz else None,
             mandou=None if not faz or pediu and acao == 'olhar' else pediu and acao in _o_que_fazer().TRABALHO, anotou={**{x[0]: f.get(x[0]) for x in anota}, **({'volta': 'a quem perguntou'} if f.get('ele') == 'respondeu' else {})})
    if f.get('assunto_do_pedido'): u['assunto'] = (' '.join(str(f['assunto_do_pedido']).split()), f.get('continua') != 'novo')


def quis_dizer(f):
    """A PRIMEIRA LINHA do formulário, inteira: a conversa e a página da escola a leem por aqui. No livro de ouvir o dono, ela é o fim de uma frase que já começa por ele: quem fala, quem diz é o login, e não a leitura"""
    diz = ' '.join(str(f.get('o_senhor') or '').split()); return 'O senhor ' + diz if diz else ' '.join(str(f.get(QUIS_DIZER) or '').split())


# ── QUAL SITUAÇÃO É ESTA (quem compra) ───────────────────────────────────────────────────────────────

def _desta_leva(f, cands, desde=0):
    """o que ele disse destas → (a posição na fila, ou None: nenhuma bate · a certeza, ou None: não veio, e a escolha vale como está · a outra que pesou, ou None: a dúvida é "esta, ou nenhuma?")"""
    n = str(f.get('mais_proxima') or ''); qual = lambda x: desde + int(x) - 1 if str(x).isdigit() and 1 <= int(x) <= len(cands) else None
    if qual(n) is None or f.get('bate') != 'sim': return None, None, None
    c = ((f.get('_forca') or {}).get('mais_proxima') or [(None, ())])[0]
    return qual(n), c[0], qual(max(((a, p) for a, p in c[1] if str(a) != n and (str(a) == '0' or qual(a) is not None)), key=lambda x: x[1], default=(None, 0))[0])


def _teve_certeza(x): return x[0] is not None and (x[1] is None or x[1] >= DUVIDA)      # abaixo da metade, ele pesou mais outra saída: A DÚVIDA É DELE, e a memória não responde com esta


def _qual_situacao(u, fila, L, seg, disse):
    """4 QUAL SITUAÇÃO É ESTA: de todas as levas, a leitura de mais certeza. fila = o que ele leu dela"""
    i, certeza, outra = max(L, key=lambda x: (_teve_certeza(x), x[0] is not None, x[1] or 0)); vezes = ', em %d levas' % len(L) if len(L) > 1 else ''
    if i is None: u['ultima'] = 'o Intelecto: nenhuma das %d candidatas bate%s · em %.1f s ("%s")' % (len(fila), vezes, seg, disse); return False
    if _teve_certeza((i, certeza)): u['ultima'] = 'o Intelecto leu %s em %.1f s%s (%s) ("%s")' % (fila[i][0], seg, vezes, 'a certeza dele: %.2f' % certeza if certeza else 'sem a certeza', disse); return i
    u['hesitou'] = (i,) if outra is None else (i, outra)
    u['ultima'] = 'o Intelecto ficou em DÚVIDA: escolheu %s com certeza %.2f (abaixo de %.2f: ele pesou mais outra saída) — a outra: %s%s · em %.1f s ("%s")' % (fila[i][0], certeza, DUVIDA, fila[outra][0] if outra is not None else 'nenhuma', vezes, seg, disse); return False


# ── O QUE ELE DISSE DE CADA FALA ────────────────────────────────────────────────────────────────────

GUARDA = 12                     # as últimas: duas falas quase juntas não apagam uma à outra
FALTA_O_NOME = 'Ele não disse de quem fala, e na conversa também não está: falta perguntar quem é.'      # DE QUEM É O FATO? não sei: quem pensa fica sabendo, e pergunta
_LIDAS = {}                     # a fala → o que ele leu nela
_AGORA = threading.local()      # a fala de que esta linha de execução trata, e o que se contou da montagem dela: dois robôs montam ao mesmo tempo, e cada um conta a sua


def _nova(frase):
    if getattr(_AGORA, 'frase', None) != frase: _AGORA.montou = ''
    _LIDAS.pop(frase, None); u = _LIDAS[frase] = {}; _AGORA.frase = frase
    while len(_LIDAS) > GUARDA: _LIDAS.pop(next(iter(_LIDAS)), None)
    return u


def _desta(frase=None):
    """o que ele leu nesta fala ({} = não a leu); sem dizer qual: a de que esta linha está tratando, ou a última"""
    if frase is None: return _LIDAS.get(getattr(_AGORA, 'frase', None)) or next(iter(list(_LIDAS.values())[-1:]), {})
    if frase in _LIDAS: _AGORA.frase = frase
    return _LIDAS.get(frase) or {}


def leu(frase): return _desta(frase).get('leu') or {}                        # o formulário inteiro, como ele o preencheu
def entendeu(frase): u = _desta(frase or ''); return ' '.join(x for x in (u.get('entendeu'), u.get('falta')) if x) if u.get('entendeu') else ''        # O QUE ELE QUIS DIZER, em uma frase ("Quero" → "O senhor quer ver o versículo que vem depois"), e o que falta saber; '' = não leu esta
def julgou(frase): return _desta(frase or '').get('julgou')                  # O QUE ELE ACHOU da última resposta: {'veredito', 'erro', 'da_voz'} · {}: não disse · None: não leu esta
def assunto(frase=None): return _desta(frase).get('assunto')                 # (o assunto, a fala continua o de antes?), ou None
def mandou(frase): return _desta(frase or '').get('mandou')                  # MANDOU FAZER? True · False: só conversa, ou pergunta · None: pediu para olhar, ou ele não leu esta
def decidiu(frase): return _desta(frase or '').get('decidiu')                # O QUE SE FAZ: uma ferramenta, 'conversar' ou 'outra coisa'; None: não leu esta
def anotou(frase): return _desta(frase or '').get('anotou') or {}            # o que mais anotou · 'volta': a fala volta a quem perguntou
def hesitou(): return _desta().get('hesitou')                                # A DÚVIDA: (a que escolheu, a outra que pesou), as posições na fila; uma só: "esta, ou nenhuma?"
def para_quem(): return _desta().get('para')                                 # os nomes a quem a fala é dita; None: não leu com a mesa
def falta_o_nome(frase): _desta(frase)['falta'] = FALTA_O_NOME
def respondeu(frase, f):
    """QUEM RESPONDEU JÁ ENTENDEU, no mesmo pedido em que falou (querer.conversa): a primeira linha dele vale até a leitura inteira chegar, e ela toma o lugar"""
    u = _LIDAS.get(frase)
    if u is None: u = _nova(frase)
    u['entendeu'] = quis_dizer(f); u['ultima'] = 'entendeu e respondeu num pedido só ("%s")' % u['entendeu'][:80]


def vai_ler(frase): _nova(frase)                                            # o que se leu da mesma frase noutra hora não vale para a de agora
def nao_leu(frase, e): u = _LIDAS.setdefault(frase, {}); u['ultima'] = ' · '.join(x for x in (u.get('ultima'), 'a leitura parou (%s: %s)' % (type(e).__name__, str(e)[:120])) if x)      # o erro em volta dela também vai ao registro


def o_que_fica(frase):
    """o que desta leitura vai com a fala ao histórico: o que ele quis dizer, e o que pareceu servir. É o que quem pensa usa quando a resposta só chega depois → {} = não leu esta"""
    f = leu(frase); return dict({'entendeu': entendeu(frase)}, **{k: f[k] for k in ('ele', 'acao', 'o_que_fazer') if f.get(k)}) if entendeu(frase) else {}


def volta(frase, ficou, assunto_=None):
    """A LEITURA VOLTA À MÃO, como ficou no histórico: a fala esperou a cabeça, ou o PC religou, e não se lê outra vez"""
    if ficou and not _desta(frase): _nova(frase).update(leu=dict(ficou), entendeu=ficou['entendeu'], decidiu=ficou.get('o_que_fazer'), **({'assunto': tuple(assunto_)} if assunto_ else {}))


def conta_a_montagem(t): _AGORA.montou = t                                   # o que se diz, no registro, da fala montada com frases prontas


def ultima():
    """o que foi feito com a última fala, para o registro da conversa: o que a bibliotecária trouxe, o que ele leu, e como se montou a resposta"""
    import bibliotecaria; u = _desta(); a = u.get('assunto')
    return bibliotecaria.ultima() + (u.get('ultima') or 'não leu') + ''.join(x for x in (' [%s]' % u['medida'] if u.get('medida') else '', ' · o que fazer: %s' % u['decidiu'] if u.get('decidiu') else '', ' · a fala é para: %s' % (', '.join(u['para']) or 'ninguém em especial') if 'para' in u else '',
        ' · da última resposta: %s' % u['leu']['o_que_ele_achou'] if u.get('julgou') else '', ' · o assunto: %s (%s)' % (a[0], 'continua' if a[1] else 'novo') if a else '', *(' · %s: %s' % x for x in (u.get('anotou') or {}).items()), getattr(_AGORA, 'montou', '')))


# ── DE QUEM É O FATO ────────────────────────────────────────────────────────────────────────────

def de_quem(frase, conhecidas=(), fio=(), porta=modelo.PORTA):
    """DE QUEM É O FATO que a fala conta, se DURA e PARA QUEM VALE → {'fato', 'corrige': a fala diz que uma coisa de antes está errada?, 'de_quem': uma pessoa, um conjunto, 'quem ouve', ou 'não sei', 'quem',
    'dura', 'vale_para': todos, ou com quem ele fala (um pedido de como tratá-lo), 'cita': a pessoa conhecida de que ela fala}. conhecidas = as pessoas e os conjuntos de que ele já contou ·
    fio = a conversa até aqui: é nela que "ele" e "ela" têm nome"""
    livro, forma = livros.aula('de-quem-e'); K = [str(k) for k in conhecidas]; forma = dict(forma, properties=dict(forma['properties'], cita={'type': 'string', 'enum': [*K, 'ninguém']})); antes = _ditas(fio, 2)
    return modelo.usa(porta)(livro, '%s%sO senhor disse: "%s"' % ('AS PESSOAS E OS CONJUNTOS DE QUE ELE JÁ FALOU:\n%s\n' % '\n'.join('- ' + k for k in K) if K else '',
        'A CONVERSA DE ANTES (só para saber de quem ele fala agora):\n%s\n' % '\n'.join('%s: %s' % x for x in antes) if antes else '', ' '.join(str(frase or '').split())[:600]), forma, 240)[0]
