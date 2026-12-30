"""Retratos HOJE × PROPOSTA dos robôs conversando (falas inventadas), pela sequência real do pedido (quem/ja/resposta, como em tests/colegas.py).
Uso: /home/jamal/.argus/venv/bin/python tmp-esboco-confere/novo/retratos.py   (antes: node build.js)
HOJE = cópia temporária de www/ com app.js e style.css do HEAD; PROPOSTA = o www atual."""
import os, sys, json, shutil, subprocess, threading, functools, tempfile, datetime
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont, ImageChops

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, 'work', 'kit')); from sim import letras_conf
ENV = dict(os.environ, FONTCONFIG_FILE=letras_conf('android'))
SAIDA = os.path.join(AQUI, 'retratos'); os.makedirs(SAIDA, exist_ok=True)

class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

def serve(pasta):
    s = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=pasta))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, 'http://localhost:%d/index.html#test' % s.server_port

def um(de, texto, voz=False): return dict(de=de, texto=texto, **({'falas': ['x']} if voz else {}))
def fala(L): return {'stringValue': json.dumps(dict(L[0], mais=L[1:]))}

P_T = um('stella', 'Titan, o senhor quer uma promoção para o Dia das Mães. Que desconto cabe sem prejuízo?')
R_T = um('titan', 'Até 15%. Acima disso, 10 preços ficam abaixo do custo.')
P_S = um('stella', 'Semp, com até 15% de desconto, que campanha de Dia das Mães você faria?')
R_S = um('semp', 'Um kit presente com cartão, anunciado uma semana antes.')
F1 = um('stella', 'Dá sim, senhor. O Titan me confirmou que cabe até 15% sem prejuízo.', True)
F2 = um('stella', 'Dá sim, senhor: até 15%, e o Semp sugere um kit presente.', True)
F3 = um('stella', 'O Titan não me respondeu sobre o desconto, senhor. Prefiro não chutar um número.', True)
FT = um('titan', 'No exemplo, o frete de teste sai por G$ 25.000, senhor.', True)
FS = um('stella', 'Posso preparar as ideias, senhor.', True)
PED = 'Stella, dá para fazer uma promoção no Dia das Mães?'
# passo = (quem pensa, falas prontas `ja`, `resposta` final)
I = [('stella', None, None), ('titan', [P_T], None)]
CASOS = {
    '1-um-colega-pensando': (PED, I),
    '1a-stella-pensa-de-novo': (PED, I + [('stella', [P_T, R_T], None)]),
    '1b-um-colega-pronto': (PED, I + [('stella', [P_T, R_T], None), (None, None, [P_T, R_T, F1])]),
    '2-dois-colegas': (PED, I + [('stella', [P_T, R_T], None), ('semp', [P_T, R_T, P_S], None), ('stella', [P_T, R_T, P_S, R_S], None), (None, None, [P_T, R_T, P_S, R_S, F2])]),
    '3-sem-resposta': (PED, I + [('stella', [P_T], None), (None, None, [P_T, F3])]),
    '4-sem-colega': ('Titan, quanto custa o frete de teste?', [('titan', None, None), (None, None, [FT])]),
    '5-so-a-stella': ('Stella, pode preparar ideias para o Dia das Mães?', [('stella', None, None), (None, None, [FS])]),
}
ESTADO = """() => { const L = document.querySelector('#chatUnico .tvLista'), r = L.getBoundingClientRect(), m = window.__LF.S.chat || [];
 return { ordem: m.map(x => x.de + (x.pensando ? '(pensando)' : '')), rola: L.scrollHeight - L.clientHeight, topo: Math.round(L.scrollTop),
  cortado: [...L.querySelectorAll('*')].filter(e => { const b = e.getBoundingClientRect(), s = getComputedStyle(e); return b.width && (b.right > r.right + .5 || b.left < r.left - .5 || (s.display !== 'inline' && s.overflowX !== 'visible' && e.scrollWidth > e.clientWidth + 1)); }).map(e => e.className || e.tagName),
  acima: [...L.children].filter(e => e.getBoundingClientRect().height && e.getBoundingClientRect().top < r.top - .5).length }; }"""

