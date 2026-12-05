# ARGUS · prova do "12" do sino (02/12): ao abrir Pendências, o número do sino no PRIMEIRO desenho = o de qualquer redesenho
# seguinte; e o Câmbio continua lendo a cotação ao voltar (o "visto" esquecido ao sair). Hoje (v642) × conserto.
import sys, json
sys.path.insert(0, '/home/claude/lafouch/work/stella/robos/argus/motor'); import esboco, abrir, aparelhos
from playwright.sync_api import sync_playwright
B = "()=>{const b=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/^\\d+$/.test(e.textContent.trim())&&getComputedStyle(e).backgroundColor=='rgb(221, 51, 51)'&&e.getBoundingClientRect().height>0);return b?b.textContent:null}"
H = esboco._monta('/tmp/argus_n12_hoje', '8a8d09740'); P = esboco.prepara('notif-lida-ao-abrir'); esboco.serve(H, 8881); esboco.serve(P, 8882)
res = {}
with sync_playwright() as pw:
    for nome, porta in (('hoje', 8881), ('conserto', 8882)):
        for ap in (aparelhos.DONO, 'PC 1440'):
            f, pg = abrir.abre(pw, ap, tema='escuro', porta=porta)
            pg.evaluate("t=>window.__LF.setView(t)", 'notif'); pg.wait_for_timeout(500); a = pg.evaluate(B)
            pg.evaluate('()=>window.__LF.render()'); pg.wait_for_timeout(300); b = pg.evaluate(B)
            pg.evaluate("t=>window.__LF.setView(t)", 'fx'); pg.wait_for_timeout(400); v1 = pg.evaluate('()=>__LF.S._fxVisto')
            pg.evaluate("t=>window.__LF.setView(t)", 'inicio'); pg.wait_for_timeout(300); v0 = pg.evaluate('()=>__LF.S._fxVisto')
            pg.evaluate("t=>window.__LF.setView(t)", 'fx'); pg.wait_for_timeout(400); v2 = pg.evaluate('()=>__LF.S._fxVisto')
            res['%s · %s' % (nome, ap)] = {'sino ao abrir': a, 'depois de redesenhar': b, 'igual': a == b, 'câmbio visto→sai→volta': [v1, v0, v2]}
            f.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
