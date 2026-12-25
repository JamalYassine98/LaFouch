# O FLUXOGRAMA DA MEMÓRIA DA STELLA — UM SÓ (dono 19/12: "pegue o fluxograma da memória, e o fluxograma da bibliotecária, junte em um único
# fluxograma… sem coisa duplicada"): o caminho de uma frase COMO DEVE FICAR com a BIBLIOTECÁRIA, dizendo em cada passo o que já existe e o que
# muda ("hoje: …"), o que ela guarda e organiza, e os conflitos achados com o que este desenho faz de cada um. Gera fluxograma.html e, com
# --png, fluxograma.png. É O DESENHO DO ESTUDO memoria/LEIA.md (§9) e do esboço work/esbocos/bibliotecaria/ESBOCO.md. Um lugar só: mudou a
# memória ou o esboço → muda o LEIA e ESTE arquivo no mesmo passo. (O desenho de "como está hoje", de antes de juntar: o ramo
# backup-2026-12-19-antes-juntar-fluxogramas.)      python3 fluxograma_gera.py [--png]
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); from desenho import *   # o lápis (as cores, a caixa, a seta, a gravação): um lugar só
W = 1700
def faixa(y, t): S.append(f'<text x="{CX}" y="{y}" class="f">{esc(t)}</text>')
def tx(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')

GX, GW = 40, 330          # a biblioteca: o que ela guarda e organiza
CX, CW = 440, 480         # o caminho de uma frase
LX, LW = 740, 250         # o desvio (o lado do "sim")
XX, XW = 1040, 620        # os conflitos e o que este desenho faz de cada um
MEIO = CX + CW / 2
def conflito(y, cor, num, titulo, linhas, de=None):
    k = caixa(XX, y, XW, cor, titulo, linhas, num=num); seta(de or CX + CW, y + 30, XX, y + 30, cor, trac=True, sem=True); return k

tx(40, 52, 'A MEMÓRIA DA STELLA — COM A BIBLIOTECÁRIA', 'h')
tx(40, 80, '24/12/2026 · só a conversa com o DONO · um desenho só: o que já existe e o que muda · o estudo: work/stella/memoria/LEIA.md §9 · o esboço: work/esbocos/bibliotecaria/ESBOCO.md')
for i, (cor, t) in enumerate(((VERDE, 'a biblioteca (o que se guarda)'), (AZUL, 'já existe e fica'), (OURO, 'NOVO ou MUDA — a fazer'), (CINZA, 'motor de fora'), (VERM, 'conflito ABERTO · erro grave'), (PARADO, 'parado'))):
    S.append(f'<rect x="{40 + i * 272}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); tx(66 + i * 272, 112, t)
tx(GX, 168, 'A BIBLIOTECA — ELA GUARDA E ORGANIZA', 'f'); tx(XX, 168, 'OS CONFLITOS ACHADOS — e o que este desenho faz de cada um', 'f')

y = 190
faixa(y - 22, '1 · A CONVERSA CHEGA')
h = caixa(CX, y, CW, AZUL, 'O DONO FALA', ('chegam as últimas falas + a frase', 'o login diz que é ele (20/12)')); y0 = y + h
conflito(y, CINZA, '12', 'A CONVERSA NÃO CHEGAVA — fechado em 21/12', ('"O que você acompanha?" só se entende com a fala de antes', '→ a bibliotecária entrega o fio da conversa'))
y += h + 34; seta(MEIO, y0, MEIO, y)
h = caixa(CX, y, 250, AZUL, 'É reação à resposta de antes?', ('um elogio ou uma reclamação',))
caixa(LX, y, LW, AZUL, 'O VEREDITO', ('bom: a frase vira jeito da ficha', 'ruim: a resposta sai de uso')); seta(CX + 250, y + 30, LX, y + 30, AZUL, 'sim')
conflito(y, CINZA, '4', 'A REAÇÃO DO DONO — menor do que parecia', ('os 2 exemplos que ele conferiu eram PERGUNTAS, não bronca;', 'a aprovação lê-se da conversa, sem palavra mágica'), de=LX + LW)
y1 = y + h; y += h + 44; seta(CX + 120, y1, CX + 120, y, rot='não')
h = caixa(CX, y, 250, AZUL, 'É um comando?', ('aprende · esquece · resposta',))
caixa(LX, y, LW, AZUL, 'ENTRA NA HORA', ('como ele disse',)); seta(CX + 250, y + 30, LX, y + 30, AZUL, 'sim')
conflito(y, CINZA, '8', 'PEÇAS VAZIAS — um fato, não um defeito', ('regra por comando: 0 · fatos da loja: 0', 'ele ensina conversando'), de=LX + LW)
y1 = y + h; y += h + 84; seta(CX + 120, y1, CX + 120, y - 40, rot='não', sem=True); seta(CX + 120, y - 14, CX + 120, y)

faixa(y - 22, '2 · A MEMÓRIA RESPONDE, SEM MOTOR')
h = caixa(CX, y, CW, OURO, 'O INTELECTO ENTENDE (um só)', ('hoje: para quem é, o assunto, e 1 ficha entre 14', 'a fazer: DETALHE por detalhe', '"poderia?"  ·  "o significado de kd vc"'))
conflito(y, OURO, '10', 'UMA FICHA POR FRASE', ('dois assuntos na mesma frase: só um era atendido', '→ a parte 1: ela traz o que CADA detalhe precisa'))
y1 = y + h; y += h + 34; seta(MEIO, y1, MEIO, y, rot='os detalhes')
yb = y
h = caixa(CX, y, CW, OURO, 'A BIBLIOTECÁRIA TRAZ', ('na hora: ela não lê, ela sabe onde está', 'hoje: 14 fichas parecidas + o SABER que a ficha aponta', '+ a FICHA DO ROBÔ que fala, completa (19/12)', 'só o que é para quem fala: a do cliente nunca vai ao dono', 'a fazer: o que a biblioteca tem de CADA detalhe'))
g1 = caixa(GX, y - 96, GW, VERDE, 'AS FICHAS · 10.197', ('as situações, com 129.538 jeitos de dizer',))
g2 = caixa(GX, y - 96 + g1 + 14, GW, VERDE, 'AS ESTANTES (o endereço)', ('14 categorias › 208 grupos', 'feitas de fora · hoje ninguém as usa'))
yi = y - 96 + g1 + 14 + g2 + 14
g3 = caixa(GX, yi, GW, AZUL, 'O ÍNDICE DELA (um só)', ('o sentido de cada ficha', '+ a estante onde ela mora', '(memoria/bibliotecaria.py)'))
seta(GX + GW, yi + 40, CX, y + 50, OURO)
conflito(y, OURO, '11', 'RESPONDIA O TEMA, NÃO O PEDIDO (medido na mesa, 19/12)', ('"o que significa kd vc?" → "A gíria não me assusta." (5 vezes)', 'ele entende; a mesa é que chegava pobre', '→ as partes 1 e 2'))
y1 = y + h; y += max(h, yi + g3 - y) + 34; seta(MEIO, y1, MEIO, y, rot='a mesa: cada detalhe com o que há dele')
h = caixa(CX, y, CW, AZUL, 'ELE MONTA A FALA COM PALAVRAS', ('a INFORMAÇÃO vem da mesa · as PALAVRAS são dele', 'fato da casa: só da memória ou da conversa', '(no ar: a aula 11 · sabendo o que entendeu na leitura)'))
g = caixa(GX, y, GW, VERDE, 'AS RESPOSTAS · 105.190', ('quase todas da colheita',)); seta(GX + GW, y + 30, CX, y + 30, VERDE, trac=True)
k = conflito(y - 6, VERM, '1', 'A NOTA ERRADA — ABERTO', ('a memória anota como "dita" a 1ª das 3 sorteadas, não a que saiu:', 'repete a frase, conta o uso errado, e a reclamação pode', 'tirar uma resposta que o dono nunca ouviu'))
y1 = y + h; y += max(h, g, k - 6) + 34; seta(MEIO, y1, MEIO, y)
yj = y
h = caixa(CX, y, CW, OURO, 'O PRÓPRIO INTELECTO CONFERE', ('a dúvida é dele: certeza abaixo da metade, sobe (o juiz saiu, 19/12)', 'fala que promete e não faz, não sai (21/12)', 'a fazer: a resposta cobriu TODOS os detalhes?'))
k = conflito(y - 6, CINZA, '7', 'RESPOSTA DE CLIENTE DADA AO DONO — fechado em 20/12', ('quem fala vem do login, e cada ficha diz para quem é',))
y1 = y + h; y += max(h, k - 6) + 44; seta(MEIO, y1, MEIO, y, rot='cobriu tudo')
h = caixa(CX, y, CW, AZUL, 'RESPONDE', ('uma fala só, completa',)); yr = y + 30
k = conflito(y - 6, VERM, '2', 'DOIS SABERES QUE NÃO SE FALAM — ABERTO', ('a REGRA só vai ao motor: nunca corrige uma resposta da memória',))
y += max(h, k - 6) + 70

faixa(y - 22, '3 · FALTOU UM DETALHE: SOBE SÓ O QUE FALTA')
S.append(f'<path d="M{CX} {yj + 30} H{CX - 40} V{y + 30} H{CX}" stroke="{OURO}" stroke-width="2" fill="none" marker-end="url(#s)"/>'); tx(CX - 88, yj + 22, 'faltou', 't r')
h = caixa(CX, y, 250, AZUL, 'A ficha diz o que resolve?', ('689 fichas dizem',))
caixa(LX, y, LW, AZUL, 'FERRAMENTA ou SESSÃO', ('o código faz, ou o Argus',)); seta(CX + 250, y + 30, LX, y + 30, AZUL, 'sim')
y1 = y + h; y += h + 44; seta(CX + 120, y1, CX + 120, y, rot='não')
h = caixa(CX, y, CW, CINZA, 'A CABEÇA RESPONDE (o Claude do plano, no PC)', ('no chat, o que a memória não sabe sobe direto a ela (20/12)', 'nas mãos, na tela ao vivo e na nuvem: a escada, com o Groq', 'a fazer: completar só o detalhe que falta')); ym = y + h
g = caixa(GX, y, GW, VERDE, 'AS REGRAS · 43', ('41 dos livros · 2 do Estuda',)); seta(GX + GW, y + 30, CX, y + 30, VERDE, trac=True)
k = conflito(y - 6, VERM, '3', 'REGRAS ESCOLHIDAS POR PALAVRA EM COMUM — ABERTO', ('só 6 por pergunta · há repetidas entre os livros ·', '20 são regras de FAZER o app, não de conversar'))
y1 = y + h; y += max(h, g, k - 6) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'A JUNÇÃO: UMA FALA SÓ', ('"Sim, senhor. Kd vc quer dizer cadê você."', '(a junção já existe: um cumprimento só, um "senhor" só)'))
S.append(f'<path d="M{CX + CW} {y + 30} H{LX + LW + 16} V{yr} H{CX + CW}" stroke="{AZUL}" stroke-width="2" fill="none" marker-end="url(#s)"/>')
y += h + 62

faixa(y - 22, '4 · DEPOIS DE RESPONDER: GUARDA — E, DISSO, APRENDE')
seta(MEIO, y - 62, MEIO, y - 40, sem=True); seta(MEIO, y - 14, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'GUARDA O CASO (de toda resposta)', ('o pedido · a resposta · quem respondeu · o que ela entendeu',))
g = caixa(GX, y, GW, VERDE, 'OS CASOS · 307', ('cada conversa vivida',)); seta(CX, y + 30, GX + GW, y + 30, VERDE, trac=True)
y1 = y + h; y += max(h, g) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, PARADO, 'PROCURA SINAIS · O ESTUDA (PAUSADO desde 19/12)', ('ruim · não sei · a dúvida dela → um motor estuda o item',), trac=True)
k = conflito(y - 6, VERM, '5', 'SINAIS FRACOS — o conferidor ABERTO', ('"estranho": 262 alarmes falsos de 275 (só conhece 5 fontes de 07/12)', '"repetiu": eram testes do dono'))
y1 = y + h; y += max(h, k - 6) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'A FOLHA: o novo espera', ('a colheita · o detalhe que o dono aprovou', 'a conversa de cada aula aprovada (24/12)', 'o professor (Claude) lê antes de entrar'))
g = caixa(GX, y, GW, VERDE, 'O QUE ESPERA (24/12)', ('na folha: 5.208 conversas · 137 aulas', 'dúvidas guardadas: 5.689')); seta(CX, y + 30, GX + GW, y + 30, VERDE, trac=True)
y1 = y + h; y += max(h, g) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'A ESCOLA prova antes de entrar', ('pergunta só os casos que o novo toca', 'a aula que passa fica na escola, e a conversa dela volta à folha'))
k = conflito(y - 6, CINZA, '9', 'A FRASE NÃO TINHA PROVA — fechado em 24/12', ('ela tem de reconhecer jeitos que não viu, sem roubar a frase das vizinhas', 'e a AULA parava na escola: agora chega à conversa por aqui'))
y1 = y + h; y += max(h, k - 6) + 34; seta(MEIO, y1, MEIO, y, rot='passou')
yg = y
h = caixa(CX, y, CW, OURO, 'A BIBLIOTECÁRIA GUARDA (as 4 regras do dono)', ('1 diz o mesmo  →  não entra', '2 é outra ideia  →  ficha nova, já com endereço', '3 mesma ideia + detalhe  →  a ficha CRESCE (uma só)', '4 corrige ou contradiz  →  fica a certa, nunca as duas', 'o que é do dono ou de livro ela nunca reescreve', '(sem motor · visto no PC em 24/12)'))
g = caixa(GX, y, GW, VERDE, 'ENTRA NA BIBLIOTECA E NO ÍNDICE', ('da próxima vez ela mesma traz', 'e precisa menos do motor')); seta(CX, y + 30, GX + GW, y + 30, OURO)
k = conflito(y - 6, OURO, '6', 'O "JUNTAR" DO ESTUDA', ('um motor reescrevia regra que já vale, escolhida por palavra', '→ saiu o motor: quem guarda é ela; o que pede leitura é do professor'))
k2 = caixa(XX, y - 6 + k + 14, XW, VERM, 'ONDE PODE DAR ERRO GRAVE (analisar ANTES do código)', ('pendurar na ficha errada · a ficha crescer e atrair outras frases ·', 'guardar em dobro · não dar para desfazer'), trac=True)
y += max(h, g, k + k2 + 8) + 60

