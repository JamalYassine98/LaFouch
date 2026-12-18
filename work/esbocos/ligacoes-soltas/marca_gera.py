"""marca as 14 ligações soltas (ESTUDO.md) em cima do circuito da Stella (a parte "o caminho de uma frase") — não mexe no circuito.png.
uso: python3 marca_gera.py  → circuito-ligacoes-soltas.png"""
import os
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.abspath(__file__))
CIRC = os.path.join(A, '..', 'sessoes-potenciadas', 'circuito.png')
TOPO = 2546                      # onde começa "o cérebro da Stella, um sistema" no circuito (3600 × 4712)
F = lambda n, b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), n)
VERM, BRANCO, FUNDO, CINZA, VERDE = (255, 82, 82), (255, 255, 255), (13, 16, 22), (170, 178, 195), (46, 160, 100)
FEITO = {1, 2, 3, 8, 9, 10, 14}   # consertadas no código em 18/12 (provas; falta ver ao vivo) — as outras esperam o dono (gasto, tela) ou a parte seguinte
# (número, x, y na parte de baixo em metade do tamanho, grave?, o texto da legenda)
M = [(1, 1012, 242, 0, 'A dúvida nem sempre sobe: as palavras soltas ainda escolhem a ficha.'),
     (2, 776, 560, 1, 'A resposta certa passa pelo Groq antes de sair: 29 reescritas.'),
     (3, 745, 398, 0, 'Quando falta um dado da loja, a memória sabe o que faltou e isso é jogado fora.'),
     (4, 1008, 520, 0, 'A ficha de personalidade vai ao Groq em toda conversa.'),
     (5, 790, 780, 1, 'A resposta boa do motor não ensina a memória (só 3 iguais de cortesia).'),
     (6, 1020, 838, 0, 'Quando o Claude confere o Groq e discorda, a resposta certa é jogada fora.'),
     (7, 1740, 520, 0, 'A resposta final de um trabalho (a sessão) não vira caso.'),
     (8, 300, 960, 0, 'A reclamação só desfaz a resposta errada se o programa não religou depois.'),
     (9, 532, 960, 0, 'O "bom" guarda o jeito de perguntar, mas não a resposta que agradou.'),
     (10, 776, 1010, 1, 'O ESTUDA NUNCA RODOU: 0 estudados de 4.683 (espera um "sim" sem lugar).'),
     (11, 715, 1034, 0, '4.121 dúvidas da colheita guardadas; ninguém lê.'),
     (12, 410, 1034, 0, '168 itens "para o dono decidir" e 19 lições pendentes: nada é mostrado ao dono.'),
     (13, 1010, 960, 0, 'O "nunca viu, respondido bem" não entra na lista do Estuda.'),
     (14, 533, 700, 0, 'A escola conta aula de qualquer ficha, mas o treino só lê as fichas da colheita.')]
c = Image.open(CIRC).convert('RGB'); L, H = c.size
base = c.crop((0, TOPO, L, H - 216))          # sem a legenda de cores do circuito
d = ImageDraw.Draw(base); R = 40
for n, x, y, g, _ in M:
    x, y = x * 2, y * 2 - (TOPO - 2356)
    cor = VERDE if n in FEITO else VERM
    if g: d.ellipse((x - R - 14, y - R - 14, x + R + 14, y + R + 14), outline=cor, width=8)
    d.ellipse((x - R, y - R, x + R, y + R), fill=cor, outline=BRANCO, width=5)
    d.text((x, y), str(n), font=F(46), fill=BRANCO, anchor='mm')
LIN, MARG = 92, 80
leg = Image.new('RGB', (L, 330 + LIN * 7 + 60), FUNDO); e = ImageDraw.Draw(leg)
e.text((MARG, 50), 'AS 14 LIGAÇÕES SOLTAS — a ida funciona, a volta está cortada', font=F(62), fill=BRANCO)
e.text((MARG, 140), 'o circuito desenha a volta completa (os casos → a escola → o dono julga → a memória); o código não fecha essa volta · estudo de 18/12/2026, só leitura', font=F(38, False), fill=CINZA)
e.text((MARG, 200), 'VERDE = consertada no código em 18/12 (provada; falta ver ao vivo) · VERMELHO = ainda solta · com anel = as três que seguram as outras', font=F(38, False), fill=CINZA)
for i, (n, _, _, g, t) in enumerate(M):
    col, lin = divmod(i, 7); x = MARG + col * (L // 2 - 20); y = 300 + lin * LIN
    cor = VERDE if n in FEITO else VERM
    if g: e.ellipse((x - 8, y - 8, x + 72, y + 72), outline=cor, width=5)
    e.ellipse((x, y, x + 64, y + 64), fill=cor); e.text((x + 32, y + 32), str(n), font=F(36), fill=BRANCO, anchor='mm')
    while e.textlength(t, font=F(36, False)) > L // 2 - 220: t = t[:-2].rstrip() + '…'
    e.text((x + 90, y + 32), t, font=F(36, False), fill=BRANCO, anchor='lm')
fim = Image.new('RGB', (L, base.size[1] + leg.size[1]), FUNDO); fim.paste(base, (0, 0)); fim.paste(leg, (0, base.size[1]))
fim.save(os.path.join(A, 'circuito-ligacoes-soltas.png'), optimize=True); print(fim.size)
