"""A RESERVA: o que responde quando quem foi chamado não pensou (fala.reserva · fala.escada · fala.fazer · motores.consulta · motores.semfonte · motores.ensina). O que a memória diz que resolve se faz sem
motor nenhum; senão, um motor da escada responde: com a ficha de quem fala, procurando o fato que não tem, e sem afirmar o que ninguém fez. A escada é a de verdade; só o motor é de mentira."""
from de_mentira import caso, fim
import json, os, re
import casos_da_conversa, cotas, livro_das_cotas, reserva_da_fala as reserva
from escada import groq_e_claude, uma_pergunta

groq_e_claude.SORTE = lambda: 0.99; os.environ.update(GROQ_API_KEY='mentira', ANTHROPIC_API_KEY='mentira')
QUEM, LEU, DIZ = [], [], []
def motor(d, texto, imagens=(), prazo=None, bolso=None, de_novo=False): QUEM.append(d['nome']); LEU.append(texto); return json.dumps(DIZ.pop(0), ensure_ascii=False), (1000, 50) if d.get('usd_mtok') else None
uma_pergunta.pergunta = motor


def conversa(frase, *disse, tela='Início', textos=('Início',), historico=(), **k):
    """a fala do dono, e o que cada motor diz, na ordem em que for perguntado"""
    QUEM.clear(); LEU.clear(); DIZ[:] = disse; return reserva.conversa(frase, tela, list(textos), list(historico), **k)


# O QUE ELE LÊ ANTES DE RESPONDER
r = conversa('Argus, o que aparece na tela?', {'resposta': 'Vejo a tela Ajustes, senhor.', 'certeza': 0.9}, tela='ajustes', textos=['Ajustes', 'Contas ligadas'], historico=[{'de': 'dono', 'texto': 'Oi'}])
caso('o Groq responde sozinho, e nada se gasta', r['texto'] == 'Vejo a tela Ajustes, senhor.' and r['degrau'] == 'Groq' and QUEM == ['Groq'] and not r['gasto']['usd'], r)
caso('ele leu quem é, a tela, o que há nela e a conversa; e a fala do dono por último', all(x in LEU[0] for x in ('QUEM VOCÊ É', 'ajustes', 'Contas ligadas', 'dono: Oi')) and LEU[0].endswith('"Argus, o que aparece na tela?"'), LEU[0][-200:])
caso('e onde ele está agora, como um fato', 'ONDE VOCÊ ESTÁ AGORA' in LEU[0] and 'Estou no PC' in LEU[0])
caso('a pergunta manda procurar o que não sabe, dizer de onde tirou cada fato, e não pedir licença para trabalhar', all(x in LEU[0] for x in ('CONSULTAR, NÃO INVENTAR', '"mudou_hoje"', '"memoria"', 'PENSE ANTES', 'Não invente botão', 'NÃO pergunte se pode')))
copiava = re.findall(r'"[^"\n]*(?:conferi|selo dado)[^"\n]*\d[^"\n]*"', reserva._ficha('x'), re.I)
caso('a ficha não traz exemplo de conferência com números: ele o repetia como se fosse um fato', not copiava, copiava[:1])
caso('e não traz o que o time faz: isso se procura', 'O TIME AGORA' not in LEU[0])

# O QUE ELE DISSE CHEGA INTEIRO, e o fato sem fonte vira estudo
ESTRANHO = {'diz': 'a atualização 5.2 tirou a permissão', 'fonte': 'tela'}
r = conversa('Argus, por que o botão Salvar sumiu?', {'resposta': 'É a atualização 5.2, senhor.', 'certeza': 0.9, 'fatos': [ESTRANHO]}, tela='ajustes', textos=['Ajustes', 'Conta'])
caso('o que não está na fonte que ele disse não cala a resposta, e fica anotado', r['texto'] == 'É a atualização 5.2, senhor.' and r['estranhos'] == [ESTRANHO], r)
casos_da_conversa.guarda('argus', 'por que o botão sumiu?', 'ajustes', r['texto'], estranhos=r['estranhos'], quem='dono'); caso('o caso fica marcado para estudo', casos_da_conversa.todos('argus')[-1].get('estudar') == [ESTRANHO])
r = conversa('Argus, das 12 telas, 3 têm defeito. Quantas estão certas?', {'resposta': 'Estão certas 9, senhor.', 'certeza': 0.9, 'fatos': [{'diz': 'subtraí os defeitos do total', 'fonte': 'regra'}, {'diz': 'estão certas 9', 'fonte': 'conta'}]})
caso('a conta e a lógica são dele: não são estranhas', r['estranhos'] == [], r['estranhos'])

