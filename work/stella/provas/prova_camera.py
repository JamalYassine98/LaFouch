# PROVA · a câmera da Reunião (CAMERA.md): DOIS aparelhos com uma nuvem de mentira — o do Argus (as mãos + camera.py) entra na mesa
# e manda a tela; o do DONO abre a mesa e vê, na Reunião, a foto e o ponteiro do Argus. E as recusas: fora da mesa, foto grande.
import base64, json, os, re, sys, time
from urllib.parse import unquote, urlparse, parse_qs
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/stella/robos/argus/maos'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim, maos, camera
from playwright.sync_api import sync_playwright
BASE = open(L + '/work/esbocos/reuniao/base.txt').read().strip()
W = esboco.prepara('reuniao', BASE); esboco.serve(W, 8893)
Wd, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
N = {'sala': None, 'aqui': {}, 'fotos': {}, 'escritas': []}
DOCS = re.compile(r'/documents/salas/(\d{6})(/aqui(?:/([A-Z]+))?)?(?:[?:].*)?$')
def nuvem(r):
    u, m = r.request.url, r.request.method
    if u.endswith('/salaEntra'): return r.fulfill(json={'ok': True, 'sala': N['sala'], 'sessao': 'ARGUS', 'vence': int(time.time() * 1000) + 3600000, 'uid': 'sala-ARGUS', 'token': 'cracha'})
    if 'identitytoolkit' in u or 'securetoken' in u: return r.fulfill(json={'idToken': 't', 'id_token': 't', 'refreshToken': 'rt', 'refresh_token': 'rt', 'expiresIn': '3600', 'expires_in': '3600', 'localId': 'dono', 'user_id': 'dono'})
    if 'firebasestorage' in u:
        if m == 'POST':
            nome = parse_qs(urlparse(u).query)['name'][0]; corpo = r.request.post_data_buffer
            jpg = corpo[corpo.index(b'\xff\xd8'):corpo.rindex(b'\xff\xd9') + 2]; N['fotos'][nome] = jpg; return r.fulfill(json={'name': nome})
        nome = unquote(urlparse(u).path.split('/o/', 1)[1])
        return r.fulfill(body=N['fotos'][nome], headers={'Content-Type': 'image/jpeg'}) if nome in N['fotos'] else r.fulfill(status=404, body='')
    if 'firestore' in u:
        if u.endswith(':commit'):
            N['sala'] = re.search(r'salas/(\d{6})', r.request.post_data).group(1); return r.fulfill(json={})
        d = DOCS.search(u)
        if not d or d.group(1) != N['sala']: return r.fulfill(status=404, body='')
        if not d.group(2):   # a sala: ligada, com o Argus na mesa
            return r.fulfill(json={'name': 'x/salas/' + N['sala'], 'fields': {'estado': {'stringValue': 'ligada'}, 'sessoes': {'mapValue': {'fields': {'ARGUS': {'integerValue': '1'}}}}}})
        if m == 'PATCH':
            N['escritas'].append(d.group(3)); N['aqui'][d.group(3)] = json.loads(r.request.post_data)['fields']; return r.fulfill(json={})
        return r.fulfill(json={'documents': [{'name': 'x/salas/%s/aqui/%s' % (N['sala'], k), 'fields': v} for k, v in N['aqui'].items()]})
    return r.fulfill(status=404, body='')
def aparelho(pw, nome):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, Wd, Hh, toque=toque, dpr=1, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    maos.cerca(c); c.route(re.compile(r'googleapis\.com|cloudfunctions\.net'), nuvem)
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8893/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=60000)
    return b, pg
ok = 0; casos = []
def caso(n, c):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n)
with sync_playwright() as pw:
    bd, dono = aparelho(pw, 'dono'); ba, arg = aparelho(pw, 'argus')
    M = maos.Maos(arg); C = camera.Camera(M)
    caso('fora da mesa: a câmera não manda nada', not C.mostra(forca=True) and 'fora da mesa' in C.erros[-1] and not N['escritas'])
    dono.evaluate("t=>window.__LF.setView(t)", 'reuniao'); dono.wait_for_timeout(600)
    dono.click('[data-act=reuAbre]'); dono.wait_for_timeout(500); dono.click('#reuAbrir'); dono.wait_for_timeout(1500)
    caso('o dono abriu a mesa (sala %s)' % N['sala'], bool(N['sala']))
    r = arg.evaluate("c=>window.__lfMesa.entra(c,'ARGUS').then(()=>'ok',e=>'erro '+e.message)", N['sala']); caso('o Argus entrou pela porta', r == 'ok')
    M.ir('inicio'); M.toca('precos'); t = time.perf_counter(); mandou = C.mostra(forca=True)
    caso('depois do passo, a câmera manda (%.2f s, foto %d KB)' % (time.perf_counter() - t, len(N['fotos'].get('salas/%s/aqui/ARGUS.jpg' % N['sala'], b'')) // 1024), mandou and N['escritas'] == ['ARGUS'])
    f = N['aqui'].get('ARGUS', {})
    caso('o documento leva só o combinado (sessão, tela, faz, ponteiro, foto, em)', sorted(f) == ['em', 'faz', 'foto', 'sessao', 'tela', 'x', 'y'] and f['sessao']['stringValue'] == 'ARGUS')
    caso('o ponteiro é onde o dedo tocou (%s, %s)' % (f.get('x'), f.get('y')), M.ponto != {'x': 50, 'y': 50})
    caso('no máximo 1 por segundo', not C.mostra() and len(N['escritas']) == 1)
    dono.wait_for_function("()=>{const i=[...document.querySelectorAll('.reuCam img')];return i.length&&i[0].complete&&i[0].naturalWidth>0}", timeout=12000)
    caso('o DONO vê a tela do Argus na câmera da Reunião', dono.evaluate("()=>document.querySelector('.reuCam img').naturalWidth") > 100)
    caso('e o ponteiro azul dele por cima, no ponto certo', dono.evaluate("()=>{const r=document.querySelector('.reuCam .tvRato.argus');return r?[parseInt(r.style.left),parseInt(r.style.top)]:null}") == [M.ponto['x'], M.ponto['y']])
    caso('a câmera diz a tela em que ele está', 'Preços' in dono.inner_text('.reuCam .saEt') or 'Pre' in dono.inner_text('.reuCam .saEt'))
    dono.screenshot(path='/tmp/prova_camera_dono.png')
    n = len(N['fotos']); dono.wait_for_timeout(4500)
    caso('sem mudança, o dono não baixa a foto de novo', len(N['fotos']) == n)
    big = base64.b64encode(os.urandom(260 * 1024)).decode()
    r = arg.evaluate("o=>window.__lfMesa.aqui(o).then(()=>'ok',e=>e.message)", {'faz': 'x', 'jpg': big}); caso('foto grande demais: recusa', r == 'foto grande demais')
    bd.close(); ba.close()
print('\n'.join(casos)); print('%d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
