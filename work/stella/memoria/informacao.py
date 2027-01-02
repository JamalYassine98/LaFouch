"""A INFORMAÇÃO: a ficha guarda o que foi CONTADO, e nunca a conversa (essa mora no histórico: conversa). Pedido, pergunta e queixa não são informação. Nada do que o dono disse se apaga.
    na conversa:    candidatas (as fichas que podem ser as desta fala) → antes_de_ler (ficam separadas) → apontada (o que já se sabia disso vai a quem pensa)
    depois dela:    pergunta (o que o Intelecto anota a mais, na leitura inteira) → junta (o que ele disse dela fica separado) → guarda (trouxe informação? → é de uma pessoa? → a ficha dela, ou a do assunto, com endereço) → o que ele corrigiu, e o que ela respondeu, esperam pela arrumacao
    entre fichas:   capitulo_de: a coisa maior de que ela é uma parte · aponta: as que ela toca · brigam: os pares de linhas que não podem ser verdade juntas, até ele dizer qual vale (quem as compara é a arrumacao)
    numa ficha:     contou: as linhas que valem · sairam: as que deixaram de valer, cada uma ligada ao que a tirou (inteira: as duas, na ordem em que foram ditas) · poe · tira
Ela não entende nada: acha o lugar e separa. Uma fala é lida mais de uma vez, mas junta-se e guarda-se uma vez só."""
import re, time
import casa
import arrumacao, bibliotecaria
from ficha_da_pessoa import COM_QUEM, DELE, DE_NINGUEM, DE_OUTRA, DE_VARIAS, QUEM_OUVE, SENHOR, SO_PARA, e_pessoa
from fichas import VIVEU

NENHUMA = 'nenhuma'   # nenhuma das fichas da mesa fala disto
CATEGORIAS = ('pessoas', 'dia a dia', 'saber geral', 'a loja', 'o app e o site', 'a Bíblia', 'os robôs')   # fixas: outra, só o dono cria. O grupo, dentro de cada uma, o Intelecto escolhe entre os que existem
CONHECIDAS = 30   # quantas pessoas e conjuntos vão à leitura dele
DE_ANTES, PARECIDAS, MOSTRA, MESA = 2, 4, 6, 30   # as fichas que vão à mesa dele: as do assunto de antes, e as mais parecidas com a fala · quantas linhas de cada uma ele vê · quantas vão à mesa de quem pensa (a ficha guarda todas)
CONTA, CORRIGE, NEGA, ESQUECE, RECLAMA, PERGUNTA, PEDE = 'conta', 'corrige', 'nega', 'manda esquecer', 'reclama ou elogia', 'pergunta', 'pede'   # o que ele FAZ com a fala (o livro 'de-quem-e'); a que falta é só conversar
TRAZ, DESFAZ, QUER_SABER = (CONTA, CORRIGE), (CORRIGE, NEGA, ESQUECE), (PERGUNTA, PEDE)   # a que traz informação · a que mexe no que já estava escrito · a que pede uma resposta, e a resposta pode ensinar
NAO_TRAZ = (NEGA, ESQUECE, RECLAMA, PERGUNTA, PEDE)   # e as que não trazem, diga o que disser a leitura grande. Uma resposta curta ("na quinta") só se entende com a conversa: dessa, quem diz é ela, que a vê
O_SENHOR, A_STELLA = ' (o senhor contou)', ' (a Stella contou%s)'   # de quem veio, no fim da linha: o que ele contou de outra pessoa · o que ela ensinou, e de onde tirou
DE_QUEM_VEIO = re.compile(r' \((?:o senhor|a Stella) contou[^()]*\)$')
_APONTADA = {}   # {a fala: o que o Intelecto disse dela (junta)}, as 12 últimas


def _nome(t, k): return casa.numa_linha(t, k).strip(' ."').lower()
def _nada(t): return not t or t.strip(' ."').lower() == 'nada'


def todas():
    """as fichas do que foi contado (as do assunto e as de uma pessoa)"""
    import fichas; return [a for a in fichas.todas() if a.get('de') == VIVEU]


