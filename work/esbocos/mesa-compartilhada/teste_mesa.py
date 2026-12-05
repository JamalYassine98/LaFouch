# Prova da Mesa (ESBOCO 05/12): precisa do pacote www-654 em /tmp/mesa/www e do emulador do Firestore (porta 8085) com regras.rules = f126 + regras-teste.patch.
# Uso: python3 teste_mesa.py dono   (dois aparelhos do dono)   |   python3 teste_mesa.py mesa   (A = dono, B = sessão com o crachá da sala + travas)
# Teste 2 da Mesa: dois "aparelhos de sessão" com o LaFouch Teste v654 sincronizando numa nuvem DE MENTIRA (emulador local).
# Nada sai daqui: todo endereço de fora é barrado; a "nuvem" é o emulador do Firestore com as regras reais do Teste.
import sys, threading, http.server, socketserver, functools, json, time, base64, urllib.request
from playwright.sync_api import sync_playwright
W = '/tmp/mesa/www'; EMU = 'http://127.0.0.1:8085'
QUEM = sys.argv[1] if len(sys.argv) > 1 else 'dono'   # dono | cracha
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(Q, directory=W)); porta = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
def tok(uid, email=None):
    b = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
    t = int(time.time()); c = {'iss': 'https://securetoken.google.com/lafouch-teste', 'aud': 'lafouch-teste', 'iat': t, 'exp': t + 3600, 'auth_time': t,
                               'sub': uid, 'user_id': uid, 'firebase': {'sign_in_provider': 'password' if email else 'custom'}}
    if email: c.update(email=email, email_verified=True)
    return b({'alg': 'none', 'typ': 'JWT'}) + '.' + b(c) + '.'
DONO = tok('uvYpqxPJZjTsSE9SACouW0nZH4d2', 'jamalaliyassine@gmail.com')
SALA = '123456'; ATE = int(time.time() * 1000) + 3600000
def tok_sala(sessao, ger=1, ate=None, sala=SALA):
    b = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
    t = int(time.time()); uid = 'sala-%s-%s' % (sala, sessao)
    c = {'iss': 'https://securetoken.google.com/lafouch-teste', 'aud': 'lafouch-teste', 'iat': t, 'exp': t + 3600, 'auth_time': t, 'sub': uid, 'user_id': uid,
         'firebase': {'sign_in_provider': 'custom'}, 'sala': sala, 'sessao': sessao, 'ger': ger, 'ate': ate or ATE}
    return b({'alg': 'none', 'typ': 'JWT'}) + '.' + b(c) + '.'
CRACHA = tok_sala('ESBOCO')
log = []
def rota(r, TOK):
    u = r.request.url
    if u.startswith('http://lafouch-teste/'): return r.continue_(url=u.replace('http://lafouch-teste', 'http://127.0.0.1:%d' % porta))
    if 'identitytoolkit.googleapis.com' in u and 'signInWithPassword' in u:
        return r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'idToken': TOK, 'refreshToken': 'rt-x', 'localId': 'x'}))
    if 'securetoken.googleapis.com' in u:
        return r.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'id_token': TOK, 'refresh_token': 'rt-x'}))
    if u.startswith('https://firestore.googleapis.com/'):
        if r.request.method == 'OPTIONS':
            return r.fulfill(status=204, headers={'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*'})
        x = r.fetch(url=u.replace('https://firestore.googleapis.com', EMU))
        log.append((r.request.method, u.split('/documents')[-1][:60], x.status))
        h = dict(x.headers); h['access-control-allow-origin'] = '*'
        return r.fulfill(status=x.status, headers=h, body=x.body())
    if u.startswith('http://127.0.0.1') or u.startswith('data:') or u.startswith('blob:'): return r.continue_()
    return r.abort()   # qualquer outro endereço (funções da nuvem real, etc.) fica barrado
def emu(method, path, body=None):
    q = urllib.request.Request(EMU + '/v1/projects/lafouch-teste/databases/(default)/documents/' + path, method=method,
                               data=json.dumps(body).encode() if body else None, headers={'Authorization': 'Bearer ' + DONO, 'Content-Type': 'application/json'})
    try: return json.loads(urllib.request.urlopen(q, timeout=20).read() or b'{}')
    except urllib.error.HTTPError as e: return {'erro': e.code}
