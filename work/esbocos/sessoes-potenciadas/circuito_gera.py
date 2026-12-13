# O CIRCUITO DA STELLA — gera circuito.html (a fonte) e, com --png, o circuito.png. Um lugar só: mudou o sistema, muda AQUI.
# Fontes de cada ligação: work/stella/robos/COMO-SAO-OS-ROBOS.md · docs/APP-MAPA.md §3 "Comunicação entre os robôs" e "Argus na colmeia"
# · work/stella/central/lugar.py (onde o robô trabalha) · ponte_stella.py / vigia.py / plantao.py · work/stella/cerebro/escada.py
# (a escada que soma) · cotas.py (o Titan) · guarda.py (uma porta) · work/nuvem/ESBOCO-STELLA-CENTRAL-02-12.md (central, crachá, digital)
# · work/esbocos/casa-stella/ESBOCO.md · work/esbocos/sessoes-potenciadas/ESBOCO.md · os LEIA de cada robô (só o Argus implementado).
# ATUALIZADO 11/12/2026 (dono 17:16: "pegue a foto do circuito… e acrescente todo o fluxograma nele e atualize tudo"): a faixa O CAMINHO DE
# UMA FRASE (as cinco ferramentas e os fios — work/esbocos/PROPOSTAS-DO-DONO-11-12.md, falas 205–217; stella-estudo/ESBOCO.md e
# escada-inteligente/ESBOCO.md) e o que mudou desde 08/12: o modelo do PC fora do pensamento (escada.py, 11/12), a porta única dos
# motores (escada.USO), a memória dos planos (memoria/planos.py), o olho RETRATOS no lugar de PLANTAS (docs/status/sessoes).
# 12/12/2026 09:08 (dono "Atualiza de novo por que eu estava elaborando uma nova versão do Argus"): o Argus novo (planos "um Argus só, olhos
# como ferramentas…" e "o Argus lê uma vez e reparte…"; falas 332–335) — as sessões com a mesma memória, os olhos = ferramentas que não
# renascem, repartir em partes, a bateria só entre as partes; os robôs anotam na hora nos planos e falam pelo caminho de uma frase (339).
# 12/12/2026 09:04 (dono "ATUALIZE O FLUXOGRAMA com detalhes… com ele vai ser o seu mapa de organização"): o conteúdo com as decisões
# do dono — UM ARGUS SÓ, a nuvem é a casa e o PC faz o mesmo mais rápido (08:59); a escada única com o teto do lugar e quem paga (06:04,
# 06:41); a escola única (06:45); a memória única, o ofício é etiqueta (falas 336–340); a caixa única de pedidos (a fazer).
# 12/12/2026 06:40 (dono "Atualiza por favor"): saíram o olho IDEIAS (os olhos agora vêm de casa.OLHOS) e o modelo do PC (Ollama, que saiu
# da escada de vez em 11/12 — escada.py).
# 12/12/2026 06:27 (dono "Sim", falas 324–327): A JUNÇÃO entre a memória/os motores e a resposta (um tratamento, o tom da ficha, a ordem
# do que foi pedido) e a colheita de 11/12 (10.909 situações conferidas, várias respostas cada — stella-estudo/ESBOCO.md).
# 13/12/2026 15:51 (dono "esse fluxograma precisa estar no circuito… se certifique de não ter ponta solta"): a faixa A ESCADA POR DENTRO
# refeita caixa por caixa igual ao fluxo-2-proposta atualizado (o leitor, o sobe, o motor fora, o nenhum motor, a escola).
# 13/12/2026 15:44 (dono "Concordo, assim você tem uma visão clara de como fica no final"): A ESCADA POR DENTRO — o fluxograma da
# escada (confirmado 14:16) vira a faixa de baixo do circuito, como a peça 3 da estrutura: um desenho só.
# 13/12/2026 15:40 (dono "Fluxograma disso e aproveitando vamos atualizar nosso circuito"): A ESTRUTURA ÚNICA DO CÉREBRO — a faixa de
# baixo vira a estrutura que serve a todos os robôs: o LEITOR (a única porta de ler e a junção) → a ESCADA → a CONSULTA e a CONFERÊNCIA (a fonte)
# → a MEMÓRIA (um caderno) → a ESCOLA (ensina todos, um placar); o FUNCIONAMENTO (cotas, saúde dos degraus) fora do caderno do aprendizado;
# o que JUNTA (o estudo da memória e do cérebro de 13/12, 15:3x). E o Argus de 13/12: a sessão única no PC, a sua tela pelo chat (v704),
# as câmeras = os cômodos ao vivo (v705), o mapa vivo.
#   python3 circuito_gera.py [--png]
import os, sys, html, pathlib
sys.path.insert(0, str(next(q for q in pathlib.Path(__file__).resolve().parents if (q / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# OS OLHOS VÊM DA CASA (12/12: IDEIAS ainda aparecia aqui, escrita à mão): casa.OLHOS + o AJUDANTE (só olho–PC, trabalho.PAPEIS)
OLHOS = [{'ESBOCO': 'ESBOÇO'}.get(o, o) for o in casa.OLHOS] + ['AJUDANTE']
PASSO = 794 // len(OLHOS); LARG = PASSO - 6
AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 1800, 2460
O = []
def a(x): O.append(x)
def esc(t): return html.escape(t)

def chip(x, y, w, h, cor, titulo, linhas=(), tam=15, tracejado=False, fundo='url(#chip)', glow=True, pinos=False):
    d = ' stroke-dasharray="6 5"' if tracejado else ''
    g = ' filter="url(#glow)"' if glow and not tracejado else ''
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fundo}" stroke="{cor}" stroke-width="2"{d}{g}/>')
    if pinos:
        a('<g stroke="%s" stroke-width="2">%s</g>' % (cor, ''.join(f'<path d="M{px} {y}v-8"/>' for px in range(x + 14, x + w - 8, 24))))
    cy = y + 24
    a(f'<text x="{x + w / 2}" y="{cy}" class="h" font-size="{tam}" text-anchor="middle">{esc(titulo)}</text>')
    for i, l in enumerate(linhas):
        a(f'<text x="{x + w / 2}" y="{cy + 20 + i * 16}" class="s" text-anchor="middle">{esc(l)}</text>')

def trilha(d, cor, seta=True, tracejado=False, glow=True, larg=2.6, op=1):
    m = {'#d4a843': 'ag', '#3fd0e6': 'ac', '#c76bff': 'am', '#f0a5c0': 'ap', '#5fdc7a': 'av', '#8fa0b6': 'ax'}.get(cor, 'ag')
    a(f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{larg}" stroke-linecap="round" stroke-linejoin="round"'
      + (' stroke-dasharray="7 6"' if tracejado else '') + (f' marker-end="url(#{m})"' if seta else '')
      + (' filter="url(#glow)"' if glow and not tracejado else '') + f' opacity="{op}"/>')

def via(x, y, cor): a(f'<circle cx="{x}" cy="{y}" r="4" fill="#05080c" stroke="{cor}" stroke-width="2"/>')
def rotulo(x, y, t, cor='#e9dcb5', ancora='start', tam=12.5): a(f'<text x="{x}" y="{y}" class="lbl" fill="{cor}" font-size="{tam}" text-anchor="{ancora}">{esc(t)}</text>')
def silk(x, y, t, ancora='start'): a(f'<text x="{x}" y="{y}" class="silk" text-anchor="{ancora}">{esc(t)}</text>')
def regiao(x, y, w, h, t):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="none" stroke="#2a3a4c" stroke-width="2" stroke-dasharray="2 6"/>'); silk(x + 16, y + 22, t)
def num(x, y, n, cor='#d4a843'):
    a(f'<circle cx="{x}" cy="{y}" r="12" fill="{cor}" filter="url(#glow)"/><text x="{x}" y="{y}" class="num">{n}</text>')

OURO, CIANO, ROXO, ROSA, VERDE, CINZA = '#d4a843', '#3fd0e6', '#c76bff', '#f0a5c0', '#5fdc7a', '#8fa0b6'
ROBO_COR = {'SEMP': '#e8a0b4', 'TITAN': '#b8913a', 'LULINET': '#e9e4da', 'LAULINET': '#f4c2d0', 'ELIA': '#f0d98a'}

# ---------- cabeçalho ----------
a(f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/>')
a('<text x="40" y="56" class="h" font-size="30" letter-spacing="3">O CIRCUITO DA STELLA</text>')
a('<text x="40" y="82" class="s" font-size="14">UM ARGUS SÓ: a nuvem é a casa e tudo funciona nela · o PC ligado faz o mesmo, mais rápido · '
  'o que aprendem volta para a memória · linha cheia = funciona hoje · tracejada = aprovado, a fazer · atualizado em 13/12/2026</text>')

# ---------- regiões ----------
regiao(20, 110, 232, 1150, 'AS PESSOAS E OS LUGARES')
regiao(270, 110, 850, 1150, 'NUVEM · A CASA DA STELLA (lafouch-stella)')
regiao(1346, 110, 434, 1150, 'PC · O MESMO, MAIS RÁPIDO (quando ligado)')
silk(1233, 132, 'DE FORA', 'middle')

# ---------- TRILHAS (embaixo dos chips) ----------
def rot_v(x, y, t, cor):   # rótulo em pé, ao lado de uma trilha vertical
    a(f'<text x="{x}" y="{y}" class="lbl" fill="{cor}" font-size="11.5" text-anchor="middle" transform="rotate(-90 {x} {y})">{esc(t)}</text>')
# o dono fala com o Argus e os olhos; e com os robôs (o chat único)
trilha('M240 205 H470', OURO); rotulo(355, 197, 'fala', '#e9dcb5', 'middle')
trilha('M240 260 H282 V800 H300', OURO, tracejado=True); rot_v(292, 400, 'o chat único: fala com os robôs', '#e9dcb5')
# clientes → Lulinet e Laulinet (a mesma hierarquia única: dono 13/12 15:47)
trilha('M240 420 H270 V948 H749 V924', ROSA, tracejado=True); trilha('M619 948 V924', ROSA, tracejado=True); via(619, 948, ROSA)
rotulo(330, 942, 'clientes: a mesma hierarquia', '#f6c6d6', 'start', 11.5)
# a loja: a Stella só LÊ; mudar = a digital · o laboratório: livre
trilha('M372 600 H262 V590 H244', OURO, tracejado=True); rotulo(296, 592, 'só lê', '#e9dcb5', 'start', 11); rotulo(296, 616, 'muda: digital', '#e9dcb5', 'start', 11)
trilha('M372 680 H262 V760 H244', VERDE, tracejado=True); rotulo(296, 672, 'livre', '#b9f3c6', 'start', 11)
# Argus → olhos
trilha(f'M690 242 V268 M{300 + LARG // 2} 268 H{300 + (len(OLHOS) - 1) * PASSO + LARG // 2} ' + ' '.join(f'M{300 + i * PASSO + LARG // 2} 268 V290' for i in range(len(OLHOS))), CIANO, seta=False)
via(690, 268, CIANO)
# o ciclo: os olhos leem a memória (A) e devolvem o que aprenderam (B)
trilha('M650 352 V418', ROXO); num(650, 385, 'A', ROXO); rotulo(636, 390, 'lê a memória', '#e2c3ff', 'end')
trilha('M740 418 V352', ROXO, tracejado=True); num(740, 385, 'B', ROXO); rotulo(754, 390, 'o que aprendeu volta', '#e2c3ff')
# Argus: vê tudo, só informa (até o barramento dos robôs)
trilha('M910 205 H1104 V792', CIANO, seta=False); rot_v(1094, 560, 'Argus: vê tudo, só informa', '#9be7f2'); via(1104, 792, CIANO)
# a central ↔ o barramento dos robôs
trilha('M490 722 V792', ROSA, seta=False); via(490, 792, ROSA)
a('<path d="M300 792 H1104" stroke="#f0a5c0" stroke-width="5" opacity=".9" filter="url(#glow)"/>')
for i in range(5): trilha(f'M{359 + i * 130} 792 V812', ROSA, seta=False)
trilha('M1021 792 V812', ROSA, seta=False)
# a escada: o cérebro → o Groq e o Claude (de fora)
trilha('M895 460 V400 H1140 V180 H1150', OURO); trilha('M1140 260 H1150', OURO); trilha('M1140 340 H1150', OURO, tracejado=True)
via(1140, 260, OURO); via(1140, 340, OURO); rotulo(1010, 393, 'a escada', '#e9dcb5', 'middle')
# a batida do PC → a presença
trilha('M1372 190 H1352 V445 H1012', VERDE); rotulo(1250, 438, 'a batida: PC presente', '#b9f3c6', 'middle', 11.5)
# o plantão e a ponte ↔ a central (os pedidos)
trilha('M1372 290 H1358 V610 H1012', ROSA); rotulo(1250, 603, 'os pedidos da central', '#f6c6d6', 'middle', 11.5)
# o corpo dos robôs no PC ↔ o barramento
trilha('M1372 400 H1364 V770 H1112 V792', ROSA, seta=False); rotulo(1240, 764, 'o corpo no PC', '#f6c6d6', 'middle', 11.5)
# a placa → a voz de cada robô
trilha('M1372 760 H1366 V850 H1112 V800', VERDE); rotulo(1240, 844, 'a voz de cada robô', '#b9f3c6', 'middle', 11.5)
# os olhos pedem ao PC pelo código: 1 pede · 2 o PC puxa · 3 devolve no ramo · 4 o olho confere e junta
trilha('M1097 320 H1132 V1100 H1160', OURO); num(1132, 700, 1)
trilha('M1240 1100 H1372', OURO); num(1352, 1100, 2)
trilha('M1372 1160 H1240', OURO); num(1352, 1160, 3)
trilha('M1160 1160 H1122 V335 H1097', OURO, tracejado=True); num(1122, 900, 4)

# ---------- COMPONENTES ----------
chip(34, 140, 206, 150, OURO, '◉ DONO', ('o chat único (app LaFouch)', 'a voz (o microfone)', 'a mesa: até o Argus fazer tudo', 'a DIGITAL muda a loja'), 17)
chip(34, 350, 206, 130, ROSA, '☺ CLIENTES · VISITAS', ('o site · o WhatsApp', 'a Lulinet atende', 'o teste de leitura', 'modo visita: só o público'), 14)
chip(34, 530, 206, 120, OURO, '▤ A LOJA (oficial)', ('lafouch-2f6bd', 'clientes · vendas · catálogo', 'a Stella só LÊ'), 15)
chip(34, 700, 206, 110, VERDE, '⚗ O LABORATÓRIO', ('lafouch-teste', 'a cópia da loja · livre'), 15)
chip(34, 860, 206, 80, CINZA, '◎ O SITE', ('Cloudflare · lafouch.com',), 15)
chip(34, 980, 206, 80, CINZA, '⬢ O APP', ('atualiza pelo Firebase',), 15, tracejado=True)

chip(470, 152, 440, 90, CIANO, 'ARGUS', ('UMA sessão: reparte aos olhos, recebe pedido no meio', 'vem à SUA TELA pelo chat (o mapa vivo) · mesa: o cômodo', 'as câmeras = os cômodos ao vivo · bateria entre partes'), 22, fundo='url(#argus)')
for i, n in enumerate(OLHOS):
    x = 300 + i * PASSO
    a(f'<rect x="{x}" y="290" width="{LARG}" height="62" rx="8" fill="url(#chip)" stroke="{CIANO}" stroke-width="1.8"/>')
    a(f'<text x="{x + LARG / 2}" y="316" class="h" font-size="12.5" text-anchor="middle">{n}</text><text x="{x + LARG / 2}" y="338" class="s" font-size="10.5" text-anchor="middle">nuvem · PC</text>')
silk(300, 372, 'OS OLHOS = AS FERRAMENTAS DO ARGUS')

a(f'<rect x="372" y="420" width="640" height="302" rx="14" fill="url(#core)" stroke="{ROXO}" stroke-width="3" filter="url(#glow2)"/>')
a('<g stroke="%s" stroke-width="2">%s</g>' % (ROXO, ''.join(f'<path d="M{px} 722v9"/>' for px in range(392, 1000, 26))))
a('<text x="692" y="446" class="h" font-size="20" text-anchor="middle" letter-spacing="8">STELLA</text>')
chip(390, 460, 196, 245, ROSA, '⇄ A CENTRAL', ('tudo passa por ela', 'visível só ao dono', 'pendências · avisos', 'A CAIXA ÚNICA de pedidos', '(onde mora: a analisar)', 'o crachá (stellaPasse)', 'a presença · a digital'), 15, fundo='#0c0814')
chip(596, 460, 196, 245, ROXO, '◈ A MEMÓRIA', ('UMA memória · UM caderno', 'o ofício é ETIQUETA, não casa', 'Sabe · Estuda · Conversas ·', 'Ofícios = os nomes das partes', 'cada robô lê o dele + "todos"', 'PLANOS: todos anotam na hora', 'a juntar: o caderno morto,', 'a conversa em dobro, os livros'), 15, fundo='#0c0814')
chip(802, 460, 196, 245, OURO, '⚙ O CÉREBRO', ('UMA estrutura para os seis:', 'o LEITOR lê a frase', 'a ESCADA: plano → créditos', '→ reserva · decide antes', 'a CONSULTA e a CONFERÊNCIA', 'a ESCOLA ensina todos', 'o funcionamento à parte', '(cotas · saúde dos degraus)'), 15, fundo='#0c0814')

silk(300, 784, 'OS ROBÔS · ÁREAS DA STELLA · FALAM PELO CAMINHO DE UMA FRASE · ANOTAM NA HORA')
R = [('SEMP', 'o marketing', 'hoje: por regras', False), ('TITAN', 'o tesoureiro', 'hoje: os avisos', False),
     ('LULINET', 'a secretária', 'a nascer', True), ('LAULINET', 'a irmãzinha', 'a nascer', True), ('ELIA', 'a fé · do dono', 'a nascer', True)]
for i, (n, papel, hoje, nascer) in enumerate(R):
    chip(300 + i * 130, 812, 118, 112, ROBO_COR[n], n, (papel, hoje), 15, tracejado=nascer)
chip(954, 812, 140, 112, CIANO, '☁ stella-mesa', ('o corpo na NUVEM', '(a casa) · o mesmo', 'do PC · acorda na', 'mensagem'), 13, fundo='url(#argus)')

a('<rect x="300" y="968" width="800" height="138" rx="10" fill="#0a1016" stroke="#2a3a4c"/>')
silk(316, 988, 'QUEM CONVERSA COM QUEM · PELA CENTRAL · O DONO VÊ TUDO')
for i, l in enumerate(('Semp ↔ Titan: as campanhas × a margem, o estoque e o câmbio',
                       'Titan → Lulinet: preços, cupons e regras (fora da regra: o Titan e o dono decidem)',
                       'Lulinet → Semp: o que as clientes procuram · Laulinet → Lulinet: o grau e o formato na compra',
                       'Laulinet ↔ Titan: os graus mais comuns × os graus em estoque · Laulinet → Semp: só totais, sem nomes',
                       'nunca dado de saúde por nome · cada um anota na hora, nos planos, as ideias do dono · a Elia é só do dono')):
    a(f'<text x="316" y="{1010 + i * 19}" class="t" font-size="12.5">{esc(l)}</text>')
a('<rect x="300" y="1120" width="800" height="120" rx="10" fill="#0a1016" stroke="#2a3a4c"/>')
silk(316, 1140, 'UM ARGUS SÓ · A NUVEM É A CASA (dono 12/12 08:59) · A RÉGUA DA ARRUMAÇÃO')
for i, l in enumerate(('tudo o que o Argus, os robôs e os olhos fazem, fazem na NUVEM: as mesmas ferramentas, caixa e memória',
                       'o PC ligado (a batida) faz o MESMO, mais rápido — nunca um caminho só dele; desligou, nada fica inútil',
                       'só no PC = ponta solta (hoje: chamar/avisar uma sessão) · a voz nova e o estudo de som são da placa',
                       'mudar a loja (preço, cupom, publicar, dinheiro, apagar) só com o "sim" do dono pela DIGITAL')):
    a(f'<text x="316" y="{1162 + i * 19}" class="t" font-size="12.5">{esc(l)}</text>')

chip(1150, 150, 170, 62, OURO, 'GROQ', ('grátis · a cota dos clientes',), 14)
chip(1150, 230, 170, 62, OURO, 'CLAUDE', ('paga: plano → créditos',), 13)
chip(1150, 310, 170, 62, OURO, 'CLAUDE · RESERVA', ('só emergência · com o sim',), 12, tracejado=True)

a('<rect x="1150" y="1060" width="180" height="180" rx="10" fill="#0a1016" stroke="#5c6b7d" stroke-width="2"/>')
silk(1240, 1052, 'O CÓDIGO · GITHUB', 'middle')
for j, (n, t) in enumerate((('PEDIDO', 'a caixa'), ('RAMO', 'o olho devolve'), ('MAIN', 'o olho junta'))):
    y = 1078 + j * 58
    a(f'<rect x="1160" y="{y}" width="80" height="44" rx="6" fill="url(#chip)" stroke="{OURO}" stroke-width="1.6"/><text x="1200" y="{y + 27}" class="h" font-size="12" text-anchor="middle">{n}</text>')
    a(f'<text x="1286" y="{y + 27}" class="s" font-size="10.5" text-anchor="middle">{t}</text>')

chip(1372, 150, 390, 70, VERDE, '♥ O ESCUDINHO · A BATIDA', ('o sinal de vida a cada 10 s · a presença do PC',), 14)
chip(1372, 250, 390, 80, ROSA, '⏱ O PLANTÃO + A PONTE', ('pega os pedidos da central e dos olhos', 'pausar · religar · estudar · a voz'), 14)
chip(1372, 360, 390, 80, ROSA, '☗ O CORPO DOS ROBÔS NO PC', ('o vigia (hoje: o Argus) · cada robô o seu', 'o mesmo molde para os seis'), 14)
chip(1372, 600, 390, 200, VERDE, '▦ A PLACA (4060 Ti · 8 GB)', ('a voz nova de cada robô (o Qwen · a régua)', 'o gesto (as cenas · a boca certa)', 'a escola: as matérias de SOM', 'a voz nova: SÓ aqui (dono 12/12 09:11)', 'na nuvem: o banco das falas gravadas'), 15, fundo='#0b1a10', pinos=True)
chip(1372, 1070, 390, 110, CIANO, '⚙ OS OLHOS (Claude Code)', ('na NUVEM (GitHub) e no PC: o mesmo olho', 'pega da caixa · paga: plano → créditos', 'uma pasta e um ramo de cada pedido'), 14, fundo='url(#argus)')

# ---------- A ESTRUTURA ÚNICA DO CÉREBRO · o caminho de uma frase (dono 13/12 15:39: "deixar tudo numa única estrutura e juntar funções
# repetidas, isso vai ser útil não apenas para o Argus, mas para todos os robôs"). Cinco peças, cada uma num lugar só; linha cheia = existe ----------
regiao(20, 1280, W - 40, 520, 'A ESTRUTURA ÚNICA DO CÉREBRO · O CAMINHO DE UMA FRASE · PARA TODOS OS ROBÔS (13/12)')
FA, FB, FC, FD = 1336, 1446, 1556, 1666   # as quatro linhas da faixa; cada chip 190 × 64
CW, CH = 190, 64
def cx(c): return 300 + c * 240           # a coluna c (0–5)
trilha(f'M{cx(0) + CW} {FA + 32} H{cx(1)}', VERDE)                                  # a fala → o ouvido
trilha(f'M{cx(1) + 95} {FA + CH} V{FB}', OURO, tracejado=True)                       # o ouvido → o leitor (a voz pausada)
trilha(f'M{cx(0) + CW} {FB + 32} H{cx(1)}', OURO)                                    # o texto → o leitor
trilha(f'M{cx(1) + CW} {FB + 32} H{cx(2)}', OURO)                                    # o leitor → a memória
trilha(f'M{cx(2) + CW} {FB + 32} H{cx(3)}', ROXO)                                    # a memória não sabe → a escada
trilha(f'M{cx(3) + CW} {FB + 32} H{cx(4)}', OURO)                                    # a escada → o motor
trilha(f'M{cx(4) + 95} {FB + CH} V{FC}', OURO)                                       # o motor ↔ a consulta e a conferência
trilha(f'M{cx(4) + 40} {FB} V{FB - 20} H{cx(3) + 95} V{FA + CH}', OURO)               # o motor → a junção
trilha(f'M{cx(2) + 95} {FB} V{FA + 32} H{cx(3)}', ROXO)                              # a memória sabe → a junção (sem motor)
rotulo(cx(2) + 170, FA + 24, 'sabe: sem motor', '#e2c3ff', 'middle', 11.5)
trilha(f'M{cx(3) + CW} {FA + 32} H{cx(4)}', ROXO)                                    # a junção → a resposta
trilha(f'M{cx(4) + CW} {FA + 32} H{cx(5)}', VERDE, tracejado=True)                   # a resposta → a voz (pausada)
trilha(f'M{cx(4) + CW} {FB + 32} H{cx(5)}', CIANO)                                   # a ordem → as mãos
trilha(f'M{cx(1) + 60} {FB + CH} V{FC + 32} H{cx(0) + CW}', CINZA, tracejado=True)   # o leitor → para aqui (spam)
trilha(f'M{cx(2) + 95} {FB + CH} V{FC}', OURO)                                       # a memória consulta os dados da loja
trilha(f'M{cx(3) + 95} {FB + CH} V{FC}', CINZA)                                      # a escada ↔ o funcionamento (cotas, saúde)
trilha(f'M{cx(0) + CW} {FD + 32} H{cx(1)}', OURO)                                    # o dono julga → a escola
trilha(f'M{cx(2)} {FD + 32} H{cx(1) + CW}', ROXO)                                    # os casos → a escola
trilha(f'M{cx(4) + 95} {FC + CH} V{FD + 32} H{cx(2) + CW}', ROXO)                    # o que foi respondido e conferido vira caso
trilha(f'M{cx(1) + 130} {FD} V{FB + CH}', ROXO, tracejado=True)                      # a escola ensina o leitor (o treinado: a ligar)
trilha(f'M{cx(1) + 160} {FD} V{FD - 14} H{cx(3) + 150} V{FB + CH}', ROXO, tracejado=True)   # a escola ensina a escada (a escola da escada)
trilha(f'M{cx(1) + 95} {FD + CH} V{FD + CH + 18} H{cx(0) - 26} V{FA - 16} H{cx(1) + 95} V{FA}', ROXO)   # a escola ensina o ouvido (existe)
chip(cx(0), FA, CW, CH, CINZA, 'A FALA (o som)', ('pelo microfone',), 13, glow=False)
chip(cx(1), FA, CW, CH, VERDE, 'O OUVIDO', ('o som vira texto e sentimento',), 13)
chip(cx(0), FB, CW, CH, CINZA, 'O TEXTO DIGITADO', ('o chat único · o site',), 13, glow=False)
chip(cx(1), FB, CW, CH, OURO, '1 · O LEITOR', ('a ÚNICA porta de ler a frase',), 13)
chip(cx(2), FB, CW, CH, ROXO, '2 · A MEMÓRIA', ('UM caderno · tem a resposta?',), 13)
chip(cx(3), FB, CW, CH, OURO, '3 · A ESCADA', ('o ÚNICO que escolhe o motor',), 13)
chip(cx(4), FB, CW, CH, CINZA, 'OS MOTORES', ('plano → créditos · o Groq',), 13, glow=False)
chip(cx(5), FB, CW, CH, CIANO, 'AS MÃOS DO ROBÔ', ('pelo mapa vivo · sem IA',), 13)
chip(cx(3), FA, CW, CH, ROXO, 'A JUNÇÃO (do leitor)', ('um tratamento · a ordem',), 13)
chip(cx(4), FA, CW, CH, CINZA, 'A RESPOSTA', ('a fala do robô',), 13, glow=False)
chip(cx(5), FA, CW, CH, VERDE, 'A VOZ', ('pausada',), 13, tracejado=True)
chip(cx(0), FC, CW, CH, CINZA, 'SEM SENTIDO · SPAM', ('para aqui · a fazer',), 13, tracejado=True)
chip(cx(2), FC, CW, CH, OURO, 'OS DADOS DA LOJA', ('a única fonte de FATO',), 13)
chip(cx(3), FC, CW, CH, CINZA, 'O FUNCIONAMENTO', ('cotas · saúde · fora do caderno',), 12)
chip(cx(4), FC, CW, CH, OURO, '4 · CONSULTA · CONFERÊNCIA', ('a fonte: antes e depois',), 12)
chip(cx(0), FD, CW, CH, OURO, '◉ O DONO JULGA', ('bom · ruim · aprova',), 13)
chip(cx(1), FD, CW, CH, ROXO, '5 · A ESCOLA', ('ensina TODOS · um placar',), 13)
chip(cx(2), FD, CW, CH, ROXO, 'OS CASOS', ('cada frase vivida · colheita',), 13)
a('<rect x="40" y="1318" width="216" height="462" rx="10" fill="#0a1016" stroke="#2a3a4c"/>')
silk(54, 1340, 'UMA ESTRUTURA SÓ')
for i, l in enumerate(('as mesmas cinco peças para', 'os seis robôs: o que muda', 'é o OFÍCIO (a etiqueta)', 'e o que cada um pode.', '',
                       'CINCO REGRAS', 'só o leitor lê a frase', 'só a escada chama motor', 'só a consulta acha a fonte', 'só a memória guarda', 'só a escola ensina', '',
                       'MELHORAR = ENSINAR', 'depois de juntar, o cérebro', 'melhora na escola, não no', 'código.')):
    a(f'<text x="54" y="{1364 + i * 21}" class="{"silk" if l.isupper() and l else "t"}" font-size="12.5">{esc(l)}</text>')
silk(cx(4) + 126, FC + 84, 'O QUE JUNTA (o estudo de 13/12)')
for i, l in enumerate(('a régua espalhada em 5 lugares → o leitor',
                       '5 jeitos de limpar a frase → o do leitor',
                       '3 placares → o da escola · o caderno morto sai',
                       'a conversa em dobro → uma · os livros → uma cópia',
                       'a saúde e as subidas → o funcionamento',
                       'o leitor treinado (66%) liga ao passar na escola')):
    a(f'<text x="{cx(4) + 126}" y="{FC + 108 + i * 20}" class="t" font-size="12.5">{esc(l)}</text>')

# ---------- A ESCADA POR DENTRO (o fluxograma confirmado pelo dono 13/12 14:16, work/esbocos/escada-inteligente/fluxo-2-proposta; posto no
# circuito 13/12 15:44: "assim você tem uma visão clara de como fica no final"). A peça 3 da estrutura: a parte 2 feita; a 3 e a 4, a fazer ----------
regiao(20, 1830, W - 40, 520, 'A ESCADA POR DENTRO · A PEÇA 3 · UM CIRCUITO SÓ PARA TODOS OS ROBÔS (o fluxograma da escada, 13/12 15:49)')
# o mesmo fluxograma de work/esbocos/escada-inteligente/fluxo-2-proposta (atualizado 13/12 15:49): CADA caixa e CADA seta dele está aqui
trilha('M520 1900 H550', CINZA)                                               # a mensagem → o leitor
trilha('M750 1900 H780', OURO)                                                # o leitor → a memória
trilha('M1000 1900 H1040', VERDE); rotulo(1020, 1892, 'sim', '#b9f3c6', 'middle', 11.5)
trilha('M890 1930 V1960', ROXO); rotulo(902, 1950, 'não', '#e2c3ff', 'start', 11.5)
trilha('M700 2032 V2050 H420 V2070', OURO); trilha('M950 2032 V2070', ROXO); trilha('M1200 2032 V2050 H1240 V2070', CIANO)
trilha('M540 2110 H570', CINZA, tracejado=True)                               # a conversa sem certeza → sobe
trilha('M790 2104 H820', CINZA, tracejado=True); trilha('M820 2124 H790', CINZA, tracejado=True)   # sobe ↔ a pergunta difícil (de degrau em degrau)
trilha('M950 2150 V2180', OURO); trilha('M1240 2150 V2180', OURO)            # o Claude e o Argus pagam pela hierarquia
trilha('M420 2150 V2180', VERDE)                                              # o Groq responde
trilha('M820 2205 H540', VERDE); via(680, 2205, VERDE)                        # a hierarquia → responde / faz
trilha('M680 2142 V2298 H540', ROXO, tracejado=True)                          # o que subiu vira caso → a escola
trilha('M420 2240 V2270', ROXO, tracejado=True)                               # o que foi respondido → a escola
trilha('M1095 2240 V2270', CINZA, tracejado=True)                             # motor fora → o seguinte do trilho
trilha('M1200 2298 H1230', CINZA, tracejado=True)
chip(300, 1870, 220, 60, CINZA, 'A MENSAGEM', ('a qualquer robô · dono ou cliente',), 13, glow=False)
chip(550, 1870, 200, 60, OURO, 'O LEITOR', ('lê a frase',), 13)
chip(780, 1870, 220, 60, ROXO, 'A MEMÓRIA', ('tem resposta pronta?',), 13)
chip(1040, 1870, 200, 60, VERDE, 'RESPONDE', ('grátis · sem motor',), 13)
chip(600, 1960, 700, 72, OURO, 'A ESCADA DECIDE ANTES DE GASTAR (parte 2 · feita)', ('lê: quem pede (o robô) · para quem (o dono ou o cliente) · o peso · o tipo',), 14)
chip(300, 2070, 240, 80, OURO, 'CONVERSA SIMPLES', ('→ o Groq', 'bom dia · dúvida rápida'), 13)
chip(570, 2078, 220, 64, CINZA, 'SEM CERTEZA → SOBE', ('um degrau · vira caso',), 12, tracejado=True)
chip(820, 2070, 260, 80, ROXO, 'PERGUNTA DIFÍCIL', ('→ o Claude: Haiku · Sonnet · Opus', 'cliente: no máximo o Haiku'), 13)
chip(1110, 2070, 260, 80, CIANO, 'ORDEM DE FAZER', ('→ a sessão do Argus + os olhos', 'só do dono · mexe, testa, Teste'), 13, fundo='url(#argus)')
chip(820, 2180, 550, 60, OURO, 'UMA HIERARQUIA PARA TODOS', ('1º o plano da semana → 2º os créditos do mês → a reserva só em emergência',), 13)
chip(300, 2180, 240, 60, VERDE, 'RESPONDE · FAZ', ('o andamento no chat',), 13)
chip(300, 2270, 240, 60, ROXO, 'A ESCOLA DA ESCADA', ('parte 4 · na escola única · a fazer',), 12, tracejado=True)
chip(990, 2270, 210, 56, CINZA, 'MOTOR FORA', ('o seguinte · todos fora →',), 12, tracejado=True)
chip(1230, 2270, 530, 60, ROXO, 'NENHUM MOTOR (parte 3 · a fazer)', ('volta à memória · app: o robô avisa o dono · site: a Lulinet encaminha ao dono',), 12, tracejado=True)
a('<rect x="40" y="1868" width="216" height="462" rx="10" fill="#0a1016" stroke="#2a3a4c"/>')
silk(54, 1890, 'AS PARTES DA ESCADA')
for i, l in enumerate(('2 · decide antes: feita', '3 · sem motor: as regras', 'de cada robô · a fazer', '4 · a escola da escada:', 'a fazer (o leitor lê,', 'a escola ensina)', '',
                       'UMA HIERARQUIA', '1º o plano da semana', '2º os créditos do mês', '3º a reserva: emergência,', 'com o sim do dono', '',
                       'O GROQ', 'a cota dos clientes:', 'o estudo nunca usa', 'o cliente: até o Haiku')):
    a(f'<text x="54" y="{1914 + i * 21}" class="{"silk" if l.isupper() and l else "t"}" font-size="12.5">{esc(l)}</text>')

a(f'<rect x="20" y="2370" width="{W - 40}" height="78" rx="10" fill="#0a1016" stroke="#1f2a37"/>')
a('<text x="40" y="2394" class="t" font-size="13"><tspan fill="#d4a843" font-weight="700">1–4</tspan> o pedido entra na caixa · o olho (PC ou nuvem) pega · devolve no ramo · o olho confere e junta no main · '
  '<tspan fill="#c76bff" font-weight="700">A · B</tspan> o ciclo: os olhos leem a memória e devolvem o que aprenderam</text>')
a('<text x="40" y="2414" class="t" font-size="13"><tspan fill="#c76bff" font-weight="700">roxo</tspan> a Stella · <tspan fill="#3fd0e6" font-weight="700">azul</tspan> o Argus e os olhos · '
  '<tspan fill="#f0a5c0" font-weight="700">rosa</tspan> os robôs e a central · <tspan fill="#d4a843" font-weight="700">ouro</tspan> o cérebro, o dono e a loja · <tspan fill="#5fdc7a" font-weight="700">verde</tspan> a placa, a batida e o laboratório</text>')
a('<text x="40" y="2434" class="t" font-size="13">linha cheia = funciona hoje · tracejada = aprovado, a fazer · fontes: COMO-SAO-OS-ROBOS, APP-MAPA §3, lugar.py, ponte_stella.py, escada.py, casa-stella, PROPOSTAS-DO-DONO-11-12, o estudo da memória e do cérebro, a escada (fluxo-2) · 13/12 15:51</text>')

SVG = f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<defs>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#0e1620" stroke-width="1"/></pattern>
  <radialGradient id="bg" cx="45%" cy="45%" r="80%"><stop offset="0" stop-color="#0b1a1c"/><stop offset="1" stop-color="#05080c"/></radialGradient>
  <linearGradient id="chip" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b232e"/><stop offset="1" stop-color="#0d1218"/></linearGradient>
  <linearGradient id="core" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a1f3d"/><stop offset="1" stop-color="#120d1d"/></linearGradient>
  <linearGradient id="argus" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#132a33"/><stop offset="1" stop-color="#0a161b"/></linearGradient>
  <filter id="glow" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="glow2" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  {''.join(f'<marker id="{i}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (('ag', OURO), ('ac', CIANO), ('am', ROXO), ('ap', ROSA), ('av', VERDE), ('ax', CINZA)))}
</defs>
{chr(10).join(O)}
</svg>'''
PAGINA = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>O circuito da Stella</title><style>
html,body{{margin:0;background:#05080c}} svg{{display:block;width:{W}px;height:{H}px;font-family:"Segoe UI",Roboto,Arial,sans-serif}}
.silk{{fill:#7f8ea3;font-size:12px;letter-spacing:2px;font-weight:600}} .h{{fill:#f4f1e8;font-weight:700}} .t{{fill:#c9d3e0;font-size:14px}}
.s{{fill:#8fa0b6;font-size:12px}} .lbl{{font-weight:600}}
.num{{font-size:13px;font-weight:800;fill:#05080c;text-anchor:middle;dominant-baseline:central}}
</style></head><body>{SVG}</body></html>'''
open(os.path.join(AQUI, 'circuito.html'), 'w', encoding='utf-8').write(PAGINA)
if '--png' in sys.argv:
    import subprocess
    subprocess.run(['node', '-e', "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d},deviceScaleFactor:2});await p.goto('file://%s');await p.waitForTimeout(300);await p.screenshot({path:'%s'});await b.close();})()" % (W, H, os.path.join(AQUI, 'circuito.html'), os.path.join(AQUI, 'circuito.png'))], check=True)
print('ok')
