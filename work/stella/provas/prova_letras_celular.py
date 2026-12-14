# PROVA: o aparelho do Argus desenha com as LETRAS DO CELULAR do dono (APP 06/12 23:24: no PC ele usava a letra do Windows e a tela
# ficava "diferente da sua") — o app pede 'Segoe UI'/'Inter'/Georgia e o aparelho entrega Roboto/serifa do Android, em qualquer PC.
import os, sys, tempfile, http.server, threading, functools
R = str(next(p for p in __import__('pathlib').Path(__file__).resolve().parents if (p / 'casa.py').is_file())); sys.path[:0] = [os.path.join(R, 'robos/argus/maos'), os.path.join(os.path.dirname(R), 'kit')]
import aparelho
from playwright.sync_api import sync_playwright
ok = 0; tot = 0
def v(c, n):
    global ok, tot; tot += 1; ok += bool(c); print(('ok  ' if c else 'FALHA ') + n)
W = tempfile.mkdtemp()
open(os.path.join(W, 'p.html'), 'w').write('<body style="font:15px \'Segoe UI\',system-ui,sans-serif"><p id=a>Vendido hoje · 3 vendas</p>'
    '<b id=b>Resultados</b><i id=c>itálico</i><h1 id=d style="font-family:Georgia,serif">LaFouch</h1><p id=e style="font:12px Inter,system-ui">Inter</p></body>')
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=W)); threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as pw:
    A = aparelho.Aparelho(pw); pg = A.pg
    pg.goto('http://lafouch-teste:%d/p.html' % srv.server_address[1]); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500)
    cdp = A.ctx.new_cdp_session(pg); doc = cdp.send('DOM.getDocument')
    def fonte(sel):
        n = cdp.send('DOM.querySelector', {'nodeId': doc['root']['nodeId'], 'selector': sel})['nodeId']
        return ','.join(f['familyName'] for f in cdp.send('CSS.getPlatformFontsForNode', {'nodeId': n})['fonts'])
    cdp.send('DOM.enable'); cdp.send('CSS.enable')
    v('Roboto' in fonte('#a'), "'Segoe UI' do app → Roboto, a letra do Android (%s)" % fonte('#a'))
    v('Roboto' in fonte('#b'), 'negrito também na Roboto (%s)' % fonte('#b'))
    v('Roboto' in fonte('#c'), 'itálico na Roboto itálica (%s)' % fonte('#c'))
    v('Noto Serif' in fonte('#d'), 'Georgia (a letra do título) → a Noto Serif, a serifa do Android do dono (%s)' % fonte('#d'))
    v('Roboto' in fonte('#e'), 'Inter → Roboto, como no Android (%s)' % fonte('#e'))
    A.ctx.close()
    if A.b: A.b.close()
srv.shutdown(); print('RESULTADO: %d/%d' % (ok, tot)); sys.exit(ok != tot)
