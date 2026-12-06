# ARGUS · prova: (1) o voltar de uma tela é o "‹" OU o botão com o nome da própria tela (o sino nas Notificações — porta da v655,
# 06/12) e não se confere voltando de novo; (2) o exame ESPERA PELA TELA, não pelo relógio: o título que chega 1,8 s depois do voltar
# (máquina carregada: a Stella na porta da v655) é lido; uma tela que nunca para (animação) não prende o exame mais de ~4 s.
import os, sys, time
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import toques
from playwright.sync_api import sync_playwright
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
ok('"‹ Stella" é voltar', toques.e_voltar('‹ Stella', 'Sala do Argus'))
ok('o sino "Notificações" na tela Notificações é o voltar dela', toques.e_voltar('Notificações', 'Notificações'))
ok('o sino "Notificações" em outra tela NÃO é voltar', not toques.e_voltar('Notificações', 'Início'))
ok('botão sem nome não vira voltar numa tela sem título', not toques.e_voltar('', ''))
BASE_JS = open(os.path.join(A, 'motor', 'js', 'base.js'), encoding='utf-8').read()
PAG = '<!doctype html><html><body><div id=t></div><div id=g></div><script>window.__LF={S:{view:"mesa"}};setTimeout(()=>{document.getElementById("t").innerHTML="<h1>Stella</h1>"},1800);setInterval(()=>{document.getElementById("g").textContent=Math.random()},16)</script></body></html>'
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_content(PAG); pg.add_script_tag(content=BASE_JS)
    tem = pg.evaluate("()=>!!(window.__argus&&window.__argus.titulo)")
    if tem:
        t = toques.titulo(pg, 'Stella [mesa]'); ok('o título que chega depois de 1,8 s é lido', t == 'Stella [mesa]', repr(t))
    else: ok('base.js carregou o __argus.titulo', False)
    t0 = time.time(); toques.quieta_antes(pg); toques.quieta(pg); dt = time.time() - t0
    ok('tela que nunca para não prende o exame (≤ 5 s)', dt <= 5, '%.1f s' % dt)
    b.close()
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
