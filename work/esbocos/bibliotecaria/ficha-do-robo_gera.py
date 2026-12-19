# O FLUXOGRAMA PEQUENO DA FICHA DO ROBÔ (dono 19/12: "faz um fluxograma pequeno de como funcionaria isso e como a bibliotecária pegaria
# as fichas para o intelecto") — a ideia do dono: "a memória tem as palavras, a ficha fica com as regras dos robôs"; só o Argus por agora.
# A lógica (dono, na mesma noite): a ficha tem quem ele é, o que ele faz, quais ferramentas pode usar (cada uma separada) e a personalidade;
# "a bibliotecária traz a ficha completinha. Ela é instantânea. Quem determina qual ferramenta usar é o intelecto maior" — ele só pega o que
# precisa, não lê tudo. (A caixa de ferramentas e o martelo foram só a analogia dele para passar a ideia: não entram no desenho.)
# É o PLANO. O que já foi montado dele (a parte A, no ramo ficha-do-robo) está em work/stella/memoria/LEIA.md §9.17.
#   python3 ficha-do-robo_gera.py [--png]        (o lápis é o da memória: work/stella/memoria/desenho.py)
import os, sys, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, str(next(p for p in pathlib.Path(AQUI).parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella/memoria')); from desenho import *
W = 1500
EX, EW, MX, MW, DX, DW = 40, 380, 460, 580, 1080, 380      # esquerda (a ficha) · meio (o caminho da frase) · direita (a memória)
def t(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')
t(40, 52, 'A FICHA DO ROBÔ — AS REGRAS NA FICHA, AS PALAVRAS NA MEMÓRIA', 'h')
t(40, 80, '19/12/2026 · a ideia do dono, só o Argus por agora · o plano: ela traz a ficha completa, o Intelecto pega só o que a frase pede')
for i, (cor, s) in enumerate(((AZUL, 'já existe e fica'), (OURO, 'o que é novo'), (VERDE, 'o resultado'), (CINZA, 'só na emergência'))):
    S.append(f'<rect x="{40 + i * 300}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); t(66 + i * 300, 112, s)
t(EX, 168, 'AS REGRAS (pouco, não cresce)', 'f'); t(MX, 168, 'O CAMINHO DE UMA FRASE', 'f'); t(DX, 168, 'AS PALAVRAS (muito, cresce)', 'f')

# o meio: o caminho de uma frase
y = 190; M = []
for cor, titulo, linhas in (
    (AZUL, '1 · O DONO FALA COM O ARGUS', ('"Que tal testarmos suas ferramentas?"',)),
    (OURO, '2 · A BIBLIOTECÁRIA TRAZ', ('as fichas da situação mais perto da frase e o saber que ela aponta (já faz)', 'NOVO: a ficha do robô que vai responder, COMPLETA, em toda frase', 'ela não lê nem escolhe: sabe onde está e traz — é instantâneo')),
    (OURO, '3 · O INTELECTO MAIOR LÊ A FRASE E PEGA SÓ O QUE PRECISA', ('escolhe a situação, igual a hoje (com o juiz por dentro)', 'NOVO: da ficha, ele pega só a parte que a frase pede — não lê tudo', 'NOVO: é ele quem determina QUAL ferramenta usar')),
    (OURO, '4 · O INTELECTO MONTA A FALA', ('com as respostas da situação, o saber e o que pegou da ficha', 'as palavras vêm da memória; a ficha diz QUEM está falando', 'fala que não é dele ("Sou o marketing") fica de fora: a ficha é a régua')),
):
    h = caixa(MX, y, MW, cor, titulo, linhas); M.append((y, h)); seta(MX + MW / 2, y + h, MX + MW / 2, y + h + 30); y += h + 30
# a saída: tem o que dizer × não tem
SX, SW = MX - 190, 460; NX = SX + SW + 40
hs = caixa(SX, y, SW, VERDE, '5a · TEM O QUE DIZER', ('o Argus responde como o ARGUS,', 'com as palavras da memória e a ferramenta que ele escolheu'))
hn = caixa(NX, y, SW, OURO, '5b · NÃO TEM O QUE DIZER', ('sobe pela escada: o motor só traz a INFORMAÇÃO', 'o Intelecto monta com a mesma ficha, e a pergunta vai à folha', '(aos 100, o professor ensina pela escola)'))
y += max(hs, hn) + 36

# a esquerda: a ficha do robô, uma só, com as quatro partes
fy = 190
hf = caixa(EX, fy, EW, OURO, 'A FICHA DE OFÍCIO DO ARGUS', ('organizada em partes, cada uma curta', '', '1 · quem ele é', '2 · o que ele faz', '3 · quais ferramentas pode usar', '(cada ferramenta separada: o nome e o que faz)', '4 · a personalidade (o tom)', '', 'as regras do robô, com as palavras do dono', 'nenhuma fala pronta mora aqui'))
ht = caixa(EX, fy + hf + 24, EW, AZUL, 'AS FERRAMENTAS JÁ EXISTEM', ('16, cada uma com o nome e o que faz,', 'separadas no código (a Fonte)', 'a ficha não escreve nenhuma de novo:', 'a parte 3 vem de lá'))
seta(EX + EW / 2, fy + hf + 24, EX + EW / 2, fy + hf, AZUL)
alvo = M[1][0] + M[1][1] / 2
seta(EX + EW, fy + hf / 2, MX, alvo, OURO)

# a direita: a memória
hm = caixa(DX, fy, DW, AZUL, 'A MEMÓRIA DA STELLA', ('as situações e as respostas (9.279 fichas)', 'o saber: as gírias e o que vier', '', 'cresce com o uso, a folha e a escola', 'nenhuma palavra mora na ficha do robô'))
seta(DX, fy + hm / 2, MX + MW, alvo, AZUL)
he = caixa(DX, fy + hm + 24, DW, CINZA, 'EMERGÊNCIA: O PC DESLIGADO', ('sem o Intelecto, o motor fala sozinho', 'com a ficha e os freios (crédito de API:', 'só com a autorização do dono)', 'o que ele responde alimenta a memória'), trac=True)
hj = caixa(DX, fy + hm + 24 + he + 24, DW, AZUL, 'JÁ MONTADO (ramo, não testado)', ('a parte A: a ficha do Argus organizada', 'e levada à montagem — hoje a parte', 'de falar vai INTEIRA (701 letras)', 'falta: a parte 3 e ele pegar só o que precisa'))

y = max(y, fy + hf + 24 + ht + 36, fy + hm + 24 + he + 24 + hj + 36)
h = caixa(40, y, W - 80, CINZA, 'O QUE AINDA NÃO SEI (nada disto rodou)', (
    'como fazer, no código, o Intelecto pegar só a parte que precisa: hoje ele lê tudo o que está na mesa dele — preciso analisar antes de mexer',
    'se o Intelecto, sabendo quem é, deixa mesmo de fora as falas de tarefa dos outros robôs — só o teste na mesa mostra',
    'decidido pelo dono (19/12): ela traz a ficha completa; quem determina a ferramenta é o Intelecto maior'))
grava(AQUI, 'ficha-do-robo', 'A ficha do robô', W, y + h + 30, '--png' in sys.argv)
