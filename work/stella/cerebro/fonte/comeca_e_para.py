"""COMEÇA E PARA: o estudo, e tudo o que se faz para o dono. “Estuda” é estudar O QUE ELE DISSE, e não sempre a folha; “pare” é para parar na hora. Só com o carimbo dele (quem).
É uma caixa da página "A FONTE · fazer" do circuito."""
import glob, json, os
import casa

A_FOLHA, OUTRO, NAO_DISSE = 'a folha', 'outro assunto', 'não disse'
SO_NO_PC = 'não dá daqui: os estudos são no PC, e agora eu estou na nuvem'


# ── o estudo ───────────────────────────────────────────────────────────────────────────────────

def estudar(busca, robo, quem=None):
    """◇ O QUE ELE MANDOU ESTUDAR? a folha: liga-se · o que uma aula ensina: a Stella a abre, assim que acabar de responder · o que nenhuma ensina: não achou, e sobe a quem prepara o material ·
    não disse: a folha; e, se ela está parada por ordem dele, continua parada, e ele escolhe"""
    if not quem: return ''
    import estudo_da_folha, vontade; from vontade import estudar as as_aulas; CX = casa.pc_central()
    if not os.path.isdir(CX): return SO_NO_PC
    A = as_aulas.aulas(vontade.paginas(CX)) or {}; assunto, o_que = _o_que_ele_disse(busca, A)
    if o_que in A: return _abre_a_aula(o_que, robo)
    if o_que == OUTRO: return 'não achei, na escola da Stella, uma aula de "%s": quem prepara o material é a cabeça' % assunto
    if o_que == NAO_DISSE and estudo_da_folha.pausado(CX): return 'não comecei: o senhor não disse o quê, e a folha está parada por ordem sua (nela %s). É para ligar a folha, ou é outro assunto?' % (_o_que_espera() or 'não há nada')
    return _liga_a_folha(CX)


LIVRO_DO_ESTUDO = '''O QUE ELE MANDOU ESTUDAR
O dono mandou a Stella estudar. Você lê a fala dele e diz o que é para estudar.
1. Em "assunto": o assunto que ele disse, com as palavras dele. Ele não disse nenhum? Escreva "nada".
2. Em "o_que", uma destas:
   - "a folha": ele falou da folha, ou de tudo o que está esperando para ser estudado.
   - O NOME DE UMA AULA da lista, igual ao que está escrito nela: o assunto que ele disse é o que essa aula ensina, mesmo com outras palavras.
   - "outro assunto": ele disse um assunto, e nenhuma aula da lista ensina isso.
   - "não disse": ele mandou estudar, e não disse o quê.
EXEMPLOS (inventados), com AS AULAS: Os planetas · Somar e subtrair
"vai estudar as contas de mais e de menos" → assunto "as contas de mais e de menos" · o_que "Somar e subtrair"
"quero que você estude os vulcões" → assunto "os vulcões" · o_que "outro assunto"
"pode estudar a folha" → assunto "a folha" · o_que "a folha"
"vai estudar um pouco" → assunto "nada" · o_que "não disse"'''


def _o_que_ele_disse(busca, A):
    """o Intelecto lê a fala, com as aulas que existem na frente dele → (o assunto, com as palavras dele, a folha | o título de uma aula | outro assunto | não disse)"""
    from intelecto import modelo; texto = {'type': 'string', 'maxLength': 120}; nomes = list(A)
    f = modelo.usa(prazo=modelo.da_conversa())(LIVRO_DO_ESTUDO, 'AS AULAS: %s\nA FALA: "%s"' % (' · '.join(nomes) or 'nenhuma', busca),
                                               {'type': 'object', 'required': ['assunto', 'o_que'], 'additionalProperties': False, 'properties': {'assunto': texto, 'o_que': {'type': 'string', 'enum': nomes + [A_FOLHA, OUTRO, NAO_DISSE]}}}, 90)[0]
    if 'ilegivel' in f: raise RuntimeError('não consegui ler o que é para estudar')
    return ' '.join(str(f.get('assunto') or '').split()), f.get('o_que')


