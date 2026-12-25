# O CIRCUITO ÚNICO (25/12): um desenho só, em que tudo tem de onde vem e para onde vai. Cada peça existe UMA vez, no lugar dela, e entra ligada: a conferência
# (confere) não deixa sair uma ponta solta, um nome repetido ou uma ligação para uma peça que não existe. Vai crescendo por partes; o que ainda não entrou
# fica no desenho antigo (circuito_gera.py), que encolhe a cada parte. 1ª parte (25/12): o cérebro, a memória com a bibliotecária e a escola.
# A PEÇA = (região, coluna, linha, cor, título, o que ela faz, a caixa que o toque abre, mais). A LIGAÇÃO = (de, para, o que passa, 'feito' | 'afazer').
# Lido no código em 25/12: memoria/bibliotecaria.py · memoria/aprende.py · memoria/estudo.py · cerebro/intelecto/maior.py · cerebro/ciclo.py · cerebro/livre.py ·
# escola/entrada.py, treina.py, professor.py · central/vigia.py, ponte_stella.py, trabalho.py.
import hashlib, html, json, os, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
OURO, CIANO, ROXO, ROSA, VERDE, CINZA = '#d4a843', '#3fd0e6', '#c76bff', '#f0a5c0', '#5fdc7a', '#8fa0b6'
SETA = {OURO: 'ag', CIANO: 'ac', ROXO: 'am', ROSA: 'ap', VERDE: 'av', CINZA: 'ax'}
COL, L0, PASSO = 240, 60, 330
Y = {'A0': 236, 'A1': 386, 'B0': 680, 'B1': 830, 'B2': 980, 'B3': 1130, 'C0': 1424, 'C1': 1574, 'C2': 1724}   # entre uma região e outra, o corredor das linhas
W, H = L0 + 7 * PASSO + COL + 130, 1870
x_ = lambda c: L0 + c * PASSO

