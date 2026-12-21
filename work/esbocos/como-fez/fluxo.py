# O COMO FEZ NA AULA + AS CÂMERAS DOS OLHOS (dono 21/12 18:50–18:51) — em cima do CIRCUITO da Stella: hoje × proposta. Lido no código: cerebro/maos/aparelho.py,
# memoria/aprende.py (caso, aprende_do_uso), memoria/estudo.py, ponte_stella.aula_da_fala, app src/89b-sala-argus-vivo.js (as câmeras).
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
CORPO=(1372,360,390,80); OLHOS=(300,290,794,62); CASOS=(788,2136,220,57); ESCOLA=(544,2136,220,57); MOT=(788,1956,220,57); AULA=(300,1808,220,75); FERR=(1032,1686,220,78)
faz(os.path.join(AQUI, 'como-fez-hoje.png'), 'HOJE — ele faz, mas a aula só ensina a falar (21/12 18:51)', VERM, [
    ('1', 'O motor responde e FAZ (as mãos, as consultas, o vídeo…)', 'funciona'),
    ('2', 'O caso guarda o que ele fez: a ação, o resultado, as consultas', 'já existe'),
    ('3', 'A aula do motor (o "bom" do senhor, o Estuda) leva só a FRASE — pula a ação', 'a raiz'),
    ('4', 'A aula da cabeça: frases + "sobe"; as mãos presas a 4 gestos (a gaiola de hoje)', 'gaiola'),
    ('5', 'As câmeras dos olhos filmam o navegador de cada olho — que saiu (um corpo só)', 'câmera vazia'),
    ('6', 'O app pergunta às câmeras de 2 em 2 s e desiste em 30 s', 'relógio'),
], [('1', *MOT), ('2', *CASOS), ('3', *ESCOLA), ('4', *AULA), ('5', *OLHOS), ('6', *CORPO)])
faz(os.path.join(AQUI, 'como-fez-proposta.png'), 'PROPOSTA — a aula ensina o que dizer E o como fazer', VERDE, [
    ('1', 'A aula leva o COMO FEZ que o caso já guardou: as ferramentas, em ordem', 'o caso'),
    ('2', 'Qualquer ferramenta: as do corpo (ir, tocar, foto, vídeo, tela ao vivo) e as da lista', 'sem gaiola'),
    ('3', 'Vale para as duas aulas: a do motor e a da cabeça — o senhor aprova no cartão', 'uma regra'),
    ('4', 'Aprovada, a ficha guarda e a memória faz sozinha, sem subir', 'sem plano'),
    ('5', 'A câmera do olho que trabalha mostra o CORPO (o cômodo do Argus) fazendo', 'um corpo'),
    ('6', 'As câmeras ligam pelo sinal (o olho começou / parou), sem relógio', 'por lógica'),
], [('1', *CASOS), ('2', *FERR), ('3', *ESCOLA), ('3', *AULA), ('5', *OLHOS), ('6', *CORPO)])