# PEDIU UM FATO: o código procura, e ele responde com o que achou
PEDE = lambda busca, onde='memoria': {'consulta': {'onde': onde, 'busca': busca}}
r = conversa('Argus, quando o chat único foi aprovado?', PEDE('chat único aprovado'), {'resposta': 'Foi aprovado em 08/12, senhor.', 'certeza': 0.9, 'fatos': [{'diz': 'chat único aprovado 08/12', 'fonte': 'consulta'}]})
caso('ele pergunta de novo, com o que se achou', len(LEU) == 2 and 'O QUE ACHOU' in LEU[1] and 'APP-MAPA' in LEU[1] and r['estranhos'] == [] and r['consultas'] == ['memoria'], r)
r = conversa('Argus, me fala disso', PEDE('a'), PEDE('b'), PEDE('c')); caso('procura duas vezes, e não mais: na terceira, diz que não achou', len(LEU) == 3 and 'sem mais consultas' in LEU[2] and 'Não achei' in r['texto'], (len(LEU), r['texto']))
r = conversa('Argus, diga oi à visita', {'resposta': 'Muito prazer.', 'certeza': 0.9}); caso('quando não precisa, não procura', len(LEU) == 1 and not r['consultas'], r)
r = conversa('Argus, confere o app inteiro', PEDE('o item 130', 'confere_app')); caso('a que só a cabeça roda ele também pede: o pedido vai a ela, com o nome', (r['chama'] or {}).get('ferramenta') == 'confere_app' and 'confere o app' in r['chama']['tarefa'], r['chama'])

# PASSA O TRABALHO, e nunca diz que fez o que ninguém fez
chama = lambda *disse: conversa('Argus, quantas telas aprovadas tem o mapa?', *disse)['chama']
caso('ele passa o trabalho à sessão dele', chama({'resposta': 'Vou pôr um olho nisso, senhor.', 'certeza': 0.9, 'chama': {'sessao': 'argus', 'tarefa': 'contar as telas'}}) == {'sessao': 'ARGUS', 'tarefa': 'contar as telas'})
for nome in ('olho3', 'ROOT; rm -rf'): c = chama({'resposta': 'Feito o pedido, senhor.', 'certeza': 0.9, 'chama': {'sessao': nome, 'tarefa': 'y'}}); caso('“%s” não é uma sessão que se chame: nada vai a ele' % nome, c is None, c)
caso('uma conversa comum não chama ninguém', chama({'resposta': 'Bom dia, senhor.', 'certeza': 0.9}) is None)
r = conversa('Argus, muda a cor do botão', {'resposta': 'Conferido, senhor.', 'certeza': 0.9}); caso('disse “Conferido”, e nada rodou: o pedido vai à sessão, e a fala não mente', r['chama'] == {'sessao': 'ARGUS', 'tarefa': 'Argus, muda a cor do botão'} and 'onferido' not in r['texto'], r)
r = conversa('Argus, veja as sessões', {'resposta': 'Vou pedir ao PC para verificar, senhor.', 'certeza': 0.9}); caso('prometeu pedir, e não chamou ninguém: a promessa se cumpre', (r['chama'] or {}).get('tarefa') == 'Argus, veja as sessões', r)
recado = lambda sessao: conversa('Argus, avisa que acabou a luz', {'resposta': 'Avisei, senhor.', 'certeza': 0.9, 'recado': {'sessao': sessao, 'texto': 'acabou a luz'}})['recado']
caso('um recado vai só ao Claudinho', [recado(s) for s in ('claudinho', 'olho2', 'ROOT')] == [{'sessao': 'CLAUDINHO', 'texto': 'acabou a luz'}, None, None])

# SEM CERTEZA: o Claude decide, com os fatos e o rascunho; sem o Claude, vale o que o Groq disse
DUVIDA, CERTA = {'resposta': 'Acho que falta pouco.', 'certeza': 0.3}, {'resposta': 'Etapa 67 de 274, senhor.', 'certeza': 0.95}
r = conversa('falta muito?', DUVIDA); caso('sem o plano do mês, ele não fica mudo', r['texto'] == 'Acho que falta pouco.' and QUEM == ['Groq'], (r, QUEM))
L = livro_das_cotas.LivroNaMemoria(); cotas.usar(L); cotas.poe_plano('max', 1, 10); r = conversa('falta muito?', DUVIDA, CERTA)
caso('com ele, o Claude recebe o que o Groq disse, e decide', r['texto'] == CERTA['resposta'] and QUEM == ['Groq', 'Haiku'] and 'RASCUNHOS DOS COLEGAS' in LEU[1] and 'Acho que falta pouco' in LEU[1] and r['gasto']['usd'] > 0, (r, QUEM))
caso('e a reserva nunca é tocada na conversa', not any(k.endswith('-tocada') for k in L.pend), list(L.pend)); cotas.usar(None)
cotas.usar(livro_das_cotas.LivroNaMemoria()); cotas.fecha('groq'); r = conversa('oi'); caso('os dois fora: ninguém responde', r['texto'] is None and r['degrau'] is None and not QUEM, r); cotas.usar(None)

fim()
