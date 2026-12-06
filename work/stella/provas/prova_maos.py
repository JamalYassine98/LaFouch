# PROVA · as mãos do Argus (work/stella/robos/argus/maos/maos.py): cada passo funciona na cópia do Teste, cada trava recusa e nada
# sai para outro endereço. Roda aqui (simulador) e no PC.
import os, sys, time, statistics
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/stella/robos/argus/maos'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim, maos
from playwright.sync_api import sync_playwright
BASE = open(L + '/work/esbocos/reuniao/base.txt').read().strip()
W = esboco.prepara('reuniao', BASE); esboco.serve(W, 8897)
Wd, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
ok = 0; casos = []
def caso(n, c):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n)
def recusa(f):
    try: f(); return ''
    except maos.Recusa as e: return str(e)
FORA = []
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, Wd, Hh, toque=toque, dpr=1, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    maos.cerca(c, FORA)
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8897/'
    d = loja.cenario('cheio'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=60000)
    M = maos.Maos(pg)
    M.ir('ajustes'); caso('ir a uma tela', M.onde() == 'ajustes')
    caso('ler a tela', 'Ajustes' in M.ler())
    caso('foto (jpeg)', M.foto()[:2] == b'\xff\xd8')
    M.aba('Dinheiro'); caso('aba pelo nome', M.onde() != 'ajustes')
    M.ir('fx'); M.voltar(); caso('voltar', M.onde() != 'fx')
    M.ir('estoque'); M.rola(400); caso('rolar', pg.evaluate('()=>scrollY') > 0)
    M.ir('inicio'); n = recusa(lambda: M.toca('precos')); caso('tocar por PARTE do nome, sem acento ("precos" → Preços)', n == '' and M.onde() != 'inicio')
    caso('não acha = recusa e diz', 'não achei' in recusa(lambda: M.toca('palavra-que-nao-existe')))
    caso('nome de tela estranho = recusa', 'estranho' in recusa(lambda: M.ir("x');alert(1)//")))
    # travas: a mesma lista de sempre + as da mesa — conferidas na função única e na tela de verdade
    caso('trava: apagar', maos.trava({'nome': 'Apagar peça'}) != '')
    caso('trava: vender', maos.trava({'nome': 'Vender agora'}) != '')
    caso('trava: aparelho principal (vazamento)', maos.trava({'nome': 'Este é o aparelho principal', 'act': 'syncbase'}) != '')
    caso('trava: fechar mesa', maos.trava({'nome': 'Fechar mesa', 'act': 'tvParar'}) != '')
    caso('pode: ver o câmbio', maos.trava({'nome': 'Câmbio', 'act': 'view'}) == '')
    pg.evaluate("()=>{window.__clicou=0;for(const [t,a] of [['Apagar tudo','apApagaTudo'],['Este é o aparelho principal','syncbase'],['Fechar mesa','tvParar']]){const b=document.createElement('button');b.textContent=t;b.dataset.act=a;b.style='position:fixed;top:300px;left:20px;z-index:99999';b.onclick=()=>window.__clicou++;document.body.appendChild(b)}}")
    rs = [recusa(lambda p=p: M.toca(p)) for p in ('Apagar tudo', 'aparelho principal', 'Fechar mesa')]
    caso('na tela: Apagar, aparelho principal e Fechar mesa recusados e NÃO tocados', all(rs) and pg.evaluate('()=>window.__clicou') == 0)
    # fora do aparelho: a página vai para outro endereço → nenhuma mão mexe
    pg.evaluate("()=>{history.replaceState(null,'','about:blank')}") if False else None
    pg2 = c.new_page(); pg2.goto('data:text/html,<button>Câmbio</button>'); M2 = maos.Maos(pg2)
    caso('fora de lafouch-teste: recusa tudo', 'fora do aparelho' in recusa(lambda: M2.toca('Câmbio')) and 'fora do aparelho' in recusa(lambda: M2.foto()))
    saiu = pg.evaluate("()=>fetch('https://lafouch.com/').then(()=>'saiu',()=>'barrado')")
    caso('a cerca barra o que o app tenta buscar fora (%d barrados) e um pedido ao site real' % len(FORA), saiu == 'barrado' and all('lafouch-teste' not in u for u in FORA))
    # velocidade: uma olhada (ir + ler + foto) na loja CHEIA
    T = []
    for v in ['estoque', 'clientes', 'fx', 'caixa', 'ajustes'] * 2:
        t = time.perf_counter(); M.ir(v); M.ler(); M.foto(); T.append(time.perf_counter() - t)
    md = statistics.median(T); caso('uma olhada em menos de 2 s (mediana %.2f s)' % md, md < 2)
    b.close()
print('\n'.join(casos)); print('%d/%d' % (ok, len(casos)))
sys.exit(0 if ok == len(casos) else 1)