PECAS = {
 # as pessoas
 'clientes': (0, 'A0', ROSA, '☺ CLIENTES', ('pelo site e pelo WhatsApp', 'só recebem o que é de cliente'), 'clientes', {'lados': 'L'}),
 'dono': (0, 'A1', OURO, '◉ DONO', ('fala, julga e aprova', 'vê tudo ao vivo'), 'conversa', {'lados': 'NSL'}),
 'claudinho': (0, 'C0', CIANO, '✦ CLAUDINHO', ('escreve as aulas, os livros', 'e a colheita'), 'claudinho', {'lados': 'NLS'}),
 # o intelecto
 'ouvido': (1, 'A0', ROXO, 'OUVIDO', ('entende o que escutou', 'hoje quem ouve é o celular'), 'ouvido', {'falta': True}),
 'porta': (1, 'A1', CINZA, 'A PORTA · o carimbo', ('o login diz quem fala', 'falas seguidas viram uma só'), 'conversa', {}),
 'spam': (2, 'A0', CINZA, 'SEM SENTIDO · SPAM', ('para aqui, antes de gastar',), 'intelecto', {'falta': True, 'fim': True}),
 'le': (2, 'A1', ROXO, 'INTELECTO · lê', ('o assunto e a situação', 'sabendo quem fala'), 'intelecto', {}),
 'mesa': (3, 'A0', ROXO, 'QUEM RESPONDE · a mesa', ('a quem o senhor fala, ou o dono', 'do assunto, e quem tem vontade'), 'mesa', {}),
 'confere': (3, 'A1', ROXO, 'INTELECTO · confere', ('os fatos sustentam?', 'a dúvida é dele'), 'intelecto', {}),
 'robos': (4, 'A0', ROSA, '☷ OS SEIS ROBÔS', ('a ficha de cada um: como fala', 'e o que nunca faz'), 'robos', {}),
 'monta': (4, 'A1', ROXO, 'INTELECTO · monta', ('a fala, com palavras', 'na língua de quem falou'), 'intelecto', {}),
 'juncao': (5, 'A1', ROXO, 'INTELECTO · a junção', ('uma fala só, dos pedaços',), 'saida', {'h': 74}),
 'resposta': (6, 'A1', CINZA, 'A RESPOSTA', ('o balão no chat',), 'saida', {'h': 74}),
 'voz': (7, 'A1', ROXO, 'VOZ', ('monta o som e confere', 'desligada desde 17/12'), 'voz', {'falta': True}),
 # a memória
 'traz': (1, 'B0', OURO, 'A BIBLIOTECÁRIA · traz, na hora da conversa', ('as 14 fichas mais perto da frase  ·  o fio da conversa e o plano aberto  ·  as respostas, e o saber que a ficha aponta',), 'memoria', {'w': 3 * PASSO + COL}),
 'planos': (1, 'B1', OURO, '▤ OS PLANOS', ('o que o senhor decidiu,', 'com as suas palavras'), 'sabe', {}),
 'conversas': (2, 'B1', OURO, '▤ CONVERSAS E CASOS', ('o que se disse', 'e o que se fez'), 'comofez', {}),
 'indice': (3, 'B1', OURO, '▤ O ÍNDICE', ('o sentido de cada ficha', 'e a estante dela'), 'memoria', {}),
 'respostas': (4, 'B1', OURO, '▤ AS RESPOSTAS', ('105 mil: várias por ficha,', 'para nunca repetir a mesma'), 'sabe', {}),
 'acerta': (1, 'B2', OURO, 'A BIBLIOTECÁRIA · acerta', ('“bom”: mais um jeito de dizer', '“errado”: a resposta sai'), 'memoria', {}),
 'arruma': (2, 'B2', OURO, 'A BIBLIOTECÁRIA · arruma', ('dá estante à ficha', 'que nasceu do uso'), 'memoria', {}),
 'fichas': (3, 'B2', OURO, '▤ AS FICHAS', ('10.197 situações: os jeitos', 'de dizer e o que resolve'), 'sabe', {}),
 'regras': (4, 'B2', OURO, '▤ AS REGRAS', ('43: quase todas saíram', 'dos livros'), 'sabe', {}),
 'cartao': (1, 'B3', ROXO, '✎ O CARTÃO DA AULA', ('o que a cabeça propõe', 'só entra com o seu sim'), 'comofez', {}),
 'estantes': (2, 'B3', OURO, '▤ AS ESTANTES', ('14 categorias,', '208 grupos'), 'memoria', {}),
 'guarda': (3, 'B3', OURO, 'A BIBLIOTECÁRIA · guarda', ('só o que foi aprovado', 'nada em dobro: as 4 regras'), 'memoria', {}),
 'livros': (4, 'B3', OURO, '▤ OS LIVROS', ('dez livros do projeto',), 'sabe', {'h': 74}),
 # quem pensa, quem faz, quem paga
 'naosabe': (5, 'B0', OURO, 'O QUE A MEMÓRIA NÃO SABE', ('no chat, com o PC ligado: sobe direto à cabeça  ·  com as mãos, a tela ao vivo e a nuvem: pela escada',), 'motores', {'w': 2 * PASSO + COL}),
 'escada': (5, 'B1', OURO, 'A ESCADA · escolhe o motor', ('o simples vai ao Groq', 'na dúvida, sobe um degrau'), 'motores', {}),
 'fonte': (6, 'B1', OURO, 'A FONTE · acha', ('a consulta, o mapa', 'e a conferência'), 'fonte', {}),
 'cabeca': (7, 'B1', ROXO, '✦ A CABEÇA', ('o Claude do plano, no PC', 'uma só para os seis robôs'), 'cabeca', {}),
 'motores': (5, 'B2', CINZA, 'OS MOTORES', ('o Groq e o Claude',), 'motores', {'h': 74}),
 'maos': (6, 'B2', CIANO, 'AS MÃOS · o corpo', ('vai à tela, toca, tira foto', 'refaz o que já aprendeu'), 'corpo', {}),
 'paga': (7, 'B2', OURO, 'QUEM PAGA', ('1º o plano · 2º os créditos', '3º a reserva, com o seu sim'), 'motores', {}),
 'motorfora': (5, 'B3', CINZA, 'MOTOR FORA', ('tenta o seguinte', 'todos fora: avisa o senhor'), 'motores', {'falta': True}),
 'loja': (6, 'B3', OURO, '▤ A LOJA', ('a única fonte de fato', 'ela só lê'), 'casas', {'comeco': True}),
 'visao': (7, 'B3', ROXO, 'VISÃO', ('a tela, a foto e o vídeo', 'só quando alguém usa'), 'visao', {}),
 # a escola
 'estuda': (1, 'C0', OURO, 'O ESTUDA · pausado', ('5.689 dúvidas guardadas',), 'escola', {'h': 74}),
 'folha': (2, 'C0', OURO, 'A FOLHA', ('tudo que é novo espera aqui', 'com o carimbo de quem trouxe'), 'escola', {}),
 'limpeza': (3, 'C0', OURO, 'A LIMPEZA', ('sai o repetido, e o que', 'a memória já tem'), 'escola', {}),
 'botao': (3, 'C1', ROSA, 'O BOTÃO DO ESTUDO', ('começar, pausar', 'ou cancelar'), 'telas', {}),
 'professor': (4, 'C0', ROXO, 'O PROFESSOR', ('o Claude do plano', 'lê 100 linhas de uma vez'), 'escola', {}),
 'naoserve': (4, 'C1', CINZA, 'NÃO SERVE', ('sai da folha',), 'escola', {'fim': True, 'h': 74}),
 'provaaula': (5, 'C0', OURO, 'A PROVA DA AULA', ('com o livro de hoje', 'e com o livro novo'), 'escola', {}),
 'provafrase': (5, 'C1', OURO, 'A PROVA DA CONVERSA', ('reconhece a situação nova?', 'não rouba a das vizinhas?'), 'escola', {}),
 'provaregra': (5, 'C2', OURO, 'A PROVA DA REGRA', ('o ensaio, a prova do novo', 'e a prova de tudo'), 'escola', {}),
 'passou': (6, 'C0', OURO, 'PASSOU?', ('uma prova de cada vez',), 'escola', {'h': 74}),
 'caderno': (6, 'C2', OURO, '▤ O CADERNO DELA', ('o que ela fez, escreveu', 'e desenhou'), 'vontade', {}),
 'aulas': (7, 'C0', OURO, '▤ AS AULAS', ('o livro e a prova', 'de cada matéria'), 'escola', {}),
 'boletim': (7, 'C1', OURO, '✎ O BOLETIM', ('as notas de cada matéria',), 'boletim', {'h': 74}),
 'vida': (7, 'C2', ROXO, '♡ A VIDA DELA', ('no tempo livre estuda, revê', 'erros, desenha e escreve'), 'vontade', {}),
}
LIGACOES = [
 ('dono', 'porta', 'escreve', 'feito'), ('dono', 'ouvido', 'a voz', 'afazer'), ('ouvido', 'porta', 'as palavras', 'afazer'), ('clientes', 'porta', 'a nascer', 'afazer'),
 ('porta', 'le', '', 'feito'), ('le', 'spam', '', 'afazer'), ('le', 'mesa', 'para quem?', 'feito'), ('mesa', 'robos', '', 'feito'), ('robos', 'monta', 'o jeito dele', 'feito'),
 ('le', 'confere', '', 'feito'), ('confere', 'monta', 'bate', 'feito'), ('monta', 'juncao', '', 'feito'), ('juncao', 'resposta', '', 'feito'),
 ('resposta', 'dono', 'volta ao chat', 'feito'), ('resposta', 'clientes', 'a nascer', 'afazer'), ('resposta', 'voz', 'o texto', 'afazer'), ('voz', 'resposta', 'o som', 'afazer'),
 ('le', 'traz', 'o assunto', 'feito'), ('traz', 'le', 'a mesa dele', 'feito'), ('traz', 'monta', 'as respostas e o saber', 'feito'),
 ('confere', 'naosabe', 'nenhuma serve, ou ele duvida', 'feito'), ('monta', 'naosabe', 'faltam palavras', 'feito'), ('confere', 'fonte', 'a ficha já diz a ferramenta', 'feito'),
 ('resposta', 'conversas', 'guarda o que disse e o que fez', 'feito'),
 ('planos', 'traz', '', 'feito'), ('conversas', 'traz', 'o fio', 'feito'), ('indice', 'traz', 'onde está', 'feito'), ('respostas', 'traz', '', 'feito'),
 ('fichas', 'indice', 'mudou: relê só ela', 'feito'), ('estantes', 'indice', 'o endereço', 'feito'), ('indice', 'arruma', 'as vizinhas', 'feito'), ('arruma', 'estantes', '', 'feito'),
 ('fichas', 'respostas', 'cada uma tem as suas', 'feito'), ('dono', 'acerta', '“bom” · “errado”', 'feito'), ('acerta', 'fichas', 'mais um jeito', 'feito'), ('acerta', 'respostas', 'a errada sai', 'feito'),
 ('guarda', 'fichas', 'nasce ou cresce', 'feito'), ('guarda', 'regras', '', 'feito'), ('livros', 'regras', 'ainda entram direto', 'feito'), ('livros', 'folha', 'pela folha, como o resto', 'afazer'),
 ('regras', 'escada', 'vão ao motor', 'feito'), ('naosabe', 'escada', '', 'feito'), ('naosabe', 'cabeca', 'com o fio e o plano', 'feito'),
 ('escada', 'motores', '', 'feito'), ('motores', 'juncao', 'a fala', 'feito'), ('escada', 'fonte', 'precisa de um fato', 'feito'), ('fonte', 'juncao', 'o que achou', 'feito'),
 ('fonte', 'maos', 'os passos', 'feito'), ('maos', 'resposta', '“Feito”', 'feito'), ('loja', 'fonte', '', 'feito'), ('maos', 'visao', 'a tela', 'feito'), ('dono', 'visao', 'a foto', 'feito'),
 ('visao', 'cabeca', 'o que se vê', 'feito'), ('cabeca', 'resposta', 'direto ao chat', 'feito'), ('cabeca', 'maos', '', 'feito'), ('cabeca', 'paga', '', 'feito'), ('paga', 'motores', 'o que pode gastar', 'feito'),
 ('cabeca', 'cartao', 'propõe a aula', 'feito'), ('dono', 'cartao', 'o seu sim', 'feito'), ('cartao', 'guarda', 'entra na hora', 'feito'), ('cartao', 'folha', 'material escolar', 'feito'),
 ('cabeca', 'planos', 'anota o que o senhor decidiu', 'feito'), ('motores', 'motorfora', '', 'afazer'), ('motorfora', 'dono', 'avisa', 'afazer'),
 ('conversas', 'estuda', 'o que ela não soube', 'feito'), ('estuda', 'folha', '', 'feito'), ('claudinho', 'folha', 'aulas e colheita', 'feito'), ('claudinho', 'livros', 'escreve', 'feito'),
 ('folha', 'claudinho', 'a que não passou, para corrigir', 'afazer'), ('folha', 'limpeza', '', 'feito'), ('limpeza', 'professor', 'encheu', 'feito'), ('botao', 'professor', '', 'feito'), ('dono', 'botao', 'quando quiser', 'feito'),
 ('professor', 'naoserve', '', 'feito'), ('professor', 'provaaula', 'serve', 'feito'), ('professor', 'provafrase', '', 'feito'), ('professor', 'provaregra', '', 'feito'),
 ('provaaula', 'passou', '', 'feito'), ('provafrase', 'passou', '', 'feito'), ('provaregra', 'passou', '', 'feito'),
 ('passou', 'guarda', 'sim: conversa ou regra', 'feito'), ('passou', 'aulas', 'sim: aula', 'feito'), ('passou', 'folha', 'não: volta com o que errou', 'feito'),
 ('aulas', 'folha', 'a conversa da aula', 'feito'), ('aulas', 'boletim', '', 'feito'), ('boletim', 'dono', 'o senhor vê', 'feito'), ('aulas', 'le', 'o livro, aberto em toda fala', 'feito'),
 ('aulas', 'ouvido', 'ouvir gente', 'feito'), ('aulas', 'voz', 'a entonação', 'feito'), ('aulas', 'vida', 'abre e refaz', 'feito'), ('vida', 'caderno', '', 'feito'),
 ('caderno', 'fonte', 'o que ela viveu', 'feito'), ('caderno', 'dono', 'a pergunta dela', 'afazer'),
]
REGIOES = [('AS PESSOAS', 0, 0, 'A0', 'C0'), ('O INTELECTO · um só, do que entra ao que sai', 1, 7, 'A0', 'A1'), ('A MEMÓRIA · a biblioteca e a bibliotecária', 1, 4, 'B0', 'B3'),
           ('QUANDO ELA NÃO SABE · quem pensa, quem faz, quem paga', 5, 7, 'B0', 'B3'), ('A ESCOLA · uma só', 1, 7, 'C0', 'C2')]


