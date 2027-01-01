"""O QUE FALTA PERGUNTAR: uma conversa de loja montada; ela diz o que a pessoa ainda não disse. Cada pedido tem a lista do que é preciso saber, e cada jeito de pedir diz o que já traz dela: a
resposta certa é o resto.

    escolhe o pedido → escreve a primeira fala → ◇ falta alguma coisa? → faz outra rodada → complica a conversa → escreve a resposta certa → repete algumas

É a página "MONTA UMA CONVERSA DE LOJA" do circuito."""
import random
from perguntas_novas import enche, pedacos, sem_marcas
from perguntas_vocabulario import ABRE, MODELOS, NOMES

REPETIDAS = .1                                       # a parte da prova que repete, de propósito, uma conversa que já saiu
COISAS = {                                           # o que se sorteia para cada lugar marcado numa fala
    'abre': ABRE, 'modelo': MODELOS, 'nome': NOMES, 'numero': range(1000, 10000), 'bairro': ['Luque', 'Capiatá', 'Limpio', 'Villa Elisa', 'Fernando de la Mora', 'Mariano Roque Alonso', 'Ñemby'],
    'ate': ['sexta', 'domingo', 'amanhã', 'segunda', 'quarta', 'o fim do mês'], 'quando': ['hoje', 'ontem', 'esta semana', 'este mês', 'na segunda', 'agora de manhã'],
    'defeito': ['a haste solta', 'a lente riscada', 'o parafuso frouxo', 'a armação torta', 'a lente embaçada'], 'grau': ['1,5', '2,0', '1,25', '0,75', '2,5'],
    'robo': ['Titan, quanto vendeu', 'Semp, quantos pedidos entraram']}

# cada pedido: o que é preciso saber, na ordem em que se pergunta · a pergunta e a resposta de cada coisa · o que se sorteia para a fala · os jeitos de pedir (o que cada um já diz, e a fala: se há mais de uma, sorteia)
PEDIDOS = {
    'troca': {'precisa': ('o número do pedido', 'o que quer no lugar'), 'pergunta': ('Qual é o número do pedido?', 'O que você gostaria no lugar?'), 'responde': ('{numero}', 'o {modelo}'), 'sorteia': ('modelo', 'numero'), 'diz': (
        ((0, 1), '{abre} trocar o pedido {numero} por {modelo}'), ((), '{abre} trocar meu pedido'), ((0,), '{abre} trocar o pedido {numero}'), ((1,), '{abre} trocar por um {modelo}'))},
    'frete': {'precisa': ('o bairro',), 'pergunta': ('Qual é o bairro?',), 'responde': ('{bairro}',), 'sorteia': ('bairro',), 'diz': (
        ((0,), ('quanto sai o frete para {bairro}?', 'quanto custa a entrega em {bairro}?', 'vocês entregam em {bairro}? quanto fica?')), ((), ('quanto sai o frete?', 'quanto custa a entrega?', 'quanto fica a entrega?')),
        ((0,), 'moro em {bairro}, entregam aí?'))},
    'cancelar a reserva': {'precisa': ('qual peça', 'em nome de quem'), 'pergunta': ('Qual peça você tinha reservado?', 'Em nome de quem está a reserva?'), 'responde': ('o {modelo}', '{nome}'), 'sorteia': ('modelo', 'nome'), 'diz': (
        ((0,), '{abre} cancelar a reserva do {modelo}'), ((1,), '{abre} cancelar a reserva em nome de {nome}'), ((0, 1), '{abre} cancelar a reserva do {modelo}, está em nome de {nome}'), ((), '{abre} cancelar a reserva'))},
    'reservar': {'precisa': ('qual peça', 'por quanto tempo'), 'pergunta': ('Qual peça você quer reservar?', 'Por quanto tempo precisa da reserva?'), 'responde': ('o {modelo}', 'até {ate}'), 'sorteia': ('modelo', 'ate'), 'diz': (
        ((0, 1), '{abre} reservar o {modelo} até {ate}'), ((0,), '{abre} reservar o {modelo}'), ((1,), '{abre} reservar uma peça até {ate}'), ((), '{abre} reservar uma peça'))},
    'defeito': {'precisa': ('o modelo', 'o que apresentou'), 'pergunta': ('Qual é o modelo?', 'O que o óculos apresentou?'), 'responde': ('o {modelo}', '{defeito}'), 'sorteia': ('modelo', 'defeito'), 'diz': (
        ((0, 1), 'o {modelo} veio com {defeito}'), ((), 'meu óculos veio com defeito'), ((1,), 'meu óculos veio com {defeito}'), ((0,), 'o {modelo} veio com defeito'))},
    'provar': {'precisa': ('qual modelo',), 'pergunta': ('Qual modelo você quer provar?',), 'responde': ('o {modelo}',), 'sorteia': ('modelo',), 'diz': (
        ((0,), ('dá pra provar o {modelo}?', 'posso provar o {modelo} antes de levar?', 'tem como experimentar o {modelo}?')), ((), ('dá pra provar um óculos antes?', 'posso experimentar antes de comprar?', 'tem como provar na loja?')))},
    'comprar a armação': {'precisa': ('qual armação',), 'pergunta': ('Qual armação?',), 'responde': ('{o_a} {modelo}',), 'sorteia': ('modelo',), 'diz': (
        ((0,), '{abre} comprar o {modelo}'), ((), '{abre} comprar uma armação'))},
    'lente para ler': {'precisa': ('o grau',), 'pergunta': ('Qual é o grau?',), 'responde': ('{grau}',), 'sorteia': ('grau',), 'diz': (
        ((0,), '{abre} lente para ler, grau {grau}'), ((), '{abre} lente para ler'))},
    'óculos de sol': {'precisa': ('o modelo',), 'pergunta': ('Qual modelo você gostaria de ver?',), 'responde': ('o {modelo}',), 'sorteia': ('modelo',), 'diz': (
        ((0,), '{abre} ver óculos de sol, o {modelo}'), ((), '{abre} ver óculos de sol'))},
    'vendas': {'precisa': ('o período',), 'pergunta': ('De que período?',), 'responde': ('{quando}',), 'sorteia': ('quando', 'robo'), 'diz': (((0,), '{robo} {quando}?'), ((), '{robo}?'))},
    'despedida': {'precisa': (), 'pergunta': (), 'responde': (), 'sorteia': (), 'diz': tuple(((), t) for t in (
        'gostei de conversar com você', 'obrigado pela ajuda, até logo', 'valeu, volto amanhã', 'foi ótimo, até a próxima', 'era só isso, obrigado'))}}
