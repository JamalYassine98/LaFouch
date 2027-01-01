"""O CAMINHO DA MENSAGEM, do pedido que a ponte pegou à resposta que volta a ele (conversa.login · prepara · abre · curso · q1 · q2 · motor · q4 · subiu · volta · pronta · acorda · balao), e a volta do que ficou esperando
(saida.cabeca · saida.nenhum · saida.cabe · saida.elia). A nuvem do app é de mentira; quem atende também, quando o caso é só do caminho: as falas dele estão em prova_caminho_da_fala."""
from de_mentira import caso, fim, espera, na_hora, nuvem_do_app
import json, os, time
import balao, caminho_da_cabeca, caminho_da_fala as caminho, caminho_da_mensagem as mensagem, casa, cadernos, casos_da_conversa, conversa, conversa_de_mesa, conversas_em_espera as em_espera, dono, escada, intelecto, ordens_do_dono
import pedido_a_cabeca, pedido_do_app, personalidade, quem_ouve, registro_da_cabeca, resposta_da_cabeca, vontade
from intelecto import juncao, leitura

juncao._hora = lambda: 9; APP, CX, LOG = nuvem_do_app(), casa.pc_central(), []
na_hora(mensagem, balao, pedido_do_app, em_espera, caminho); de_verdade = caminho.atende; OLHOU = []; caminho_da_cabeca.olha = lambda **k: OLHOU.append(1)
pedido_a_cabeca.git = lambda pasta, *a: type('R', (), {'stdout': 'a' * 40 if a[0] == 'rev-parse' else '', 'returncode': 1})()
intelecto.assunto = lambda t: None; intelecto.mandou = lambda t: False; vontade.ouviu = lambda *a: None; vontade.vai_abrir = lambda: False; leitura.lida = lambda *a, **k: None
VIU = {}


def atende(q='argus', disse='', enquanto=None, tambem=(), **r):
    """quem atende, de mentira: responde isto"""
    def faz(F):
        VIU.update(F=F, mesa=F.mesa); F.q, F.disse, F.tambem = q, disse, list(tambem); F.r = dict({'texto': disse, 'degrau': 'Vontade'}, **r)
        if enquanto: enquanto(F)
        return F
    caminho.atende = faz


def manda(texto='oi', de='dono', **dados):
    """o app deixa o pedido, e ele anda até o fim → (como ficou o pedido, a resposta)"""
    id_ = APP.pede('conversa', dict({'texto': texto}, **dados), de); doc = next(d for d in pedido_do_app.novos('argus', ('conversa',)) if d['_id'] == id_); pedido_do_app.pega(CX, doc); pedido_do_app.anota(CX, doc); LOG.clear()
    mensagem.atende(mensagem.Mensagem(CX, doc, LOG.append)); p = APP.pedido(id_); return p, p.get('resposta')