urllib.request.urlopen(urllib.request.Request(EMU + '/emulator/v1/projects/lafouch-teste/databases/(default)/documents', method='DELETE'))  # nuvem de mentira zerada
def admin(method, path, body=None):
    q = urllib.request.Request(EMU + '/v1/projects/lafouch-teste/databases/(default)/documents/' + path, method=method,
                               data=json.dumps(body).encode() if body else None, headers={'Authorization': 'Bearer owner', 'Content-Type': 'application/json'})
    return json.loads(urllib.request.urlopen(q, timeout=20).read() or b'{}')
admin('PATCH', 'salas/' + SALA, {'fields': {'uid': {'stringValue': 'celular-do-dono'}, 'criada': {'timestampValue': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())},
      'vence': {'timestampValue': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() + 3600))}, 'estado': {'stringValue': 'ligada'}, 'sessoes': {'mapValue': {'fields': {'ESBOCO': {'integerValue': '1'}}}}}})
def como(t, method, path, body=None):
    q = urllib.request.Request(EMU + '/v1/projects/lafouch-teste/databases/(default)/documents/' + path, method=method,
                               data=json.dumps(body).encode() if body else None, headers={'Authorization': 'Bearer ' + t, 'Content-Type': 'application/json'})
    try: urllib.request.urlopen(q, timeout=20); return 200
    except urllib.error.HTTPError as e: return e.code
def aparelho(b, nome, tok_):
    c = b.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=1); c.route('**/*', lambda r: rota(r, tok_)) 
    p = c.new_page(); p.erros = []; p.on('pageerror', lambda e: p.erros.append(str(e)[:160]))
    p.goto('http://lafouch-teste/index.html#test'); p.wait_for_timeout(4000)
    p.evaluate("""() => { const d=document.createElement('div'); d.style.cssText='position:fixed;left:-9999px';
        d.innerHTML='<input id=nvEm value="jamalaliyassine@gmail.com"><input id=nvPw value="senha-de-mentira"><button id=xEnt data-act=nvEntrar>e</button>';
        document.body.appendChild(d); document.getElementById('xEnt').click(); }""")
    p.wait_for_timeout(3000); p.nome = nome; return p
