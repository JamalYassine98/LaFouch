"""A CONVERSA DE MESA: ele fala com todos na mesma conversa, e responde quem ele chamou (mesa.arrastou · soele · falou · falava · chamado · claudinho · vaimesa · balao · outra · junta · juntos · responde).
De mentira, só o que o Intelecto leria e o que cada um iria querer. O que é “ao mesmo tempo” aqui é mesmo: uma fala espera no meio do pensamento enquanto a outra chega."""
from de_mentira import caso, fim
import threading
import aviso, caminho_da_fala as caminho, casa, casos_da_conversa, conversa_de_mesa as mesa, informacao, intelecto, licoes, vigia, vontade
from intelecto import juncao, leitura

juncao._hora = lambda: 9; CX = casa.pc_central(); N, LEU, PARA, QUER, LOG, ACORDOU = [0], [], {}, {}, [], []
def responde(frase, fio, receita='', log=print, robo=None, para=None, cumpre=None, **k): q = QUER.get(robo); return q(frase, para, cumpre) if callable(q) else q
vontade.responde = responde; vontade.ouviu = lambda *a: None; vontade.vai_abrir = lambda: False; informacao.guarda = lambda *a: None; aviso.acorda = lambda *a: ACORDOU.append(1)
def pela_mesa(texto, com, quem_esta, quem=None, aula=None): LEU.append((texto, tuple(quem_esta))); para = tuple(x for x in PARA.get(texto, ()) if x in quem_esta); return para or (com,), para
leitura.pela_mesa, leitura.lida, leitura.hesitou, intelecto.entendeu = pela_mesa, lambda *a, **k: None, lambda *a: None, lambda t: 'entendi'
diz = lambda fala, **k: dict({'escolha': 'falar', 'fala': fala, 'usou': [], 'pensou': ''}, **k)
class Balao:
    def __init__(s): s.nomes = []
    def quem(s, nomes): s.nomes.append(list(nomes))


def fala(texto, com='argus', lugar='sala', quem='dono', arrastou=False, senta=True):
    """a fala chega à mesa, e anda pelo caminho → (a fala, a mesa dela)"""
    N[0] += 1; M = mesa.Mesa(texto, lugar, 'p%d' % N[0], LOG.append); M.balao = Balao()
    if senta: M.senta(quem, arrastou)
    F = caminho.Fala(texto, '2027-01-01T10:%02d:%02d.000Z' % divmod(N[0], 60), CX, LOG.append, quem=quem, com=com, lugar=lugar, mesa=M)
    try: caminho.atende(F)
    finally: M.saiu.set()
    return F, M
def ao_lado(*a, **k): T = threading.Thread(target=lambda: VEIO.append(fala(*a, **k)), daemon=True); T.start(); return T
def levanta(M): M.levanta()
casos = lambda q: [c['pedido'] for c in casos_da_conversa.todos(q)]

# QUEM ESTÁ NA MESA
m = mesa.Mesa('oi', 'sala', 'x'); m.senta('dono'); todos = m.quem; m.levanta(); m = mesa.Mesa('oi', 'sala', 'x'); m.senta('cliente'); cliente = m.quem; m.levanta()
caso('com ele, à mesa estão todos os robôs; com um cliente, não os que são só dele', set(todos) >= {'argus', 'stella', 'elia'} and not set(cliente) & set(casa.SO_DO_DONO), (todos, cliente))
PARA['só com você'] = ('stella',); QUER.update(argus=diz('Eu respondo, senhor.'), stella=diz('Não era comigo.'))
F, M = fala('só com você', arrastou=True); levanta(M); caso('arrastou a fala de alguém: só esse responde, chame ele quem chamar', F.q == 'argus' and LEU[-1][1] == ('argus',), (F.q, LEU[-1]))
F, M = fala('só com você'); levanta(M); caso('sem arrastar: responde quem ele chamou, e o balão ganha o rosto de quem vai responder', F.q == 'stella' and M.balao.nomes == [['stella']], (F.q, M.balao.nomes))

# AS DUAS VIRAM UMA SÓ
VEIO, ABRE, PENSANDO = [], threading.Event(), threading.Event()
def devagar(frase, para, cumpre):
    if '\n' in frase or frase != 'quero ver': return diz('Vi as duas, senhor: %s' % frase.replace('\n', ' + '))
    PENSANDO.set(); ABRE.wait(10); return None if para() else diz('Não devia sair.')
