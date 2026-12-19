# O FLUXOGRAMA DO INTELECTO UM SÓ (dono 19/12: "quero o fluxograma para ver como ficaria a melhoria do intelecto, onde o 'juiz' e o
# 'intelecto maior' se tornam apenas 'intelecto', um só"). A analogia dele: "a 'consciência' de uma pessoa, a capacidade de duvidar do
# próprio fundamento, verificar os fatos primeiro antes do próprio 'achismo'" · "se eles virarem um só: o juiz aprende junto com o intelecto".
# Só desenho: nada foi mexido. Os fatos do dia: work/stella/memoria/LEIA.md §9.19.
#   python3 intelecto-um-so_gera.py [--png]        (o lápis é o da memória: work/stella/memoria/desenho.py)
import os, sys, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, str(next(p for p in pathlib.Path(AQUI).parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella/memoria')); from desenho import *
W = 1500
AX, BX, LW = 40, 780, 680
def t(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')
t(40, 52, 'O INTELECTO, UM SÓ — O JUIZ DEIXA DE SER UMA PEÇA À PARTE', 'h')
t(40, 80, '19/12/2026 · a ideia do dono: a dúvida é a consciência do próprio Intelecto, e aprende junto com ele · só desenho, nada foi mexido')
for i, (cor, s) in enumerate(((AZUL, 'já existe e fica'), (VERM, 'onde está o problema'), (OURO, 'o que muda'), (VERDE, 'o resultado'))):
    S.append(f'<rect x="{40 + i * 300}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); t(66 + i * 300, 112, s)
t(AX, 168, 'HOJE: DUAS PEÇAS', 'f'); t(BX, 168, 'COMO FICA: UMA SÓ, O INTELECTO', 'f')
def coluna(x, passos):
    y = 190; Y = []
    for k, (cor, titulo, linhas) in enumerate(passos):
        h = caixa(x, y, LW, cor, titulo, linhas); Y.append((y, h))
        if k < len(passos) - 1: seta(x + LW / 2, y + h, x + LW / 2, y + h + 30)
        y += h + 30
    return Y
A = coluna(AX, [
    (AZUL, '1 · A BIBLIOTECÁRIA TRAZ', ('as fichas da situação, o saber e a ficha do robô',)),
    (AZUL, '2 · O INTELECTO MAIOR LÊ E ESCOLHE', ('escolhe a ficha, diz se ela "bate" com o pedido', 'e escreve o número com uma certeza (0 a 1)')),
    (VERM, '3 · O JUIZ DÁ A NOTA (uma peça à parte)', ('uma camada ensinada pela ESCOLA, com as leituras de ontem', 'olha o que o Intelecto pensou por dentro e a certeza dele', 'nota abaixo de 0,42 = dúvida: a frase sobe')),
    (VERM, '4 · O INTELECTO APRENDE, O JUIZ NÃO', ('19/12: a ficha do robô chegou à mesa e o Intelecto leu certo,', 'com certeza 1,00, as duas perguntas sobre as ferramentas dele', 'o juiz, ensinado sem a ficha, barrou as duas (0,36 e 0,14)')),
    (VERM, '5 · PARA ACOMPANHAR, SÓ COM A ESCOLA', ('a cada mudança na mesa, alguém tem de mandar a escola', 'reler tudo e ensinar o juiz de novo', 'enquanto isso, a melhoria do Intelecto fica presa')),
])
B = coluna(BX, [
    (AZUL, '1 · A BIBLIOTECÁRIA TRAZ: igual', ('os FATOS na mesa: a frase, quem ele é, o que a memória tem',)),
    (AZUL, '2 · O INTELECTO LÊ: "o que eu acho"', ('a ficha que parece a certa — até aqui é só o achismo dele',)),
    (OURO, '3 · O INTELECTO CONFERE: "os fatos sustentam o que eu acho?"', ('a consciência dele, não um fiscal de fora — o julgamento é DELE:', 'o "bate / não bate" · a certeza · o que ele pensa por dentro', '(a capacidade que era do juiz passa a ser um sentido do Intelecto)')),
    (VERDE, '4 · SUSTENTA → MONTA · NÃO SUSTENTA → SOBE', ('19/12, "Poderia me mostrar uma foto?": sem a ficha ele forçou', '"pedir um exemplo"; com a ficha, ele mesmo disse "nenhuma bate"', 'ninguém de fora precisou dar nota')),
    (OURO, '5 · ELE APRENDE JUNTO, SOZINHO, COM O USO', ('cada leitura guarda o que ele pensou; a verdade chega depois:', 'o motor diz a ficha certa · o dono julga · ninguém reclamou', 'com o PC parado ele se reajusta — só entra se não ficar pior')),
])
seta(AX + LW, A[2][0] + A[2][1] / 2, BX, B[2][0] + B[2][1] / 2, OURO, trac=True)
seta(AX + LW, A[4][0] + A[4][1] / 2, BX, B[4][0] + B[4][1] / 2, OURO, trac=True)
y = max(A[-1][0] + A[-1][1], B[-1][0] + B[-1][1]) + 36
h = caixa(40, y, W - 80, CINZA, 'O QUE AINDA NÃO SEI (antes de mexer)', (
    'a régua da certeza dele: antes da ficha na leitura, duas escolhas erradas vieram com 0,66 e 0,71; depois, as certas com 1,00 — medir antes de escolher',
    'se a conversa guarda hoje o que ele pensou em cada leitura (li que ela usa para a nota; não li onde fica) · o reajuste precisa de volume, e a verdade do motor às vezes erra',
    'o nome "juiz" sair do código, do registro e do circuito é limpeza: só com cópia de segurança e a palavra do dono'))
grava(AQUI, 'intelecto-um-so', 'O Intelecto, um só', W, y + h + 30, '--png' in sys.argv)
