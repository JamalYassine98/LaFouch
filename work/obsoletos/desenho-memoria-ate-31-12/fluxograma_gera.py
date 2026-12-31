# O DESENHO DA MEMÓRIA DA STELLA, SÓ COM O QUE É DELA (dono 24/12/2026 21:25, "Concordo": cada informação num lugar só): o que ela guarda, como a
# BIBLIOTECÁRIA traz, guarda e arruma, e os problemas ainda ABERTOS. O caminho da frase mora no desenho do cérebro (esbocos/sessoes-potenciadas/circuito_gera.py) e o da
# folha, do professor e da prova, no ciclo (esbocos/colheita-fila-de-entrada/fluxograma.mmd); os números, na caixa "O que ela sabe". Os conflitos já fechados: o estudo,
# memoria/LEIA.md §9, e a cópia de antes, work/obsoletos/circuito-ate-24-12-noite. Mudou a memória → muda o LEIA e ESTE arquivo.      python3 fluxograma_gera.py [--png]
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); from desenho import *   # o lápis (as cores, a caixa, a seta, a gravação): um lugar só
W = 1560
GX, GW = 40, 350          # a biblioteca: o que ela guarda
CX, CW = 470, 480         # o que a bibliotecária faz
XX, XW = 1010, 510        # os problemas ainda abertos
def tx(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')
def liga(y, cor, volta=False): seta(*((CX, y, GX + GW, y) if volta else (GX + GW, y, CX, y)), cor)
def aberto(y, titulo, linhas, de=None):   # de = o y do primeiro do grupo: os outros descem pelo mesmo tronco
    if de is None: seta(CX + CW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
    else: seta(XX - 30, de + 30, XX - 30, y + 30, VERM, trac=True, sem=True); seta(XX - 30, y + 30, XX, y + 30, VERM, trac=True, sem=True)
    return caixa(XX, y, XW, VERM, titulo, linhas)

tx(40, 52, 'A MEMÓRIA E A BIBLIOTECÁRIA', 'h')
for i, (cor, t) in enumerate(((VERDE, 'o que ela guarda'), (AZUL, 'funciona'), (OURO, 'funciona, e ainda vai melhorar'), (VERM, 'problema aberto'))):
    S.append(f'<rect x="{40 + i * 250}" y="78" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); tx(66 + i * 250, 92, t)
tx(GX, 146, 'A BIBLIOTECA', 'f'); tx(CX, 146, 'O QUE A BIBLIOTECÁRIA FAZ', 'f'); tx(XX, 146, 'OS PROBLEMAS AINDA ABERTOS', 'f')

# 1 · TRAZ
y = 168
g = caixa(GX, y, GW, VERDE, 'AS FICHAS', ('cada situação, com os jeitos de dizer',)); g += 14 + caixa(GX, y + g + 14, GW, VERDE, 'AS ESTANTES', ('o endereço de cada ficha:', '14 categorias › 208 grupos'))
g += 14 + caixa(GX, y + g + 14, GW, VERDE, 'O ÍNDICE', ('o sentido de cada ficha + a estante dela', 'é por ele que ela acha'))
h = caixa(CX, y, CW, OURO, '1 · ELA TRAZ, na hora da conversa', ('ela não lê: ela sabe onde está', 'as 14 fichas mais parecidas com a frase', 'o SABER que a ficha aponta', 'a FICHA DO ROBÔ que fala, completa', 'a fazer: o que há de CADA detalhe da frase')); liga(y + 30, VERDE)
k = aberto(y, 'UMA FICHA POR FRASE', ('dois assuntos na mesma frase: só um é atendido',)); k += 14 + aberto(y + k + 14, 'RESPONDE O TEMA, NÃO O PEDIDO', ('"o que significa kd vc?" → "A gíria não me assusta."', 'ele entende; o que chega à mesa é que é pobre'), y)
y += max(g, h, k) + 40
# 2 · AS RESPOSTAS E O VEREDITO
g = caixa(GX, y, GW, VERDE, 'AS RESPOSTAS', ('várias para cada ficha, quase todas da colheita',)); g += 14 + caixa(GX, y + g + 14, GW, VERDE, 'OS CASOS', ('cada conversa vivida: o pedido, a resposta,', 'quem respondeu e o que ela entendeu'))
h = caixa(CX, y, CW, AZUL, '2 · O SENHOR REAGIU: ela acerta a ficha', ('bom: a frase vira mais um jeito daquela ficha', 'ruim: aquela resposta sai de uso')); liga(y + 30, VERDE, True)
k = aberto(y, 'A NOTA ERRADA', ('ela anota como dita a 1ª das 3 respostas sorteadas,', 'não a que saiu: a reclamação pode tirar a errada')); k += 14 + aberto(y + k + 14, 'OS ALARMES FALSOS', ('"estranho": 262 enganos em 275', 'porque só conhece 5 fontes de 07/12'), y)
y += max(g, h, k) + 40
# 3 · GUARDA
g = caixa(GX, y, GW, VERDE, 'AS REGRAS', ('quase todas saíram dos livros',)); g += 14 + caixa(GX, y + g + 14, GW, VERDE, 'OS LIVROS', ('só a capa está na estante;', 'o senhor: "nem mexe nisso"'))
h = caixa(CX, y, CW, AZUL, '3 · ELA GUARDA o que a escola aprovou (as 4 regras)', ('1 diz o mesmo  →  não entra', '2 é outra ideia  →  ficha nova, já com endereço', '3 mesma ideia + detalhe  →  a ficha CRESCE (uma só)', '4 corrige ou contradiz  →  fica a certa, nunca as duas', 'o que é do dono ou de livro ela nunca reescreve', 'sem motor')); liga(y + 30, OURO, True)
k = aberto(y, 'A REGRA SÓ VAI AO MOTOR', ('nunca corrige uma resposta da própria memória',)); k += 14 + aberto(y + k + 14, 'A REGRA É ESCOLHIDA POR PALAVRA EM COMUM', ('só 6 por pergunta · há repetidas entre os livros', '20 são de FAZER o app, não de conversar'), y); k += 14 + aberto(y + k + 14, 'ONDE UM ERRO SERIA GRAVE', ('pendurar na ficha errada · a ficha crescer e atrair', 'outras frases · guardar em dobro · não dar para desfazer'), y)
y += max(g, h, k) + 40
# 4 · ARRUMA
h = caixa(CX, y, CW, OURO, '4 · ELA ARRUMA, fora da conversa', ('dá estante à ficha que nasce do uso', 'mostra as estantes grandes demais:', 'o senhor vê antes de mexer', '(montado em 19/12, ainda não testado)'))
h2 = caixa(XX, y, XW, CINZA, 'A ORDEM DO QUE FALTA, uma parte por vez', ('1 · ela TRAZ por detalhe', '2 · o Intelecto CONFERE se a resposta cobriu tudo', '3 · os LIVROS entram pela folha, como o resto', '4 · ela ARRUMA as estantes'))
grava(AQUI, 'fluxograma', 'A memória da Stella', W, y + max(h, h2) + 40, '--png' in sys.argv)