def caixas():
    """as peças no lugar → [{id, x, y, w, h, …}]"""
    R = []
    for k, (c, l, cor, t, L, abre, m) in PECAS.items():
        R.append(dict(id=k, x=x_(c), y=Y[l], w=m.get('w', COL), h=m.get('h', 58 + 16 * (len(L) - 1)), lados=m.get('lados', 'NSLO'), cor=cor, t=t, linhas=L, abre=abre, falta=bool(m.get('falta'))))
    return R


def confere(dentro):
    """SEM PONTA SOLTA: toda peça tem de onde vem e para onde vai (o começo e o fim de verdade são marcados), cada nome existe uma vez e toda ligação leva a uma peça que existe"""
    erros = [str(l[:2]) + ': peça que não existe' for l in LIGACOES if l[0] not in PECAS or l[1] not in PECAS]
    ts = [p[3] for p in PECAS.values()]; erros += ['nome repetido: ' + t for t in set(ts) if ts.count(t) > 1]
    pares = [l[:2] for l in LIGACOES]; erros += ['ligação repetida: %s' % (p,) for p in set(pares) if pares.count(p) > 1]
    for k, p in PECAS.items():
        if not any(l[1] == k for l in LIGACOES) and not p[6].get('comeco'): erros.append(k + ': nada chega nela')
        if not any(l[0] == k for l in LIGACOES) and not p[6].get('fim'): erros.append(k + ': nada sai dela')
        if p[5] not in dentro: erros.append(k + ': abre uma caixa que não existe (%s)' % p[5])
    assert not erros, 'O CIRCUITO TEM PONTA SOLTA:\n' + '\n'.join(erros)