def tot(p): return p.evaluate('__syncApp.totais()')
def info(p): return p.evaluate('JSON.stringify(__syncApp.info)')
with sync_playwright() as pw:
    b = pw.chromium.launch()
    A = aparelho(b, 'A', DONO); B = aparelho(b, 'B', DONO if QUEM == 'dono' else CRACHA)
    print('A totais', tot(A), '| B totais', tot(B))
    A.evaluate('__syncApp.base()'); A.wait_for_timeout(4000)
    print('base na nuvem:', 'fields' in emu('GET', 'backups/zbase-sync'), '| A info', info(A))
    B.evaluate('__syncApp.entra()'); B.wait_for_timeout(3000)
    pend = [d['name'].split('/')[-1] for d in emu('GET', 'backups?pageSize=50').get('documents', []) if d['name'].split('/')[-1].startswith('zap-')]
    print('pedidos de entrada:', pend)
    for z in pend:   # o "dono" aprova (aqui simulado direto na nuvem de mentira)
        d = emu('GET', 'backups/' + z)
        if d.get('fields', {}).get('st', {}).get('stringValue') == 'pend':
            if QUEM != 'dono':
                print('TRAVA: a sessão se aprova sozinha?', como(CRACHA, 'PATCH', 'backups/' + z + '?updateMask.fieldPaths=st', {'fields': {'st': {'stringValue': 'ok'}}}))
            A.evaluate("ap => { const x=document.createElement('button'); x.dataset.act='apaprova'; x.dataset.id=ap; x.style.cssText='position:fixed;left:-9999px'; document.body.appendChild(x); x.click(); }", z[4:])
            A.wait_for_timeout(1500); print('o dono aprovou', z, '→', emu('GET', 'backups/' + z).get('fields', {}).get('st'))
    B.wait_for_timeout(9000)
    print('B info depois de entrar', info(B))
    A.screenshot(path='/tmp/mesa/A0.png'); A.locator('text=Clientes >> visible=true').first.click(timeout=5000); A.wait_for_timeout(1500); A.screenshot(path='/tmp/mesa/A1.png')
    print([ (e.get_attribute('data-act'), (e.get_attribute('aria-label') or e.inner_text()[:20])) for e in A.query_selector_all('[data-act]') if e.is_visible()][:30])
    A.click('[data-act=clinovo]'); A.wait_for_timeout(1200); A.screenshot(path='/tmp/mesa/A2.png')
    print([(e.get_attribute('id'), e.get_attribute('placeholder')) for e in A.query_selector_all('input,textarea') if e.is_visible()])
    print([(e.get_attribute('data-act'), e.inner_text()[:20]) for e in A.query_selector_all('[data-act]') if e.is_visible()][-8:])
    A.fill('#cNome', 'Cliente da Mesa A'); A.fill('#cTel', '0981 111 222'); A.click('[data-act=clisave]'); A.wait_for_timeout(1500)
    A.evaluate('__syncApp.ciclo()'); A.wait_for_timeout(5000)
    movs = emu('GET', 'mov?pageSize=50').get('documents', [])
    print('movimentos na nuvem:', len(movs), [m['fields'].get('a', {}).get('stringValue') for m in movs][:5])
    B.evaluate('__syncApp.ciclo()'); B.wait_for_timeout(5000)
    B.screenshot(path='/tmp/mesa/B_antes.png'); B.keyboard.press('Escape'); B.wait_for_timeout(800); B.locator('text=Clientes >> visible=true').first.click(timeout=5000); B.wait_for_timeout(1500)
    print('B VÊ o cliente de A?', 'Cliente da Mesa A' in B.inner_text('body'))
    B.screenshot(path='/tmp/mesa/B_ve.png')
    # volta: B cria, A recebe
    B.click('[data-act=clinovo]'); B.wait_for_timeout(1000); B.fill('#cNome', 'Cliente da Mesa B'); B.fill('#cTel', '0981 333 444'); B.click('[data-act=clisave]'); B.wait_for_timeout(1500)
    B.evaluate('__syncApp.ciclo()'); B.wait_for_timeout(5000); A.evaluate('__syncApp.ciclo()'); A.wait_for_timeout(5000)
    A.click('[data-act=clifecha]') if A.locator('[data-act=clifecha]').is_visible() else None
    A.wait_for_timeout(800); print('A VÊ o cliente de B?', 'Cliente da Mesa B' in A.inner_text('body'))
    A.screenshot(path='/tmp/mesa/A_ve.png')
    A.screenshot(path='/tmp/mesa/A.png'); B.screenshot(path='/tmp/mesa/B.png')
    print('erros A', A.erros[:3], '| B', B.erros[:3])
    print('nuvem (últimos):', log[-12:])
    if QUEM != 'dono':
        print('TRAVA: a sessão troca a base?', como(CRACHA, 'PATCH', 'backups/zbase-sync', {'fields': {'ts': {'integerValue': '1'}}}))
        print('TRAVA: a sessão apaga/escreve a cópia do dia?', como(CRACHA, 'PATCH', 'backups/2099-01-01', {'fields': {'d': {'stringValue': 'x'}}}))
        print('TRAVA: crachá vencido lê?', como(tok_sala('ESBOCO', ate=int(time.time()*1000)-1000), 'GET', 'backups/zbase-sync'))
        print('TRAVA: crachá de geração velha lê?', como(tok_sala('ESBOCO', ger=0), 'GET', 'backups/zbase-sync'))
        print('TRAVA: crachá de outra sala lê?', como(tok_sala('ESBOCO', sala='999999'), 'GET', 'backups/zbase-sync'))
        print('TRAVA: crachá lê o que não é da mesa (clientes do site)?', como(CRACHA, 'GET', 'atacadoContas/x'))
    json.dump({'porta': porta}, open('/tmp/mesa/porta.json', 'w'))
    b.close()