def _abre_a_aula(titulo, robo):
    """quem estuda é a Stella: a aula fica escolhida, e é a primeira coisa que ela faz quando a conversa acaba (vontade.vai_abrir)"""
    import estudo_da_folha; from vontade import estudar as as_aulas
    if robo != casa.STELLA: return 'não abri: quem abre a aula "%s" é a Stella, e é a ela que o senhor manda' % titulo
    if estudo_da_folha.estado(casa.pc_central()).get('estado') == 'estudando': return 'não abri a aula "%s" agora: o estudo da folha está correndo, e é um de cada vez' % titulo
    as_aulas.ABRE['q'] = {'escolha': 'estudar', 'aula': titulo, 'quero': 'estudar a aula "%s"' % titulo, 'porque': 'o senhor me mandou estudar isso'}
    return 'a aula "%s" está escolhida: eu a abro, e faço as perguntas dela, logo que acabar de responder ao senhor' % titulo


def _liga_a_folha(CX):
    """o mesmo estudo dos Controles da Stella (central/estudo_da_folha.estado). Não há nada a estudar? Ela diz"""
    import estudo_da_folha; o_que = _o_que_espera()
    if estudo_da_folha.estado(CX).get('estado') == 'estudando': return 'já está correndo o estudo da folha'
    if not o_que: return 'não há nada na folha para estudar' + _material_sem_aprovar(CX)
    estudo_da_folha.estado(CX, 'estudando', 'dono')
    return 'liguei o estudo da folha: nela %s. O professor lê e a escola faz a prova; quando terminar, o senhor pergunta como foi' % o_que


def _o_que_espera():
    """o que está na folha, em palavras; '' = nada"""
    import folha; F = folha.esperam(); aulas = ['a aula "%s"' % x['pergunta'] for x in F if x['novo'].get('tipo') == 'aula']; outras = len(F) - len(aulas)
    return 'espera: %s' % ', '.join(aulas + ['%d linha%s' % (outras, 's' if outras > 1 else '')] * bool(outras)) if F else ''


def _material_sem_aprovar(CX):
    """o material mais novo ainda espera o dono no cartão? É por isso que a folha está vazia"""
    for f in sorted(glob.glob(os.path.join(CX, 'aulas', '*.json')), key=os.path.getmtime, reverse=True):
        try: a = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError): continue
        if a.get('material'): return '' if a.get('estado') == 'aprovada' else ': o material "%s" ainda espera o senhor aprovar no cartão' % a['titulo']
    return ''


# ── parar ───────────────────────────────────────────────────────────────────────────────────

def parar_estudos(busca, robo, quem=None):
    """a parada é do DONO, venha do botão ou da conversa: quem a desfaz é só ele (estudo_da_folha.pausado)"""
    if not quem: return ''
    import estuda, estudo_da_folha; CX = casa.pc_central()
    if not os.path.isdir(CX): return SO_NO_PC
    estudava = estudo_da_folha.estado(CX).get('estado') == 'estudando'; estuda.pede_parar(CX, 'dono')
    if estudava: estudo_da_folha.estado(CX, 'pausado', 'dono')
    return 'parei os estudos: a placa ficou livre%s' % (' e a folha pausada (continua de onde ficou)' if estudava else '')


def parar_trabalho(busca, robo, quem=None):
    """PARE É PARA PARAR (dono 26/12): o que faz quem ele chamou, e o estudo dela. Quem foi chamado, o Intelecto disse na leitura; nenhum nome = todos; a sós com um, ele"""
    if not quem: return ''
    import intelecto, caminho_da_cabeca, estudo_da_folha; chamou = intelecto.para_quem(); de = [str(x).lower() for x in ((robo,) if chamou is None else chamou)]; CX = casa.pc_central()
    parou, segue = caminho_da_cabeca.para_tudo(de); diz = lambda L: ' e '.join('%s ("%s")' % (casa.o_a(q), o[:80]) for q, o in L)
    estudo = parar_estudos(busca, robo, quem) if (not de or casa.STELLA in de) and os.path.isdir(CX) and estudo_da_folha.estado(CX).get('estado') == 'estudando' else ''
    if not parou and not estudo: return 'não havia nada rodando' + ('. Quem trabalha agora é %s; se é para parar também, me diga' % diz(segue) if segue else '')
    return '; '.join(x for x in ('parei %s, e o que já estava feito ficou guardado' % diz(parou) if parou else '', estudo, 'continua %s' % diz(segue) if segue else '') if x)