def nomes_das_regioes():
    """onde fica o nome de cada região, dentro da moldura dela → [(o nome, x, y, largura, altura)]"""
    return [(t, x_(c1) - 18, Y[l1] - 58, len(t) * 13.4 + 16, 30) for t, c1, _, l1, _ in REGIOES]


def rotas(C):
    """o caminho de cada ligação (rotas.mjs), guardado em supremo-rotas.json enquanto as peças e as ligações forem as mesmas"""
    dados = json.dumps({'caixas': [{k: c[k] for k in ('id', 'x', 'y', 'w', 'h', 'lados')} for c in C] + [{'id': n[0], 'x': n[1], 'y': n[2], 'w': n[3], 'h': n[4], 'lados': ''} for n in nomes_das_regioes()], 'ligacoes': [{'de': l[0], 'para': l[1]} for l in LIGACOES]})
    marca = hashlib.sha1((dados + open(os.path.join(AQUI, 'rotas.mjs'), encoding='utf-8').read()).encode()).hexdigest(); arq = os.path.join(AQUI, 'supremo-rotas.json')
    if os.path.exists(arq):
        g = json.load(open(arq, encoding='utf-8'))
        if g['marca'] == marca: return g['rotas']
    r = subprocess.run(['node', os.path.join(AQUI, 'rotas.mjs')], input=dados, capture_output=True, text=True)
    assert r.returncode == 0, 'as linhas não saíram (npm i libavoid-js, e LIBAVOID=<a pasta dele>):\n' + r.stderr[-800:]
    R = json.loads(r.stdout); json.dump({'marca': marca, 'rotas': R}, open(arq, 'w', encoding='utf-8')); return R


