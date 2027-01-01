"""AS PALAVRAS NA ENTRADA, E A FALA NA SAÍDA (saida.junta · saida.lingua · intelecto.naoleu): o que se escreve depressa vira a palavra inteira, na língua de quem fala, sem perder o que muda o sentido; e os
pedaços de uma resposta viram uma fala só: um “senhor”, um cumprimento, o da hora dele, e uma língua."""
from de_mentira import caso, fim
import intelecto
from intelecto import juncao

P, extenso, J = intelecto.palavras, intelecto.por_extenso, intelecto.junta; juncao._hora = lambda: 9

# NA ENTRADA
caso('a abreviação vira a palavra inteira', P('qnto sai pra hj?') == P('quanto sai para hoje?') and 'whatsapp' in P('me chama no zap'), P('qnto sai pra hj?'))
caso('o que muda o sentido fica: “não entendi” não é “entendi”, e o “no” do espanhol também nega', P('não entendi') != P('entendi') and P('no entendí') != P('entendí') and P('para tudo') != P('tudo'))
caso('o nome do robô e o que só liga a frase saem', P('Argus, por favor, abre a tela de peças') == P('peças'), P('Argus, por favor, abre a tela de peças'))
caso('só a abreviação muda; o resto vai como veio', [extenso(t) for t in ('Kd você?', 'Vc ta no pc ou na nuvem?', 'Abre a tela de Despesas')] == ['cadê você?', 'você está no pc ou na nuvem?', 'Abre a tela de Despesas'], [extenso(t) for t in ('Kd você?', 'Vc ta no pc ou na nuvem?')])
caso('em espanhol, vira a palavra do espanhol', (extenso('Bn y tb, q podemos hacer ahora?'), extenso('xq no me respondes')) == ('bien y también, que podemos hacer ahora?', 'porque no me respondes'), (extenso('Bn y tb, q podemos hacer ahora?'), extenso('xq no me respondes')))
caso('e o que a língua da frase não tem fica: “tu” em espanhol é “tu”', (extenso('cual es tu nombre'), extenso('tu tb pode vir pfv')) == ('cual es tu nombre', 'você também pode vir por favor'), (extenso('cual es tu nombre'), extenso('tu tb pode vir pfv')))
caso('a uma letra de distância, ou duas vizinhas trocadas', intelecto.perto('entrga', 'entrega') and intelecto.perto('entrgea', 'entrega') and not intelecto.perto('entrega', 'entrega') and not intelecto.perto('frete', 'frota1') and not intelecto.perto('rosto', 'resta'))
caso('a língua da frase; a que não diz segue a última fala dele que disse', [intelecto.lingua(t) for t in ('quero ver os óculos', '¿cuánto cuesta el marco?', 'ok')] == ['pt', 'es', None] and intelecto.lingua('ok', (('dono', '¿cómo está la tienda?'), ('robô', 'Está bem.'))) == 'es')
a, b = 'o que dizem (argus · português · para dono)', 'o que dizem (argus · espanhol · para dono)'; caso('o endereço de uma ficha faz parte do nome dela: a mesma situação noutra língua é outra ficha', intelecto.chave(a) != intelecto.chave(b) and intelecto.chave('Formato de Rosto') == intelecto.chave('formato do rosto'))

# NA SAÍDA: os pedaços da memória
caso('o “senhor” que chama fica só no primeiro', J(['Bom dia, senhor.', 'Estou no PC, senhor.'], {'lingua': 'pt'}) == 'Bom dia, senhor. Estou no PC.')
caso('o que faz parte da frase fica', J(['Pois não, senhor, estou aqui.', 'Senhor, o pedido saiu.'], {}) == 'Pois não, senhor, estou aqui. O pedido saiu.' and J('O senhor quer o relatório?') == 'O senhor quer o relatório?')
caso('o cumprimento não se repete; o pedaço que era só isso sai', J(['Bom dia, senhor.', 'Bom dia! Às ordens.'], {}) == 'Bom dia, senhor. Às ordens.' and J(['Olá, senhor.', 'Bom dia, senhor.'], {}) == 'Olá, senhor.')
caso('línguas diferentes não se juntam', J(['Hola, señor.', 'Estou no PC, senhor.'], {}) is None and J(['Bom dia, senhor.'], {'lingua': 'es'}) is None)
caso('em espanhol também, e cada pedaço é uma frase inteira', J(['¡Hola, señor!', 'aquí estoy, señor'], {'lingua': 'es'}) == '¡Hola, señor! Aquí estoy.')

# A FALA DE UM MOTOR
caso('“Conferido.” colado numa conversa sai: nada foi conferido; a fala que era só isso fica, e é ela que se sabe vazia', (J('Estou na nuvem, senhor. Conferido.'), J('Conferido.'), intelecto.so_conferencia('Conferido, senhor.'), intelecto.so_conferencia('Conferi o preço, senhor.')) == ('Estou na nuvem, senhor.', 'Conferido.', True, False))
caso('a palavra no meio de uma frase não é tocada', J('O preço foi conferido ontem, senhor.') == 'O preço foi conferido ontem, senhor.')
fala = 'Claro, senhor. Veja:\n\n1. O título\n2. A cor\n\nQuer que eu siga, senhor?'; caso('os parágrafos e a lista que ela escreveu continuam separados', J(fala) == 'Claro, senhor. Veja:\n\n1. O título\n2. A cor\n\nQuer que eu siga?', J(fala))
caso('o que ela já disse nesta resposta não se diz de novo', juncao.sem_o_dito('Vou usar a calculadora, senhor. São 80 mil.', ['Vou usar a calculadora.']) == 'São 80 mil.' and juncao.sem_o_dito(fala, []) == fala)

# O CUMPRIMENTO É O DA HORA DELE
def na_hora(h, fala, dele=''): juncao._hora = lambda: h; return J(fala, dele=dele)
caso('“bom dia” às dez da noite vira “boa noite”, nas duas línguas', [na_hora(h, 'Bom dia, senhor.') for h in (9, 15, 22)] == ['Bom dia, senhor.', 'Boa tarde, senhor.', 'Boa noite, senhor.'] and na_hora(22, '¡Buenos días, señor!') == '¡Buenas noches, señor!', [na_hora(h, 'Bom dia, senhor.') for h in (9, 15, 22)])
caso('um voto não é um cumprimento', na_hora(22, 'Tenha um bom dia de trabalho, senhor.') == 'Tenha um bom dia de trabalho, senhor.')
caso('e a quem vai dormir se diz “boa noite” a qualquer hora', na_hora(15, 'Boa noite, senhor.', dele='vou dormir') == 'Boa noite, senhor.' and na_hora(15, 'Boa noite, senhor.') == 'Boa tarde, senhor.')
fim()
