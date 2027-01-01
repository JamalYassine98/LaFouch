"""A RESPOSTA PRONTA (fala.reserva · intelecto.naoleu · atendimento.palavras · atendimento.ligada · casa_atendimento.situ · clientes): a memória responde sem pensar, quando entendeu a fala toda. Por pedaços (o
cumprimento, a pergunta), sem repetir a da última vez, com o fato da loja no lugar dele; e cada um só recebe o que foi escrito para ele. Aqui o Intelecto não está: quem acha a ficha são as palavras."""
from de_mentira import caso, fim, memoria_nova
import atendimento, cadernos, casa, fichas, intelecto, licoes, o_que_resolve, ordens_do_dono
from intelecto import juncao

juncao._hora = lambda: 9                      # de manhã: o cumprimento é pela hora dele
manda = lambda frase: ordens_do_dono.cumpre('argus', frase)
def pronta(frase, robo='argus', quem='dono', conta=True): return (atendimento.pronta(robo, frase, conta=conta, quem=quem) or {}).get('resposta')
def pela_memoria(quer, *frases): return [f for f in frases if (pronta(f) is not None) != quer]      # as que deram o contrário
def colhe(situacao, jeitos, respostas, area='todos', lingua='pt', para='dono', **mais): return atendimento.colhe([dict({'area': area, 'lingua': lingua, 'para': para, 'situacao': situacao, 'colhido': {'jeitos': jeitos, 'respostas': respostas}}, **mais)])
L = lambda: cadernos.le('licoes.jsonl')
ficha = lambda situacao: next(f for f in fichas.todas() if f.get('situacao') == situacao)

# POR PEDAÇOS, e só quando entendeu tudo
for o_que, resposta in (('bom dia', 'Bom dia, senhor.'), ('oi', 'Olá, senhor.'), ('hola', 'Olá, senhor.'), ('tudo bem', 'Tudo bem, senhor. E o senhor?'), ('que tal', 'Tudo bem, senhor. E o senhor?'), ('onde você está', '{onde estou}'), ('cade você', '{onde estou}')): manda('Argus, resposta: %s = %s' % (o_que, resposta))
caso('a mesma resposta dita de outro jeito é o mesmo assunto: sete ensinadas, quatro fichas e quatro respostas', len(fichas.todas()) == 4 and len([l for l in L() if l.get('resposta')]) == 4, [f['assunto'] for f in fichas.todas()])
caso('uma frase com dois pedaços: as duas respostas, na ordem em que foram ditas, e um “senhor” só', pronta('Bom dia, tudo bem?') == 'Bom dia, senhor. Tudo bem. E o senhor?', pronta('Bom dia, tudo bem?'))
caso('o que é uma consulta diz o de agora', all(pronta(f).startswith(c) and 'Estou no PC' in pronta(f) for f, c in (('Oi, kd vc?', 'Olá, senhor. '), ('Bom dia, onde você ta?', 'Bom dia, senhor. '), ('Cade tu?', 'Estou'))), [pronta(f) for f in ('Oi, kd vc?', 'Bom dia, onde você ta?', 'Cade tu?')])
fora = pela_memoria(False, 'Boa tarde, kd vc?', 'Bom dia, quanto vendi ontem?', 'vocês entregam no domingo?'); caso('sobrou um pedaço que ela não conhece: não responde pela metade', not fora, fora)
manda('resposta: boa tarde = Boa tarde, senhor.'); juncao._hora = lambda: 15; caso('ensinou o pedaço que faltava: as combinações novas já saem', pronta('Boa tarde argus, onde vc ta agora').startswith('Boa tarde, senhor. Estou no PC'), pronta('Boa tarde argus, onde vc ta agora')); juncao._hora = lambda: 9
caso('a fala em espanhol não leva a resposta em português', pronta('Hola, todo bien por ahí?') is None)

