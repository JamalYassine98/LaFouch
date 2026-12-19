# O FLUXOGRAMA PEQUENO DA FICHA DO ROBÔ (dono 19/12: "faz um fluxograma pequeno de como funcionaria isso e como a bibliotecária pegaria
# as fichas para o intelecto") — a ideia do dono: "a memória tem as palavras, a ficha fica com as regras dos robôs"; só o Argus por agora.
# Só desenho: nada foi mexido.
#   python3 ficha-do-robo_gera.py [--png]        (o lápis é o da memória: work/stella/memoria/desenho.py)
import os, sys, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, str(next(p for p in pathlib.Path(AQUI).parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella/memoria')); from desenho import *
W = 1500
EX, EW, MX, MW, DX, DW = 40, 380, 460, 580, 1080, 380      # esquerda (a ficha) · meio (o caminho da frase) · direita (a memória)
def t(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')
t(40, 52, 'A FICHA DO ROBÔ — AS REGRAS NA FICHA, AS PALAVRAS NA MEMÓRIA', 'h')
t(40, 80, '19/12/2026 · a ideia do dono, só o Argus por agora · só desenho, nada foi mexido nem testado')
for i, (cor, s) in enumerate(((AZUL, 'já existe e fica'), (OURO, 'o que é novo'), (VERDE, 'o resultado'), (CINZA, 'só na emergência'))):
    S.append(f'<rect x="{40 + i * 300}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); t(66 + i * 300, 112, s)
t(EX, 168, 'AS REGRAS (pouco, não cresce)', 'f'); t(MX, 168, 'O CAMINHO DE UMA FRASE', 'f'); t(DX, 168, 'AS PALAVRAS (muito, cresce)', 'f')

# o meio: o caminho de uma frase
y = 190; M = []
for cor, titulo, linhas in (
    (AZUL, '1 · O DONO FALA COM O ARGUS', ('"Que tal testarmos suas ferramentas?"',)),
    (OURO, '2 · A BIBLIOTECÁRIA TRAZ', ('as fichas da situação mais perto da frase (já faz)', 'o saber que a ficha aponta, como as gírias (já faz)', 'NOVO: a ficha do robô que vai responder — sempre, em toda frase')),
    (AZUL, '3 · O INTELECTO LÊ E ESCOLHE A SITUAÇÃO', ('igual a hoje (com o juiz por dentro)',)),
    (OURO, '4 · O INTELECTO MONTA A FALA', ('na mesa dele: a frase · as respostas da situação · o saber · A FICHA DO ROBÔ', 'as palavras vêm da memória; a ficha diz QUEM está falando', 'fala que não é dele ("Sou o marketing") fica de fora: a ficha é a régua')),
):
    h = caixa(MX, y, MW, cor, titulo, linhas); M.append((y, h)); seta(MX + MW / 2, y + h, MX + MW / 2, y + h + 30); y += h + 30
# a saída: tem o que dizer × não tem
SX, SW = MX - 190, 460; NX = SX + SW + 40
hs = caixa(SX, y, SW, VERDE, '5a · TEM O QUE DIZER', ('o Argus responde como o ARGUS,', 'com as palavras da memória e as ferramentas dele'))
hn = caixa(NX, y, SW, OURO, '5b · NÃO TEM O QUE DIZER', ('sobe pela escada: o motor só traz a INFORMAÇÃO', 'o Intelecto monta com a mesma ficha, e a pergunta vai à folha', '(aos 100, o professor ensina pela escola)'))
ysai = y; y += max(hs, hn) + 36

# a esquerda: a ficha do robô
fy = M[1][0] - 20
hf = caixa(EX, fy, EW, OURO, 'A FICHA DO ARGUS (limpa)', ('1 · quem ele é', '2 · o que ele faz', '3 · quais ferramentas pode usar', '4 · a personalidade (o tom)', '', 'poucas linhas, com as palavras do dono', 'sai: exemplos de fala, freios do motor,', 'história, voz e cenas (têm outro lugar)'))
seta(EX + EW, fy + hf / 2, MX, M[1][0] + M[1][1] / 2, OURO)
hl = caixa(EX, fy + hf + 30, EW, AZUL, 'A LISTA DAS FERRAMENTAS', ('já mora no código (a Fonte)', 'a ficha não escreve a lista de novo:', 'a bibliotecária a traz de lá'))
seta(EX + EW / 2, fy + hf + 30, EX + EW / 2, fy + hf, AZUL)

# a direita: a memória
hm = caixa(DX, fy, DW, AZUL, 'A MEMÓRIA DA STELLA', ('as situações e as respostas (9.279 fichas)', 'o saber: as gírias e o que vier', '', 'cresce com o uso, a folha e a escola', 'nenhuma palavra mora na ficha do robô'))
seta(DX, fy + hm / 2, MX + MW, M[1][0] + M[1][1] / 2, AZUL)
he = caixa(DX, fy + hm + 30, DW, CINZA, 'EMERGÊNCIA: O PC DESLIGADO', ('sem o Intelecto, o motor fala sozinho', 'com a ficha e os freios (crédito de API:', 'só com a autorização do dono)', 'o que ele responde alimenta a memória'), trac=True)

h = caixa(40, y, W - 80, CINZA, 'O QUE AINDA NÃO SEI (nada disto rodou)', (
    'se o Intelecto, sabendo quem é, deixa mesmo de fora as falas de tarefa dos outros robôs — só o teste na mesa mostra',
    'quantas linhas a ficha limpa precisa para ele manter o tom — começa pequena e cresce só se o teste pedir',
    'hoje a ficha de personalidade só chega ao motor que pensa; a montagem nem recebe o nome do robô (lido no código, 19/12)'))
grava(AQUI, 'ficha-do-robo', 'A ficha do robô', W, y + h + 30, '--png' in sys.argv)