# O QUE VAI JUNTO COM A FALA
atende(disse='Certo, senhor.'); p, r = manda('tudo certo?', lugar='mesa', fuso='America/Asuncion', com='stella')
caso('a resposta volta ao pedido: de quem é, o texto, quem pensou e a língua', p['estado'] == 'feito' and p['respondido'] and r == {'de': 'argus', 'texto': 'Certo, senhor.', 'degrau': 'Vontade', 'lingua': 'pt'}, p)
F = VIU['F']; caso('com a fala vai: de quem é o login, com quem ele falava, de onde, e a hora do celular dele', (F.quem, F.com, F.lugar, F.texto) == ('dono', 'stella', 'mesa', 'tudo certo?') and casa.fuso() == 'America/Asuncion', (F.quem, F.com, F.lugar, casa.fuso()))
caso('ele falou: o estudo sozinho espera', dono.ocupado(CX)); caso('terminou: já não está em curso, e a mesa se levantou', not pedido_do_app.no_meio(CX) and not conversa_de_mesa.alguem_conversa())
caso('o sinal acordou o app', 'conversas/argus' in APP.vivo, APP.vivo)
for de in ('sessao', None): manda('oi', de=de, com='elia'); caso('sem o carimbo do dono (%s) é um cliente, e não chega a quem é só dele' % (de or 'nenhum'), (VIU['F'].quem, VIU['F'].com, VIU['F'].na_escada) == ('cliente', 'argus', False), (VIU['F'].quem, VIU['F'].com))
p, r = manda('   '); caso('sem texto nem foto: volta o motivo, e nunca o silêncio', p['estado'] == 'falhou' and 'sem texto' in r['erro'], p)
caso('a foto de outro lugar não é buscada', mensagem.a_foto(CX, 'stellaFotos/../segredo.jpg') is None and mensagem.a_foto(CX, 'https://outro/conv1234567890.jpg') is None)
guardada = mensagem.a_foto; mensagem.a_foto = lambda CX_, onde, log: '/tmp/a.jpg' if onde else None; manda('', foto='stellaFotos/conv1234567890.jpg'); mensagem.a_foto = guardada; caso('só a foto: a fala diz isso, e a foto vai junto', VIU['F'].foto == '/tmp/a.jpg' and 'só uma foto' in VIU['F'].texto, VIU['F'].texto)
atende(enquanto=lambda F: 1 / 0); p, r = manda(); caso('quem atende quebrou: o pedido volta com o motivo, e nada fica aberto', p['estado'] == 'falhou' and 'ZeroDivisionError' in r['erro'] and not conversa_de_mesa.alguem_conversa() and not pedido_do_app.no_meio(CX), p)
atende(disse='x ' * casa.PACOTE); p, r = manda(); caso('não coube no pacote: ele diz isso, e o pacote abre no app', p['estado'] == 'feito' and 'ficou grande demais' in r['texto'] and r['de'] == 'argus', str(r)[:200])

# O BALÃO CONTA AO VIVO
def enquanto(F): quem_ouve.conta('para', ('Stella',)); VIU['rosto'] = APP.docs[ID()].get('quem'); quem_ouve.conta('passo', 'Usando calculadora'); VIU['passo'] = APP.docs[ID()].get('andamento'); quem_ouve.conta('Gemma', 'A conta dá'); VIU['escrita'] = APP.docs[ID()].get('escrevendo')
ID = lambda: list(APP.docs)[-1]; atende('stella', 'A conta dá 12, senhor.', enquanto); p, r = manda('faz a conta', com='stella'); caso('enquanto se pensa, o app vê o rosto, o passo e a fala sendo escrita', (VIU['rosto'], VIU['passo'], VIU['escrita']) == ('stella', 'Usando calculadora', 'A conta dá'), VIU)
def da_elia(F): quem_ouve.conta('Gemma', 'O Salmo diz: “um texto'); VIU['elia'] = APP.docs[ID()].get('escrevendo')
atende('elia', 'Está ali.', da_elia); manda('lê para mim', com='elia'); caso('com a Elia, a escrita ao vivo para onde o versículo começaria', VIU['elia'] == 'O Salmo diz', VIU['elia'])
atende('argus', 'Eu vi, senhor.', tambem=('stella',)); guardada = conversa_de_mesa.tambem; conversa_de_mesa.tambem = lambda F, q, *a: 'Eu também, senhor.'; p, r = manda('os dois viram?'); conversa_de_mesa.tambem = guardada
caso('chamou dois: a primeira vai já ao balão, e a do outro chega com a resposta', json.loads(p['ja'])['texto'] == 'Eu vi, senhor.' and r['mais'] == [{'de': 'stella', 'texto': 'Eu também, senhor.'}], (p.get('ja'), r))

