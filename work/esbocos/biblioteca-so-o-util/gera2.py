#!/usr/bin/env python3
"""O LIVRO ABERTO COMO CADERNO (30/12/2026, dono 08:44: "não era mais fácil reaproveitar o esboço dos cadernos?"): o app com a mudança (mudanca.patch) e os livros
como o PC os conta (aula_ao_vivo.livros/livro: cada livro é uma parte 'b-…' do caderno dele).   uso: python3 gera2.py <pasta www do app com a mudança>"""
import sys, os, subprocess, time, socket
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); sys.path[:0] = [os.path.join(R, 'work/kit'), os.path.join(R, 'work/stella/escola'), os.path.join(R, 'work/stella')]
import sim, aula_ao_vivo as A
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
AQUI = os.path.dirname(os.path.abspath(__file__)); WWW = sys.argv[1]; PORTA = 8833
I, P = [], {}
for i, t, m, f in (x for x in A.livros() if x[2] != 'artes'): pg = A.livro(f); I.append({'id': i, 'c': A.caderno_de(m), 't': t[:1].upper() + t[1:80], 'd': 'para ler', 'n': len(pg)}); P[i] = pg
for k, (c, n) in enumerate((('Voz e ouvido', 662), ('Diário', 267))): I.append({'id': 'l-2026123008%04d' % k, 'c': c, 't': c, 'd': '', 'n': n})   # o que é dela: contado no PC em 30/12
if socket.socket().connect_ex(('127.0.0.1', PORTA)): subprocess.Popen(['python3', '-m', 'http.server', str(PORTA)], cwd=WWW, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True); time.sleep(1)
def foto(pg, js, saida, alto=1100):
    pg.evaluate(js); pg.wait_for_timeout(1100); pg.set_viewport_size({'width': 390, 'height': alto}); pg.wait_for_timeout(400); pg.screenshot(path=saida); pg.set_viewport_size({'width': 390, 'height': 844})
abre = lambda c: "(function(){ var S = window.__LF.S; S.stella.cad = %r; var el = document.getElementById('v-stcad'); if (el) el.innerHTML = ''; window.__LF.setView('stbib'); window.__LF.setView('stcad'); })()" % c
with sync_playwright() as pw:
    b = sim.navegador(pw, 'android'); c = sim.contexto(b, 390, 844, toque=True, dpr=2, lingua='pt-BR', escuro=True, movimento=False, sem_trabalhador=True); c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); pg.goto('http://localhost:%d/index.html#test' % PORTA); pg.wait_for_function('window.__LF', timeout=15000); pg.wait_for_timeout(1200)
    pg.evaluate("a => { var S = window.__LF.S; S.stella = { pc: null, estudo: null, material: { aulas: [], frases: {}, estantes: a[0] }, indice: a[1], pags: a[2] }; window.__LF.setView('central'); }", [[dict(e, c=[c for c in e['c'] if c not in ('Artes', 'Desenhos')]) for e in A.estantes()], I, P])
    foto(pg, "window.__LF.setView('stbib')", '/tmp/c1.png')
    foto(pg, abre('O que fazer'), '/tmp/c2.png')
    pg.click('[data-act="cdVira"][data-id="1"]'); foto(pg, "0", '/tmp/c3.png')
    foto(pg, abre('Conhecer a Bíblia'), '/tmp/c4.png'); pg.click('[data-act="cdIr"]'); foto(pg, "0", '/tmp/c5.png')
    b.close()
F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
J = [Image.open('/tmp/c%d.png' % k) for k in (1, 2, 3, 4, 5)]; p, top = 28, 84; B = Image.new('RGB', (sum(i.width for i in J) + p * 6, max(i.height for i in J) + top + p), '#1d2330'); d = ImageDraw.Draw(B); x = p
for i, t in zip(J, ('1 · a Biblioteca', '2 · toca em "O que fazer"', '3 · vira a página', '4 · um caderno da Elia', '5 · as lições dele')): d.text((x, 28), t, font=F(30), fill='#f1dfae'); B.paste(i, (x, top)); x += i.width + p
B.save(os.path.join(AQUI, '2-o-livro-aberto.jpg'), quality=86); print('ok', B.size)
