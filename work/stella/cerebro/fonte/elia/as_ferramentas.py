"""▤ AS FERRAMENTAS DA ELIA, e o que cada uma traz. Quem escolhe é o Intelecto, na leitura: o nome é o da ficha da memória que fala da mesma coisa. É a página "As ferramentas da Elia" do circuito.

    o nome, a fala, a conversa e a aula aberta → ◇ a aula já responde essa dúvida? a resposta dela → ◇ não? a ferramenta traz
    → ◇ a pergunta da aula está no ar? ela volta no fim → ◇ ele quer a Bíblia noutra língua? a marca da troca → ◇ há aula aberta? vai junto o que ela explica"""
import random, re
import casa, personalidade
from intelecto import lingua
from . import a_historia, a_palavra, a_resposta_dele, o_livro, o_pedaco_lembrado, o_versiculo_pedido, para_a_hora
from .a_aula_do_dia import continua, o_que_ela_explica, pergunta_no_ar
from .a_mesa import DA_HISTORIA, EXPLICAR, ORAR, Mesa, Pedido, de_qual
from .a_resposta_dele import A_RESPOSTA
from .as_aulas import partes_para_dizer
from .as_marcas import na_lingua
from .as_partes import oferecidas
from .o_endereco import enderecos, os_capitulos
from .o_texto import lingua_dele

DIA_A_DIA = ('o dia a dia', 'sentimento')      # as estantes das fichas dela que cedem à ferramenta que o Intelecto disse (o_que_resolve.decide); as outras (as dúvidas, quem ela é) já são a resposta
PARA_A_HORA = 'biblia-um-versiculo-para-a-hora'
PEDE_LINGUA = {'biblia-em-espanhol': 'es', 'biblia-em-portugues': 'pt'}
LINGUA = {'espanhol': 'es', 'português': 'pt'}
FALA_DE_LINGUA = re.compile(r'espan|castel|portug|idioma|lingua|lengua')      # a língua que o Intelecto anotou só troca a Bíblia dele quando se falou disso: "sí" numa conversa em espanhol não é pedido
OFERTA = re.compile(r'\s*Quer [^.?!]*\?$')      # "Quer ver o que vem depois?", no fim de uma fala


# ── AS QUE SÓ PRECISAM DE UMA LINHA ────────────────────────────────────────────────────────────────────

def ora(c):
    """ELE PEDE, OU ACEITA, UMA ORAÇÃO: as que ela já tem na ficha dão o jeito"""
    O = personalidade.falas('elia', 'Orações'); O = [x for x in O if lingua(x) == c.lg] or O; return Mesa(ORAR, random.sample(O, min(3, len(O))), [], False)


def _outra_da_aula(c):
    """outra pergunta dele sobre a aula: o que já está escrito (o versículo que ele disse, a palavra) sai como está; o resto o Intelecto responde com a aula na mesa (traz a põe), e o que não está nela sobe"""
    m = o_versiculo_pedido.explica(c) if c.E else a_palavra.explica(c); return m if m and m.certa else Mesa(DA_HISTORIA, partes_para_dizer(c.aula), [], False)


# ── ▤ A LISTA: o nome → (o que ela faz, a linha que o Intelecto lê · quem a faz) ───────────────────────────────────────

FAZ = {
    'biblia-mostrar-um-endereco': ('MOSTRAR o versículo ou o capítulo que ele diz pelo endereço ("João 3:16", "o salmo 23", "o versículo 29")', o_versiculo_pedido.mostra),
    'biblia-o-que-vem-depois': ('CONTINUAR a leitura: o versículo que vem DEPOIS daquele de que se falava', o_versiculo_pedido.ao_lado(1)),
    'biblia-o-que-vem-antes': ('mostrar o versículo que vem ANTES daquele de que se falava', o_versiculo_pedido.ao_lado(-1)),
    'biblia-mostrar-de-novo': ('mostrar DE NOVO o mesmo versículo', o_versiculo_pedido.de_novo),
    'biblia-outro-versiculo': ('mostrar OUTRO versículo no lugar daquele, ou mais um', para_a_hora.escolhe),
    'biblia-o-de-hoje': ('mostrar o versículo de HOJE, o da aula do dia', o_versiculo_pedido.do_dia),
    'biblia-em-espanhol': ('pôr a Bíblia em ESPANHOL: os versículos, a leitura e as aulas passam a sair em espanhol', o_versiculo_pedido.noutra_lingua),
    'biblia-em-portugues': ('pôr a Bíblia em PORTUGUÊS: os versículos, a leitura e as aulas passam a sair em português', o_versiculo_pedido.noutra_lingua),
    'biblia-explicar-um-versiculo': ('EXPLICAR o que um versículo ou um trecho quer dizer: o que ele disse, ou aquele de que se falava', o_versiculo_pedido.explica),
    'biblia-achar-o-que-lembra': ('ACHAR onde está escrito um pedaço que ele lembra, ou dizer SE UMA FRASE ESTÁ NA BÍBLIA ou é só um ditado do povo', o_pedaco_lembrado.acha),
    PARA_A_HORA: ('ESCOLHER um versículo, quando ele PEDE um, ou pede que ela LEIA alguma coisa, para o que está vivendo (medo, tristeza, gratidão, trabalho, família) · NÃO FAZ: contar o que sente, sem pedir nada, é conversa', para_a_hora.escolhe),
    'biblia-o-que-quer-dizer-a-palavra': ('dizer o que quer dizer uma PALAVRA da Bíblia (graça, profeta, aliança)', a_palavra.explica),
    'biblia-quem-foi': ('dizer QUEM FOI uma pessoa que está na Bíblia (Moisés, Rute, Paulo), ou ONDE FICA e o que é um LUGAR dela', a_palavra.explica),
    'biblia-contar-uma-historia': ('CONTAR uma história ou uma parábola da Bíblia, ou dizer EM QUE PARTE da Bíblia ela está', a_historia.conta),
    'biblia-pergunta-de-uma-historia': ('RESPONDER uma pergunta sobre o que acontece numa história da Bíblia: o que alguém disse, respondeu ou fez, por quê, quem estava ali', a_historia.responde),
    'biblia-do-que-fala-o-livro': ('dizer DO QUE FALA um livro ou um capítulo da Bíblia, ou RESUMIR um deles', o_livro.do_que_fala),
    'biblia-quem-escreveu-o-livro': ('dizer QUEM ESCREVEU a Bíblia, um livro dela, um evangelho, uma carta ou um salmo, para quem, quando e em que língua', o_livro.quem_escreveu),
    'biblia-pedir-oracao': ('ORAR com ele agora: uma oração curta, quando ele pede ou aceita', ora)}


