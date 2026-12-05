# ESBOCO 02/12 — Mesa montável, fotos Hoje × Proposta (celular do dono, escuro). Parte 1 = a base (hoje + só escuro + 112a).
import sys, json
sys.path.insert(0, '/home/claude/lafouch/work/stella/robos/argus/motor'); import esboco, abrir, aparelhos
from playwright.sync_api import sync_playwright
H = esboco.hoje(); P = esboco.prepara('mesa-lab'); esboco.serve(H, 8851); esboco.serve(P, 8852)
TOCA = "(t)=>{const e=[...document.querySelectorAll('button,[data-act],a,.msC')].find(x=>x.getBoundingClientRect().height>0&&x.textContent.includes(t));if(e){e.click();return true}return false}"
SEAT = "(k)=>{const g=document.querySelector('[data-act=msVer][data-id='+k+']');if(!g)return false;g.dispatchEvent(new MouseEvent('click',{bubbles:true}));return true}"
CEN = {'hoje_pendencias': (8851, [('t', 'Titan ·')]),
       'mesa': (8852, [('v', 'mesa')]),
       'todas': (8852, [('v', 'mesa'), ('js', "()=>{const d=document.querySelector('#v-mesa details');if(d){d.open=true;d.scrollIntoView({block:'start'})}}")]),
       'escritorio_titan': (8852, [('v', 'mesa'), ('seat', 'titan')]),
       'escritorio_argus': (8852, [('v', 'mesa'), ('seat', 'argus')]),
       'notificacoes': (8852, [('v', 'notif')])}
out = {}
with sync_playwright() as pw:
    for nome, (porta, passos) in CEN.items():
        f, pg = abrir.abre(pw, aparelhos.DONO, tema='escuro', porta=porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        for k, a in passos:
            r = pg.evaluate("t=>window.__LF.setView(t)", a) if k == 'v' else pg.evaluate(SEAT, a) if k == 'seat' else pg.evaluate(a) if k == 'js' else pg.evaluate(TOCA, a)
            pg.wait_for_timeout(2500 if a == 'mesa' else 800)
        out[nome] = {'view': pg.evaluate("()=>window.__LF.S&&__LF.S.view"), 'erros': E,
                     'titulo': pg.evaluate("()=>{const h=[...document.querySelectorAll('.view:not([hidden]) h1,.view.on h1,h1')].find(x=>x.getBoundingClientRect().height>0);return h?h.textContent.trim():''}")}
        pg.add_style_tag(content='#mainnav,.tabbar,nav{visibility:hidden}')   # foto inteira: a barra de baixo fixa sairia no meio
        pg.wait_for_timeout(200); pg.screenshot(path='/tmp/eb/ml_%s.png' % nome, full_page=nome not in ('mesa', 'todas')); f.close()   # a Mesa na tela do celular (a foto inteira estica a janela e o 3D)
print(json.dumps(out, ensure_ascii=False, indent=0))