# O FATO DA LOJA NO LUGAR DELE
memoria_nova(); fichas.completa('entrega', 'lulinet', nomes=['frete', 'prazo de entrega']); manda('fato: prazo de entrega = ainda não sei')
cadernos.soma('licoes.jsonl', {'robo': 'lulinet', 'texto': 'O prazo é o do fato.', 'de': 'stella', 'estado': 'provada', 'assunto': 'entrega', 'em': '2026-12-10T08:00:00', 'perguntas': ['qual o prazo de entrega?'], 'resposta': 'Chega em {prazo de entrega}. Estou aqui.'})
r = atendimento.pronta('lulinet', 'qual o prazo do frete?', quem='dono'); caso('a loja ainda não sabe: não responde, e diz o que falta', r['resposta'] is None and r['falta'] == ['prazo de entrega'], r)
manda('fato: prazo de entrega = 3 dias úteis'); tres = pronta('qual o prazo do frete?', 'lulinet'); manda('fato: prazo de entrega = 5 dias úteis')
caso('ele disse o fato, e ele mudou: a resposta muda junto, sem reestudar', (tres, pronta('qual o prazo de entrega?', 'lulinet')) == ('Chega em 3 dias úteis. Estou aqui.', 'Chega em 5 dias úteis. Estou aqui.'), (tres, pronta('qual o prazo de entrega?', 'lulinet')))
caso('o erro de digitação é perdoado; a palavra curta nunca é “corrigida”', pronta('qual o prazo de entrgea?', 'lulinet') is not None and atendimento.do_assunto('vcs fazem entrga pra assuncion?') == ['entrega'] and atendimento.do_assunto('tem ftre aí') == [], atendimento.do_assunto('tem ftre aí'))
caso('a de um robô não vaza para outro', pronta('qual o prazo de entrega?', 'laulinet') is None)

# NUNCA A DA ÚLTIMA VEZ
memoria_nova(); tres = ('Boa noite, senhor.', 'Boa noite! Às ordens.', 'Boa noite, senhor. Pode falar.'); juncao._hora = lambda: 21; [licoes.ensina_resposta('argus', 'boa noite', r, de='uso') for r in tres]; saiu = [pronta('Boa noite Argus') for _ in range(40)]
caso('usa as três que servem, e nunca repete a da última vez', set(saiu) == set(tres) and all(a != b for a, b in zip(saiu, saiu[1:])), saiu[:5])
licoes.ensina_resposta('argus', 'tudo certo', 'Tudo certo, senhor.', de='dono'); caso('com uma só, é ela', [pronta('tudo certo') for _ in range(3)] == ['Tudo certo, senhor.'] * 3)
licoes.guarda_usos(); usos = lambda: sum(l.get('usos', 0) for l in L()); antes = usos(); pronta('Boa noite Argus', conta=False); licoes.guarda_usos(); mesmo = usos(); pronta('Boa noite Argus'); licoes.guarda_usos(); caso('só conferir não conta um uso; responder conta', (mesmo, usos()) == (antes, antes + 1), (antes, mesmo, usos()))
r = atendimento.pronta('argus', 'Boa noite Argus', quem='dono'); licoes.desaprende('argus', {'licao': licoes.nome(r['licao'])}); caso('a reclamação aposenta a que saiu, e não outra', [l['resposta'] for l in L() if l['estado'] == 'aposentada'] == [r['resposta']])
M = fichas.mapa(); pronta('Boa noite Argus'); igual = fichas.mapa() is M; fichas.completa('frete', nomes=['entrega']); caso('o mapa da memória só se refaz quando o caderno muda', igual and fichas.mapa() is not M and atendimento.do_assunto('qual o frete') == ['frete']); juncao._hora = lambda: 9

