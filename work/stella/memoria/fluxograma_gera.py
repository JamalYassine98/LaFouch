# O FLUXOGRAMA DA MEMÓRIA DA STELLA — COMO ELA ESTÁ HOJE, com os conflitos achados. Gera fluxograma.html e, com --png, fluxograma.png.
# É O DESENHO DO ESTUDO memoria/LEIA.md (dono 19/12: "estude a memória DIREITINHO do jeito que tá agora… com todos os conflitos e todos os
# detalhes, E FAÇA UM FLUXOGRAMA DELE"). Um lugar só: mudou a memória → muda o LEIA e ESTE arquivo no mesmo passo.
#   python3 fluxograma_gera.py [--png]
import os, sys, html, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__))
W = 1640; S = []; esc = html.escape
VERDE, AZUL, CINZA, OURO, VERM, PARADO = '#5fdc7a', '#3fd0e6', '#8fa0b6', '#d4a843', '#ff5c5c', '#9a9a9a'
FUNDO = {VERDE: '#12331f', AZUL: '#10202a', CINZA: '#1b232e', OURO: '#3a2a12', VERM: '#3a1212', PARADO: '#242424'}
def caixa(x, y, w, cor, titulo, linhas=(), trac=False, num=None):
    h = 34 + 19 * len(linhas) + (6 if linhas else 0)
    t_ = ' stroke-dasharray="7 5"' if trac else ''
    S.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"{t_}/>')
    S.append(f'<text x="{x + w / 2}" y="{y + 23}" text-anchor="middle" class="t b">{esc((num + " · " if num else "") + titulo)}</text>')
    for i, l in enumerate(linhas): S.append(f'<text x="{x + w / 2}" y="{y + 45 + 19 * i}" text-anchor="middle" class="t">{esc(l)}</text>')
    return h
def seta(x1, y1, x2, y2, cor=CINZA, rot='', trac=False, sem=False):
    t_ = (' stroke-dasharray="5 5"' if trac else '') + ('' if sem else ' marker-end="url(#s)"')
    S.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{cor}" stroke-width="2" fill="none"{t_}/>')
    if rot and y1 == y2: S.append(f'<text x="{(x1 + x2) / 2}" y="{y1 - 7}" text-anchor="middle" class="t r">{esc(rot)}</text>')
    elif rot: S.append(f'<text x="{x1 + 9}" y="{(y1 + y2) / 2 + 4}" class="t r">{esc(rot)}</text>')
def faixa(y, t): S.append(f'<text x="{CX}" y="{y}" class="f">{esc(t)}</text>')

GX, GW = 40, 300          # a coluna do que ela guarda
CX, CW = 430, 470         # a coluna do caminho
LX, LW = 720, 250         # o desvio (o lado do "sim")
XX, XW = 1010, 590        # a coluna dos conflitos
MEIO = CX + CW / 2

S.append(f'<text x="40" y="52" class="h">A MEMÓRIA DA STELLA — COMO ESTÁ HOJE</text>')
S.append(f'<text x="40" y="80" class="t">19/12/2026 · só a conversa com o DONO (o cliente fica para depois) · o estudo inteiro: work/stella/memoria/LEIA.md</text>')
for i, (cor, t) in enumerate(((VERDE, 'o que ela guarda'), (AZUL, 'um passo do caminho'), (CINZA, 'motor de fora'), (VERM, 'CONFLITO ou defeito achado'), (PARADO, 'parado'))):
    S.append(f'<rect x="{40 + i * 250}" y="98" width="18" height="18" rx="4" fill="{FUNDO[cor]}" stroke="{cor}" stroke-width="2"/><text x="{66 + i * 250}" y="112" class="t">{t}</text>')
S.append(f'<text x="{GX}" y="168" class="f">O QUE ELA GUARDA</text><text x="{XX}" y="168" class="f">OS CONFLITOS (cada um ao lado do passo onde acontece)</text>')

