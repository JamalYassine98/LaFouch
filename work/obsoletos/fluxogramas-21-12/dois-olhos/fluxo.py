# DOIS OLHOS PARA A MESMA COISA? (dono 21/12 18:38) — em cima do CIRCUITO da Stella: hoje × proposta. Lido no código: cerebro/maos/aparelho.py,
# olho.py, central/vigia.py (o corpo), ponte_stella.py (o pedido ao olho), cerebro/fonte/ferramentas.py (as mãos).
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
CORPO=(1372,360,390,80); CAB=(1372,458,390,124); OLHOS=(300,290,794,62); MAOS=(1032,1696,220,76); ARGUS=(330,152,720,90)
faz(os.path.join(AQUI, 'dois-olhos-hoje.png'), 'HOJE — dois corpos fazem a mesma coisa (21/12 18:38)', VERM, [
    ('1', 'O CORPO no seu celular (o vigia): tocar, ir à tela, olhar, foto — as mãos do Argus', 'não gasta'),
    ('2', 'O Intelecto usa essas mãos direto (a ferramenta "mãos"): "abre a aba de marketing"', 'não gasta'),
    ('3', 'O que a memória não sabe fazer sobe ao OLHO: o Claude Code no seu PC', 'gasta o plano'),
    ('4', 'O olho tem OUTRO corpo: um navegador no PC com o LaFouch Teste baixado', 'o 2º olho'),
    ('5', 'As mesmas mãos em dois lugares: a foto de Ajustes saiu do navegador, não do celular', 'duplicado'),
    ('6', 'A memória guarda só o que ele disse; o como fez fica com o olho e se perde', 'por isso sobe'),
], [('1', *CORPO), ('2', *MAOS), ('3', *CAB), ('4', *OLHOS), ('5', *ARGUS)])
faz(os.path.join(AQUI, 'dois-olhos-proposta.png'), 'PROPOSTA — um corpo só, e o como fez vai à memória', VERDE, [
    ('1', 'Um corpo só: o do seu celular. As mãos e os olhos do Argus são dele', 'um lugar'),
    ('2', 'O Intelecto chama as ferramentas direto: tocar, ir, olhar, foto', 'não gasta'),
    ('3', 'O olho (o plano) só para o que precisa pensar; quando toca ou vê, usa o MESMO corpo', 'olho.py → o corpo'),
    ('4', 'Sai o navegador próprio do olho (o 2º corpo) — a conferência das telas passa ao corpo', 'você confirma'),
    ('5', 'O caso guarda o como fez (quais ferramentas, em que ordem) e vira aula', 'o que já existe'),
    ('6', 'Da 2ª vez o Intelecto faz sozinho, sem subir ao olho', 'menos plano'),
], [('1', *CORPO), ('2', *MAOS), ('3', *CAB), ('4', *OLHOS), ('5', *ARGUS)])