# A COLHEITA, E PARA QUEM FOI ESCRITO
memoria_nova(); licoes.ensina_resposta('argus', 'bom dia', 'Bom dia, senhor.', de='dono'); colhe('dono-diz-bom-dia', ['bom dia', 'bom dia, {robo}'], ['Bom dia! Às ordens, senhor.']); colhe('cliente-saluda', ['hola'], ['¡Hola! ¿En qué le ayudo?'], 'lulinet', 'es', 'cliente')
saiu = {pronta('Bom dia Argus') for _ in range(30)}; caso('a dele e a colhida da mesma fala entram num sorteio só, com as palavras delas, uma de cada vez', saiu == {'Bom dia, senhor.', 'Bom dia! Às ordens, senhor.'}, saiu)
caso('a da Lulinet é só dela: com o cliente ela responde, e o Argus não a acha', pronta('hola', 'lulinet', 'cliente') == '¡Hola! ¿En qué le ayudo?' and pronta('hola', 'argus') is None)
caso('o que é só do dono não chega ao cliente', pronta('bom dia', 'lulinet', 'cliente') is None); caso('e ele nunca é tratado como cliente: a ficha escrita para o cliente não chega a ele', pronta('hola', 'lulinet') is None and atendimento.do_assunto('hola', 'lulinet', quem='dono') == [])
ve = lambda quem: [fichas.para_quem(x, quem) for x in ({'para': 'dono'}, {'para': 'cliente'}, {'para': 'todos'}, {})]
caso('a regra é uma só: o dele, e o de todos; quem não se sabe quem é recebe a parte do cliente', (ve('dono'), ve('cliente'), ve('alguém'), ve(None)) == ([True, False, True, True], [False, True, True, False], [False, True, True, False], [False, True, True, False]))
try: atendimento.achados('bom dia', 'argus'); sem_dizer = False
except TypeError: sem_dizer = True
caso('perguntar sem dizer quem fala é um erro, e não “o dono”', sem_dizer)
import indice_do_sentido, numpy as np
V = {'centro': np.eye(4, dtype=np.float32), 'contexto': np.eye(4, dtype=np.float32), 'oficio': np.array(['todos'] * 4), 'para': np.array(['dono', 'cliente', 'todos', ''])}; passa = lambda quem: list(indice_do_sentido.notas(V, np.ones(4, dtype=np.float32), 'argus', quem) > -9)
caso('e o índice da bibliotecária obedece a ela', (passa('dono'), passa('cliente')) == ([True, False, True, True], [False, True, True, False]), (passa('dono'), passa('cliente')))

# COMO ELA ENTRA
n = len(L()), len(fichas.todas()); r = colhe('dono-diz-bom-dia', ['bom dia'], ['Bom dia! Às ordens, senhor.']); caso('colher de novo a mesma não repete nada', (len(L()), len(fichas.todas())) == n and (r['fichas'], r['licoes']) == (0, 0), r)
comprido = 'ey {robo}, mira qué cambió entre la pantalla de antes y la de ahora mismo, por favor'; colhe('dono-compara-telas', [comprido, comprido.capitalize()], ['Ya lo miro, señor.'], lingua='es')
caso('o jeito de dizer entra inteiro, uma vez só, sem o lugar do nome do robô nem a vírgula dele', ficha('dono-compara-telas')['nomes'] == ['ey mira qué cambió entre la pantalla de antes y la de ahora mismo, por favor'], ficha('dono-compara-telas')['nomes'])
caso('só o nome, ou comprido demais, não é um jeito de dizer', [fichas.jeito(x) for x in ('¡{robo}!', 'x' * (fichas.JEITO + 1), '{robo}, tudo bem?')] == [None, None, 'tudo bem?'])
r = atendimento.colhe([{'area': 'argus', 'lingua': 'pt', 'para': 'dono', 'situacao': s, 'colhido': {'jeitos': ['manda ver', j], 'respostas': ['Certo.']}} for s, j in (('aprova', 'pode mandar'), ('apressa', 'anda logo'))])
caso('o mesmo jeito em duas situações não entra em nenhuma: volta como dúvida', [d['jeito'] for d in r['duvidas']] == ['manda ver'] and ficha('aprova')['nomes'] == ['pode mandar'] and ficha('apressa')['nomes'] == ['anda logo'], r)
colhe('olhar-uma-tela', ['confere essa tela'], ['Vou olhar, senhor.'], 'argus', categoria='trabalho'); so_promete = pronta('confere essa tela', conta=False); licoes.ensina_resposta('argus', 'confere essa tela', 'Abrindo a conferência, senhor.', de='dono')
caso('o pedido de trabalho não se responde com a frase colhida, que só promete; a que o dono ensinou vale', (so_promete, pronta('confere essa tela', conta=False)) == (None, 'Abrindo a conferência, senhor.'), (so_promete, pronta('confere essa tela', conta=False)))
colhe('publicar', ['sobe pro teste'], [], 'argus', categoria='trabalho', resolve={'por': 'sessao', 'de': 'professor'}); do_professor = o_que_resolve.decide(ficha('publicar'))
cadernos.muda('assuntos.jsonl', lambda F: [dict(f, resolve={'ferramenta': 'confere_tela', 'caso': 'x'}) if f.get('situacao') == 'publicar' else f for f in F]); colhe('publicar', ['sobe pro teste'], [], 'argus', categoria='trabalho', resolve={'por': 'sessao', 'de': 'professor'})
caso('a marca do professor diz o que resolve, e não troca o que o elogio do dono ensinou', (do_professor, o_que_resolve.decide(ficha('publicar'))) == (('sessao', None), ('ferramenta', 'confere_tela')))
fim()
