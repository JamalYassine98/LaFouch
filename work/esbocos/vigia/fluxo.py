# Fluxograma do VIGIA em cima do CIRCUITO da Stella (o circuito inteiro): hoje × proposta — APROVADO pelo dono 21/12 16:50 ("concordo, pode implementar").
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
DONO=(22,90,138,104); LAB=(22,465,138,75); CLAU=(22,732,138,88); ARGUS=(220,100,515,60); CORPO=(913,240,262,58)
PONTE=(913,167,262,58); NUVEM=(636,541,92,75); CENTRAL=(262,305,128,165); MESA_C=(200,944,147,38); LE=(363,944,147,38)
MAOS=(525,1364,147,38); VISAO=(688,884,147,38); CASOS=(525,1424,147,38)
faz(os.path.join(AQUI, 'vigia-hoje.png'), 'HOJE — o Argus só tem corpo no seu celular com a mesa aberta', VERM, [
    ('1', 'O senhor abre a mesa: o app cria a sala (vale 55 min)', 'a faixa'),
    ('2', 'O app manda "sala_entra": o PC liga o vigia, e o Argus passa a morar na sala', 'o vigia'),
    ('3', 'PC desligado: a nuvem liga a stella-mesa, e o Argus entra na sala por lá', ''),
    ('4', 'Na sala ele conversa pela regra de nomes: sem a leitura, sem balão, sem imagem', 'outro caminho'),
    ('5', 'O chat com a mesa aberta manda à sala o que tem nome de sessão', ''),
    ('6', 'As mãos dele no seu celular (tocar, "vem na minha tela") só pela sala', 'só com mesa'),
    ('7', 'A visão da sua tela e o vídeo também só pela sala', 'só com mesa'),
    ('8', 'A mesa fecha: a ata é escrita na memória', 'lixo'),
    ('9', 'O Claudinho: o app copia o chamado, o senhor cola na conversa', ''),
], [('1', *LAB), ('2', *CORPO), ('3', *NUVEM), ('4', *ARGUS), ('5', *DONO), ('6', *MAOS), ('7', *VISAO), ('8', *CASOS), ('9', *CLAU)])
faz(os.path.join(AQUI, 'vigia-proposta.png'), 'PROPOSTA — o corpo do Argus sempre ligado; a conversa sempre pelo chat', VERDE, [
    ('1', 'O app do Teste aberto = o corpo do Argus ligado: mãos e olhos no seu celular', 'sem mesa'),
    ('2', 'O vigia vira só o CORPO: cumpre os gestos e mostra a tela; não conversa mais', 'o mesmo vigia'),
    ('3', 'O canal é o que já existe (as ordens e respostas da sala); o app o abre e renova sozinho', 'por lógica'),
    ('4', 'O PC acorda o app pelo SINAL (o mesmo do chat) só quando tem um gesto', 'sem ronda'),
    ('5', 'Toda fala vai pelo chat, aberta ou fechada: a leitura decide, com balão, imagem e aula', 'um caminho'),
    ('6', 'Mãos e Visão sempre à mão do Argus; tocar na SUA tela continua pedindo o seu "Pode"', ''),
    ('7', 'Abrir a mesa = só chamar o Claudinho; na mesa, a leitura diz se a fala é para mim', ''),
    ('✕', 'Saem: a conversa do vigia, a regra de nomes, o "sala_entra", a ata, a conversa na stella-mesa', 'backup feito'),
], [('1', *LAB), ('2', *CORPO), ('3', 22, 652, 138, 55), ('4', *PONTE), ('5', *MESA_C), ('6', *MAOS), ('7', *CLAU), ('✕', *ARGUS), ('✕', *CASOS)])