def fotografa(b, url, w, h, pedido, passos, destino, erros):
    c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=2, color_scheme='dark', service_workers='block', has_touch=True, is_mobile=True, reduced_motion='reduce', timezone_id='America/Asuncion')
    c.clock.install(time=datetime.datetime(2026, 12, 30, 17, 0, tzinfo=datetime.timezone.utc))
    doc = {}
    def nuvem(route):
        u = route.request.url
        if u.startswith('http://localhost'): return route.continue_()
        if 'googleapis.com' not in u: return route.abort()
        if 'securetoken' in u: return route.fulfill(json={'id_token': 't', 'refresh_token': 'r'})
        if 'documents:commit' in u:
            for x in json.loads(route.request.post_data)['writes']: doc[x['update']['name'].split('/')[-1]] = {'estado': {'stringValue': 'novo'}}
            return route.fulfill(json={})
        n = u.split('/')[-1]
        route.fulfill(json={'fields': doc[n]} if n in doc else {'documents': []})
    c.route('**/*', nuvem)
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); pg.on('pageerror', lambda e: erros.append(str(e)))
    pg.goto(url); pg.wait_for_function('!!(window.__LF && window.__chatEsboco)', timeout=15000)
    pg.evaluate("() => { window.__LF.S.nuvem.rt = 'x'; window.__chatEsboco([]); }")
    cx = pg.locator('#chatUnico textarea, #chatUnico input:not([type=file])').first
    cx.fill(pedido); pg.locator('#chatUnico .tvEnv').first.tap(); pg.wait_for_timeout(700)
    assert doc, 'o pedido não saiu'
    for quem, ja, fim in passos:
        f = {'estado': {'stringValue': 'feito' if fim else 'recebido'}}
        if quem: f['quem'] = {'stringValue': quem}
        if ja: f['ja'] = fala(ja)
        if fim: f['resposta'] = fala(fim)
        for k in doc: doc[k] = f
        pg.evaluate("() => window.dispatchEvent(new Event('online'))"); pg.wait_for_timeout(900)
    pg.evaluate("() => document.activeElement && document.activeElement.blur()")
    pg.wait_for_timeout(3000)
    pg.screenshot(path=destino, animations='disabled', caret='hide')
    e = pg.evaluate(ESTADO); c.close()
    return e

def lado(a, b, destino, rotulo):
    A, B = Image.open(a).convert('RGB'), Image.open(b).convert('RGB')
    f = ImageFont.load_default(size=26)
    im = Image.new('RGB', (A.width + B.width + 24, A.height + 56), (70, 70, 78)); d = ImageDraw.Draw(im)
    d.text((12, 12), 'HOJE  -  ' + rotulo, fill=(255, 255, 255), font=f); d.text((A.width + 36, 12), 'PROPOSTA  -  ' + rotulo, fill=(120, 210, 255), font=f)
    im.paste(A, (0, 56)); im.paste(B, (A.width + 24, 56)); im.save(destino, quality=90)

def main():
    tmp = tempfile.mkdtemp(); hoje = os.path.join(tmp, 'hoje')
    shutil.copytree(os.path.join(RAIZ, 'www'), hoje)
    for n in ('app.js', 'style.css'):
        open(os.path.join(hoje, n), 'wb').write(subprocess.check_output(['git', 'show', 'HEAD:www/' + n], cwd=RAIZ))
    sh, uh = serve(hoje); sp, up = serve(os.path.join(RAIZ, 'www'))
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(args=['--no-sandbox'], env=ENV)
            for w, h in ((390, 844), (360, 740)):
                for nome, (pedido, passos) in CASOS.items():
                    t = '%dx%d' % (w, h); erros = []
                    fh, fp = os.path.join(tmp, 'h.png'), os.path.join(tmp, 'p.png')
                    eh = fotografa(b, uh, w, h, pedido, passos, fh, erros); ep = fotografa(b, up, w, h, pedido, passos, fp, erros)
                    lado(fh, fp, os.path.join(SAIDA, '%s-%s.jpg' % (nome, t)), nome + ' ' + t)
                    d = ImageChops.difference(Image.open(fh).convert('RGB'), Image.open(fp).convert('RGB'))
                    n = sum(1 for px in d.getdata() if px != (0, 0, 0))
                    print(nome, t, 'px', n, d.getbbox(), '\n  HOJE', eh, '\n  PROP', ep, ('\n  ERROS %s' % erros[:3]) if erros else '')
            b.close()
    finally:
        sh.shutdown(); sp.shutdown(); shutil.rmtree(tmp, ignore_errors=True)

main()
