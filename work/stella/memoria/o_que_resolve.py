"""◇ O QUE RESOLVE A SITUAÇÃO: uma ferramenta, a cabeça, a conversa, ou quem pensa. Quem diz é o Intelecto, ao ler a fala; a marca que a ficha traz é só a dica.

    'ferramenta', o nome  → ela faz, ou consulta            'sessao'   → trabalho da cabeça (o Claude do PC)
    'conversa'            → as palavras da ficha respondem   'fio'      → é sobre o que já foi dito: está na conversa, e nenhuma frase pronta o cumpre
    'sobe'                → as palavras só prometeriam: quem pensa responde                 None → a ficha não diz"""
import casa, intelecto

MARCAS = ('sessao', 'conversa', 'fio', 'sobe')


def decide(f, frase=None, dito=None):
    """f = a ficha que o Intelecto leu, ou None · frase = a fala do dono: sem ela, e sem o dito, vale a marca · dito = o que ele disse para fazer, quando quem pergunta já o tem (a escola)
    → (um dos de cima, o nome da ferramenta ou None)"""
    from fonte import ferramentas, o_que_fazer
    passos = ((f or {}).get('resolve') or {}).get('passos'); marca = a_marca(f)
    if frase is None and dito is None or ferramentas.so_le(passos): return marca                    # a receita que só lê vale sempre
    d = dito or intelecto.decidiu(frase); conversa = d in (o_que_fazer.CONVERSAR, o_que_fazer.OUTRA)
    if not d or passos and not ferramentas.so_consulta(d): return marca                             # ele não leu; ou a receita aprovada mexe no app, e ele não disse que só quer saber
    if marca[0] == 'sessao' and conversa or marca[0] == 'fio' and ferramentas.da_sessao(d): return marca         # ninguém abre um trabalho para dizer melhor o que acabou de dizer
    dela = _da_elia(f, marca, d, conversa) if f and f.get('oficio') in casa.SO_DO_DONO else None
    if dela: return dela
    if d == o_que_fazer.OUTRA or d == o_que_fazer.CONVERSAR and marca[0] == 'ferramenta' and not ferramentas.so_consulta(marca[1]): return 'sobe', None         # a ficha é de um trabalho: as palavras dela só prometem
    return marca if d == o_que_fazer.CONVERSAR else ('ferramenta', d)


def a_marca(f):
    """o que a ficha traz escrito: a ferramenta (a do professor, ou a que o elogio do dono ensinou), ou uma das MARCAS. A da Elia sem marca: são as palavras dela que respondem"""
    r = (f or {}).get('resolve') or {}
    if r.get('ferramenta'): return 'ferramenta', r['ferramenta']
    if r.get('por') in MARCAS: return r['por'], None
    return ('conversa' if f and f.get('oficio') in casa.SO_DO_DONO else None), None


def _da_elia(f, marca, d, conversa):
    """A FICHA É DA ELIA, e as dela foram escritas uma a uma. A que já é a resposta (as dúvidas, quem ela é) fica; a do dia a dia (triste, não entendi) cede à ferramenta que ele disse; a marcada 'conversa'
    nunca cede; a resposta à aula aberta passa na frente. Quem pede ajuda com a pergunta da aula recebe a ajuda, e não a resposta → o que resolve, ou None: vale a regra de todos"""
    from fonte.elia import a_resposta_dele, as_ferramentas
    r = f.get('resolve') or {}; sit = f.get('situacao')
    if marca[0] != 'ferramenta' and not d.startswith('aula-duvida-') and (r.get('por') == 'conversa' or conversa or f.get('categoria') not in as_ferramentas.DIA_A_DIA and d not in a_resposta_dele.A_RESPOSTA): return marca
    if sit == a_resposta_dele.A_RESPOSTA[1] and d != a_resposta_dele.A_RESPOSTA[0]: return 'ferramenta', sit
    if marca[0] == 'ferramenta' and conversa: return ('ferramenta', sit) if sit in as_ferramentas.FAZ else ('sobe', None)
