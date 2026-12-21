# SEM RELÓGIO — PARTE 1: O CORAÇÃO DO PC (dono 21/12 18:59: "Tire tudo. Precisa ser por lógica" · "Só a Stella, em partes") — em cima do CIRCUITO da Stella: hoje × proposta. Lido no código: cerebro/maos/aparelho.py,
# central/plantao.py (o laço, o coração, os motores de voz), ponte_stella.py (o laço, a máquina), presenca.mjs (a escuta ao vivo).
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
        x, y = (sx * 2 - X0) * F, (sy * 2 - Y0) * F + topo
        if cx:
            w, h = cx[0] * 2 * F, cx[1] * 2 * F; d.rounded_rectangle((x - 5, y - 5, x + w + 5, y + h + 5), radius=12, outline=cor if m.isdigit() else CINZA, width=5)
        bola(x, y, m, 22)
    im.save(arq); print(arq, im.size)
ESC=(1372,150,390,70); PLA=(1372,250,390,80); GIT=(1160,1078,80,160); CORPO=(1372,360,390,80); CEN=(390,460,196,245); PLACA=(1372,600,390,160)
faz(os.path.join(AQUI, 'parte1-hoje.png'), 'HOJE — o coração do PC anda por relógio (21/12 18:59)', VERM, [
    ('1', 'O laço do plantão acorda de 3 em 3 s para ver se há pedido', '3 s'),
    ('2', 'Código novo: pergunta ao GitHub de 30 em 30 s; o Argus novo, de 5 em 5 min', '30 s · 5 min'),
    ('3', 'Os pedidos do Claudinho (pelo main): de minuto em minuto', '1 min'),
    ('4', 'A batida de 10 em 10 s; o escudinho religa com 60 s sem batida', '10 s · 60 s'),
    ('5', 'A ponte dorme 3 a 15 s; a Central conta o PC de 2 em 2 min', '3–15 s · 2 min'),
    ('6', 'A voz: espera o motor de segundo em segundo (15 s, 90 s, o teto da fala)', '1 s · 15 · 90'),
], [('1', *PLA), ('2', *GIT), ('3', *GIT), ('4', *ESC), ('5', *CEN), ('6', *PLACA)])
faz(os.path.join(AQUI, 'parte1-proposta.png'), 'PROPOSTA — o PC dorme até alguém avisar (a escuta ao vivo, que já existe)', VERDE, [
    ('1', 'O plantão dorme até um AVISO: pedido novo, trabalho terminou, controle do senhor', 'a escuta'),
    ('2', 'Código novo: quem envia ao main marca o aviso (o GitHub, como já publica)', 'o envio avisa'),
    ('3', 'Os pedidos do Claudinho chegam com esse mesmo aviso do main', 'o mesmo aviso'),
    ('4', 'Vivo = a presença ao vivo (já existe: cai a conexão, o app sabe); o escudinho vê o processo sair', 'sem batida'),
    ('5', 'A ponte e a Central: só quando algo muda (a escuta e o sinal)', 'por mudança'),
    ('6', 'A voz: o motor responde quando acaba; o processo que sai é o aviso', 'por resposta'),
], [('1', *PLA), ('2', *GIT), ('3', *GIT), ('4', *ESC), ('5', *CEN), ('6', *PLACA)])
