"""O QUE O DONO ACHOU ENSINA (fala.veredito · fala.elogio · atendimento.julga · atendimento.bom · atendimento.ruim · atendimento.davoz · atendimento.escada · comofez.disse): cada resposta fica guardada com o
que foi feito, e o “bom” ou o “errado” dele vai àquela, uma vez só. O elogio ensina o jeito de dizer, a ferramenta que resolveu e a resposta; a reclamação desfaz o que ela aprendeu sozinha."""
from de_mentira import caso, fim, memoria_nova
import json, os
import atendimento, cadernos, casos_da_conversa as casos, fichas, intelecto, licoes, placar

LEU = [None]; intelecto.julgou = lambda frase: LEU[0]      # o que o Intelecto leu na fala do dono; None: ele não está aqui, e valem as palavras
N = [0]
def hora(n): return '2026-12-20T10:%02d:%02d.000' % divmod(n, 60)
def guarda(pedido, resposta, degrau='Groq', **k): N[0] += 1; return casos.guarda('argus', pedido, 'inicio', resposta, degrau=degrau, em=hora(N[0]), quem='dono', **k)
def disse(frase, leu=None, **k):
    LEU[0] = leu
    try: return casos.veredito('argus', frase, **k)
    finally: LEU[0] = None
BOM, RUIM, MISTO = ({'assunto': 'x', 'veredito': v} for v in ('bom', 'ruim', 'misto'))
ficha = lambda nome: fichas.acha(fichas.todas(), nome) or {}
ultimo = lambda: casos.todos('argus')[-1]
pronta = lambda frase: (atendimento.pronta('argus', frase, conta=False, quem='dono') or {}).get('resposta')

# GUARDA, E JULGA UMA VEZ SÓ
guarda('abre os ajustes', 'Abrindo Ajustes, senhor.', acao={'faz': 'toca', 'texto': 'Ajustes'}, resultado='toquei em "Ajustes"', consultas=['tela'], juntou=['a', 'b'])
caso('o caso leva o que foi feito, quem respondeu, e por que porta a fala chegou', {k: ultimo().get(k) for k in ('pedido', 'resposta', 'degrau', 'quem', 'juntou', 'consultas', 'veredito')} == {'pedido': 'abre os ajustes', 'resposta': 'Abrindo Ajustes, senhor.', 'degrau': 'Groq', 'quem': 'dono', 'juntou': ['a', 'b'], 'consultas': ['tela'], 'veredito': None}, ultimo())
caso('o elogio vale uma vez só, para aquele', [disse('Exatamente, muito bem'), disse('Excelente')] == ['bom', None] and ultimo()['veredito'] == 'bom')
guarda('abre o câmbio', 'Abrindo o câmbio.'); caso('a reclamação', disse('Você não fez nada, está errado') == 'ruim' and ultimo()['porque'] == 'Você não fez nada, está errado')
guarda('me responda', 'Conferido.'); caso('a fala que não julga não julga', disse('Ok') is None and ultimo()['veredito'] is None)
caso('elogio com reclamação é reclamação', casos.julga('Excelente, mas você não apertou') == 'ruim')
caso('os parecidos voltam ao motor: o que deu certo, e o que não deve repetir, com o que ele disse', 'DEU CERTO' in casos.exemplos('argus', 'abre ajustes de novo') and all(x in casos.exemplos('argus', 'abre o câmbio') for x in ('DEU ERRADO', 'está errado')) and casos.exemplos('argus', 'zebra') == '')
guarda('pedido um', 'um'); arrastou = hora(N[0]); guarda('pedido dois', 'dois'); disse('perfeito', cita=arrastou)
caso('ele arrastou uma fala para responder: o que achou vai àquela, e não à última', [c['veredito'] for c in casos.todos('argus')[-2:]] == ['bom', None])