faixa(y - 22, '5 · FORA DA CONVERSA: ELA ARRUMA')
h = caixa(CX, y, CW, OURO, 'A BIBLIOTECÁRIA ARRUMA', ('dá estante à ficha que nasce do uso (nunca a do trabalho)', 'mostra as estantes grandes demais — o dono vê antes de mexer', '(montado em 19/12; NÃO testado) · nada disto atrasa a fala'))
g = caixa(GX, y, GW, VERDE, 'AS CAPAS DOS LIVROS · 7', ('onde moram as 41 regras · sem endereço', 'o dono: "nem mexe nisso"'))
y += max(h, g) + 40
h = caixa(GX, y, W - 80, CINZA, 'AS OUTRAS ENTRADAS · AS PARTES, NA ORDEM (uma por vez, cada uma testada na mesa antes da próxima)',
          ('a COLHEITA entra pela folha desde 24/12 · os LIVROS entram hoje direto (a fazer: pela folha)',
           '1 · ela TRAZ por detalhe      2 · ele CONFERE a resposta      3 · ela GUARDA o saber novo      4 · ela ARRUMA as estantes',
           'O que NÃO muda: o Intelecto maior lê e monta · a folha e a escola · não inventar fato da casa · o cliente e o oficial ficam de fora'))
grava(AQUI, 'fluxograma', 'A memória da Stella', W, y + h + 30, '--png' in sys.argv)
