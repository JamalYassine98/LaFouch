"""◉ OUVIR A FALA: o que a pessoa quis dizer, e o que se faz com isso. Uma leitura só, com o livro Situação, e duas curtas em volta.

    COM QUEM ELE FALA (com_quem, só com mais de um à mesa) → A LEITURA DA FALA (gaveta) → DE QUEM É O FATO que ela conta (de_quem, ao lado)

    a página que ele lê: quem responde (a ficha) · a conversa · as situações que a memória trouxe · o que anotar a mais
    o que ele preenche, nesta ordem: 1 o que a pessoa quis dizer · 2 se contou, perguntou ou mandou, e de que assunto · o que mais anota · 3 o que se faz com isso · 4 qual situação é esta
    → ◇ leu? · ◇ a dúvida é dele

O que ele disse de cada fala fica à mão para quem vem depois: entendeu · assunto · mandou · decidiu · anotou · hesitou · para_quem. É a página "O INTELECTO · ele ouve" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import functools, re, threading
from . import livros, modelo, o_que_leu

CANDIDATAS = 6                  # quantas situações o formulário de uma aula traz
DO_CATALOGO = 14                # quantas a bibliotecária põe na mesa, na conversa
DUVIDA = .5                     # a metade: com menos que isso, ele achou outra saída mais provável do que a que escreveu
DO_FAZER = ('ele', 'acao', 'que_acao', 'a_linha', 'o_que_fazer')            # as linhas do formulário em que ele diz o que se faz: só com as ferramentas de quem responde na mesa
DA_FICHA = ('mais_proxima', 'assunto_da_candidata', 'mesmo_assunto', 'bate')      # e as em que diz qual situação é esta: só quando a memória trouxe alguma


def _o_que_fazer(): from fonte import o_que_fazer; return o_que_fazer


# ── A PÁGINA QUE ELE LÊ ─────────────────────────────────────────────────────────────────────────

def na_mesa(ficha): return 'QUEM RESPONDE:\n%s\n\n' % ficha if ficha else ''         # QUEM RESPONDE vem na frente, na leitura e na montagem


def a_conversa(frase, fio, quem):
    """O FIO DA CONVERSA e, por último, a fala a responder, cada uma com quem a disse. quem = 'dono' ou 'cliente', dito pela porta: ele só lê isto, e nunca decide quem é o dono"""
    return 'CONVERSA:\n' + ''.join('%s: %s\n' % (q, t) for q, t in fio) + ('dono' if quem == 'dono' else 'cliente') + ': ' + frase


# ── COM QUEM ELE FALA ───────────────────────────────────────────────────────────────────────────

def com_quem(frase, mesa, falava='', fio=(), porta=modelo.PORTA):
    """→ os nomes da mesa a quem a fala é dita, na ordem da mesa; () = ninguém em especial: a conversa segue com quem falava. Falar SOBRE um robô não é chamá-lo. Que nomes estão ESCRITOS na
    fala, quem olha é o programa (ele "achava" nomes que não estavam lá); se cada um é chamado ou só citado, e se a fala é para todos, quem entende é ele"""
    livro, forma = livros.aula('com-quem-fala'); M = [str(m).capitalize() for m in mesa]; eu = str(falava).capitalize(); diz = ' '.join(str(frase or '').split()); dita = casa.sem_acento(diz).lower()
    escritos = [m for m in M if re.search(r'(?<![^\W_])%s(?![^\W_])' % re.escape(casa.sem_acento(m).lower()), dita)]
    falas = [(n if n in M else 'dono', ' '.join(str(t).split())[:300]) for n, t in ((eu if q == 'robô' else str(q).capitalize(), t) for q, t in fio) if n in M or n == 'Dono'][-4:]      # (o que um robô pensou não vai: ele não disse)
    forma = dict(forma, properties={**{m: {'type': 'string', 'enum': ['chamado', 'citado']} for m in escritos}, **forma['properties']}, required=[*escritos, *forma['required']])
    r = com_quem.leu = modelo.usa(porta)(livro, 'NA MESA: %s\nELE FALAVA COM: %s\nCONVERSA:\n%sdono: %s\nNOMES ESCRITOS NA FALA: %s' % (', '.join(M), eu or 'ninguém', ''.join('%s: %s\n' % x for x in falas), diz[:600], ', '.join(escritos) or 'nenhum'), forma, 80)[0]
    return tuple(M) if r.get('a_todos') == 'sim' else tuple(m for m in escritos if r.get(m) == 'chamado')


def _falou(mesa, nomes): return tuple(p for p in mesa if p in (nomes or []))


# ── A LEITURA DA FALA, UMA SÓ ────────────────────────────────────────────────────────────────────

def _onde(anota, faz):
    """O QUE MAIS ELE ANOTA, e depois de qual linha do formulário: a que o pedido diz, ou a do que fazer → [(o campo, as saídas, o que é, a linha)]"""
    return [(n, E, t, (mais or ('o_que_fazer' if faz else 'assunto_do_pedido',))[0]) for n, E, t, *mais in anota]


def forma_da_leitura(forma, candidatas, faz=(), anota=()):
    """O FORMULÁRIO com o que ESTA fala permite, e nada mais: os números das situações que estão na mesa, as saídas de quem responde, e o que anotar a mais (as saídas, ou até quantas letras).
    É o mesmo na conversa e na escola"""
    P = {}; anota = _onde(anota, faz)
    for c, x in forma['properties'].items():
        if c in DO_FAZER and not faz or c in DA_FICHA and not candidatas: continue
        P[c] = {'type': 'string', 'enum': [str(i + 1) for i in range(candidatas)]} if c == 'mais_proxima' else {'type': 'string', 'enum': list(faz)} if c == 'o_que_fazer' else x
        P.update((n, {'type': 'string', **({'enum': list(E)} if isinstance(E, tuple) else {'maxLength': E or 24})}) for n, E, _, onde in anota if onde == c)
    return dict(forma, properties=P, required=[k for k in P if k in forma['required'] or k in [x[0] for x in anota]])


@functools.lru_cache(maxsize=256)
def _entende(frase, cands, ficha, fio, porta, mesa, quem, faz, anota, pensada, para):
    """→ (o formulário preenchido, os segundos, onde eles foram). A mesma fala com a mesma mesa não é lida duas vezes"""
    livro, forma = livros.aula('situacao'); forma = forma_da_leitura(forma, len(cands), faz, anota)
    eu = next((m for m in mesa if m.lower() == str(ficha).split('\n')[0].strip().lower()), '')      # numa mesa, as falas de quem responde também levam o nome dele: sem isso, tudo parecia dito ao único nome da conversa
    if eu: fio = tuple((eu if q == 'robô' else q, t) for q, t in fio)
    pagina = ('NA MESA: %s\n\n' % ', '.join(mesa) if mesa else '') + na_mesa(ficha) + a_conversa(frase, fio, quem) + '\n\nSITUAÇÕES CANDIDATAS:\n' + ('\n'.join('[%d] %s — %s' % (i + 1, n, a) for i, (n, a) in enumerate(cands)) or '(nenhuma)')
    pagina += ''.join('\n\nANOTE TAMBÉM "%s" (logo depois d%s %s): %s' % (n, 'a' if onde.endswith('cao') else 'o', onde, t) for n, _, t, onde in sorted(_onde(anota, faz), key=lambda x: [*forma['properties']].index(x[0])))
    f, seg, _, t = modelo.usa(porta, prazo=modelo.da_conversa())(livro, pagina, forma, 360 + sum(E // 2 for _, E, *_ in anota if isinstance(E, int)), forcas={'mais_proxima': r'\d'})
    tempos = ' · '.join('%s %.1f s (%s pedaços)' % (nome, t[c + '_ms'] / 1000, t.get(c + '_n', '?')) for nome, c in (('ler o pedido', 'prompt'), ('escrever a ficha', 'predicted')) if t.get(c + '_ms') is not None)
    f = _o_que_fazer().conclui(f, pensada); o_que_leu.guarda('ler', frase, dict(f, para=list(para)) if mesa else f, cands, ficha, quem, fio); return f, seg, tempos


def gaveta(frase, candidatas, quem_responde='', porta=modelo.PORTA, teto=CANDIDATAS, fio=(), mesa=(), faz=(), anota=(), pensada='', para=(), *, quem):
    """→ a posição da situação que é a desta fala · False: leu, e não é nenhuma, ou ficou em dúvida (a fala sobe) · None: NÃO LEU (desligado, ou não respondeu a tempo), ou não havia
    situação na mesa.

    candidatas = [(o nome da situação, do que ela trata)] · quem_responde = a ficha dele · fio = a conversa até aqui · mesa = os nomes de quem está nela · para = a quem a fala é dita
    (com_quem) · faz = o que quem responde pode fazer · anota = ((o campo, as saídas, o que é), …) · pensada = a última fala do robô, se foi a cabeça que a fez · quem = quem fala"""
    cands = tuple(tuple(c) for c in candidatas)[:teto]; mesa = tuple(mesa); u = _nova(frase)
    if mesa: u['para'] = _falou(mesa, para)      # dito antes de ler: não se perde se esta leitura falhar
    if not cands and not faz: u['ultima'] = 'o Intelecto não leu: a memória não tem candidata'; return None
    if not modelo.vivo(porta, prazo=2): u['ultima'] = 'o Intelecto não está ligado'; return None
    try: f, seg, u['medida'] = _entende(frase or '', cands, str(quem_responde or ''), tuple(tuple(x) for x in fio), porta, mesa, quem, tuple(faz), tuple(anota), pensada, _falou(mesa, para))
    except Exception as e: u['ultima'] = 'o Intelecto não leu (%s: %s)' % (type(e).__name__, str(e)[:80]); return None
    _anota_o_que_disse(u, f, faz, anota); return _qual_situacao(u, f, cands, seg, ', com a ficha de quem responde,' if quem_responde else '')


def _anota_o_que_disse(u, f, faz, anota):
    """1 O QUE ELE QUIS DIZER · 2 CONTOU, PERGUNTOU OU MANDOU, e o assunto · 3 O QUE SE FAZ · O QUE MAIS ELE ANOTA"""
    pediu, acao = f.get('ele') in ('mandou', 'respondeu'), f.get('que_acao')
    u.update(leu=f, entendeu=str(f.get('interpretacao') or '').strip(), decidiu=f.get('o_que_fazer') if faz else None, mandou=None if not faz or pediu and acao == 'olhar' else pediu and acao in _o_que_fazer().TRABALHO,
             anotou={**{x[0]: f.get(x[0]) for x in anota}, **({'volta': 'a quem perguntou'} if f.get('volta') else {})})
    if f.get('assunto_do_pedido'): u['assunto'] = (' '.join(str(f['assunto_do_pedido']).split()), f.get('continua') != 'novo')


def _qual_situacao(u, f, cands, seg, com_a_ficha):
    """4 QUAL SITUAÇÃO É ESTA → ◇ A DÚVIDA É DELE: escreveu o número com certeza abaixo da metade, então pesou mais outra saída, e a memória não responde com esta"""
    disse = str(f.get('interpretacao', f))[:80]; n = str(f.get('mais_proxima') or ''); qual = lambda x: int(x) - 1 if str(x).isdigit() and 1 <= int(x) <= len(cands) else None; i = qual(n)
    if not cands: u['ultima'] = 'o Intelecto leu, sem candidata da memória, em %.1f s ("%s")' % (seg, disse); return None
    if i is None or f.get('bate') != 'sim': u['ultima'] = 'o Intelecto: nenhuma das %d candidatas bate (a mais perto: %s) · em %.1f s ("%s")' % (len(cands), cands[i][0] if i is not None else None, seg, disse); return False
    c = ((f.get('_forca') or {}).get('mais_proxima') or [None])[0]      # (a certeza, as alternativas); None: não veio, e a escolha vale como está
    if not c or c[0] >= DUVIDA: u['ultima'] = 'o Intelecto leu %s%s em %.1f s (%s) ("%s")' % (cands[i][0], com_a_ficha, seg, 'a certeza dele: %.2f' % c[0] if c else 'sem a certeza', disse); return i
    outra = qual(max(((a, p) for a, p in c[1] if str(a) != n and (str(a) == '0' or qual(a) is not None)), key=lambda x: x[1], default=(None, 0))[0])      # nenhuma outra: a dúvida é "esta, ou nenhuma?"
    u['hesitou'] = (i,) if outra is None else (i, outra)
    u['ultima'] = 'o Intelecto ficou em DÚVIDA: escolheu %s com certeza %.2f (abaixo de %.2f: ele pesou mais outra saída) — a outra: %s · em %.1f s ("%s")' % (cands[i][0], c[0], DUVIDA, cands[outra][0] if outra is not None else 'nenhuma', seg, disse); return False


# ── O QUE ELE DISSE DE CADA FALA ────────────────────────────────────────────────────────────────────

GUARDA = 12                     # as últimas: duas falas quase juntas não apagam uma à outra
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
def entendeu(frase): return _desta(frase or '').get('entendeu') or ''        # O QUE ELE QUIS DIZER, em uma frase ("Quero" → "o dono quer ver o versículo que vem depois"); '' = não leu esta
def assunto(frase=None): return _desta(frase).get('assunto')                 # (o assunto, a fala continua o de antes?), ou None
def mandou(frase): return _desta(frase or '').get('mandou')                  # MANDOU FAZER? True · False: só conversa, ou pergunta · None: pediu para olhar, ou ele não leu esta
def decidiu(frase): return _desta(frase or '').get('decidiu')                # O QUE SE FAZ: uma ferramenta, 'conversar' ou 'outra coisa'; None: não leu esta
def anotou(frase): return _desta(frase or '').get('anotou') or {}            # o que mais anotou · 'volta': a fala volta a quem perguntou
def hesitou(): return _desta().get('hesitou')                                # A DÚVIDA: (a que escolheu, a outra que pesou), as posições na mesa; uma só: "esta, ou nenhuma?"
def para_quem(): return _desta().get('para')                                 # os nomes a quem a fala é dita; None: não leu com a mesa


def conta_a_montagem(t): _AGORA.montou = t                                   # o que se diz, no registro, da fala montada com frases prontas


def ultima():
    """o que foi feito com a última fala, para o registro da conversa: o que a bibliotecária trouxe, o que ele leu, e como se montou a resposta"""
    import bibliotecaria; u = _desta(); a = u.get('assunto')
    return bibliotecaria.ultima() + (u.get('ultima') or 'não leu') + ''.join(x for x in (' [%s]' % u['medida'] if u.get('medida') else '', ' · o que fazer: %s' % u['decidiu'] if u.get('decidiu') else '', ' · a fala é para: %s' % (', '.join(u['para']) or 'ninguém em especial') if 'para' in u else '',
        ' · o assunto: %s (%s)' % (a[0], 'continua' if a[1] else 'novo') if a else '', *(' · %s: %s' % x for x in (u.get('anotou') or {}).items()), getattr(_AGORA, 'montou', '')))


# ── DE QUEM É O FATO ────────────────────────────────────────────────────────────────────────────

def de_quem(frase, conhecidas=(), porta=modelo.PORTA):
    """DE QUEM É O FATO que a fala conta, se DURA e PARA QUEM VALE → {'fato', 'corrige': a fala diz que uma coisa de antes está errada?, 'de_quem': uma pessoa, um conjunto, ou 'quem ouve', 'quem',
    'dura', 'vale_para': todos, ou com quem ele fala (um pedido de como tratá-lo), 'cita': a pessoa conhecida de que ela fala}. conhecidas = as pessoas e os conjuntos de que ele já contou"""
    livro, forma = livros.aula('de-quem-e'); K = [str(k) for k in conhecidas]; forma = dict(forma, properties=dict(forma['properties'], cita={'type': 'string', 'enum': [*K, 'ninguém']}))
    return modelo.usa(porta)(livro, '%sO senhor disse: "%s"' % ('AS PESSOAS E OS CONJUNTOS DE QUE ELE JÁ FALOU:\n%s\n' % '\n'.join('- ' + k for k in K) if K else '', ' '.join(str(frase or '').split())[:600]), forma, 240)[0]