# AS TRÊS PERGUNTAS
atende(enquanto=lambda F: setattr(F, 'levada', True) or setattr(F.mesa, 'levada_por', 'pedido-9')); p, r = manda(); caso('uma fala seguida levou esta: o app tira este balão', r == {'texto': '', 'junto': 'pedido-9'}, r)
atende(enquanto=lambda F: setattr(F, 'so_o_claudinho', True)); p, r = manda(); caso('era só para o Claudinho: o app tira o balão, e ele responde na mesa', r == {'texto': '', 'mesa': True}, r)
atende(disse=personalidade.sem_motor('argus'), enquanto=lambda F: setattr(F, 'espera_motor', True), texto=None); p, r = manda('e agora?'); esta = ID()
caso('faltou motor: o balão avisa, e a conversa fica guardada, esperando um', p['estado'] == 'recebido' and p['andamento'] == personalidade.sem_motor('argus')[:200] and [c['doc']['_id'] for c in em_espera.lista(CX) if c.get('motor')] == [ID().split('/')[1]], p)
DE_NOVO = []; volta = lambda: em_espera.olha(CX, DE_NOVO.append, LOG.append)
escada.alguem_pode = lambda: False; volta(); calado = not DE_NOVO; escada.alguem_pode = lambda: True; volta(); caso('um motor voltou: a mesma fala é pensada de novo, uma vez', calado and [d['dados']['texto'] for d in DE_NOVO] == ['e agora?'] and not em_espera.lista(CX), DE_NOVO)
nuvem, casa.na_nuvem = casa.na_nuvem, lambda: True; em_espera.espera_um_motor(CX, dict(DE_NOVO[0], _desde=time.time() - em_espera.MOTOR_NA_NUVEM - 1)); volta(); casa.na_nuvem = nuvem; caso('na nuvem, passou do prazo: ele diz que não conseguiu', 'Não consegui confirmar a tempo' in APP.pedido(esta.split('/')[1])['resposta']['texto'] and not em_espera.lista(CX))


# SOBE À CABEÇA, E A RESPOSTA CHEGA DEPOIS
def sobe(q='argus', texto='confere a tela', disse='', **chama):
    atende(q, disse, texto=disse, chama={'sessao': pedido_a_cabeca.sessao_de(q), **chama}); manda(texto, com=q); return ID().split('/')[1], (em_espera.lista(CX) or [{}])[-1]
def acaba(c, estado='pronto', **r): f = resposta_da_cabeca._da_conversa(c['id']); os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(dict(r, id=c['id'], estado=estado), open(f, 'w', encoding='utf-8')); volta()
id_, c = sobe(ferramenta='confere_app'); pedido = pedido_a_cabeca.da_caixa_do_pc()[-1]
caso('pediu ajuda: o pedido entra na caixa da cabeça, com a ferramenta que ele escolheu, e a cabeça acorda', 'confere a tela' in pedido['tarefa'] and '"confere_app"' in pedido['tarefa'] and pedido['papel'] == 'ARGUS' and pedido['robo'] == 'argus' and OLHOU, pedido)
caso('e a conversa espera por ela: o app continua com o pedido aberto', APP.docs['stellaPedidos/' + id_]['estado'] == 'recebido' and c['id'] == pedido['id'] and c['fala']['texto'] == 'confere a tela', c)
registro_da_cabeca.passo = lambda pid, sessao: 'o Argus está lendo o mapa'; n = len(APP.chamadas); volta(); volta(); caso('o balão mostra o passo dela, só quando muda', APP.docs['stellaPedidos/' + id_]['andamento'] == 'o Argus está lendo o mapa' and len(APP.chamadas) == n + 1, len(APP.chamadas) - n)
APP.fora = True; acaba(c, resumo='PEDIDO x: PARA O DONO: A tela está certa. — TÉCNICO: git diff vazio'); parada = em_espera.lista(CX); APP.fora = False; volta(); r = APP.pedido(id_)['resposta']
caso('ela terminou sem internet: a resposta fica guardada, e vai quando a internet volta', len(parada) == 1 and parada[0]['resposta'] and r['texto'] == 'Senhor, a tela está certa.' and not em_espera.lista(CX), (r, em_espera.lista(CX)))
caso('o que foi dito entra no histórico de quem respondeu', conversa.todas('argus')[-1]['texto'].startswith('Senhor, a tela') if conversa.todas('argus')[-1].get('de') != 'dono' else conversa.todas('argus')[-2:], conversa.todas('argus')[-2:])
for estado, motivo, diz in (('erro', 'o PC caiu', 'Senhor, não consegui terminar: o PC caiu'), ('parado', '', 'Parei, senhor.'), ('parado', 'passou de 60 min sem notícia', 'Senhor, não consegui terminar: passou de 60 min sem notícia')):
    id_, c = sobe(); acaba(c, estado, motivo=motivo); caso('ela não terminou (%s): ele diz isso, e por quê' % (motivo or 'ele mandou parar'), APP.pedido(id_)['resposta']['texto'] == diz, APP.pedido(id_)['resposta'])