esc = html.escape
larg = lambda t, f: len(t) * f * .56
claro = lambda c: '#' + ''.join('%02x' % round(int(c[i:i + 2], 16) * .5 + 255 * .5) for i in (1, 3, 5))   # o texto da linha tem a cor dela, mais clara


def _rotulo(P, t, ocupado):
    """onde o texto da ligação fica: no trecho mais comprido em que ele cabe sem encostar em caixa nem em outro texto"""
    w = larg(t, 12) + 8; S = sorted(zip(P, P[1:]), key=lambda s: -(abs(s[0][0] - s[1][0]) + abs(s[0][1] - s[1][1]))); livre = lambda r: not any(r[0] < o[2] and r[2] > o[0] and r[1] < o[3] and r[3] > o[1] for o in ocupado)
    for (x1, y1), (x2, y2) in S:
        for f in (.5, .35, .65, .2, .8, .1, .9):
            if y1 == y2 and abs(x2 - x1) > w + 14:
                x = min(max(x1 + (x2 - x1) * f, min(x1, x2) + w / 2 + 6), max(x1, x2) - w / 2 - 6); r = (x - w / 2, y1 - 17, x + w / 2, y1 - 3)
                if livre(r): return x, y1 - 6, 'middle', r
                r = (x - w / 2, y1 + 3, x + w / 2, y1 + 17)   # não coube em cima: embaixo
                if livre(r): return x, y1 + 14, 'middle', r
    for (x1, y1), (x2, y2) in S:
        for f in (.5, .35, .65, .2, .8):
            if x1 == x2 and abs(y2 - y1) > 22:
                y = y1 + (y2 - y1) * f
                for a_, r in (('start', (x1 + 5, y - 8, x1 + 5 + w, y + 7)), ('end', (x1 - 5 - w, y - 8, x1 - 5, y + 7))):
                    if livre(r): return (x1 + 7 if a_ == 'start' else x1 - 7), y + 4, a_, r
    return None


