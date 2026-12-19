# O FLUXOGRAMA PEQUENO DA FICHA DO ROBÔ (dono 19/12: "faz um fluxograma pequeno de como funcionaria isso e como a bibliotecária pegaria
# as fichas para o intelecto") — a ideia do dono: "a memória tem as palavras, a ficha fica com as regras dos robôs"; só o Argus por agora.
# Atualizado na mesma noite com a analogia dele: "na ficha de ofício tem vários livros dentro. Cada livro ensina o que precisa ser usado na
# hora. E as ferramentas são divididas em cada ferramenta… só a ferramenta que precisa" (o martelo, não a caixa inteira).
# É o PLANO. O que já foi montado dele (a parte A, no ramo ficha-do-robo) está em work/stella/memoria/LEIA.md §9.17.
#   python3 ficha-do-robo_gera.py [--png]        (o lápis é o da memória: work/stella/memoria/desenho.py)
import os, sys, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, str(next(p for p in pathlib.Path(AQUI).parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella/memoria')); from desenho import *
W = 1500
EX, EW, MX, MW, DX, DW = 40, 380, 460, 580, 1080, 380      # esquerda (a ficha) · meio (o caminho da frase) · direita (a memória)
def t(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')
t(40, 52, 'A FICHA DO ROBÔ — AS REGRAS NA FICHA, AS PALAVRAS NA MEMÓRIA', 'h')
t(40, 80, '19/12/2026 · a ideia do dono, só o Argus por agora · o plano: a ficha é uma estante de livros, e ela tira só o livro da hora')
for i, (cor, s) in enumerate(((AZUL, 'já existe e fica'), (OURO, 'o que é novo'), (VERDE, 'o resultado'), (CINZA, 'só na emergência'))):
    S.append(f'<rect x="{40 + i * 300}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); t(66 + i * 300, 112, s)
t(EX, 168, 'AS REGRAS (pouco, não cresce)', 'f'); t(MX, 168, 'O CAMINHO DE UMA FRASE', 'f'); t(DX, 168, 'AS PALAVRAS (muito, cresce)', 'f')

# o meio: o caminho de uma frase
y = 190; M = []
for cor, titulo, linhas in (
    (AZUL, '1 · O DONO FALA COM O ARGUS', ('"Que tal testarmos suas ferramentas?"',)),
    (AZUL, '2 · O INTELECTO LÊ E ESCOLHE A SITUAÇÃO', ('entre as fichas que a bibliotecária aponta, igual a hoje', 'aqui o assunto é o próprio robô e as ferramentas dele')),
    (OURO, '3 · A BIBLIOTECÁRIA TRAZ SÓ O QUE A HORA PEDE', ('da memória: as respostas da situação e o saber que ela aponta (já faz)', 'NOVO · da ficha do robô: só o LIVRO do assunto, não a ficha inteira', 'NOVO · da caixa: só a FERRAMENTA que a frase pede — o martelo, não a caixa')),
    (OURO, '4 · O INTELECTO MONTA A FALA', ('na mesa dele: a frase · as respostas · o saber · o livro e a ferramenta da hora', 'as palavras vêm da memória; o livro diz QUEM está falando', 'fala que não é dele ("Sou o marketing") fica de fora: o livro é a régua')),
):
    h = caixa(MX, y, MW, cor, titulo, linhas); M.append((y, h)); seta(MX + MW / 2, y + h, MX + MW / 2, y + h + 30); y += h + 30
# a saída: tem o que dizer × não tem
SX, SW = MX - 190, 460; NX = SX + SW + 40
hs = caixa(SX, y, SW, VERDE, '5a · TEM O QUE DIZER', ('o Argus responde como o ARGUS,', 'com as palavras da memória e a ferramenta certa'))
hn = caixa(NX, y, SW, OURO, '5b · NÃO TEM O QUE DIZER', ('sobe pela escada: o motor só traz a INFORMAÇÃO', 'o Intelecto monta com o mesmo livro, e a pergunta vai à folha', '(aos 100, o professor ensina pela escola)'))
y += max(hs, hn) + 36

# a esquerda: a ficha do robô = a estante dele, e a caixa de ferramentas
fy = 190
hf = caixa(EX, fy, EW, OURO, 'A FICHA DE OFÍCIO DO ARGUS', ('a estante dele: vários livros, cada um curto', '', 'livro · quem ele é', 'livro · o que ele faz', 'livro · a personalidade (o tom)', 'livros · o trabalho: botões, telas,', 'design, quem conserta (já existem)', '', 'cada livro ensina o que se usa na hora'))
ht = caixa(EX, fy + hf + 24, EW, OURO, 'A CAIXA DE FERRAMENTAS', ('16 ferramentas, cada uma uma peça:', 'o nome e o que ela faz', '', 'já moram separadas no código (a Fonte);', 'a ficha não escreve nenhuma de novo'))
alvo = M[2][0] + M[2][1] / 2
seta(EX + EW, fy + hf / 2, MX, alvo - 12, OURO)
seta(EX + EW, fy + hf + 24 + ht / 2, MX, alvo + 12, OURO)

# a direita: a memória
hm = caixa(DX, fy, DW, AZUL, 'A MEMÓRIA DA STELLA', ('as situações e as respostas (9.279 fichas)', 'o saber: as gírias e o que vier', '', 'cresce com o uso, a folha e a escola', 'nenhuma palavra mora na ficha do robô'))
seta(DX, fy + hm / 2, MX + MW, alvo, AZUL)
he = caixa(DX, fy + hm + 24, DW, CINZA, 'EMERGÊNCIA: O PC DESLIGADO', ('sem o Intelecto, o motor fala sozinho', 'com a ficha e os freios (crédito de API:', 'só com a autorização do dono)', 'o que ele responde alimenta a memória'), trac=True)
hj = caixa(DX, fy + hm + 24 + he + 24, DW, AZUL, 'JÁ MONTADO (ramo, não testado)', ('a parte A: a ficha do Argus organizada', 'e levada à montagem — hoje a parte', 'de falar vai INTEIRA (701 letras)', 'falta: tirar só o livro e a ferramenta'))

y = max(y, fy + hf + 24 + ht + 36, fy + hm + 24 + he + 24 + hj + 36)
h = caixa(40, y, W - 80, CINZA, 'O QUE AINDA NÃO SEI (nada disto rodou)', (
    'como ela sabe QUAL livro a hora pede: pela estante da situação lida (elas existem e hoje ninguém as usa) ou a situação aponta o livro, como já aponta as gírias',
    '"quem ele é" e o tom: vão em toda fala (o "Sou o marketing" pode aparecer em qualquer assunto) ou também só quando o assunto pede? — o dono decide',
    'se o Intelecto, sabendo quem é, deixa mesmo de fora as falas de tarefa dos outros robôs — só o teste na mesa mostra'))
grava(AQUI, 'ficha-do-robo', 'A ficha do robô', W, y + h + 30, '--png' in sys.argv)