# ---------- na conversa
def candidatas(frase, parecidas=PARECIDAS, de_antes=DE_ANTES):
    """as fichas de ASSUNTO que podem ser as desta fala, pelo sentido (o nome e as últimas linhas de cada uma): as mais parecidas com ela e, para a fala curta que só continua ("e a outra?"), as do assunto de antes.
    A mexida por último não vem só por isso: trazia a ficha do jogo de ontem numa bronca sobre a demora"""
    V = [a for a in todas() if a.get('contou') and not e_pessoa(a)]; T = ['%s. %s' % (a['assunto'], ' '.join(a['contou'][-8:])) for a in V]
    C = [V[i] for i in dict.fromkeys(bibliotecaria.perto(T, frase, parecidas) + bibliotecaria.perto(T, bibliotecaria.o_assunto_de_antes(casa.STELLA), de_antes))]
    bibliotecaria.conta('a bibliotecária trouxe as fichas: %s · ' % (', '.join('"%s"' % a['assunto'] for a in C) or 'nenhuma')); return C


def conhecidas():
    """as outras pessoas e os conjuntos de que o dono já contou alguma coisa → os nomes, o mexido por último primeiro"""
    return [a['assunto'] for a in sorted((a for a in todas() if a.get('pessoa') in (DE_OUTRA, DE_VARIAS)), key=lambda a: str(a.get('em')), reverse=True)][:CONHECIDAS]


def grupos():
    """os grupos que já existem nas fichas do que foi contado → {a categoria: [os grupos]}"""
    G = {}
    for a in todas():
        if a.get('categoria') in CATEGORIAS and a.get('grupo') and a['grupo'] not in G.setdefault(a['categoria'], []): G[a['categoria']].append(a['grupo'])
    return G


def pergunta(frase=''):
    """o que o Intelecto anota a mais quando a Stella ouve (intelecto.gaveta: anota): a informação da fala, as fichas que falam da mesma coisa, a categoria e o grupo do assunto.
    O que ele FAZ com a fala (conta, corrige, pede, reclama…), de quem é o fato e se dura são outra leitura, curta e só disso (intelecto.de_quem)"""
    C = candidatas(frase); nomes = (*(a['assunto'] for a in C), NENHUMA); curta = lambda x: x if len(x) <= 220 else x[:219] + '…'
    G = grupos(); tem = '\n'.join('%s › %s' % (c, ' · '.join(G[c])) for c in CATEGORIAS if G.get(c)) or '(ainda não há nenhum grupo)'
    return (('contou', 300, 'a INFORMAÇÃO que esta fala traz, e só ela: o que fica valendo depois da conversa, numa frase que se entenda sozinha amanhã. Diga o nome da coisa, e nunca "isso", "ele" ou "o outro". '
                            'Escreva de fora, nunca com "eu": o dono é "o senhor" (ele diz "troquei": escreva "o senhor trocou"); a Stella é "a Stella". '
                            'Um FATO que vale para qualquer um vai sem dono: "o suco de maracujá leva maracujá, água e açúcar". O que é DE ALGUÉM (o que a pessoa fez, tem, acha ou gosta) vai com o nome de quem: '
                            '"o senhor trocou a corrente da bicicleta do sobrinho dele, de manhã", "o senhor acha a chuva boa para dormir". Não troque a coisa pela categoria dela: nunca "comenta sobre um hobby". '
                            'Estas falas não trazem informação nenhuma, e nelas você escreve "nada": a que PERGUNTA ("você gosta de chuva?") · a que PEDE ("me faz uma lista de compras") · a que RECLAMA de quem ouve '
                            '("você demorou", "já me disse isso") · a que diz só o que ele sente ou faz AGORA ("estou com sede") · a que cumprimenta, agradece ou brinca. Nunca conte a conversa: "o senhor perguntou…", '
                            '"o senhor pediu…" e "o senhor reclamou…" não são informação.', 'interpretacao'),
            ('ficha', nomes, 'qual das FICHAS DA MEMÓRIA DELA, abaixo, fala da MESMA COISA que esta fala. Leia o que está escrito DENTRO de cada uma, e não só o nome. É a do mesmo assunto, a mesma coisa ou o mesmo '
                             'acontecimento, ainda que dito com outras palavras. Contar, perguntar e corrigir valem igual: "o que foi que eu consertei?" é da ficha da coisa consertada; "não foi isso que eu falei da cerca" é da '
                             'ficha em que a cerca está escrita. A fala curta que não diz do que fala ("e a outra?", "por quê?") é da coisa de que a última fala da CONVERSA falava. "%s": nenhuma destas fala disso. É '
                             '"%s" também quando ele fala da própria conversa (a demora, uma coisa repetida, um cumprimento, um obrigado), mesmo que a coisa de antes esteja na lista. Se a fala traz informação e nenhuma '
                             'ficha serve, nasce uma com o nome que você escreve em "assunto_do_pedido": então ele é a coisa em si ("bicicleta do sobrinho", "suco de maracujá"), e nunca a categoria ("hobby", "pergunta").\n'
                             'AS FICHAS DA MEMÓRIA DELA (o nome de cada uma e, embaixo, o que já está escrito nela):\n%s'
                             % (NENHUMA, NENHUMA, '\n'.join('"%s"%s\n%s' % (a['assunto'], ', capítulo de "%s"' % a['capitulo_de'] if a.get('capitulo_de') else '', '\n'.join('   - ' + curta(x) for x in a['contou'][-MOSTRA:])) for a in C) or '(ainda não há nenhuma ficha)'), 'interpretacao'),
            ('outra_ficha', nomes, 'OUTRA ficha da mesma lista, só quando a fala junta DUAS coisas ("o aquário cabe na estante nova?": numa vai o aquário, na outra a estante). Uma coisa só: "%s".' % NENHUMA, 'interpretacao'),
            ('categoria', CATEGORIAS, 'em qual das SETE CATEGORIAS mora o assunto desta fala (o que você escreve em "assunto_do_pedido"). São fixas, e é sempre uma delas: "pessoas" (alguém: a família, um amigo, um fornecedor como pessoa) · '
                                      '"dia a dia" (comida, bebida, casa, tempo, saúde, passeio, bichos, o que se faz e do que se gosta) · "saber geral" (ciência, história, contas, línguas, o mundo) · "a loja" (óculos, lentes, preços, '
                                      'vendas, estoque, clientes, promoção) · "o app e o site" (telas, botões, defeitos, o que se constrói neles) · "a Bíblia" (versículos, livros, fé) · "os robôs" (a Stella, o Argus, a Elia e os outros: '
                                      'quem são, como falam, como aprendem).', 'interpretacao'),
            ('grupo', 40, 'o GRUPO do assunto dentro da categoria que você escolheu: a prateleira. Escolha um dos que JÁ EXISTEM, escrito igual, sempre que o assunto couber nele ("suco de maracujá" cabe em "bebidas"). '
                          'Só escreva um grupo novo quando nenhum serve; então é uma ou duas palavras comuns, no plural, que sirvam a outros assuntos parecidos ("bebidas", "bichos", "fornecedores"), e nunca o próprio assunto.\n'
                          'OS GRUPOS QUE JÁ EXISTEM (a categoria › os grupos dela):\n%s' % tem, 'interpretacao'))


