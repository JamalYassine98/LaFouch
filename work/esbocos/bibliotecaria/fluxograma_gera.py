# O FLUXOGRAMA DA BIBLIOTECÁRIA DA STELLA — O ESBOÇO (nada disto é código ainda). É o desenho de ESBOCO.md, ao lado. Mudou o esboço → muda aqui.
#   python3 fluxograma_gera.py [--png]          (o lápis é o da memória: work/stella/memoria/desenho.py — um lugar só)
import os, sys, pathlib
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, str(next(p for p in pathlib.Path(AQUI).parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella/memoria')); from desenho import *
W = 1640
BX, BW = 40, 420          # a biblioteca (o que ela organiza)
CX, CW = 560, 480         # o caminho da conversa
GX, GW = 1140, 460        # o saber novo (ela guarda)
MEIO = CX + CW / 2
def t(x, y, s, c='t'): S.append(f'<text x="{x}" y="{y}" class="{c}">{esc(s)}</text>')

t(40, 52, 'A BIBLIOTECÁRIA DA STELLA — O ESBOÇO', 'h')
t(40, 80, '19/12/2026 · só a conversa com o DONO · "a mesma que organiza é a mesma que traz" · nada disto é código ainda · o texto: work/esbocos/bibliotecaria/ESBOCO.md')
for i, (cor, s) in enumerate(((VERDE, 'a biblioteca (o que se guarda)'), (AZUL, 'já existe e fica como está'), (OURO, 'NOVO ou MUDA (a bibliotecária)'), (CINZA, 'motor de fora'), (VERM, 'onde pode dar erro grave'))):
    S.append(f'<rect x="{40 + i * 300}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/>'); t(66 + i * 300, 112, s)
t(BX, 168, '1 · ELA ORGANIZA (fora da conversa)', 'f'); t(CX, 168, '2 · ELA TRAZ (na conversa, na hora)', 'f'); t(GX, 168, '3 · ELA GUARDA (o saber novo)', 'f')

# ── a coluna do meio: o caminho de uma frase
y = 190
h = caixa(CX, y, CW, AZUL, 'A CONVERSA CHEGA', ('as últimas falas + a frase do dono', '(hoje chega só a última frase)')); seta(MEIO, y + h, MEIO, y + h + 34); y += h + 34
h = caixa(CX, y, CW, OURO, 'O INTELECTO MAIOR ENTENDE', ('diz o que o dono pede, DETALHE por detalhe', '"poderia?"  ·  "o significado de kd vc"', '(hoje: escolhe 1 ficha entre 14 parecidas)')); seta(MEIO, y + h, MEIO, y + h + 34, rot='os detalhes'); y += h + 34
yb = y
h = caixa(CX, y, CW, OURO, 'A BIBLIOTECÁRIA TRAZ', ('para CADA detalhe, o que a biblioteca tem dele', 'na hora: ela não lê, ela sabe onde está', 'detalhe sem nada = "a memória não tem" — fica à vista')); hb = h; seta(MEIO, y + h, MEIO, y + h + 34); y += h + 34
h = caixa(CX, y, CW, AZUL, 'A MESA DO INTELECTO MAIOR', ('"poderia?"  →  "Sim, senhor."', '"o significado de kd vc"  →  (a memória não tem)', '(hoje: 1 ficha, 3 respostas sorteadas)')); seta(MEIO, y + h, MEIO, y + h + 34); y += h + 34
h = caixa(CX, y, CW, AZUL, 'ELE MONTA A FALA', ('a INFORMAÇÃO vem da mesa · as PALAVRAS são dele', 'fato da casa: só da memória ou da conversa')); seta(MEIO, y + h, MEIO, y + h + 34); y += h + 34
yj = y
h = caixa(CX, y, CW, OURO, 'O JUIZ CONFERE', ('a resposta cobriu TODOS os detalhes?', '(hoje ele só confere a escolha da ficha)')); hj = h
seta(MEIO - 90, y + h, MEIO - 90, y + h + 60, rot='cobriu'); seta(MEIO + 90, y + h, MEIO + 90, y + h + 60, rot='faltou um detalhe'); y += h + 60
ym = y
caixa(CX + CW / 2 + 10, y, CW / 2 - 10, CINZA, 'O MOTOR COMPLETA', ('recebe o que a memória', 'já disse; traz só o', 'detalhe que falta'))
hr = caixa(CX, y, CW / 2 - 10, VERDE, 'RESPOSTA AO DONO', ('uma fala só, completa:', '"Sim, senhor. Kd vc quer', 'dizer cadê você."'))
seta(CX + CW / 2 + 10, y + 50, CX + CW / 2 - 10, y + 50)
yr = y + hr

# ── a coluna da esquerda: a biblioteca e a arrumação
y = 190
h = caixa(BX, y, BW, VERDE, 'AS FICHAS', ('9.279 · cada uma com os jeitos de dizer', 'e as respostas dela')); y += h + 22
h = caixa(BX, y, BW, VERDE, 'AS ESTANTES (o endereço)', ('13 categorias › 205 grupos', 'feitas uma vez, de fora · hoje ninguém as usa')); y += h + 22
yi = y
h = caixa(BX, y, BW, OURO, 'O ÍNDICE DELA (um só)', ('o catálogo de hoje: o sentido de cada ficha', '+ a estante onde ela mora', '(hoje são duas arrumações que não se falam)')); hi = h; y += h + 22
h = caixa(BX, y, BW, OURO, 'ELA ARRUMA', ('dá endereço ao que não tem (as 8 fichas do dono)', 'propõe dividir ou abrir estante — o dono vê antes', 'tudo fora da conversa: nada disto atrasa a fala')); y += h + 22
ye = y
seta(BX + BW, yi + hi / 2, CX, yb + hb / 2, OURO, rot='')   # o índice → ela traz

# ── a coluna da direita: o saber novo
y = 190
h = caixa(GX, y, GW, AZUL, 'A FOLHA', ('o que é novo espera aqui (decisão de 18/12)', 'ex.: o detalhe que o motor trouxe e o dono aprovou')); seta(GX + GW / 2, y + h, GX + GW / 2, y + h + 34); y += h + 34; yf = 190
h = caixa(GX, y, GW, AZUL, 'A ESCOLA', ('o professor lê · a prova de entrada', 'só o que passa segue')); seta(GX + GW / 2, y + h, GX + GW / 2, y + h + 34, rot='passou'); y += h + 34
yg = y
h = caixa(GX, y, GW, OURO, 'A BIBLIOTECÁRIA GUARDA (as 4 regras do dono)', ('1 diz o mesmo  →  não entra', '2 é outra ideia  →  ficha nova, já com endereço', '3 mesma ideia + detalhe  →  a ficha CRESCE (uma só)', '4 corrige ou contradiz  →  fica a certa, nunca as duas', 'o que é do dono ou de livro ela nunca reescreve')); hg = h; y += h + 22
h = caixa(GX, y, GW, VERM, 'ONDE PODE DAR ERRO GRAVE', ('pendurar na ficha errada', 'a ficha crescer e passar a atrair outras frases', 'guardar a mesma coisa duas vezes', 'não dar para desfazer', '→ cada um analisado antes de qualquer código'), trac=True); y += h + 22
yd = y
# a volta: a resposta completa → a folha (pela direita) · o que ela guardou → a biblioteca (por baixo)
xv = GX + GW + 22
S.append(f'<path d="M{CX + CW} {ym + 50} L{GX - 28} {ym + 50} L{GX - 28} {yf + 30} L{GX} {yf + 30}" stroke="{CINZA}" stroke-width="2" fill="none" stroke-dasharray="5 5" marker-end="url(#s)"/>')
t(GX - 20, ym + 42, 'o dono aprovou → vai à folha', 't r')
yv = max(yr, ye, yd) + 30
S.append(f'<path d="M{xv - 22} {yg + hg / 2} L{xv} {yg + hg / 2} L{xv} {yv} L{BX - 18} {yv} L{BX - 18} {yi + hi / 2} L{BX} {yi + hi / 2}" stroke="{OURO}" stroke-width="2" fill="none" marker-end="url(#s)"/>')
t(MEIO - 250, yv - 9, 'o que ela guardou entra na biblioteca e no índice — da próxima vez ela mesma traz', 't r')

y = yv + 34
h = caixa(40, y, W - 80, CINZA, 'AS PARTES, NA ORDEM (uma por vez, cada uma testada na mesa antes da próxima)',
          ('1 · ela TRAZ por detalhe      2 · o JUIZ confere a resposta      3 · ela GUARDA o saber novo      4 · ela ARRUMA as estantes',
           'O que NÃO muda: o Intelecto maior lê e monta · a folha e a escola · a regra de não inventar fato da casa · o oficial e o cliente ficam de fora'))
grava(AQUI, 'fluxograma', 'A bibliotecária da Stella', W, y + h + 30, '--png' in sys.argv)
