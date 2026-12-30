"""Prova da correção proposta (injetada só no navegador, nada em www/): o vão dos balões dentro da dobra aberta."""
import os, json
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, 'retratos.py'), encoding='utf-8').read().replace('\nmain()\n', '\n')
exec(src)
CSS = '.cvz .cvAnt[open]::details-content,.cvz .cvCol[open]::details-content{display:flex;flex-direction:column;gap:8px}'
VAOS = """() => [...document.querySelectorAll('#chatUnico details[open]')].map(d => { const k = [...d.children].slice(1).map(e => e.getBoundingClientRect());
 const eu = d.querySelector('.tvB.eu'), h = eu && eu.querySelector('.cvH');
 return { dobra: d.className, vaos: k.slice(1).map((r, i) => Math.round(r.top - k[i].bottom)), horaDentroDoBalao: h ? h.getBoundingClientRect().bottom <= eu.getBoundingClientRect().bottom + .5 : null }; })"""
s, u = serve(os.path.join(RAIZ, 'www'))
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'], env=ENV)
    for w, h in ((390, 844), (360, 740)):
        for nome, L in (('dois', CENAS['3b-dois-aberta'][0]), ('antes', SEM)):
            er = []; c, pg = abre(b, u, w, h, er); mostra(pg, L)
            pg.locator('#chatUnico details>summary').tap(); pg.wait_for_timeout(300)
            a = pg.evaluate(VAOS); pg.add_style_tag(content=CSS); pg.wait_for_timeout(300); d = pg.evaluate(VAOS)
            print(w, nome, 'sem:', a, '| com:', d, er)
            pg.screenshot(path=os.path.join(SAIDA, '6-correcao-%s-%dx%d.jpg' % (nome, w, h)), type='jpeg', quality=88)
            c.close()
    b.close()
s.shutdown()