def junta(frase, anotou, assunto, ela=True, pessoa=None, com=''):
    """O INTELECTO JUNTOU: o que ele disse desta fala fica separado para quem pensa; guardar é depois (guarda). Vale a primeira leitura da fala; dita de novo, já guardada a de antes, é outra fala. anotou = o que ele
    escreveu (pergunta) · assunto = o da fala · ela = a Stella está ouvindo · pessoa = o que ele FAZ com a fala, e de quem é o fato (intelecto.de_quem) · com = o robô com quem ele fala"""
    anotou, P = anotou or {}, pessoa or {}
    if not juntou(frase).get('guardada', True) or not (anotou or P): return
    import intelecto
    chave = intelecto.chave; F = {chave(a['assunto']): a['assunto'] for a in todas() if not e_pessoa(a)} if ela else {}; K = conhecidas(); faz = P.get('a_fala'); cat = anotou.get('categoria')
    traz = faz not in NAO_TRAZ                                           # quem diz que não há informação é a leitura curta, que tem os exemplos
    ficha, outra = (F.get(chave(anotou.get(c))) for c in ('ficha', 'outra_ficha')); dela = a_ficha_de(P, K)
    de = P['de_quem'] if traz and dela and P.get('de_quem') in (DELE, DE_OUTRA, DE_VARIAS) and P.get('dura') == 'sim' and not _nada(casa.numa_linha(P.get('fato'), 300)) else ''
    nome, contou = (dela, casa.numa_linha(P['fato'], 300)) if de else (ficha or _nome(assunto, 60), casa.numa_linha(anotou.get('contou'), 300) if ela and traz else '')
    _APONTADA.pop(frase, None)
    _APONTADA[frase] = {
        'guardada': False, 'faz': faz,
        'leva': [x for x in dict.fromkeys((ficha, outra)) if x],                                # as fichas do assunto que vão a quem pensa
        'nome': nome if chave(nome) else '', 'pessoa': de,                                      # a ficha em que a informação entra, e de quem ela é ('' = é de um assunto)
        'linha': '' if _nada(contou) else a_linha(contou, de, com, P),
        'cita': P.get('cita') if P.get('cita') in K else '',                                    # a pessoa conhecida de que a fala fala
        'desfaz': [x for x in dict.fromkeys((ficha, dela)) if x] if faz in DESFAZ else [],      # as fichas em que a coisa errada pode estar escrita
        'estante': ('pessoas', de) if de else (cat, _nome(anotou.get('grupo'), 40)) if cat in CATEGORIAS else None}
    while len(_APONTADA) > 12: _APONTADA.pop(next(iter(_APONTADA)))


