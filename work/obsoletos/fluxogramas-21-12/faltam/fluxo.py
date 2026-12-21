# Fluxograma dos PONTOS QUE FALTAM (21/12 17:59) em cima do CIRCUITO da Stella (o circuito inteiro): hoje × proposta — APROVADO pelo dono 21/12 16:50 ("concordo, pode implementar").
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
MONTA=(688,944,147,38); BIB=(363,1004,147,38); LE=(363,944,147,38); AULA=(200,1205,147,50); CASOS=(525,1424,147,38)
ESCOLA=(363,1424,147,38); MOT=(525,1304,147,38); CONV=(200,944,147,38); FERR=(688,1124,147,52)
faz(os.path.join(AQUI, 'faltam-hoje.png'), 'O QUE FALTA — 21/12 17:59 (os pontos do fluxograma "tudo-hoje")', VERM, [
    ('1', 'A MONTAGEM: as aulas só ensinam a colar peças ("um quebra-cabeça")', 'a raiz'),
    ('2', 'Nenhuma aula ensina a ESCREVER a frase nem o que cada frase tem de fazer', 'o experimento'),
    ('3', 'Uma ficha só por vez: a frase pronta vira a resposta, não a referência', 'pontos 4 e 6'),
    ('4', 'As fichas da colheita: respostas que só prometem, fatos vazios', 'ponto 5'),
    ('5', 'O que fica guardado é só a fala; o COMO fez (as ações) não vai à aula', 'ponto 10'),
    ('6', 'O tempo: 12 a 16 s por resposta, a leitura sozinha 8 a 10 s', 'ponto 11'),
    ('7', 'Conversa longa: o fio cresce e a leitura pesa (o item 6 do ponto 2)', 'com o 11'),
    ('✓', 'Feitos hoje: a mesa (1), o fio é o assunto (2), o plano no fio, a ferramenta "andamento" (7)', ''),
    ('✕', 'Saiu: reler a fala montada (8) — é consequência da montagem, não se remenda depois', ''),
], [('1', *MONTA), ('2', *ESCOLA), ('3', *BIB), ('4', 470, 1004), ('5', *AULA), ('5', *CASOS), ('6', *LE), ('7', *CONV)])