# QUEM DIZ SE É ELOGIO É O INTELECTO; sem ele, as palavras
def julga(frase, leu=None): LEU[0] = leu; v = casos.julga(frase); LEU[0] = None; return v
caso('ele leu: “não errou nada” é elogio, e o “certo” de um bom dia não é nada', (julga('você não errou nada dessa vez', BOM), julga('certo, bom dia', {'assunto': 'bom-dia'})) == ('bom', None))
caso('ele não leu: valem as palavras', (julga('errado, não é isso'), julga('perfeito')) == ('ruim', 'bom'))
cadernos.muda('assuntos.jsonl', lambda _: [{'assunto': a, 'oficio': 'argus', 'nomes': [], 'fatos': {}} for a in ('olhar-uma-tela', 'outra')])
guarda('resume os avisos', 'Resumi.', consultas=['mudou_hoje'], gaveta='olhar-uma-tela'); caso('“obrigado, mas não resolveu” fica no caso, e não ensina nada', disse('obrigado, mas ainda não resolveu', MISTO) == 'misto' and ultimo()['veredito'] == 'misto' and 'resolve' not in ficha('olhar-uma-tela') and not ficha('olhar-uma-tela')['nomes'])

# O ELOGIO ENSINA À FICHA: o jeito de dizer, e o que a resolveu
guarda('Argus, bota o olho na tela de vendas', 'Seis sobras.', consultas=['confere_tela'], gaveta='olhar-uma-tela'); disse('perfeito')
caso('a frase vira mais um jeito de dizer aquela situação, sem o nome do robô', ficha('olhar-uma-tela')['nomes'] == ['bota o olho na tela de vendas'], ficha('olhar-uma-tela'))
caso('e a ficha guarda a ferramenta que resolveu', ficha('olhar-uma-tela')['resolve'].get('ferramenta') == 'confere_tela' and ficha('olhar-uma-tela')['aulas_de'] == {'dono': 1}, ficha('olhar-uma-tela'))
guarda('olha essa tela', 'Igual.', consultas=['confere_tela'], gaveta='olhar-uma-tela'); disse('errado, não é isso'); caso('errou com ela: a ficha a esquece, e a frase não entra', 'resolve' not in ficha('olhar-uma-tela') and len(ficha('olhar-uma-tela')['nomes']) == 1, ficha('olhar-uma-tela'))
guarda('abre o câmbio e toca em registrar', 'Feito.', acao=[{'faz': 'vai', 'tela': 'Câmbio'}, {'faz': 'toca', 'texto': 'Registrar troca'}], consultas=['maos'], gaveta='outra'); disse('perfeito')
caso('o que ele fez com as mãos vira os passos: o que estava na frase fica aberto, o resto fica o nome', ficha('outra')['resolve'].get('passos') == [{'faz': 'vai', 'tela': '<frase>'}, {'faz': 'toca', 'texto': 'Registrar troca'}], ficha('outra').get('resolve'))
guarda('olha o caixa de hoje', 'Igual.', gaveta='outra'); disse('você entendeu errado', dict(RUIM, erro='entendeu')); guarda('confere de novo', 'Nove sobras.', gaveta='outra'); disse('você inventou isso', RUIM)
caso('“entendeu errado” ensina que a frase não é daquela ficha; “inventou”, não: quem errou foi a resposta', ficha('outra').get('nao_e') == ['olha o caixa de hoje'], ficha('outra').get('nao_e'))
guarda('sim, é a de ajustes', 'Seis diferenças.', gaveta='outra', herdou=True); disse('muito bem'); caso('a que só continuou a conversa não é um jeito de dizer aquilo', 'sim, é a de ajustes' not in ficha('outra')['nomes'], ficha('outra')['nomes'])