def a_ficha_de(P, K):
    """de que pessoa esta fala fala → o nome da ficha dela, ou ''. Quem ele já citou antes leva o nome da ficha que já existe (dito de outro jeito, faria uma gêmea). O que ele diz que é de quem ouve, e não dele, mexe na ficha DELE"""
    import intelecto
    de = P.get('de_quem')
    if de in (DELE, QUEM_OUVE): return SENHOR
    nome = P['cita'] if P.get('cita') in K else _nome(P.get('quem'), 60) if de in (DE_OUTRA, DE_VARIAS) else ''
    return '' if intelecto.chave(nome) in ('', intelecto.chave(SENHOR), intelecto.chave(DE_NINGUEM), 'nada') else nome   # sem um nome que a memória guarde, não é ficha de outra pessoa


def a_linha(contou, de, com, P):
    """a linha como a ficha a guarda: a de outra pessoa diz quem contou; o pedido de como tratá-lo, feito a um robô só, diz a quem ele vale"""
    contou = contou.replace(QUEM_OUVE, casa.o_a(com) if com else 'os robôs')
    return contou if not de else (SO_PARA % com if com and P.get('vale_para') == COM_QUEM else '') + contou + (O_SENHOR if de != DELE else '')


def juntou(frase): return _APONTADA.get(frase) or {}


def antes_de_ler(frase, fio=()):
    """QUEM RESPONDE NÃO ESPERA PELA LEITURA INTEIRA: a bibliotecária separa, pelo sentido, as fichas que podem ser as desta fala e, pelo nome, a pessoa de que ela fala (ou de que ele falava há pouco). O que a
    leitura disser depois (junta) toma o lugar"""
    import intelecto
    ditas = intelecto.palavras(' '.join([frase, *[t for q, t in fio if q == 'dono'][-2:]])); cita = next((n for n in conhecidas() if intelecto.palavras(n) and intelecto.palavras(n) <= ditas), '')
    _APONTADA.pop(frase, None); _APONTADA[frase] = {'leva': [a['assunto'] for a in candidatas(frase, 2, 1)], 'cita': cita}
    while len(_APONTADA) > 12: _APONTADA.pop(next(iter(_APONTADA)))


def apontada(frase):
    """o que já se sabe do ASSUNTO desta fala: a ficha que fala da mesma coisa e, se ela junta duas, a outra → o texto para quem pensa, ou ''. (a de uma pessoa chega por ficha_da_pessoa.leva)"""
    T = todas(); F = {a['assunto']: a for a in T if a.get('contou')}
    return '\n'.join('a ficha "%s", com o que eu sei disto:\n%s' % (n, '\n'.join(['- ' + x for x in F[n]['contou'][-MESA:]] + _leva_a(F[n], T))) for n in juntou(frase).get('leva') or () if n in F)


def _leva_a(f, T):
    """O ÍNDICE, ao pé da ficha: só o capítulo certo vem inteiro, e aqui está escrito aonde ele leva"""
    L = []; de = f.get('capitulo_de'); nomes = [a['assunto'] for a in T if a.get('contou')]
    irmas = [a['assunto'] for a in T if a.get('contou') and a is not f and (a.get('capitulo_de') == de or a['assunto'] == de)] if de else [a['assunto'] for a in T if a.get('contou') and a.get('capitulo_de') == f['assunto']]
    if irmas: L.append('(há mais %s, noutras fichas: %s)' % ('de "%s"' % de if de else 'disto', ', '.join('"%s"' % x for x in irmas)))
    if [x for x in f.get('aponta') or () if x in nomes]: L.append('(isto toca também: %s)' % ', '.join('"%s"' % x for x in f['aponta'] if x in nomes))
    return L + que_brigam(f, T)


