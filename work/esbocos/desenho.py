# O LÁPIS DOS FLUXOGRAMAS DA STELLA, um lugar só (19/12: o da memória e o da bibliotecária desenham por aqui): as cores, a caixa, a seta e
# a gravação (o .html e, pedido, o .png). Quem desenha: from desenho import * · enche S com caixa()/seta() · grava(pasta, nome, título, W, H, png).
import os, html, subprocess
S = []; esc = html.escape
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
CSS = '''svg{background:#05080c;font-family:"Segoe UI",Roboto,Arial,sans-serif}.t{fill:#e8e4d8;font-size:14.5px}.b{font-weight:700;font-size:15.5px;fill:#fff}
.h{fill:#fff;font-size:30px;font-weight:800;letter-spacing:2px}.f{fill:#9fb0c6;font-size:14px;font-weight:700;letter-spacing:2.5px}.r{fill:#cbd3de;font-size:13px}'''
def grava(pasta, nome, titulo, W, H, png=False):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><style>{CSS}</style><defs><marker id="s" viewBox="0 0 10 10" refX="9" refY="5" '
           f'markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#aab6c6"/></marker></defs>' + ''.join(S) + '</svg>')
    arq = os.path.join(pasta, nome + '.html')
    open(arq, 'w', encoding='utf-8').write('<!doctype html><meta charset="utf-8"><title>%s</title><body style="margin:0;background:#05080c">' % titulo + svg)
    print('ok', W, H)
    if png: subprocess.run(['node', '-e', "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d},deviceScaleFactor:2});await p.goto('file://%s');await p.screenshot({path:'%s'});await b.close()})()" % (W, H, arq, os.path.join(pasta, nome + '.png'))], check=True)