# E ENSINA A RESPOSTA
def elogia(pedido, resposta, leu=BOM, frase='perfeito, era isso', **k): guarda(pedido, resposta, **k); disse(frase, leu)
elogia('Argus, que dia comprido', 'Foi mesmo, senhor. Estou aqui.', leu=None); caso('o elogio lido só pelas palavras não cria resposta', pronta('que dia comprido') is None)
elogia('Argus, que dia comprido', 'Foi mesmo, senhor. Estou aqui.'); nova = [l for l in cadernos.le('licoes.jsonl') if l.get('resposta') == 'Foi mesmo, senhor. Estou aqui.']
caso('o que o Intelecto leu, sim: a resposta do motor vira da memória, com a prova escrita', pronta('que dia comprido') == 'Foi mesmo, senhor. Estou aqui.' and [(l['de'], l['estado']) for l in nova] == [('uso', 'provada')] and 'o dono disse que serviu' in nova[0]['prova'], nova)
elogia('quanto deu o caixa', 'Deu 3 mil, senhor.'); elogia('qual é a novidade', 'A vitrine nova, senhor.', consultas=['mudou_hoje']); elogia('sabe a receita do bolo', 'Não sei, senhor.')
caso('a que envelhece não: a que tem número, a que veio de uma consulta, e o “não sei”', [pronta(f) for f in ('quanto deu o caixa', 'qual é a novidade', 'sabe a receita do bolo')] == [None] * 3)

# A RECLAMAÇÃO DESFAZ O QUE ELA APRENDEU SOZINHA
disse_da_memoria = lambda frase: (lambda p: guarda(frase, p['resposta'], degrau='Memória', licao=p['licao']))(atendimento.pronta('argus', frase, quem='dono'))
disse_da_memoria('que dia comprido'); atendimento._ULTIMA.clear(); disse('errado, não foi isso'); caso('a resposta que ela aprendeu sai de uso, mesmo com o programa religado: quem diz qual foi é o caso', pronta('que dia comprido') is None and [l['estado'] for l in cadernos.le('licoes.jsonl') if l.get('de') == 'uso'] == ['aposentada'])
licoes.ensina_resposta('argus', 'boa tarde', 'Boa tarde, senhor.', de='dono'); disse_da_memoria('boa tarde'); disse('errado'); caso('a que ele ensinou, ninguém tira', pronta('boa tarde') == 'Boa tarde, senhor.')

# A ESCADA APRENDE TAMBÉM
n = len(placar.linhas('escada')); guarda('quanto vendeu hoje', 'Vendeu 100 mil.', degrau='Haiku', tipo='conta'); disse('errado, não foi isso'); nova = placar.linhas('escada')[n:]
caso('o motor que errou fica anotado, e por quem', [(x['degrau'], x['tipo'], x['subiu'], x['por']) for x in nova] == [('Haiku', 'conta', True, 'dono')], nova)
guarda('bom dia', 'Bom dia, senhor.', degrau='Memória'); disse('perfeito'); caso('a resposta que não veio de um motor não ensina motor nenhum', len(placar.linhas('escada')) == n + 1)

# ERA DA VOZ, E NÃO DO QUE FOI DITO
CX = memoria_nova(); cadernos.na_caixa(CX); [os.makedirs(os.path.join(CX, *p), exist_ok=True) for p in (('voz',), ('resultados', 'fala-1'))]; open(os.path.join(CX, 'resultados', 'fala-1', 'fala.wav'), 'wb').write(b'RIFF')
json.dump({'etiqueta1': {'robo': 'argus', 'frase': 'Fechei o caixa, senhor.', 'lingua': 'pt', 'pedido': 'fala-1'}}, open(os.path.join(CX, 'voz', 'banco-falas.json'), 'w'))
guarda('fecha o caixa', 'Fechei o caixa, senhor.'); v = disse('a sua voz saiu robótica', {'da_voz': 'ruim'}); P = [json.load(open(os.path.join(CX, 'pedidos', f))) for f in os.listdir(os.path.join(CX, 'pedidos'))]
caso('vai à escola da voz, com a frase e o que ele achou, e o caso fica sem veredito', v is None and ultimo()['veredito'] is None and [(p['setor'], p['ensina']['fala'], p['ensina']['texto']) for p in P] == [('voz', 'ruim', 'Fechei o caixa, senhor.')], P)
fim()