def que_brigam(f, T):
    """as duplas que ainda brigam: as duas linhas continuam valendo. Uma saiu, e acabou a briga"""
    valem = {x for a in T for x in a.get('contou') or ()}
    return ['(estas duas não podem ser verdade juntas, e só o senhor sabe qual vale; na hora certa, pergunte a ele: "%s" ou "%s"?)' % tuple(p) for p in f.get('brigam') or () if set(p) <= valem]


# ---------- depois dela
def guarda(frase, robo=None, ouviu=None):
    """a informação da fala vai à ficha dela, quem quer que tenha respondido: quem guarda é quem ouviu. Uma pergunta ou um bom-dia não trazem nenhuma, e nada nasce deles. robo = quem respondeu: a resposta DELA ao que ele
    queria saber pode ensinar. O que ele corrigiu, ou mandou esquecer, espera pela arrumação com as linhas que já estavam lá, como estavam. ouviu = a fala a que ele respondia"""
    a = juntou(frase)
    if a.get('guardada', True): return
    a['guardada'] = True
    antes = {n: _a_julgar(n) for n in a['desfaz']}; por = a['linha'] or 'ele disse: "%s"' % frase
    if a['linha'] and a['nome']: poe(a['nome'], a['linha'], a['pessoa'], a['estante'])
    for n, L in antes.items():
        if L: arrumacao.espera(n, linhas=L, disse=frase, ouviu=o_que_ele_ouviu(frase) if ouviu is None else ouviu, por=por)
    if a['faz'] in QUER_SABER and a['nome'] and (robo or casa.STELLA) == casa.STELLA: arrumacao.espera(a['nome'], perguntou=frase, estante=a['estante'])


def o_que_ele_ouviu(frase, fio=None):
    """a fala a que ele responde: a que marcou no app, ou a última de um robô. "Errado" só se entende com ela. fio = o de quando ele falou, se a resposta já foi ao histórico"""
    import fio_da_conversa
    return next((t for q, t in reversed(fio_da_conversa.fio(casa.STELLA, citou=frase) if fio is None else fio) if q not in ('dono', 'cliente') and not q.startswith(('o que ', 'o plano'))), '')


# ---------- numa ficha
def _acha(F, nome, pessoa=None):
    """a ficha com este nome (pessoa = True ou False: só entre as de uma pessoa, ou só entre as de assunto). Duas com nomes parecidos: a que se escreve igual"""
    import intelecto; k = intelecto.chave(nome); C = [a for a in F if a.get('de') == VIVEU and intelecto.chave(a['assunto']) == k and pessoa in (None, e_pessoa(a))]
    return next((a for a in C if a['assunto'] == nome), C[0] if C else None)


def _igual(a, b):
    """a mesma linha, dita de novo? As mesmas palavras, na mesma ordem, seja de quem for a voz"""
    import intelecto; so = lambda t: intelecto.lista(DE_QUEM_VEIO.sub('', t)); return so(a) == so(b)


def inteira(f):
    """a ficha toda, na ordem em que as coisas foram ditas: as linhas que valem e, no lugar delas, as que saíram → [{'linha', e, na que saiu, 'por': o que a tirou, 'em': quando}]"""
    T = [{'linha': x} for x in (f or {}).get('contou') or []]
    for x in (f or {}).get('sairam') or []: T.insert(x['n'], {k: x[k] for k in ('linha', 'por', 'em')})
    return T


def _reparte(f, T):
    """e de volta: as que valem em 'contou', e as que saíram em 'sairam', com o lugar de cada uma"""
    f['contou'] = [x['linha'] for x in T if not x.get('por')]; f['sairam'] = [dict(x, n=i) for i, x in enumerate(T) if x.get('por')]
    if not f['sairam']: f.pop('sairam')


def _a_julgar(nome):
    """as linhas que uma correção pode desmentir: as que valem, e as que outra linha desta ficha já tinha desmentido (se aquela cai, estas podem voltar)"""
    import fichas; T = inteira(_acha(fichas.todas(), nome)); L = [x['linha'] for x in T]; return [x['linha'] for x in T if not x.get('por') or x['por'] in L]


def _agora(): return time.strftime('%Y-%m-%dT%H:%M:%S')


