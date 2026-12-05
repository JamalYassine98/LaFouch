# ESBOCO 02/12 — Ajustes sem Tema: fotos Hoje × Proposta + comparador de todas as telas principais (escuro), em vários aparelhos.
import sys, os, json, hashlib
sys.path.insert(0, '/home/claude/lafouch/work/stella/robos/argus/motor'); import esboco, abrir, aparelhos
from playwright.sync_api import sync_playwright
H = esboco.hoje(); P = esboco.prepara('ajustes-sem-tema'); esboco.serve(H, 8841); esboco.serve(P, 8842)
TELAS = ['inicio', 'estoque', 'caixa', 'clientes', 'ped', 'hist', 'ajustes']
APS = [aparelhos.DONO, 'celular 320', 'tablet 768', 'PC 1440', 'PC 2560']
TXT = "()=>[...document.querySelectorAll('#v-ajustes *')].filter(e=>e.children.length==0&&e.textContent.trim()&&e.getBoundingClientRect().height>0).map(e=>{const r=e.getBoundingClientRect();return e.textContent.trim().slice(0,40)+' @'+Math.round(r.x)+','+Math.round(r.y)})"
out = {'dif': [], 'erros': {}}
with sync_playwright() as pw:
    for ap in APS:
        for tela in TELAS:
            img = {}
            for nome, porta, tema in (('hoje', 8841, 'escuro'), ('prop', 8842, 'escuro')):
                f, pg = abrir.abre(pw, ap, tema=tema, porta=porta)
                E = []; pg.on('pageerror', lambda e: E.append(str(e)))
                if tela != 'inicio': pg.evaluate("t=>window.__LF.setView(t)", tela); pg.wait_for_timeout(700)
                p = '/tmp/eb/ast_%s_%s_%s.png' % (nome, tela, ap.replace(' ', '_').replace('(', '').replace(')', ''))
                pg.screenshot(path=p, full_page=True); img[nome] = open(p, 'rb').read()
                if tela == 'ajustes' and ap == aparelhos.DONO: out['txt_' + nome] = pg.evaluate(TXT)
                if E: out['erros']['%s %s %s' % (nome, tela, ap)] = E
                f.close()
            if hashlib.md5(img['hoje']).digest() != hashlib.md5(img['prop']).digest(): out['dif'].append('%s · %s' % (tela, ap))
    # o "Hoje" no claro (o que sai) só para o esboço
    f, pg = abrir.abre(pw, aparelhos.DONO, tema='claro', porta=8841); pg.evaluate("t=>window.__LF.setView(t)", 'ajustes'); pg.wait_for_timeout(700)
    pg.screenshot(path='/tmp/eb/ast_hoje_claro.png', full_page=True); f.close()
    # Proposta com o sistema do aparelho no CLARO: tem de sair escuro igual
    f, pg = abrir.abre(pw, aparelhos.DONO, tema='claro', porta=8842); pg.evaluate("t=>window.__LF.setView(t)", 'ajustes'); pg.wait_for_timeout(700)
    pg.screenshot(path='/tmp/eb/ast_prop_sistema_claro.png', full_page=True); f.close()
json.dump(out, open('/tmp/eb/ast_compara.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: (v if k != 'txt_hoje' and k != 'txt_prop' else len(v)) for k, v in out.items()}, ensure_ascii=False)[:1500])
