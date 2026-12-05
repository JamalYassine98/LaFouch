# ARGUS NOVO · prova da Fase A1 — o MUNDO FIXO (motor/mundo.py), com os 3 erros da v642 PLANTADOS (aprovado 01/12 19:57 e 02/12 00:59):
#  1 REDE · um dado de fora entrou (Android: a cotação de verdade pelo CapacitorHttp) → a rodada não vale; nada de fora no simulador
#  2 VAZAMENTO · a loja da abertura anterior ficou na origem do app (o WebView do APK guardava tudo) → a abertura não vale
#  3 LETRA · a letra grande chegava DEPOIS de o app medir se o texto cabe (lfCabe) → agora ela entra antes; o jeito antigo reprova
# e o mundo normal (app e site, letra 1× e 1,2×) continua abrindo sem queixa.
import os, sys, json, threading, http.server, socketserver, functools, tempfile, subprocess
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import mundo, abrir, loja, aparelhos
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)

# ── 1 · REDE ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
ok('o mundo é só a cópia servida aqui', mundo.dentro('http://localhost:8123/x') and mundo.dentro('http://127.0.0.1:9/y') and not mundo.dentro('https://api.lamoneda.com.py/c'))
REG_FORA = "12-01 10:00 I Capacitor/Plugin: CapacitorCookies: Setting cookie 'sid=1' at: 'https://www.cambioslamoneda.com.py/api/cotiz'\n"
REG_LIMPO = "12-01 10:00 I Capacitor/Plugin: CapacitorCookies: Setting cookie 'lf=1' at: 'http://localhost/index.html'\n"
ok('v642 · 1: a resposta de fora no registro do Android é vista', mundo.fora_no_registro(REG_FORA) == ['www.cambioslamoneda.com.py'], str(mundo.fora_no_registro(REG_FORA)))
ok('o registro só com o app (localhost) é limpo', mundo.fora_no_registro(REG_LIMPO) == [])
q = mundo.confere([True, True, True, 1], fora=mundo.fora_no_registro(REG_FORA))
ok('resposta de fora = a rodada NÃO vale', q and 'internet de fora' in q[0], q[0] if q else 'nada')

# ── 2 · VAZAMENTO ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
with sync_playwright() as pw:
    porta = abrir.porta_hoje()
    f, c, pg = abrir.pagina(pw, aparelhos.DONO, escuro=True)
    d = loja.cenario('cheio')
    pg.goto('http://localhost:%d/version.json' % porta)
    g1 = pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    ok('aparelho novo: a origem do app não tinha nada (só o que o Argus põe)', not mundo.confere([True, True, True, 1], guardado=g1), str(g1))
    pg.goto('http://localhost:%d/version.json?2' % porta)   # a MESMA origem aberta de novo, sem limpar: o WebView do APK da v642
    g2 = pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    q = mundo.confere([True, True, True, 1], guardado=g2)
    ok('v642 · 2: a loja da abertura anterior é vista e a abertura NÃO vale', q and 'não começou limpa' in q[0], q[0][:140] if q else str(g2))
    f.close()
    # o app de verdade abre num mundo fixo (o abre confere sozinho e para se quebrar)
    try: f, pg = abrir.abre(pw, tema='claro'); ok('o app abre num mundo fixo (letra 1×)', not mundo.confere(pg)); f.close()
    except SystemExit as e: ok('o app abre num mundo fixo (letra 1×)', False, str(e))

    # ── 3 · LETRA ───────────────────────────────────────────────────────────────────────────────────────────────────────────────────
    # uma página com o lfCabe do app (a letra desce um degrau por vez até o texto caber) logo que o texto entra, como o app faz
    pasta = tempfile.mkdtemp(prefix='argus_a1_')
    open(os.path.join(pasta, 'index.html'), 'w').write('''<!doctype html><html><head><meta charset="utf-8">
<style>body{margin:0;font-family:sans-serif} #c{width:120px;white-space:nowrap;overflow:hidden}</style></head><body><div id="c"></div>
<script>var c=document.getElementById('c');c.innerHTML='<b style="font-size:16px">Vendido hoje 5</b>';var b=c.firstChild,n=0;
while(c.scrollWidth>c.clientWidth+1&&n<6){n++;b.style.fontSize=(16-n)+'px'}window.__cabe=n;</script></body></html>''')
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    socketserver.ThreadingTCPServer.daemon_threads = True
    srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(Q, directory=pasta)); pt = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    medir = "()=>{const c=document.getElementById('c'),b=c.firstChild;return {degrau:window.__cabe,cabe:c.scrollWidth<=c.clientWidth+1,letra:getComputedStyle(b).fontSize}}"
    def novo(f_):
        f, c, pg = abrir.pagina(pw, aparelhos.DONO, letra=f_); pg.goto('http://localhost:%d/index.html' % pt); pg.wait_for_timeout(600)
        r = pg.evaluate(medir); f.close(); return r
    def antigo(f_):   # o jeito de até 01/12: a letra entrava no fim do <head> e o que o código escrevia crescia DEPOIS, por um vigia
        velho = subprocess.run(['git', '-C', A, 'show', 'backup-2026-12-02-antes-argus-novo:work/stella/robos/argus/motor/js/letra.js'], capture_output=True, text=True).stdout
        velho = '\n'.join(l for l in velho.split('\n') if not l.lstrip().startswith('//')).strip()
        f, c, pg = abrir.pagina(pw, aparelhos.DONO)
        def poe(r):
            resp = r.fetch(); h = resp.text(); k = h.find('</head>')
            r.fulfill(response=resp, body=h[:k] + '<script>(' + velho + ')(' + repr(f_) + ')</script>' + h[k:])
        c.route('http://localhost:%d/index.html' % pt, poe); pg.goto('http://localhost:%d/index.html' % pt); pg.wait_for_timeout(600)
        r = pg.evaluate(medir); f.close(); return r
    r1 = novo(1.0); ok('letra 1×: o texto cabe sem descer', r1['cabe'] and r1['degrau'] == 0, json.dumps(r1))
    r2 = novo(1.2); ok('letra 1,2× (mundo novo): o lfCabe mede a letra crescida e o texto CABE', r2['cabe'] and r2['degrau'] > 0, json.dumps(r2))
    r3 = antigo(1.2); ok('v642 · 3: o jeito antigo reprova (mediu a letra pequena e o texto passou do quadro)', not r3['cabe'], json.dumps(r3))
    srv.shutdown()
    # o site abre num mundo fixo também na letra 1,2× (a página chega crescida, a conferência acha a letra certa)
    sys.path.insert(0, os.path.join(A, 'setor_site')); import lfsite
    try: f, pg = lfsite.abre(pw, letra=1.2); ok('o site abre num mundo fixo na letra 1,2×', not mundo.confere(pg, letra=1.2)); f.close()
    except SystemExit as e: ok('o site abre num mundo fixo na letra 1,2×', False, str(e))
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