def as_de_agora(a=None):
    """as de sempre, e as da aula aberta: uma para cada dúvida que ela já espera e responde por escrito e, só com a pergunta no ar, acolher, ajudar e outra pergunta"""
    duvidas = {'aula-duvida-%d' % (i + 1): ('RESPONDER a esta dúvida, dita assim ou com outras palavras: "%s"' % x['se'], lambda c, x=x: a_historia.a_resposta_da_duvida(x)) for i, x in enumerate((a or {}).get('mais') or ())}
    if not pergunta_no_ar(a): return {**FAZ, **duvidas}
    return {**FAZ,
            A_RESPOSTA[0]: ('ACOLHER a resposta dele, com as palavras dele, à pergunta da aula: "%s" — certa, errada ou curta' % a['pergunta'], a_resposta_dele.acolhe),
            A_RESPOSTA[1]: ('AJUDAR com a pergunta da aula: ele diz que não sabe, que não entendeu a pergunta, pede uma dica, ou pede para repetir', a_resposta_dele.ajuda), **duvidas,
            'aula-outra-pergunta': ('RESPONDER outra pergunta dele sobre o que está na aula aberta (uma pessoa, uma coisa, um porquê), que não é nenhuma das dúvidas de cima', _outra_da_aula)}


def como_as_da_casa(a=None):
    """no formato das da casa (fonte/ferramentas.FERRAMENTAS): o nome → (o que faz, a função (frase, robô), None). A função põe na mesa a conversa até aqui, a aula aberta e o que o Intelecto entendeu e anotou na mesma
    leitura"""
    def de(nome):
        def f(frase, robo='elia'):
            import intelecto, fio_da_conversa
            return traz(nome, frase, fio_da_conversa.fio(robo), a, intelecto.anotou(frase), intelecto.entendeu(frase))
        return f
    return {nome: (o_que, de(nome), None) for nome, (o_que, _) in as_de_agora(a).items()}


# ── UMA DELAS ─────────────────────────────────────────────────────────────────────────────────────

def traz(nome, frase, fio=(), a=None, anotou=None, entendeu=''):
    """O QUE ESTA FERRAMENTA TRAZ, pronto para a mesa (memoria/para_a_montagem.monta) → Mesa · None = a fonte não tem: sobe a quem pensa. frase = a fala dele · fio = a conversa até aqui · a = a aula aberta ·
    anotou = o que o Intelecto anotou (o_que_ele_quer) · entendeu = o que ele escreveu que entendeu"""
    faz = (as_de_agora(a).get(nome) or (None, None))[1]; anotou = anotou or {}
    if not faz: return None
    na = PEDE_LINGUA.get(nome) or (LINGUA.get(anotou.get('lingua_dos_versiculos')) if FALA_DE_LINGUA.search(casa.sem_acento('%s %s' % (frase, entendeu)).lower()) else None)
    c = Pedido(frase, fio, a, entendeu, *de_qual(frase, fio, a), lingua_dele(frase, fio), na, next(iter(os_capitulos(enderecos(anotou.get('passagem')))), None), oferecidas(fio).get(anotou.get('a_parte')), anotou.get('a_resposta_da_aula'))
    d = faz is not a_resposta_dele.acolhe and not na and a_historia.duvida([a or {}], frase, entendeu); m = d or faz(c)      # a dúvida que a aula aberta já responde por escrito vem antes: "foram dias de 24 horas?" não é "do que fala o capítulo"
    if not m or not d and faz in (a_resposta_dele.acolhe, a_resposta_dele.ajuda): return m or None      # (a fala da resposta já diz o que vem depois)
    if m.falas and pergunta_no_ar(a): m = m._replace(falas=[OFERTA.sub('', x) + continua(a, m.situacao in (ORAR, EXPLICAR)) for x in m.falas])      # uma pergunta só por fala: a oferta de seguir dá lugar à da aula
    if na and m.certa: m = m._replace(falas=[x + ' ' + na_lingua(na) for x in m.falas])
    if m.falas and not lingua(frase) and c.lg == 'es': m = m._replace(situacao='%s (a fala inteira em espanhol)' % (m.situacao or 'responder'))      # "Juan 14:6": quem diz a língua é o nome do livro, ou a conversa
    return m._replace(saber=m.saber + o_que_ela_explica(a)) if a and a.get('id') and (m.falas or m.saber) else m
