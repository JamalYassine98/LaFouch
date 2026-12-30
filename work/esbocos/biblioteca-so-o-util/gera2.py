#!/usr/bin/env python3
"""O LIVRO ABERTO (30/12/2026): o app com a mudança (mudanca.patch), com os livros que o PC conta (aula_ao_vivo.livros/livro).
uso: python3 gera2.py <pasta www do app com a mudança>"""
import sys, os, json, subprocess, time, socket
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); sys.path[:0] = [os.path.join(R, 'work/kit'), os.path.join(R, 'work/stella/escola'), os.path.join(R, 'work/stella')]
import sim, aula_ao_vivo as A
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); WWW = sys.argv[1]; PORTA = 8832
L = A.livros(); M = []; P = {}
for i, t, m, f in L: F = A.livro(f); M.append({'id': i, 't': t[:80], 'm': A.diz_a_materia(m).split('\n')[0].strip()[:40], 'c': A.caderno_de(m), 'estado': 'livro', 'de': 'professor', 'n': len(F)}); P['aula-' + i] = [{'regras': F}]
E_ = A.estantes(M); DELA = {'Voz e ouvido': 662, 'Desenhos': 26, 'Diário': 267}
if socket.socket().connect_ex(('127.0.0.1', PORTA)): subprocess.Popen(['python3', '-m', 'http.server', str(PORTA)], cwd=WWW, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True); time.sleep(1)
def foto(pg, js, saida, alto=844):
    pg.evaluate(js); pg.wait_for_timeout(900); pg.set_viewport_size({'width': 390, 'height': alto}); pg.wait_for_timeout(300); pg.screenshot(path=saida); pg.set_viewport_size({'width': 390, 'height': 844})
with sync_playwright() as pw:
    b = sim.navegador(pw, 'android'); c = sim.contexto(b, 390, 844, toque=True, dpr=2, lingua='pt-BR', escuro=True, movimento=False, sem_trabalhador=True); c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); pg.goto('http://localhost:%d/index.html#test' % PORTA); pg.wait_for_function('window.__LF', timeout=15000); pg.wait_for_timeout(1200)
    pg.evaluate("""a => { var S = window.__LF.S; S.stella = { pc: null, estudo: null, material: { aulas: a[0], frases: {}, estantes: a[1] }, pags: a[2],
        indice: Object.keys(a[3]).map(function (c, i) { return { id: 'l-' + i, c: c, t: c, d: '', n: a[3][c] }; }) }; window.__LF.setView('central'); }""", [M, E_, P, DELA])
    foto(pg, "window.__LF.setView('stbib')", '/tmp/l1.png', 1500)
    foto(pg, "(function(){ var S = window.__LF.S; S.stella.cad = 'O que fazer'; window.__LF.setView('stcad'); })()", '/tmp/l2.png', 1500)
    foto(pg, "(function(){ var S = window.__LF.S; S.stella.aula = 'livro-situacao-06'; window.__LF.setView('staula'); })()", '/tmp/l3.png', 1500)
    foto(pg, "(function(){ var S = window.__LF.S; S.stella.cad = 'Conhecer a Bíblia'; window.__LF.setView('stcad'); })()", '/tmp/l4.png', 1500)
    b.close()
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
I = [Image.open('/tmp/l%d.png' % k) for k in (1, 2, 3, 4)]; p, top = 28, 84; B = Image.new('RGB', (sum(i.width for i in I) + p * 5, max(i.height for i in I) + top + p), '#1d2330'); d = ImageDraw.Draw(B); x = p
for i, t in zip(I, ('1 · a Biblioteca', '2 · toca em "O que fazer"', '3 · o livro aberto', '4 · um caderno da Elia')): d.text((x, 28), t, font=F(30), fill='#f1dfae'); B.paste(i, (x, top)); x += i.width + p
B.save(os.path.join(AQUI, '2-o-livro-aberto.jpg'), quality=86); print('ok', B.size)
