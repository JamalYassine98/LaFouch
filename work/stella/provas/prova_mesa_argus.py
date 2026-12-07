# PROVA · o Argus na mesa pelo VIGIA do PC (central/vigia.maos_na_mesa): o dono abre a mesa no celular; o vigia (com o crachá que a
# porta lhe deu) abre o aparelho do Argus, que entra com A MESMA porta (sem 2ª geração) e a câmera dele chega à Reunião do dono.
import base64, json, os, re, sys, time
QUEM = (sys.argv[1] if len(sys.argv) > 1 else 'ARGUS').upper()   # ARGUS (o vigia) ou uma sessão (Reunião parte 2: o aparelho de cada sessão)
from urllib.parse import unquote, urlparse, parse_qs
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, L + '/work/stella/robos/argus/motor'); sys.path.insert(0, L + '/work/stella/robos/argus/maos'); sys.path.insert(0, L + '/work/kit')
import esboco, loja, aparelhos, sim, maos, camera, threading
sys.path.insert(0, L + '/work/stella/central'); import vigia
from playwright.sync_api import sync_playwright
BASE = open(L + '/work/esbocos/reuniao/base.txt').read().strip()
W = esboco.prepara('reuniao', BASE); esboco.serve(W, 8893)
Wd, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
N = {'sala': None, 'aqui': {}, 'fotos': {}, 'escritas': []}
DOCS = re.compile(r'/documents/salas/(\d{6})(/aqui(?:/([A-Z]+))?)?(?:[?:].*)?$')
def nuvem(r):
    u, m = r.request.url, r.request.method
    if u.endswith('/salaEntra'): return r.fulfill(json={'ok': True, 'sala': N['sala'], 'sessao': QUEM, 'vence': int(time.time() * 1000) + 3600000, 'uid': 'sala-' + QUEM, 'token': 'cracha'})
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
            return r.fulfill(json={'name': 'x/salas/' + N['sala'], 'fields': {'estado': {'stringValue': 'ligada'}, 'sessoes': {'mapValue': {'fields': {QUEM: {'integerValue': '1'}}}}}})
        if m == 'PATCH':
            N['escritas'].append(d.group(3)); N['aqui'][d.group(3)] = json.loads(r.request.post_data)['fields']; return r.fulfill(json={})
        return r.fulfill(json={'documents': [{'name': 'x/salas/%s/aqui/%s' % (N['sala'], k), 'fields': v} for k, v in N['aqui'].items()]})
    return r.fulfill(status=404, body='')
def dono_abre(pw):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, Wd, Hh, toque=toque, dpr=1, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    maos.cerca(c); c.route(re.compile(r'googleapis\.com|cloudfunctions\.net'), nuvem)
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8893/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=60000)
    return b, pg
ok = 0; casos = []; LOG = []
def caso(n, c):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n)
PORTAS = []
def rotas(ctx):
    ctx.route(re.compile(r'googleapis\.com|cloudfunctions\.net(?!/salaEntra)'), nuvem)
    def login(r):   # o crachá com que o aparelho entrou (tem de ser o do vigia)
        PORTAS.append(json.loads(r.request.post_data or '{}').get('token')); nuvem(r)
    ctx.route('**/accounts:signInWithCustomToken*', login)
with sync_playwright() as pw:
    bd, dono = dono_abre(pw)
    dono.evaluate("t=>window.__LF.setView(t)", 'reuniao'); dono.wait_for_timeout(600)
    dono.click('[data-act=reuAbre]'); dono.wait_for_timeout(500); dono.click('#reuAbrir'); dono.wait_for_timeout(1500)
    caso('o dono abriu a mesa (sala %s)' % N['sala'], bool(N['sala']))
    class Sala: pass
    S = Sala(); S.codigo = N['sala']; S.porta = {'ok': True, 'sala': N['sala'], 'sessao': QUEM, 'vence': int(time.time() * 1000) + 3600000, 'uid': 'sala-' + QUEM, 'token': 'cracha-do-vigia'}
    para = threading.Event(); import queue; PED = queue.Queue()
    import aparelho
    alvo, args = (vigia.maos_na_mesa, (S, time.time() + 300, LOG.append, para, {'pasta': W, 'rotas': rotas}, PED)) if QUEM == 'ARGUS' else \
        (aparelho.na_mesa, (S, time.time() + 300, LOG.append, para, QUEM, {'pasta': W, 'rotas': rotas}))
    th = threading.Thread(target=alvo, args=args, daemon=True); th.start()
    t0 = time.time()
    while time.time() - t0 < 60 and QUEM not in N['aqui']: dono.wait_for_timeout(500)
    caso('o aparelho de %s entrou e a câmera mandou a tela (%.1f s)' % (QUEM, time.time() - t0), QUEM in N['aqui'])
    caso('entrou com o MESMO crachá do vigia (nenhuma 2ª geração): %s' % PORTAS, PORTAS == ['cracha-do-vigia'])
    try: dono.wait_for_function("()=>{return [...document.querySelectorAll('.reuCam img')].some(i=>i.complete&&i.naturalWidth>0)}", timeout=15000); viu = True
    except Exception: viu = False
    caso('o DONO vê a tela de %s na Reunião' % QUEM, viu)
    if QUEM == 'ARGUS':   # AS MÃOS (06/12 18:28): o cérebro pede um toque; o aparelho DELE toca e conta o que aconteceu
        volta = queue.Queue(); PED.put(({'faz': 'toca', 'texto': 'Ajustes'}, volta))
        try: r = volta.get(timeout=20)
        except queue.Empty: r = ''
        caso('as mãos: "toca Ajustes" no aparelho do Argus → %s' % r, 'ajustes' in r and 'para ajustes' in r)
        volta = queue.Queue(); PED.put(({'faz': 'toca', 'texto': 'Botão que não existe'}, volta))
        try: r = volta.get(timeout=20)
        except queue.Empty: r = ''
        caso('as mãos: botão que não existe → diz que não achou (não inventa) · %s' % r, r.startswith('não achei'))
        dono.wait_for_timeout(3000)   # depois de um gesto a tela muda de verdade: a medida do "parado" começa com ela quieta
    n = len(N['escritas']); dono.wait_for_timeout(4000)
    caso('parado, a câmera não fica mandando (%d envios em 4 s)' % (len(N['escritas']) - n), len(N['escritas']) - n <= 1)
    para.set(); th.join(30)
    caso('mandou parar: o aparelho sai da mesa', not th.is_alive() and any('saiu da mesa' in x for x in LOG))
    dono.screenshot(path='/tmp/prova_mesa_%s.png' % QUEM.lower()); bd.close()
print('\n'.join(casos)); print('%d/%d' % (ok, len(casos))); print(LOG[-3:]); sys.exit(0 if ok == len(casos) else 1)
