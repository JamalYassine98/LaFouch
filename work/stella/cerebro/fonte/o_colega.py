"""UM ROBÔ PERGUNTA AO OUTRO, À VISTA (dono 30/12): quem conversa com o senhor não sabe, e é do ofício de um colega? Ele leva a pergunta, espera, e conta. Cada um fala no balão dele.

    de quem é (o nome dito na pergunta; sem nome, o Intelecto lê nas fichas de quem é o ofício) → a pergunta aparece → o colega pensa, com a ficha, a memória e as ferramentas dele, pelo pensar de
    todos (vontade.responde) → a resposta dele aparece → volta a quem perguntou

Quem responde a um colega só olha: não faz nada, e não pergunta a outro. Quem é só do dono (a Elia) não pergunta nem é perguntado. São as caixas “é do ofício dele?”, “ele pergunta ao colega” e
“o colega responde a ele” da página "A CONVERSA DE MESA" do circuito."""
import datetime, re, threading
import casa, quem_ouve

_NESTA_LINHA = threading.local()
NINGUEM = 'ninguém'


def respondendo():
    """◇ nesta linha, alguém responde a um colega?"""
    return getattr(_NESTA_LINHA, 'sim', False)


def quem_conversa(): return tuple(r for r in casa.mesa('dono') if r not in casa.SO_DO_DONO)
def _nome(r): return casa.o_a(r)


def pergunta(busca, robo):
    """→ o que ele perguntou, e o que o colega respondeu. O colega não conseguiu pensar: levanta, e a lista diz que falhou"""
    c = _de_quem_e(busca, robo)
    if c is None: return 'não perguntei a ninguém: isto não é do ofício de nenhum colega'
    if c in casa.SO_DO_DONO: return 'não perguntei: com %s é só o senhor que fala' % _nome(c)
    if c not in quem_conversa(): return 'não perguntei: isto é do ofício d%s, que ainda não conversa' % _nome(c)
    _disse(robo, busca); quem_ouve.conta('para', (c,))
    try:
        fala = _ele_pensa(c, busca, robo)
        if fala: _disse(c, fala)
    finally: quem_ouve.conta('para', (robo,))
    return 'perguntei %s %s: "%s". %s' % ('ao' if _nome(c)[0] == 'o' else 'à', c.capitalize(), busca, 'A resposta: "%s"' % fala if fala else 'A resposta: não sabe.')


def _disse(robo, texto):
    """o que um diz ao outro aparece no balão de quem disse, e fica no histórico dele, na hora em que foi dito"""
    import conversa
    quem_ouve.conta('disse:' + robo, texto)
    conversa.lembra(robo, 'sala', datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:-3] + 'Z', None, texto)


def _ele_pensa(c, busca, robo):
    """O COLEGA PENSA → a fala dele; '' = não soube. O que ele começa a escrever não vai ao balão de quem perguntou; o passo dele, sim"""
    import fio_da_conversa, vontade; ouve = quem_ouve.quem()
    _NESTA_LINHA.sim = True; quem_ouve.poe(ouve and (lambda o_que, valor: o_que == 'passo' and ouve(o_que, valor)))
    try: q = vontade.responde(busca, fio_da_conversa.fio(c, busca), log=lambda t: None, robo=c, de=robo)
    except Exception as e: raise RuntimeError('%s não conseguiu responder agora (%s: %s)' % (_nome(c), type(e).__name__, str(e)[:160]))
    finally: _NESTA_LINHA.sim = False; quem_ouve.poe(ouve)
    return str(q.get('fala') or '').strip() if q and q.get('escolha') == 'falar' else ''


LIVRO_DO_OFICIO = '''DE QUEM É ESTE OFÍCIO
Um robô da casa quer perguntar uma coisa a um colega. Você lê o que cada colega faz e a pergunta, e diz quem é o colega que cuida disso.
Em "colega": o nome dele, igual ao da lista. Nenhum deles cuida disso? Escreva "ninguém".
EXEMPLOS (inventados), com QUEM FAZ O QUÊ: bento: cuida do jardim · rosa: cuida da cozinha
"as roseiras já foram regadas?" → "bento"
"o que tem para o almoço?" → "rosa"
"quem ganhou o jogo de ontem?" → "ninguém"'''


def _de_quem_e(busca, robo):
    """o colega chamado pelo nome, o primeiro que foi dito; sem nome, o do ofício → o robô, ou None: de ninguém"""
    import personalidade; O = personalidade.colegas(robo); dita = casa.sem_acento(busca).lower()
    L = [(m.start(), r) for r in O for m in [re.search(r'(?<![^\W_])%s(?![^\W_])' % r, dita)] if m]
    if L: return min(L)[1]
    from intelecto import modelo
    f = modelo.usa(prazo=modelo.da_conversa())(LIVRO_DO_OFICIO, 'QUEM FAZ O QUÊ:\n%s\nA PERGUNTA: "%s"' % ('\n'.join('- %s: %s' % x for x in O.items()), busca),
                                               {'type': 'object', 'required': ['colega'], 'additionalProperties': False, 'properties': {'colega': {'type': 'string', 'enum': [*O, NINGUEM]}}}, 20)[0]
    if 'ilegivel' in f: raise RuntimeError('não consegui ler de quem é o ofício')
    return f['colega'] if f.get('colega') in O else None