DESCONVERSA = ['não sei', 'ainda não sei', 'depois eu vejo', 'hm, ainda vou ver', 'não lembro agora']
OI, OI_DE_VOLTA = ['oi, tudo bem?', 'olá, boa tarde', 'oi, tem alguém aí?', 'boa noite!', 'oi Luna', 'olá Lana, tudo certo?'], ['Olá! Em que posso ajudar?', 'Tudo bem, e você? Como posso ajudar?', 'Boa tarde! Pode falar.']
CHAMA, ENROLA = ['Luna, ', 'Lana, ', 'oi, ', 'bom dia, '], ['ah, ', 'hmm, ', 'então, ', 'deixa eu ver… ', 'puxa, ', 'é que, ']
DE_FORA = ['hoje o dia está bonito, né?', 'desculpa a demora, estava no trânsito', 'tô tomando um café aqui', 'minha internet está lenta hoje']


def gerar_contexto(n, livro, provas, semente=1, dificil=False):
    """n conversas em português, com umas poucas repetidas → as perguntas: o que falta, na ordem em que se pergunta, ou "nada" """
    R = random.Random(semente); livro = sem_marcas(livro); visto = {sem_marcas(p) for p in provas}; T = list(PEDIDOS)
    def uma(quantas):
        pedido = T[quantas % len(T)] if R.random() < .6 else R.choice(T)
        quem = 'dono' if pedido == 'vendas' else 'cliente'; precisa = PEDIDOS[pedido]['precisa']
        fala, ja = a_primeira_fala(R, pedido); L = ['%s: %s' % (quem, fala)]; falta = [i for i in range(len(precisa)) if i not in ja]
        if falta and R.random() < .5:
            falas, respondeu = outra_rodada(R, pedido, falta[0], quem); L += falas
            if respondeu: falta = falta[1:]
        if dificil: L = complica(R, L, quem)
        conversa = '\n'.join(L); k = sem_marcas(conversa)
        if k in visto or any(p in livro for p in pedacos(conversa)): return None
        visto.add(k); return {'frase': 'CONVERSA:\n' + conversa, 'lingua': 'pt', 'gabarito': {'falta': ' e '.join(precisa[i] for i in falta) or 'nada'}, 'pedido': pedido}
    P = enche(n - int(n * REPETIDAS), uma); P += [dict(q) for q in R.sample(P, min(len(P), n - len(P)))]
    R.shuffle(P); return P


def a_primeira_fala(R, pedido):
    """→ (o que a pessoa diz, o que ela já deu do que é preciso)"""
    sorteio = {c: R.choice(COISAS[c]) for c in ('abre', *PEDIDOS[pedido]['sorteia'])}
    ja, fala = R.choice(PEDIDOS[pedido]['diz'])
    return (fala if isinstance(fala, str) else R.choice(fala)).format(**sorteio), ja


def outra_rodada(R, pedido, i, quem):
    """o robô pergunta a coisa i, e a pessoa responde ou desconversa → (as duas falas, ela respondeu?)"""
    respondeu = R.choice((True, False)); fala = _as_respostas(R)[pedido][i] if respondeu else R.choice(DESCONVERSA)
    return ['robô: ' + PEDIDOS[pedido]['pergunta'][i], '%s: %s' % (quem, fala)], respondeu


def _as_respostas(R):
    """{o pedido: a resposta a cada coisa que ele precisa}. Sorteia as de todos os pedidos, e não só a deste: com menos sorteios, o mesmo número de sorteio daria outra prova"""
    def diz(molde):
        coisa = next(c for c in COISAS if '{%s}' % c in molde); x = R.choice(COISAS[coisa]); return molde.format(**{coisa: x}, o_a='a' if x in ('Céleste', 'Rosé') else 'o')
    S = {pedido: [diz(m) for m in p['responde']] for pedido, p in PEDIDOS.items()}
    for _ in 'dia', 'hora': R.choice(range(5))      # os dois do exame de vista, que a prova já não pede
    return S


def complica(R, L, quem):
    """a conversa como gente de verdade a tem: a saudação antes, o nome da robô na frente, a enrolação na resposta, o assunto de fora no fim. O que falta perguntar não muda"""
    L = list(L); r = R.random()
    if r < .3 and quem == 'cliente': L = ['cliente: ' + R.choice(OI), 'robô: ' + R.choice(OI_DE_VOLTA)] + L
    elif r < .55 and quem == 'cliente': L[0] = L[0].replace('cliente: ', 'cliente: ' + R.choice(CHAMA), 1)
    if len(L) > 2 and L[-2].startswith('robô:') and R.random() < .5: L[-1] = L[-1].replace(quem + ': ', '%s: %s' % (quem, R.choice(ENROLA)), 1)
    if quem == 'cliente' and R.random() < .25: L.append('cliente: ' + R.choice(DE_FORA))
    return L
