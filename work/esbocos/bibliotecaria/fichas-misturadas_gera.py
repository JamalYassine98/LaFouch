# O FLUXOGRAMA PEQUENO DAS FICHAS MISTURADAS (dono 19/12: "vamos fazer um pequeno fluxograma que permite ver onde está o problema e a
# possível solução") — o caso do Argus dizendo "Sou o marketing". Só desenho: nada foi mexido. Os fatos: ESBOCO.md, "AS FICHAS MISTURADAS".
#   python3 fichas-misturadas_gera.py [--png]        (o lápis é o da memória: work/stella/memoria/desenho.py)
import os, sys, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, str(next(p for p in pathlib.Path(AQUI).parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella/memoria')); from desenho import *
W = 1500
AX, BX, LW = 40, 780, 680
def t(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')
t(40, 52, 'AS FICHAS MISTURADAS — ONDE A FALA PERDE O DONO', 'h')
t(40, 80, '19/12/2026 · o caso: "Que tal testarmos suas ferramentas?" → o Argus: "Sou o marketing, senhor…" · só desenho, nada foi mexido')
for i, (cor, s) in enumerate(((AZUL, 'funciona e fica'), (VERM, 'onde está o problema'), (OURO, 'a solução possível'), (VERDE, 'o resultado'))):
    S.append(f'<rect x="{40 + i * 300}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); t(66 + i * 300, 112, s)
t(AX, 168, 'HOJE', 'f'); t(BX, 168, 'A SOLUÇÃO POSSÍVEL', 'f')
def coluna(x, passos):
    y = 190; Y = []
    for k, (cor, titulo, linhas) in enumerate(passos):
        h = caixa(x, y, LW, cor, titulo, linhas); Y.append((y, h))
        if k < len(passos) - 1: seta(x + LW / 2, y + h, x + LW / 2, y + h + 30)
        y += h + 30
    return Y
A = coluna(AX, [
    (AZUL, '1 · A COLHEITA: cada robô fala por si', ('3 linhas de origem, cada uma com 10 respostas e o dono certo:', 'Laulinet: "Ajudo no teste de leitura…"  ·  Titan: "Sou o tesoureiro…"', 'Semp: "Sou o marketing, senhor…"')),
    (AZUL, '2 · AS GÊMEAS VIRAM UMA FICHA (17/12)', ('"o que o robô faz": uma ficha só, marcada "de todos"', 'a ferramenta ANOTA de onde veio cada pedaço e quem falou', '(404 fichas assim; 10 na estante "quem é, nome e papel")')),
    (VERM, '3 · ENTRA NA MEMÓRIA — e o dono da fala some', ('cada resposta vira lição "de todos"', 'a anotação de quem falou fica para trás, no arquivo', '(nenhum passo da memória a lê)')),
    (AZUL, '4 · O REPASSE POR OFÍCIO (a porta já existe)', ('cada robô só recebe as falas dele e as "de todos"', 'como TODAS chegam como "de todos", a porta deixa passar tudo',)),
    (VERM, '5 · O ARGUS SORTEIA 3 FALAS DA FICHA', ('vieram 2 do Semp e 1 da Laulinet', 'nessa ficha, em português, não há NENHUMA fala do Argus', 'o juiz desconfiou: nota 0,48 (a régua 0,42)')),
    (VERM, '6 · ELE MONTA COM PALAVRAS', ('"Sou o marketing, senhor… Ajudo quem quer encontrar um jeito', 'mais confortável de ler… Cuido para a LaFouch aparecer bonita"', 'não inventou: a memória é que lhe deu as falas de outros')),
])
B = coluna(BX, [
    (AZUL, '1 · A COLHEITA: igual', ('nada muda',)),
    (AZUL, '2 · A FICHA JUNTADA: igual', ('a ficha continua UMA só (não se divide nada)', 'a anotação de quem falou já está lá')),
    (OURO, '3 · ENTRA NA MEMÓRIA — com o dono de cada fala', ('a bibliotecária lê a anotação de origem e cada resposta', 'entra dizendo de quem é: "do Semp", "do Titan", "da Laulinet"', 'a fala que serve a qualquer um continua "de todos"')),
    (AZUL, '4 · O REPASSE POR OFÍCIO: a mesma porta', ('agora ela tem o que barrar:', 'o Argus não recebe a fala do Semp',)),
    (VERDE, '5 · O ARGUS SÓ VÊ AS FALAS DELE E AS DE TODOS', ('nessa ficha ele não tem fala própria →', 'a memória não responde → a frase SOBE', '(e a resposta certa, aprovada, entra como fala DELE)')),
    (VERDE, '6 · CADA ROBÔ SE APRESENTA COMO ELE MESMO', ('o Semp continua dizendo "Sou o marketing"', 'o Argus nunca mais',)),
])
for k in (2,):   # o mesmo passo, lado a lado: onde se perde × onde se conserta
    seta(AX + LW, A[k][0] + A[k][1] / 2, BX, B[k][0] + B[k][1] / 2, OURO, trac=True)
y = max(A[-1][0] + A[-1][1], B[-1][0] + B[-1][1]) + 36
h = caixa(40, y, W - 80, CINZA, 'O QUE AINDA NÃO SEI (antes de mexer)', (
    'quantas das 404 são falas que servem a qualquer um (ficam "de todos") e quantas são de um robô só — li só as de "quem é"; a contagem por palavras deu ~49',
    'o que fazer com as lições que JÁ estão na memória como "de todos" (corrigir o dono delas é mexer na memória: cópia de segurança antes)',
    'princípio do dono (17/12): "o ofício é a regra do repasse — a Stella entrega a cada robô só os livros do papel dele + os de todos"'))
grava(AQUI, 'fichas-misturadas', 'As fichas misturadas', W, y + h + 30, '--png' in sys.argv)
