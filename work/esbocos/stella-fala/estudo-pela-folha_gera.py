# O FLUXOGRAMA PEQUENO DO ESTUDO PELA FOLHA (dono 19/12 noite): o desenho dele (work/esbocos/colheita-fila-de-entrada/fluxograma.png) ×
# o que existe hoje no código e no PC — e o PORQUÊ de ele falar com a Stella: "muitos ajustes da escola precisam de instruções: que material
# pegar, lógica utilizada, pedagogia, metodologia de didática aplicada, formas de estudo e ensino. Podendo falar com a Stella eu ganho o
# controle dessas informações". Só desenho: nada foi mexido. Os números: medidos no PC em 19/12 (só leitura).
#   python3 estudo-pela-folha_gera.py [--png]        (o lápis é o da memória: work/stella/memoria/desenho.py)
import os, sys, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, str(next(p for p in pathlib.Path(AQUI).parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella/memoria')); from desenho import *
W = 1500
AX, BX, LW = 40, 780, 680
def t(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')
t(40, 52, 'O ESTUDO PELA FOLHA — O DESENHO DO DONO × O QUE EXISTE HOJE', 'h')
t(40, 80, '19/12/2026 · para decidir por onde começar · só desenho, nada foi mexido · os números foram medidos no PC (só leitura)')
for i, (cor, s) in enumerate(((CINZA, 'o desenho combinado'), (AZUL, 'já existe e funciona'), (OURO, 'pela metade, ou parado'), (VERM, 'não existe'), (VERDE, 'o que o dono ganha'))):
    S.append(f'<rect x="{40 + i * 290}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); t(66 + i * 290, 112, s)
h0 = caixa(40, 140, W - 80, VERDE, 'O PORQUÊ: O DONO FALA COM A STELLA E ORIENTA A ESCOLA', (
    'que material pegar · a lógica · a pedagogia · a didática · as formas de estudar e de ensinar',
    'ela conhece a escola (o livro da escola) e guarda as instruções dele; o professor e a escola ensinam seguindo o que ele disse',
    'o botão da Central é dele: iniciar, pausar e cancelar o estudo quando ELE quiser'))
y0 = 140 + h0 + 40
t(AX, y0, 'O DESENHO DO DONO', 'f'); t(BX, y0, 'O QUE EXISTE HOJE', 'f')
def coluna(x, passos):
    y = y0 + 22; Y = []
    for k, (cor, titulo, linhas) in enumerate(passos):
        h = caixa(x, y, LW, cor, titulo, linhas); Y.append((y, h))
        if k < len(passos) - 1: seta(x + LW / 2, y + h, x + LW / 2, y + h + 30)
        y += h + 30
    return Y
A = coluna(AX, [
    (CINZA, '1 · DE ONDE VEM O NOVO', ('as sessões (a colheita, os livros) · ela mesma (o Estuda, a dúvida', 'respondida) · o cliente, no futuro — só o dono entra na hora')),
    (CINZA, '2 · A FOLHA: tudo o que é novo espera aqui', ('frase ou regra, com o carimbo de quem veio', 'a limpeza automática tira o repetido')),
    (CINZA, '3 · ENCHEU (100 linhas) OU O DONO INICIA', ('o professor (o Claude do plano) lê tudo de uma vez', 'o que não serve sai')),
    (CINZA, '4 · A ESCOLA, UMA SÓ', ('o ensaio numa cópia da memória · a prova do novo · a prova de tudo', 'não passou: volta ao professor com o que ela errou')),
    (CINZA, '5 · PASSOU: ENTRA NA MEMÓRIA', ('por um lugar só (a bibliotecária, as 4 regras)', 'e a folha fica limpa')),
])
B = coluna(BX, [
    (OURO, '1 · AS FONTES NÃO PASSAM PELA FOLHA', ('a colheita, os livros e a dúvida respondida entram DIRETO na memória', 'o Estuda está pausado; 106 coisas esperam por ele numa fila')),
    (OURO, '2 · A FOLHA EXISTE E ESTÁ VAZIA', ('só o Estuda escreve nela, e ele está pausado: 0 linhas', 'o carimbo existe; a limpeza automática não')),
    (VERM, '3 · NADA CHAMA O PROFESSOR', ('não há o disparo aos 100 nem o botão', 'a função de "o professor leu" existe e ninguém a chama')),
    (OURO, '4 · A ESCOLA SÓ PROVA REGRA', ('a entrada sabe ensaiar e provar uma REGRA, e nada a dispara', 'para frase e para escolha de ficha não há prova')),
    (AZUL, '5 · A BIBLIOTECÁRIA SABE GUARDAR', ('as 4 regras estão prontas (montadas em 19/12)', 'nunca vistas funcionando: a folha nunca chegou até aqui')),
])
for k in range(5): seta(AX + LW, A[k][0] + A[k][1] / 2, BX, B[k][0] + B[k][1] / 2, CINZA, trac=True)
y = max(A[-1][0] + A[-1][1], B[-1][0] + B[-1][1]) + 36
h = caixa(40, y, W - 80, CINZA, 'O QUE FALTA PARA O DONO ORIENTAR A ESCOLA PELA CONVERSA', (
    'a Stella na conversa: a ficha dela (pronta, esboço) · o livro da escola (rascunho, falta o dono ler) · o app e o PC encaminharem o nome dela',
    'as instruções do dono sobre a escola terem um lugar na memória que o professor LEIA antes de ensinar (hoje não existe esse elo)',
    'as duas regras da nuvem para o botão (recados deixados à Cofre) · a câmera dos olhos (anotada, para depois)'))
grava(AQUI, 'estudo-pela-folha', 'O estudo pela folha', W, y + h + 30, '--png' in sys.argv)
