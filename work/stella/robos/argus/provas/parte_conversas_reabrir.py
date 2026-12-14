# PROVA DO ARGUS · AS CONVERSAS DEPOIS DE REABRIR O APP (dono 14/12 15:17: "Quando reinicio o app as mensagens bugam"; 16:04: a prova é o
# Argus fazendo o que o dono fez — não ler o código). O aparelho do Argus abre o app, manda "Argus, oi", FECHA o app com o Argus ainda
# pensando, abre de novo e confere NA TELA: a mensagem dele está lá, e a resposta que o PC grava depois CHEGA no balão que pensava.
# A nuvem é de mentira (a mesma conversa com os pedidos do Firestore); o resto é o app de verdade (a pasta www que se der; padrão: a do projeto).
#   python3 parte_conversas_reabrir.py [pasta www]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
import os, json, threading, functools, http.server, socketserver
sys.path.insert(0, casa.kit()); import sim
from playwright.sync_api import sync_playwright
WWW = sys.argv[1] if len(sys.argv) > 1 else os.path.join(casa.raiz(), 'www')
class Calado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
H = functools.partial(Calado, directory=WWW)
srv = socketserver.TCPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/index.html#test' % srv.server_address[1]
ok = []; caso = lambda n, c, d='': (ok.append(bool(c)), print(('ok   ' if c else 'FALHA ') + n + ('' if c else '  · %s' % d)))
NUVEM = {'pedidos': {}, 'responde': False}
def nuvem(route):
    u, m = route.request.url, route.request.method
    if 'securetoken' in u or 'identitytoolkit' in u: return route.fulfill(status=200, content_type='application/json', body=json.dumps({'id_token': 't', 'refresh_token': 'r', 'expires_in': '3600'}))
    if u.endswith(':commit') and m == 'POST':
        for w in json.loads(route.request.post_data or '{}').get('writes', []):
            nm = (w.get('update') or {}).get('name', '')
            if '/stellaPedidos/' in nm: NUVEM['pedidos'][nm.rsplit('/', 1)[1]] = w['update']['fields']
        return route.fulfill(status=200, content_type='application/json', body='{}')
    if '/stellaPedidos/' in u and m == 'GET':
        i = u.rsplit('/', 1)[1].split('?')[0]
        if i not in NUVEM['pedidos']: return route.fulfill(status=404, content_type='application/json', body='{"error":{"message":"not found"}}')
        f = {'estado': {'stringValue': 'feito' if NUVEM['responde'] else 'recebido'}}
        if NUVEM['responde']: f['resposta'] = {'stringValue': json.dumps({'texto': 'Oi, senhor. Estou aqui.'})}
        return route.fulfill(status=200, content_type='application/json', body=json.dumps({'fields': f}))
    if 'googleapis.com' in u or 'firebase' in u: return route.fulfill(status=200, content_type='application/json', body='{}')
    return route.continue_()
def lista(pg): return pg.evaluate("() => (window.__LF.S.chat || []).map(m => ({de: m.de, texto: m.texto, pensando: !!m.pensando, pedido: m.pedido || ''}))")
with sync_playwright() as pw:
    b = sim.navegador(pw); c = sim.contexto(b, sem_trabalhador=True)
    c.route('**/*', nuvem); pg = c.new_page(); pg.goto(URL); pg.wait_for_function('() => window.__LF && window.__LF.S')
    pg.evaluate("() => { window.__LF.S.nuvem = {rt: 'teste'}; window.__LF.S.chat = []; }")
    pg.evaluate("() => window.__tvAbre && window.__tvAbre(true)"); pg.wait_for_timeout(400)
    pg.fill('#chatUnico input[type=text]', 'Argus, oi'); pg.click('#chatUnico .tvEnv'); pg.wait_for_timeout(2500)
    L = lista(pg); ele = [m for m in L if m['de'] == 'argus']
    caso('1 a mensagem foi e o Argus está pensando, com o pedido guardado na fala', any(m['de'] == 'dono' and m['texto'] == 'Argus, oi' for m in L) and ele and ele[-1]['pensando'] and ele[-1]['pedido'] in NUVEM['pedidos'], L)
    pg.wait_for_timeout(600); pg.close()   # FECHA o app com o Argus pensando (o salvamento já passou: 400 ms)
    NUVEM['responde'] = True   # o PC respondeu com o app fechado
    pg = c.new_page(); pg.goto(URL); pg.wait_for_function('() => window.__LF && window.__LF.S'); pg.evaluate("() => window.__tvAbre && window.__tvAbre(true)")
    L = lista(pg)
    caso('2 reaberto: a conversa voltou inteira (a mensagem do dono e o balão do Argus)', any(m['de'] == 'dono' and m['texto'] == 'Argus, oi' for m in L) and any(m['de'] == 'argus' for m in L), L)
    pg.wait_for_timeout(3500); L = lista(pg); ele = [m for m in L if m['de'] == 'argus']
    caso('3 a resposta que o PC gravou com o app fechado CHEGOU no mesmo balão (não ficou girando)', ele and not ele[-1]['pensando'] and ele[-1]['texto'] == 'Oi, senhor. Estou aqui.', L)
    tela = pg.eval_on_selector('#chatUnico .tvLista', 'e => e.textContent')   # a lista de mensagens (a mesma que a janela mostra)
    caso('4 na TELA: a mensagem e a resposta aparecem', 'Argus, oi' in tela and 'Oi, senhor. Estou aqui.' in tela, repr(tela))
    b.close()
srv.shutdown(); print('%d/%d' % (sum(ok), len(ok))); sys.exit(0 if all(ok) else 1)
