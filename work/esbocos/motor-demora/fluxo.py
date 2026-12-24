# A DEMORA DO MOTOR (dono 24/12 13:17 "ela quando precisa subir o motor demora demais, temos que analisar isso também" · 15:11 "sim" aos dois fluxogramas).
# As peças são as do CIRCUITO (sessoes-potenciadas/circuito_gera.py, a caixa A CABEÇA por dentro). Os números: central/ponte.log de 24/12 (11 conversas que subiram).
import os, sys, textwrap, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'sessoes-potenciadas'))
import circuito_gera as C
VERM = '#f06262'; W = 480


def faz(nome, titulo, sub, cor, P, fim):
    O = C.O; O.clear(); y = 128; X, LW = 58, 404; ys = []
    for i, p in enumerate(P):
        c, tam = p.get('cor', C.ROXO), 34; T = textwrap.wrap(p['t'], 46); h = 46 + 20 * len(T) + (26 if p.get('selo') else 0)
        p.update(y=y, h=h, T=T, c=c); ys.append(y + 24); y += h + 20
    C.trilha(f'M28 {ys[0]} V{ys[-1]}', C.ROXO, seta=False, larg=3)
    for i, p in enumerate(P):
        yy, c = p['y'], p['c']; C.trilha(f'M40 {ys[i]} H{X - 3}', c, seta=c != VERM); C.chip(X, yy, LW, p['h'], c, '', dentro='')
        C.a(f'<text x="{X + 14}" y="{yy + 27}" class="h" font-size="17">{C.esc(p["n"])}</text>')
        if p.get('s'): C.a(f'<text x="{X + LW - 14}" y="{yy + 27}" text-anchor="end" font-size="17" font-weight="800" fill="{c}">{C.esc(p["s"])}</text>')
        for j, l in enumerate(p['T']): C.a(f'<text x="{X + 14}" y="{yy + 50 + j * 20}" font-size="15" fill="#c9d3e0">{C.esc(l)}</text>')
        if p.get('selo'): C.a(f'<text x="{X + 14}" y="{yy + p["h"] - 13}" font-size="14" font-weight="700" fill="{c}">{C.esc(p["selo"])}</text>')
        C.num(28, ys[i], i + 1, c)
    y += 8; C.a(f'<rect x="18" y="{y}" width="{W - 36}" height="{34 + 27 * len(fim)}" rx="10" fill="#0a1016" stroke="{cor}" stroke-width="2"/>')
    for j, (a, b) in enumerate(fim):
        C.a(f'<text x="34" y="{y + 34 + 27 * j}" font-size="15.5" fill="#f4f1e8">{C.esc(a)}</text><text x="{W - 34}" y="{y + 34 + 27 * j}" text-anchor="end" font-size="16.5" font-weight="800" fill="{cor}">{C.esc(b)}</text>')
    H = y + 34 + 27 * len(fim) + 20
    svg = (f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">' + C.SVG[C.SVG.index('<defs>'):C.SVG.index('</defs>') + 7] +
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#grid)"/><text x="20" y="40" font-size="25" font-weight="800" fill="{cor}">{C.esc(titulo)}</text>' +
           ''.join(f'<text x="20" y="{68 + 20 * j}" font-size="15" fill="#8fa0b6">{C.esc(l)}</text>' for j, l in enumerate(sub)) + ''.join(O) + '</svg>')
    css = C.PAGINA[C.PAGINA.index('<style>'):C.PAGINA.index('</style>') + 8]; h = os.path.join(AQUI, nome + '.html')
    open(h, 'w', encoding='utf-8').write('<!DOCTYPE html><meta charset="utf-8">' + css + '<style>body>svg{min-width:0!important;width:%dpx!important}</style>' % W + svg)
    subprocess.run(['node', '-e', "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d},deviceScaleFactor:2.5});await p.goto('file://%s');await p.waitForTimeout(300);await p.screenshot({path:'%s'});await b.close();})()" % (W, H, h, os.path.join(AQUI, nome + '.png'))], check=True); os.remove(h)


SOBE = dict(n='A memória não sabe', s='~4 s', t='A Stella lê a frase, vê que não tem a resposta e sobe ao motor.')
faz('1-hoje', 'HOJE', ('Quando a Stella precisa do motor', 'Medido em 11 conversas de 24/12'), VERM, [
    SOBE,
    dict(n='Copia o projeto inteiro', s='~16 s', cor=VERM, t='A cada fala, o PC apaga a pasta de trabalho e copia tudo outra vez: 14 mil arquivos, 2,9 GB.', selo='✗ ela ainda nem começou a pensar'),
    dict(n='A bateria decide', cor=VERM, t='Continuar a conversa ou nascer outra? Ela conta os trabalhos grandes e o próprio nascer como se toda fala fosse assim, e manda nascer à toa.', selo='✗ previu 73 passos; o normal é de 1 a 4'),
    dict(n='Se nasce outra', s='~80 s a mais', cor=VERM, t='Ela nasce com a ordem de procurar na memória antes de responder, até em conversa simples: 16 a 56 passos.', selo='✗ uma correção de frase virou obra: 16 min'),
    dict(n='Ela pensa e responde', s='8 a 21 s', t='A parte que é pensar de verdade. A resposta volta ao chat.'),
], [('Conversa que continua', '25 a 38 s'), ('Quando nasce outra', 'cerca de 2 min'), ('O pior caso de hoje', '16 min')])
# 24/12 15:17 — o dono: "concordo com o 1 e 2": o 3º conserto (nascer leve) ficou de fora, porque muda a instrução dela, e o motor de hoje "está perfeito em termos de funcionalidade".
faz('2-proposta', 'APROVADO', ('Só o 1 e o 2 (24/12 15:17).', 'O jeito de ela pensar não muda.'), C.VERDE, [
    SOBE,
    dict(n='A pasta já está pronta', s='~1 s', cor=C.VERDE, t='A pasta fica montada. A cada fala troca só o que mudou e limpa o que sobrou.', selo='✓ conserto 1'),
    dict(n='A bateria conta certo', cor=C.VERDE, t='Olha quantos passos uma fala comum gasta, sem contar o nascer. Nasce outra só depois de 1 hora parada ou quando a conversa pesar.', selo='✓ conserto 2: não nasce mais à toa'),
    dict(n='Se nasce outra', s='~80 s a mais', t='Igual a hoje: ela procura na memória o que o senhor já decidiu, e só então responde.'),
    dict(n='Ela pensa e responde', s='8 a 21 s', t='Igual a hoje: aqui eu não mexo.'),
], [('Conversa que continua', '~10 a 25 s'), ('Depois de 1 h parada', '~1 min e meio'), ('São estimativas:', 'medir no PC')])