y = 190
faixa(y - 22, '1 · A FRASE CHEGA')
h = caixa(CX, y, CW, OURO, 'O DONO FALA'); y0 = y + h
y += h + 34; seta(MEIO, y0, MEIO, y)
h = caixa(CX, y, 250, AZUL, 'É reação à resposta de antes?', ('um elogio ou uma reclamação',)); yv = y
caixa(LX, y, LW, AZUL, 'O VEREDITO', ('bom: a frase vira jeito da ficha', 'ruim: a resposta sai de uso')); seta(CX + 250, y + 30, LX, y + 30, AZUL, 'sim')
caixa(XX, y, XW, VERM, 'A REAÇÃO QUASE NUNCA CHEGA', ('12 vereditos em 505 conversas: o dono não julga —', 'ele continua, repete ou reformula, e para isso não há entrada'), num='4'); seta(LX + LW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
y1 = y + h; y += h + 44; seta(CX + 120, y1, CX + 120, y, rot='não')
h = caixa(CX, y, 250, AZUL, 'É um comando?', ('aprende · esquece · resposta',))
caixa(LX, y, LW, AZUL, 'ENTRA NA HORA', ('como ele disse',)); seta(CX + 250, y + 30, LX, y + 30, AZUL, 'sim')
caixa(XX, y, XW, VERM, 'PEÇAS VAZIAS', ('regra ensinada por comando: 0 · fatos da loja guardados: 0', 'ele ensina conversando, não por comando'), num='8'); seta(LX + LW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
y1 = y + h; y += h + 84; seta(CX + 120, y1, CX + 120, y - 34, rot='não', sem=True); seta(CX + 120, y - 34, CX + 120, y)

faixa(y - 22, '2 · A MEMÓRIA RESPONDE, SEM MOTOR (38 de 49 conversas em 17–18/12)')
h = caixa(CX, y, CW, AZUL, 'O CATÁLOGO põe a mesa', ('até 14 fichas perto da frase, PELO SENTIDO',))
g = caixa(GX, y, GW, VERDE, 'FICHAS · 9.279', ('as situações, com 118.703', 'jeitos de dizer')); seta(GX + GW, y + 30, CX, y + 30, VERDE, trac=True)
y1 = y + h; y += max(h, g) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'O INTELECTO MAIOR lê uma vez', ('escolhe UMA ficha — ou nenhuma',))
caixa(XX, y, XW, VERM, 'UMA FICHA POR FRASE', ('dois assuntos na mesma frase: só um é atendido',), num='10'); seta(CX + CW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
y1 = y + h; y += h + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'O JUIZ: tem certeza?', ('olha por dentro e dá a nota (a régua: 0,42)',)); yj = y + 30
y1 = y + h; y += h + 44; seta(MEIO, y1, MEIO, y, rot='sim')
h = caixa(CX, y, CW, AZUL, 'SORTEIA 3 RESPOSTAS da ficha', ('o maior diz UMA delas',))
g = caixa(GX, y, GW, VERDE, 'RESPOSTAS PRONTAS · 97.790', ('quase todas da colheita',)); seta(GX + GW, y + 30, CX, y + 30, VERDE, trac=True)
k = caixa(XX, y - 16, XW, VERM, 'A NOTA ERRADA', ('a memória anota como "dita" a 1ª das 3 sorteadas, não a que saiu.', 'Por isso: repete a mesma frase (51 de 64 vezes seguidas) ·', 'conta o uso da resposta errada · e a reclamação do dono', 'pode tirar da memória uma resposta que ele nunca ouviu'), num='1'); seta(CX + CW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
y1 = y + h; y += max(h, k - 16) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'RESPONDE — e acabou', ('as regras e os casos nem são lidos',)); yr = y + h
k = caixa(XX, y - 10, XW, VERM, 'DOIS SABERES QUE NÃO SE FALAM', ('a REGRA só vai ao motor: nunca corrige uma resposta pronta', '(a regra "não repita igual" não muda nada quando a memória responde)'), num='2'); seta(CX + CW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
y += h + 20
k = caixa(XX, y + 10, XW, VERM, 'RESPOSTA DE CLIENTE DADA AO DONO', ('"Boa noite, seja bem-vindo à LaFouch. O que gostaria de ver?"', 'e o caso do Google Flow ("Não ensino código")'), num='7'); seta(CX + CW, yr - 10, XX, y + 40, VERM, trac=True, sem=True)
y += k + 56

faixa(y - 22, '3 · NÃO SOUBE, OU FICOU EM DÚVIDA: SOBE')
S.append(f'<path d="M{CX} {yj} H{CX - 40} V{y + 30} H{CX}" stroke="{AZUL}" stroke-width="2" fill="none" marker-end="url(#s)"/><text x="{CX - 30}" y="{yj + 54}" class="t r">dúvida, ou nenhuma: sobe</text>')
h = caixa(CX, y, 250, AZUL, 'A ficha diz o que resolve?', ('657 fichas dizem',))
caixa(LX, y, LW, AZUL, 'FERRAMENTA ou SESSÃO', ('o código faz, ou o Argus',)); seta(CX + 250, y + 30, LX, y + 30, AZUL, 'sim')
y1 = y + h; y += h + 44; seta(CX + 120, y1, CX + 120, y, rot='não')
h = caixa(CX, y, CW, CINZA, 'UM MOTOR PENSA (Groq → Claude pelo plano)', ('recebe: quem o robô é + 6 REGRAS + casos parecidos + consultas',)); ym = y + h
g = caixa(GX, y - 8, GW, VERDE, 'REGRAS · 43', ('41 dos livros · 2 do Estuda', 'conselhos escritos')); seta(GX + GW, y + 30, CX, y + 30, VERDE, trac=True)
k = caixa(XX, y - 16, XW, VERM, 'REGRAS ESCOLHIDAS POR PALAVRA EM COMUM', ('só 6 por pergunta · há repetidas entre os livros (ocupam lugar) ·', '20 são regras de FAZER o app, não de conversar ·', 'os "casos parecidos" quase nunca vêm (precisam de veredito)'), num='3'); seta(CX + CW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
y += max(h, g, k - 16) + 62

faixa(y - 22, '4 · DEPOIS DE RESPONDER: GUARDA — E, DISSO, APRENDE')
seta(MEIO, ym, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'GUARDA O CASO (de toda resposta: memória, ferramenta ou motor)', ('o pedido · a resposta · quem respondeu · a ficha lida',))
g = caixa(GX, y, GW, VERDE, 'CASOS · 505 do Argus', ('cada conversa vivida',)); seta(CX, y + 30, GX + GW, y + 30, VERDE, trac=True)
y1 = y + h; y += max(h, g) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'PROCURA SINAIS NO CASO', ('ruim · não sei · dúvida do juiz · "repetiu" · "disse algo estranho"',))
g = caixa(GX, y, GW, VERDE, 'A FILA DO ESTUDO · 77', ('13 invenções · 41 "não sei"', '23 dúvidas · e A FOLHA')); seta(CX, y + 30, GX + GW, y + 30, VERDE, trac=True)
k = caixa(XX, y - 16, XW, VERM, 'SINAIS FRACOS, ADIVINHADOS PELO TEXTO', ('"estranho": 262 alarmes falsos de 275 — o conferidor de fontes', 'só conhece as 5 fontes de 07/12 e conta palavras iguais ·', '"repetiu": a mesma resposta duas vezes vira "erro"'), num='5'); seta(CX + CW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
y1 = y + h; y += max(h, g, k - 16) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, PARADO, 'O ESTUDA — PAUSADO desde 19/12', ('um motor estuda o item e escreve uma regra ou uma frase',), trac=True)
k = caixa(XX, y - 10, XW, VERM, 'O "JUNTAR" DO ESTUDA', ('um motor reescreve regra que JÁ VALE, escolhida por palavra;', 'só a do dono é protegida — a de LIVRO pode ser trocada'), num='6'); seta(CX + CW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
y1 = y + h; y += max(h, k - 10) + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'A FOLHA: o novo espera', ('o professor (Claude) lê antes de entrar',))
y1 = y + h; y += h + 34; seta(MEIO, y1, MEIO, y)
h = caixa(CX, y, CW, AZUL, 'A ESCOLA prova antes de entrar', ('pergunta só os casos que a regra nova toca',))
k = caixa(XX, y - 10, XW, VERM, 'A FRASE NÃO TEM PROVA', ('a escola só prova REGRA; a frase nova e a dúvida respondida', 'esperam na folha — e nada disso rodou ainda no PC de verdade'), num='9'); seta(CX + CW, y + 30, XX, y + 30, VERM, trac=True, sem=True)
g = caixa(GX, y, GW, VERDE, 'ENTRA NA MEMÓRIA', ('passou: a regra passa a valer', 'não passou: volta ao professor')); seta(CX, y + 30, GX + GW, y + 30, VERDE, trac=True)
y += max(h, k - 10, g) + 40
caixa(GX, y, W - 80, CINZA, 'AS OUTRAS ENTRADAS DA MEMÓRIA', ('a COLHEITA (as sessões, em quantidade): fichas, jeitos e respostas  ·  os LIVROS: cada linha vira uma regra  ·  hoje as duas entram direto, sem folha',))
y += 90
H = y + 20
css = '''svg{background:#05080c;font-family:"Segoe UI",Roboto,Arial,sans-serif}.t{fill:#e8e4d8;font-size:14.5px}.b{font-weight:700;font-size:15.5px;fill:#fff}
.h{fill:#fff;font-size:30px;font-weight:800;letter-spacing:2px}.f{fill:#9fb0c6;font-size:14px;font-weight:700;letter-spacing:2.5px}.r{fill:#cbd3de;font-size:13px}'''
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><style>{css}</style><defs><marker id="s" viewBox="0 0 10 10" refX="9" refY="5" '
       f'markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#aab6c6"/></marker></defs>' + ''.join(S) + '</svg>')
open(os.path.join(AQUI, 'fluxograma.html'), 'w', encoding='utf-8').write('<!doctype html><meta charset="utf-8"><title>A memória da Stella</title><body style="margin:0;background:#05080c">' + svg)
print('ok', W, H)
if '--png' in sys.argv:
    subprocess.run(['node', '-e', "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d},deviceScaleFactor:2});await p.goto('file://%s');await p.screenshot({path:'%s'});await b.close()})()" % (W, H, os.path.join(AQUI, 'fluxograma.html'), os.path.join(AQUI, 'fluxograma.png'))], check=True)
