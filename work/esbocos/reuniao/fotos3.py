# ESBOCO 05/12 18:3x — ABRIR MESA (porta única na Reunião, várias sessões de uma vez; o Argus chama cada uma). Antes: as duas telas novas da Mesa que esperam o dono: (A) a PORTA DA SESSÃO em Ajustes › Ligar laboratório e
# (B) SAIR DA STELLA (exercício 10). Hoje × Proposta, montados do v654 com o mesmo mudanca.patch da Reunião.
import sys, os, json
L = '/home/claude/lafouch'
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)); OUT = '/tmp/reu3'; os.makedirs(OUT, exist_ok=True)
BASE = open(D + '/base.txt').read().strip()
H = esboco._monta('/tmp/argus_reu_hoje', BASE); P = esboco.prepara('reuniao', BASE)
esboco.serve(H, 8881); esboco.serve(P, 8882)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
VENCE = 1796503200000   # 17:40 do dia
def abre(pw, porta):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    # a porta da sala e o login de mentira (na versão real: salaEntra + signInWithCustomToken do projeto de teste)
    c.route('**/salaEntra', lambda r: r.fulfill(json={'ok': True, 'sala': '123456', 'sessao': 'ESBOCO', 'vence': VENCE, 'uid': 'sala-123456-ESBOCO', 'token': 'cracha-de-mentira'}))
    c.route('**/accounts:signInWithCustomToken*', lambda r: r.fulfill(json={'idToken': 'x', 'refreshToken': 'rt-sessao', 'expiresIn': '3600'}))
    c.route('**/securetoken.googleapis.com/**', lambda r: r.fulfill(json={'id_token': 'x', 'refresh_token': 'rt-sessao', 'expires_in': '3600'}))
    c.route('**/accounts:signUp*', lambda r: r.fulfill(json={'idToken': 'x', 'refreshToken': 'rt-anon', 'expiresIn': '3600', 'localId': 'aparelho'}))
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(json={}))   # a nuvem de mentira: aceita tudo, nada sai daqui
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)   # sem a página do version.json no histórico: o voltar fica no app, como no APK; pg.wait_for_timeout(1500)
    return b, pg
def act(pg, a):
    if a == 'tvTeste':   # a linha "Ligar laboratório" de Ajustes: um toque de verdade no texto
        pg.get_by_text('Ligar laboratório', exact=True).first.click(); pg.wait_for_timeout(2500); return   # o botão do app (data-act) ou a linha de Ajustes que leva a ele (data-vai) — toca no que está à vista
    pg.evaluate("a=>{const e=[...document.querySelectorAll('[data-act='+a+'],[data-vai='+a+'] button,[data-vai='+a+']')].filter(x=>x.offsetParent)[0]||document.querySelector('[data-act='+a+'],[data-vai='+a+']');e.scrollIntoView({block:'center'});e.click()}", a); pg.wait_for_timeout(1500)
CEN = {'aj_hoje': (8881, [('v', 'ajustes'), ('fim',)]),
       'aj_prop': (8882, [('v', 'ajustes'), ('fim',)]),
       'fechada': (8882, [('v', 'reuniao')]),
       'abrir': (8882, [('v', 'reuniao'), ('a', 'reuAbre')]),
       'abrir_menos': (8882, [('v', 'reuniao'), ('a', 'reuAbre'), ('q', 'SITE'), ('q', 'PC')]),
       'chegando': (8882, [('v', 'reuniao'), ('a', 'reuAbre'), ('q', 'SITE'), ('q', 'PC'), ('abre',), ('chega',)]),
       'sessao': (8882, [('v', 'reuniao'), ('a', 'tvSessao')])}
CHEGA = {'ate': '19:33', 'chama': ['ARGUS', 'APP', 'ESBOCO', 'NUVEM'], 'quem': {
    'ARGUS': {'faz': 'chegou', 'tela': 'Início', 'foto': 'reu-cam/argus.jpg', 'ponteiro': {'x': 50, 'y': 40}}}}
out = {}
with sync_playwright() as pw:
    for nome, (porta, passos) in CEN.items():
        b, pg = abre(pw, porta); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        pg.route('**/reu-cam/*.jpg', lambda r: r.fulfill(path=D + '/img/' + r.request.url.rsplit('/', 1)[1]))
        for p in passos:
            if p[0] == 'v': pg.evaluate("t=>window.__LF.setView(t)", p[1]); pg.wait_for_timeout(1500)
            elif p[0] == 'a': act(pg, p[1])
            elif p[0] == 'q': pg.click('[data-q=%s]' % p[1]); pg.wait_for_timeout(400)
            elif p[0] == 'abre': pg.click('#reuAbrir'); pg.wait_for_timeout(2000)
            elif p[0] == 'chega': pg.evaluate("o=>window.__reuEsboco(o)", CHEGA); pg.wait_for_timeout(800)
            elif p[0] == 'fim': pg.evaluate("()=>window.scrollTo(0,document.body.scrollHeight)"); pg.wait_for_timeout(800)
        out[nome] = {'view': pg.evaluate("()=>__LF.S.view"), 'faixa': pg.evaluate("()=>document.getElementById('canalFaixa').textContent"), 'erros': E}
        pg.screenshot(path=OUT + '/%s.png' % nome); b.close()
print(json.dumps(out, ensure_ascii=False))
def folha(fs, tit, arq):
    ims = [Image.open(OUT + '/%s.png' % f).convert('RGB') for f in fs]
    w, h = ims[0].size; g = 40; top = 90
    fol = Image.new('RGB', (len(ims) * w + (len(ims) + 1) * g, h + top + g), (28, 28, 32)); dr = ImageDraw.Draw(fol)
    fn = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 40)
    for i, (im, t) in enumerate(zip(ims, tit)):
        x = g + i * (w + g); fol.paste(im, (x, top)); dr.text((x, 24), t, fill=(240, 240, 240), font=fn)
    fol.save(D + '/' + arq, quality=85)
folha(['aj_hoje', 'aj_prop', 'fechada', 'abrir_menos', 'chegando', 'sessao'],
      ['HOJE · Ajustes', 'PROPOSTA · sem a linha', 'Reunião fechada', 'Abrir mesa: quem vem', 'Abriu: chegando', 'Entrar como sessão'], 'esboco_abrir_mesa.jpg')