id_, c = sobe(); como = caminho_da_cabeca.como_esta; caminho_da_cabeca.como_esta = lambda p: {'estado': 'erro', 'motivo': 'o pedido não está mais na caixa do PC'}; volta(); time.sleep(.3); caminho_da_cabeca.como_esta = como; caso('ninguém mais vem: ela não fica à espera', APP.docs['stellaPedidos/' + id_]['estado'] == 'feito' and not em_espera.lista(CX), APP.pedido(id_))

# A STELLA E A ELIA
CONTOU, GUARDOU = [], []; vontade.aprendeu = lambda frase, explicou, fio, CX_, log, ferramenta=None: CONTOU.append((explicou, ferramenta)) or 'Entendi, senhor: a maré é a Lua puxando o mar.'; vontade.guarda = lambda frase, explicou, CX_, log: GUARDOU.append(explicou)
id_, c = sobe('stella', 'como é a maré?'); acaba(c, resumo='PARA ELA: A Lua puxa a água do mar. — TÉCNICO: nada'); time.sleep(.2); r = APP.pedido(id_)['resposta']
caso('a Stella pediu ajuda: quem conta é ela, com as palavras dela, e o que aprendeu vai ao diário', (r['de'], r['texto']) == ('stella', 'Entendi, senhor: a maré é a Lua puxando o mar.') and CONTOU[-1] == ('A Lua puxa a água do mar.', None) and GUARDOU == ['A Lua puxa a água do mar.'], (r, CONTOU, GUARDOU))
aula = {'titulo': 'A maré', 'de_quem': 'stella', 'para': 'dono', 'lingua': 'pt', 'situacao': 'pergunta-da-mare', 'assunto': 'o dono pergunta da maré', 'jeitos': ['como é a maré'], 'respostas': ['É a Lua, senhor.'], 'resolve': 'conversa'}
id_, c = sobe('stella', 'como é a maré?'); acaba(c, resumo='PARA ELA: É a Lua. AULA%s' % json.dumps(aula)); r = APP.pedido(id_)['resposta']
import fichas; f = next((f for f in fichas.todas() if f.get('situacao') == 'pergunta-da-mare'), None); caso('a aula que veio na fala sai dela, e entra na memória na hora, sem cartão', 'AULA' not in str(r) and 'aula' not in r and CONTOU[-1][0] == 'É a Lua.' and f and f['oficio'] == 'stella', (r, f))
id_, c = sobe('elia', 'e então?'); acaba(c, resumo='PARA O DONO: Está escrito: “uma frase inventada que parece versículo” (Salmo 200:99).'); r = APP.pedido(id_)['resposta']; caso('o que a cabeça escreveu pela Elia também passa pela trava: o versículo que não existe não sai', r['de'] == 'elia' and 'inventada' not in str(r), r)
atende('elia', 'Leia comigo. VERSICULO{João 3:16} O que lhe parece?'); p, r = manda('um versículo', com='elia'); L = [r] + r.get('mais', []); caso('na fala dela, cada versículo vira um cartão, e o texto é o da Bíblia', [bool(x.get('versiculo')) for x in L] == [False, True] and L[1]['versiculo']['r'].startswith('João 3:16') and len(L[1]['versiculo']['t']) > 40 and 'VERSICULO' not in str(L), L)
pedido_a_cabeca.pede = lambda *a, **k: 1 / 0; id_, c = sobe(); r = APP.pedido(id_)['resposta']; caso('o pedido não pôde subir: ele diz isso, em vez de calar', 'não consegui passar o pedido' in r['texto'] and not em_espera.lista(CX), r)

# TUDO DE VERDADE, uma vez: a memória responde, e a resposta chega ao app
caminho.atende = de_verdade; leitura.pela_mesa = lambda texto, com, mesa, quem=None, aula=None: ((com,), ()); ordens_do_dono.cumpre('argus', 'Argus, resposta: boa noite = Boa noite, senhor.'); juncao._hora = lambda: 21
p, r = manda('Boa noite, Argus', com='argus'); caso('a fala entra por um lado e a resposta da memória sai pelo outro', p['estado'] == 'feito' and (r['de'], r['texto'], r['degrau']) == ('argus', 'Boa noite, senhor.', 'Memória') and casos_da_conversa.todos('argus')[-1]['pedido'] == 'Boa noite, Argus', r); fim()