QUER['argus'] = devagar; a = ao_lado('quero ver'); PENSANDO.wait(10); F, M = fala('a tela de ajustes'); ABRE.set(); a.join(10); antes, M0 = VEIO.pop()
caso('chegou outra fala para ele enquanto pensava: as duas viram uma só, e ele responde às duas', F.disse == 'Vi as duas, senhor: quero ver + a tela de ajustes.', F.disse)
caso('a de antes para onde está: não responde, e diz quem a levou', antes.levada and not antes.disse and M0.levada_por == M.id, (antes.disse, M0.levada_por))
caso('e as duas juntas são lidas de novo, já sabendo quem responde', LEU[-1] == ('quero ver\na tela de ajustes', ('argus',)), LEU[-1])
caso('no histórico fica uma vez, com as duas', casos('argus')[-1] == 'quero ver\na tela de ajustes' and casos('argus').count('quero ver') == 0, casos('argus')[-3:])
n = len(ACORDOU); aberta = mesa.alguem_conversa(); M0.levanta(); meio = (mesa.alguem_conversa(), len(ACORDOU) - n); M.levanta()
caso('enquanto há fala aberta o plantão não recomeça, e é a última que o acorda', aberta and meio == (True, 0) and not mesa.alguem_conversa() and len(ACORDOU) == n + 1, (aberta, meio, len(ACORDOU) - n))
for o_que, mais in (('outro robô', {'com': 'stella'}), ('outro lugar', {'lugar': 'mesa'})):
    QUER['stella'] = diz('Sou eu, senhor.'); ABRE.clear(); PENSANDO.clear(); a = ao_lado('quero ver'); PENSANDO.wait(10); F, M = fala('outra coisa', **mais); ABRE.set(); a.join(10); antes, M0 = VEIO.pop(); levanta(M0); levanta(M)
    caso('a fala com %s não leva esta: cada uma tem a sua resposta' % o_que, not antes.levada and antes.disse == 'Não devia sair.' and '+' not in F.disse, (antes.disse, F.disse))
F1, M1 = fala('uma'); F2, M2 = fala('duas'); levanta(M1); levanta(M2); caso('a resposta já tinha saído: a fala seguinte é outra, e não a leva mais', not F1.levada and F2.texto == 'duas', F2.texto)

# OS OUTROS, AO MESMO TEMPO
PARA['os dois aí'] = ('argus', 'stella'); CUMPRE = []
JUNTOS = threading.Barrier(2, timeout=10)
def junto(nome):
    def q(frase, para, cumpre): CUMPRE.append((nome, bool(cumpre))); JUNTOS.wait(); return diz('%s aqui, senhor.' % nome)
    return q
QUER.update(argus=junto('Argus'), stella=junto('Stella')); F, M = fala('os dois aí'); outra = M.fala_de(F, 'stella'); levanta(M)
caso('chamou dois: pensam ao mesmo tempo, e cada um tem a sua fala', (F.q, F.disse, F.tambem, outra) == ('argus', 'Argus aqui, senhor.', ['stella'], 'Stella aqui, senhor.'), (F.disse, outra)); caso('o balão tem os dois rostos, o de quem responde na frente', M.balao.nomes == [['argus', 'stella']], M.balao.nomes)
caso('só quem responde primeiro faz alguma coisa: o outro fala, e não tem com que fazer', sorted(CUMPRE) == [('Argus', True), ('Stella', False)], CUMPRE); caso('e o que o outro disse fica no histórico dele', casos('stella')[-1] == 'os dois aí')
QUER.update(argus=diz('Eu faço, senhor.'), stella=dict(diz(''), escolha='pedir ajuda')); F, M = fala('os dois aí'); caso('o outro não quis falar: fica calado, e daqui nada sobe', M.fala_de(F, 'stella') is None); levanta(M)
licoes.ensina_resposta('stella', 'os dois aí', 'Estou aqui, senhor.', de='dono'); QUER['stella'] = None; F, M = fala('os dois aí'); caso('o outro não pensou: vale a resposta já escrita dele', M.fala_de(F, 'stella') == 'Estou aqui, senhor.', casos('stella')[-1:]); levanta(M)
PARA['todos nós'] = ('argus', 'stella'); F, M = fala('todos nós'); caso('nem pensou, nem há nada escrito: fica calado', M.fala_de(F, 'stella') is None); levanta(M)
ABRE.clear(); PENSANDO.clear(); n = len(casos('stella')); QUER.update(argus=lambda frase, para, cumpre: (PENSANDO.set(), ABRE.wait(10), None if para() else diz('As duas, senhor.'))[2] if frase == 'os dois aí' else diz('As duas, senhor.'), stella=diz('Sobrei, senhor.'))
a = ao_lado('os dois aí'); PENSANDO.wait(10); F, M = fala('e mais isto'); ABRE.set(); a.join(10); antes, M0 = VEIO.pop(); sobrou = M0.fala_de(antes, 'stella'); levanta(M0); levanta(M)
caso('a fala foi levada: o que o outro disse a ela não sai, nem fica guardado', antes.levada and sobrou is None and len(casos('stella')) == n, (sobrou, casos('stella')[n:]))

# É PARA O CLAUDINHO
FOI = []; vigia.claudinho_na_mesa, vigia.ao_claudinho = lambda: True, FOI.append; C = casa.SESSAO.lower(); QUER.update(argus=diz('Aqui, senhor.'), stella=None); PARA.update({'Claudinho, olha isto': (C,), 'vocês dois, olhem': (C, 'argus')})
F, M = fala('Claudinho, olha isto'); levanta(M); caso('era só para ele: vai à mesa dele, e daqui ninguém responde', F.so_o_claudinho and not F.disse and FOI == ['Claudinho, olha isto'], (F.disse, FOI))
F, M = fala('vocês dois, olhem'); levanta(M); caso('era também para ele: vai à mesa, e o outro responde daqui', not F.so_o_claudinho and F.q == 'argus' and F.disse == 'Aqui, senhor.' and FOI[-1] == 'vocês dois, olhem', (F.q, FOI))
vigia.claudinho_na_mesa = lambda: False; F, M = fala('Claudinho, olha isto'); levanta(M); caso('ele não está na mesa: responde quem estava falando', F.q == 'argus' and len(FOI) == 2, (F.q, FOI)); fim()
