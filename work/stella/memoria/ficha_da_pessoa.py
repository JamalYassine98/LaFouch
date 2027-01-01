"""A FICHA DA PESSOA: o que alguém conta de si, e que DURA. É uma ficha comum da memória (fichas, de = viveu), com o nome da pessoa e a marca 'pessoa'; guarda o que ela é e gosta, e como quer ser
tratada — NUNCA poder: quem é dono vem só do carimbo (casa.ve). Vai sempre ao lado da ficha de quem responde, sem busca nenhuma."""
import casa

SENHOR = 'o dono'   # o nome da ficha de quem fala, quando é o dono (a memória tira "senhor" de um nome ao guardá-lo: uma ficha "o senhor" ficaria sem nome)
DELE, DE_OUTRA, DE_VARIAS, DE_NINGUEM = 'quem fala', 'outra pessoa', 'um conjunto de pessoas', 'ninguém'   # de quem é o fato contado (intelecto.de_quem)
QUEM_OUVE = 'quem ouve'   # o fato é do robô com quem ele fala: não vai à ficha de pessoa nenhuma (o gosto DELA, só ela diz)
COM_QUEM = 'com quem ele fala'   # a saída do livro 'de-quem-e' para o pedido de como tratá-lo: vale só para o robô com quem ele fala
SO_PARA = 'só para %s: '         # e assim começa a linha desse pedido


def e_pessoa(a):
    """a ficha é de uma pessoa ou de um conjunto? (a marca 'pessoa'; a do dono, também pelo nome)"""
    import intelecto; return bool(a.get('pessoa')) or intelecto.chave(a['assunto']) == intelecto.chave(SENHOR)


def leva(robo=None, frase='', eu=True):
    """→ o texto que vai ao lado da ficha de quem responde, ou '': a ficha de QUEM FALA, e a de quem esta fala cita ou de quem ela conta um fato. Só os fatos; como se comportar com eles é dos livros.
    A linha pedida a UM robô só chega a ele. eu = False: quem lê não é ele, e sim quem pensa por ele (um motor, a cabeça)"""
    import informacao, intelecto
    T = informacao.todas(); P = {intelecto.chave(a['assunto']): a for a in T if e_pessoa(a)}; juntou = informacao.juntou(frase); meu = SO_PARA % (robo or casa.STELLA)
    def texto(nome, titulo):
        f = P.get(intelecto.chave(nome)) or {}; L = f.get('contou') or []; de_todos, so_minhas = ['- ' + x for x in L if not x.startswith(SO_PARA.split('%')[0])], ['- ' + x[len(meu):] for x in L if x.startswith(meu)]
        return '\n'.join([titulo] * bool(de_todos or so_minhas) + de_todos + ['Pediu só a %s:' % ('mim' if eu else 'você')] * bool(so_minhas) + so_minhas + informacao.que_brigam(f, T))
    citadas = dict.fromkeys(x for x in (juntou.get('nome') if juntou.get('pessoa') in (DE_OUTRA, DE_VARIAS) else '', juntou.get('cita')) if x)
    return '\n\n'.join(filter(None, [texto(SENHOR, 'COM QUEM %s:' % ('EU FALO' if eu else 'VOCÊ FALA'))] + [texto(n, 'O QUE ELE CONTOU DE "%s":' % n) for n in citadas]))