def desenha(dentro):
    """o desenho inteiro → o SVG (as cores, as caixas e as linhas do circuito)"""
    confere(dentro); C = caixas(); R = rotas(C); cor = {c['id']: c['cor'] for c in C}; O = []; a = O.append
    a('<rect width="%d" height="%d" fill="url(#grid)"/>' % (W, H))
    ocupado = [(c['x'] - 3, c['y'] - 9, c['x'] + c['w'] + 3, c['y'] + c['h'] + 9) for c in C]
    a('<text x="42" y="58" class="h" font-size="34" letter-spacing="4">O CIRCUITO DA STELLA</text>')
    a('<text x="42" y="92" class="s" font-size="17">linha cheia = funciona hoje  ·  linha tracejada = falta fazer  ·  a cor da linha é a da peça de onde ela sai  ·  toque numa peça: ela abre por dentro</text>')
    a('<text x="42" y="118" class="s" font-size="17">o novo entra dentro de uma peça que já existe: gíria → uma matéria · assunto → uma ficha · frete → uma consulta · motor → um degrau. Peça nova, só para uma tarefa que nenhuma faz</text>')
    for (t, x, y, w, h), (_, c1, c2, l1, l2) in zip(nomes_das_regioes(), REGIOES):
        y1, y2 = Y[l1] - 68, Y[l2] + 74 + 24; a('<rect x="%d" y="%d" width="%d" height="%d" rx="18" fill="rgba(255,255,255,.012)" stroke="#2a3a4c" stroke-width="1.6" stroke-dasharray="3 6"/>' % (x_(c1) - 34, y1, x_(c2) + COL - x_(c1) + 68, y2 - y1))
        a('<text x="%d" y="%d" class="reg">%s</text>' % (x + 4, y + 23, esc(t))); ocupado.append((x, y, x + w, y + h))
    F = []
    for (de, para, t, est), P in zip(LIGACOES, R):
        c = cor[de] if est == 'feito' else CINZA; d = 'M' + ' L'.join('%g %g' % tuple(p) for p in P); tr = '' if est == 'feito' else ' stroke-dasharray="7 6"'
        a('<g class="fio" data-de="%s" data-para="%s">' % (de, para) + ('<path d="%s" stroke="%s" stroke-width="8" opacity=".13"/>' % (d, c) if est == 'feito' else '') + '<path d="%s" stroke="%s" stroke-width="2.4"%s marker-end="url(#%s)"/></g>' % (d, c, tr, SETA[c]))
    for (de, para, t, est), P in zip(LIGACOES, R):
        if not t: continue
        r = _rotulo(P, t, ocupado)
        if r: ocupado.append(r[3]); F.append('<text x="%.1f" y="%.1f" class="fala" data-de="%s" data-para="%s" text-anchor="%s" fill="%s">%s</text>' % (r[0], r[1], de, para, r[2], claro(cor[de] if est == 'feito' else CINZA), esc(t)))
        else: print('sem lugar para o texto: %s → %s (%s)' % (de, para, t))
    for c in C:
        x, y, w, h, k = c['x'], c['y'], c['w'], c['h'], c['cor'] if not c['falta'] else CINZA; m = x + w / 2; tr = ' stroke-dasharray="7 6"' if c['falta'] else ''
        a('<g class="toca peca" data-peca="%s" data-dentro="%s" role="button" tabindex="0" aria-label="Abrir por dentro: %s">' % (c['id'], c['abre'], esc(c['t'])))
        if not c['falta']: a('<rect x="%g" y="%g" width="%g" height="%g" rx="10" fill="none" stroke="%s" stroke-width="9" opacity=".14"/>' % (x, y, w, h, k))
        a('<rect class="cx" x="%g" y="%g" width="%g" height="%g" rx="10" fill="url(#chip)" stroke="%s" stroke-width="2"%s/><text x="%g" y="%g" class="h" font-size="15" text-anchor="middle">%s</text>' % (x, y, w, h, k, tr, m, y + 25, esc(c['t'])))
        for i, l in enumerate(c['linhas']): a('<text x="%g" y="%g" class="s" font-size="12.5" text-anchor="middle">%s</text>' % (m, y + 45 + i * 16, esc(l)))
        a('</g>')
    return '<svg id="unico" viewBox="0 0 %d %d" width="%d" height="%d" xmlns="http://www.w3.org/2000/svg"><g fill="none">%s</g></svg>' % (W, H, W, H, ''.join(O[:1]) + ''.join(O[1:]) + ''.join(F))
