# Fluxograma do PLANO NO FIO (o ponto 2, itens 3 e 7) em cima do CIRCUITO da Stella (o circuito inteiro): hoje × proposta — APROVADO pelo dono 21/12 16:50 ("concordo, pode implementar").
# Desenhado sobre o circuito de antes da mudança: rodar de novo desenharia sobre o circuito novo.
import os
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__))
C = Image.open(os.path.join(AQUI, '..', 'sessoes-potenciadas', 'circuito.png')).convert('RGB')
X0, Y0, X1, Y1 = 0, 180, 3600, 4712; W = 2000; F = W / (X1 - X0)
rec = C.crop((X0, Y0, X1, Y1)).resize((W, round((Y1 - Y0) * F)), Image.LANCZOS)
def letra(t, b=False): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), t)
VERDE, VERM, CINZA, BRANCO, FUNDO = (62, 207, 142), (240, 98, 98), (150, 154, 165), (240, 240, 245), (12, 14, 20)
def faz(arq, titulo, cor, linhas, marcas):
    topo = 100 + 50 * len(linhas) + 30
    im = Image.new('RGB', (W, topo + rec.height), FUNDO); im.paste(rec, (0, topo)); d = ImageDraw.Draw(im)
    d.text((34, 28), titulo, fill=cor, font=letra(40, True))
    def bola(x, y, m, r=21):
        c = cor if m.isdigit() else CINZA
        d.ellipse((x - r, y - r, x + r, y + r), fill=c, outline=FUNDO, width=3); t = letra(24, True); w = d.textlength(m, font=t)
        d.text((x - w / 2, y - 15), m, fill=FUNDO, font=t)
    for i, (m, tx, dir_) in enumerate(linhas):
        y = 120 + 50 * i; bola(55, y, m); d.text((92, y - 18), tx, fill=BRANCO if m.isdigit() else CINZA, font=letra(29))
        if dir_: w = d.textlength(dir_, font=letra(29, True)); d.text((W - 40 - w, y - 18), dir_, fill=cor, font=letra(29, True))
    for m, sx, sy, *cx in marcas:
        x, y = (sx * 3 - X0) * F, (sy * 3 - Y0) * F + topo
        if cx:
            w, h = cx[0] * 3 * F, cx[1] * 3 * F; d.rounded_rectangle((x - 5, y - 5, x + w + 5, y + h + 5), radius=12, outline=cor if m.isdigit() else CINZA, width=5)
        bola(x, y, m, 22)
    im.save(arq); print(arq, im.size)
CAB=(913,305,262,80); SES=(913,712,262,70); MAIN=(772,795,55,28); BIB=(363,1004,147,38); LE=(363,944,147,38); MONTA=(688,944,147,38)
MOT=(525,1304,147,38); CLAU=(22,732,138,88); CASOS=(525,1424,147,38); CENT=(262,305,128,165)
faz(os.path.join(AQUI, 'planos-hoje.png'), 'HOJE — os planos existem, mas a conversa não os vê nem os escreve', VERM, [
    ('1', 'A fala vira trabalho: a cabeça (o Claude do PC) recebe o pedido', ''),
    ('2', 'A cabeça só LÊ os planos (planos.py busca / cartao), se lembrar', 'só lê'),
    ('3', 'Quem grava um plano: só as sessões, à mão, pelo git', 'à mão'),
    ('4', 'O trabalho terminou: o plano fica como estava (nunca "implementada")', 'parado'),
    ('5', 'A leitura, a montagem e o motor não recebem o plano do assunto', 'cego'),
    ('6', 'O .txt: pedido e feito, mas nenhum plano guardou "o dono quer um .txt"', '16:34'),
], [('1', *CAB), ('2', *SES), ('3', *CLAU), ('4', *MAIN), ('5', *BIB), ('6', *LE)])
faz(os.path.join(AQUI, 'planos-proposta.png'), 'PROPOSTA — quem faz o trabalho grava o plano; o fio leva o cartão', VERDE, [
    ('1', 'A fala vira trabalho → a cabeça grava o plano: as palavras do dono, o assunto lido, "aprovada"', 'já existe'),
    ('2', 'O trabalho terminou → a cabeça muda o MESMO plano para "implementada" (fechado)', 'planos.muda'),
    ('3', 'O plano chega ao PC e à nuvem com o main, como todo o resto', 'um lugar só'),
    ('4', 'A bibliotecária põe no fio o cartão do plano ABERTO do assunto, antes das falas', 'planos.cartao'),
    ('5', 'O mesmo fio, com o cartão, vai à leitura, à montagem, ao motor e à cabeça', 'um fio'),
    ('6', 'Conversa (o meme) não vira plano: só o que vai à cabeça como trabalho', 'o seu critério'),
    ('✕', 'Nada novo na nuvem: os planos continuam só no git, escritos por quem já escreve', ''),
], [('1', *SES), ('2', *MAIN), ('3', *CENT), ('4', *BIB), ('5', *MONTA), ('5', *MOT), ('6', *CASOS)])
