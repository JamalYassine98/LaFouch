# PROVA (Fila 146, a trava 12e) — conta só o que APAGA o cartão ou o que há DENTRO dele, como a foto (opacidade < 1; o deslizar do lugar não pisca): ao digitar na busca de Peças e de Vender, o cartão que JÁ estava à vista não reanima (não pisca);
# só o que entrou de novo no resultado anima. Roda numa cópia do app: ARGUS_COMMIT/base + o patch do esboço (ou o app de hoje).
#   python3 work/stella/provas/prova_busca_pisca.py [patch]
import sys, os
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
patch = sys.argv[1] if len(sys.argv) > 1 else None
www = esboco._monta('/tmp/prova_b146', open(L + '/work/esbocos/busca-pisca/base.txt').read().strip(), patch) if patch else esboco.hoje()
esboco.serve(www, 8897)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
ok = 0; casos = []
def caso(n, c, d=''):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n + ('' if c else ' · ' + str(d)))
CONTA = """()=>{const v={};document.querySelectorAll('#v-'+window.__LF.S.view+' .pcard[data-ref]').forEach(c=>{v[c.dataset.ref]=(c.getAnimations?c.getAnimations({subtree:true}).filter(a=>a.playState!=='finished'&&a.effect&&a.effect.getKeyframes().some(k=>k.opacity!==undefined&&+k.opacity<1)).length:0)});return v}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    for view in ('estoque', 'vendas'):
        for reduz in (False, True):
            c = sim.contexto(b, W, Hh, toque=toque, dpr=1, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
            if reduz: c.close(); c = b.new_context(viewport={'width': W, 'height': Hh}, reduced_motion='reduce', color_scheme='dark', service_workers='block')
            c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
            c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
            pg = c.new_page(); base = 'http://lafouch-teste:8897/'
            d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
            pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
            pg.evaluate("t=>window.__LF.setView(t)", view); pg.wait_for_timeout(1000)
            campo = pg.locator('#v-%s input:not([type=file])' % view).first; campo.click()
            reanim, novos_anim = 0, 0
            for ch in 'Kazwini':
                antes = set(pg.evaluate(CONTA).keys()); campo.press(ch); pg.wait_for_timeout(60)
                a = pg.evaluate(CONTA)
                reanim += sum(n for r, n in a.items() if r in antes); novos_anim += sum(n for r, n in a.items() if r not in antes)
                pg.wait_for_timeout(250)
            nome = '%s%s' % ('Peças' if view == 'estoque' else 'Vender', ' (reduzir movimento)' if reduz else '')
            caso(nome + ': o cartão que já estava não reanima a cada letra', reanim == 0, 'reanimações=%d' % reanim)
            if reduz: caso(nome + ': nada anima', novos_anim == 0, novos_anim)
            c.close()
    b.close()
print('\n'.join(casos)); print('RESULTADO: %d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