def poe(nome, linha, pessoa='', estante=None):
    """UMA LINHA ENTRA, no fim. Já estava lá, valendo: nada muda. Tinha saído, e foi dita de novo: volta. A ficha que não existe nasce com endereço: o grupo que já existe naquela categoria, escrito como está lá; senão, o novo"""
    import fichas, intelecto; chave = intelecto.chave
    def na_ficha(F):
        f = _acha(F, nome, bool(pessoa)); T = inteira(f); ja = next((x for x in T if _igual(x['linha'], linha)), None); e = estante
        if ja and not ja.get('por'): return None
        if not f: f = fichas.nasce(F, nome, casa.STELLA); f.update(de=VIVEU, separada=True)
        if pessoa: f['pessoa'] = pessoa
        if e and e[1] and not f.get('grupo'):
            f['categoria'], f['grupo'], f['estante_de'] = e[0], next((x['grupo'] for x in F if x.get('de') == VIVEU and x.get('categoria') == e[0] and chave(x.get('grupo') or '') == chave(e[1])), e[1]), 'intelecto'
        _reparte(f, [x for x in T if x is not ja] + [{'linha': linha}]); f['em'] = _agora(); return F
    fichas.muda(na_ficha)


def tira(nome, linhas, por):
    """ESTAS LINHAS DEIXAM DE VALER: saem da mesa, e ficam na ficha, ligadas ao que as tirou (por: a linha que corrige, ou o que ele disse). A que só estava fora por causa de uma delas volta → as que saíram agora"""
    import fichas; sairam = []
    def na_ficha(F):
        f = _acha(F, nome); T = inteira(f); sairam[:] = [x['linha'] for x in T if x['linha'] in linhas and not x.get('por') and x['linha'] != por]
        for x in T:
            if x['linha'] in linhas and x['linha'] != por: x.update(por=por, em=_agora())
            elif x.get('por') in linhas: x.pop('por'); x.pop('em')
        if f: _reparte(f, T); return F
    fichas.muda(na_ficha); return sairam


def marca(nome, **x):
    """o que a arrumação já fez nesta ficha: separada = cada linha dela passou pela porta de hoje (as que nascem agora já nascem assim) · comparada = com quantas linhas ela foi posta ao lado das vizinhas"""
    import fichas
    def na_ficha(F): f = _acha(F, nome); return f.update(x) or F if f else None
    fichas.muda(na_ficha)


# ---------- entre fichas
def capitulos(maior, nomes):
    """ESTAS SÃO PARTES DE UMA COISA MAIOR: cada uma fica com as linhas dela, e diz de que é capítulo. A que já era de uma coisa maior leva a outra para lá; a que tem o nome do todo é ela mesma o começo do livro"""
    import fichas, intelecto; chave = intelecto.chave
    def na_ficha(F):
        P = [f for f in (_acha(F, n, False) for n in nomes) if f]; de = next((f['capitulo_de'] for f in P if f.get('capitulo_de')), None) or (_acha(F, maior, False) or {}).get('assunto') or maior.lower()
        for f in P:
            if chave(f['assunto']) != chave(de): f['capitulo_de'] = de
        return F
    fichas.muda(na_ficha)


def _soma(nome, campo, x):
    import fichas
    def na_ficha(F):
        f = _acha(F, nome)
        if not f or x in (f.get(campo) or ()): return None
        f[campo] = [*(f.get(campo) or ()), x]; return F
    fichas.muda(na_ficha)


def aponta(a, b): _soma(a, 'aponta', b); _soma(b, 'aponta', a)      # UMA TOCA A OUTRA: em cada uma, onde fica a outra
def briga(nome, par): _soma(nome, 'brigam', par)                    # as duas linhas ficam; quem decide é ele (que_brigam)


def junta_em(fica, sai):
    """A MESMA COISA, EM DUAS FICHAS: fica uma só. As linhas passam para ela, e na outra ficam guardadas, ligadas a onde foram"""
    L = [x['linha'] for x in inteira(next((a for a in todas() if a['assunto'] == sai), None)) if not x.get('por')]
    for l in L: poe(fica, l)
    tira(sai, L, 'está na ficha "%s"' % fica)


def devolve(nome, linha):
    """A LEITURA ERROU: a linha que tinha saído volta ao lugar dela → voltou?"""
    import fichas; voltou = []
    def na_ficha(F):
        f = _acha(F, nome); T = inteira(f); voltou[:] = [x for x in T if x.get('por') and _igual(x['linha'], linha)]
        for x in voltou: x.pop('por'); x.pop('em')
        if voltou: _reparte(f, T); return F
    fichas.muda(na_ficha); return bool(voltou)
