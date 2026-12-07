# PROVA · A MESA SOBREVIVE AO REINÍCIO DO APP (dono 06/12 22:06) — a mesma nuvem de mentira da prova do vídeo.
# (cabeçalho herdado) PROVA · MESA COM VÍDEO DE VERDADE V1 (aprovado 06/12 21:13; work/esbocos/mesa-video): DOIS aparelhos e uma nuvem de mentira.
# O do Argus entra na mesa e o TRANSMISSOR (central/video.py) filma a aba dele; o do DONO (o app com o video-app.patch) abre a mesa:
# na Reunião e na visita a câmera do Argus vira VÍDEO ao vivo; saindo da Reunião, o vídeo fecha e o PC para de filmar.
import json, os, re, sys, time, subprocess
from urllib.parse import unquote, urlparse, parse_qs
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
for p in ('work/stella/robos/argus/motor', 'work/stella/robos/argus/maos', 'work/kit', 'work/stella/central'): sys.path.insert(0, os.path.join(L, p))
import esboco, loja, aparelhos, sim, maos, camera, video
from playwright.sync_api import sync_playwright
BASE = subprocess.check_output(['git', '-C', L, 'rev-parse', 'origin/app/atualiza-ao-vivo'], text=True).strip()
W = esboco._monta('/tmp/argus_reinicia_prova', BASE, '/tmp/reinicia_full.patch'); esboco.serve(W, 8897)
Wd, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
N = {'sala': None, 'aqui': {}, 'fotos': {}, 'pede': {}, 'resp': {}}
DOCS = re.compile(r'/documents/salas/(\d{6})(?:/(aqui|videoPede|videoResp)(?:/([A-Z]+))?)?(?:[?:].*)?$')
def nuvem(r):
    u, m = r.request.url, r.request.method
    if u.endswith('/salaEntra'): return r.fulfill(json={'ok': True, 'sala': N['sala'], 'sessao': 'ARGUS', 'vence': int(time.time() * 1000) + 3600000, 'uid': 'sala-ARGUS', 'token': 'cracha'})
    if 'identitytoolkit' in u or 'securetoken' in u: return r.fulfill(json={'idToken': 't', 'id_token': 't', 'refreshToken': 'rt', 'refresh_token': 'rt', 'expiresIn': '3600', 'expires_in': '3600', 'localId': 'dono', 'user_id': 'dono'})
    if 'firebasestorage' in u:
        if m == 'POST':
            nome = parse_qs(urlparse(u).query)['name'][0]; corpo = r.request.post_data_buffer
            N['fotos'][nome] = corpo[corpo.index(b'\xff\xd8'):corpo.rindex(b'\xff\xd9') + 2]; return r.fulfill(json={'name': nome})
        nome = unquote(urlparse(u).path.split('/o/', 1)[1])
        return r.fulfill(body=N['fotos'][nome], headers={'Content-Type': 'image/jpeg'}) if nome in N['fotos'] else r.fulfill(status=404, body='')
    if 'firestore' in u:
        if u.endswith(':commit'): N['sala'] = N['sala'] or re.search(r'salas/(\d{6})', r.request.post_data).group(1); return r.fulfill(json={})
        d = DOCS.search(u)
        if not d or d.group(1) != N['sala']: return r.fulfill(status=404, body='')
        col, quem = d.group(2), d.group(3)
        if not col: return r.fulfill(json={'name': 'x/salas/' + N['sala'], 'fields': {'estado': {'stringValue': 'ligada'}, 'sessoes': {'mapValue': {'fields': {'ARGUS': {'integerValue': '1'}}}}}})
        k = {'aqui': 'aqui', 'videoPede': 'pede', 'videoResp': 'resp'}[col]
        if m == 'PATCH': N[k][quem] = json.loads(r.request.post_data)['fields']; return r.fulfill(json={})
        if quem: return r.fulfill(json={'name': 'x', 'fields': N[k][quem]}) if quem in N[k] else r.fulfill(status=404, body='')
        return r.fulfill(json={'documents': [{'name': 'x/salas/%s/%s/%s' % (N['sala'], col, q), 'fields': v} for q, v in N[k].items()]})
    return r.fulfill(status=404, body='')
class SinalDeMentira:   # o mesmo contrato do video.SinalSala (o pedido do celular, a resposta do aparelho), na nuvem de mentira
    def pedido(self):
        f = N['pede'].get('ARGUS'); return {'id': f['id']['stringValue'], 'oferta': f['oferta']['stringValue']} if f else None
    def responde(self, id_, resp): N['resp']['ARGUS'] = {'id': {'stringValue': id_}, 'resposta': {'stringValue': resp}, 'em': {'integerValue': '1'}}
def aparelho(pw):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--disable-features=WebRtcHideLocalIpsWithMdns', '--autoplay-policy=no-user-gesture-required'])
    c = sim.contexto(b, Wd, Hh, toque=toque, dpr=1, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    maos.cerca(c); c.route(re.compile(r'googleapis\.com|cloudfunctions\.net'), nuvem)
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8897/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=60000)
    return b, c, pg
ok = 0; casos = []
def caso(n, c):
    global ok; ok += bool(c); casos.append(('ok    ' if c else 'FALHA ') + n); print(casos[-1], flush=True)
with sync_playwright() as pw:
    bd, cd, dono = aparelho(pw)
    dono.evaluate("t=>window.__LF.setView(t)", 'reuniao'); dono.wait_for_timeout(600)
    dono.click('[data-act=reuAbre]'); dono.wait_for_timeout(500); dono.click('#reuAbrir'); dono.wait_for_timeout(2500)
    cod = N['sala']; caso('o dono abriu a mesa (sala %s)' % cod, bool(cod))
    antes = dono.inner_text('#v-reuniao .saNums')
    dono.wait_for_timeout(1500)
    dono.goto('http://lafouch-teste:8897/index.html?r=%d#test' % time.time()); dono.wait_for_function('window.__LF', timeout=60000); dono.wait_for_timeout(2500)
    dono.evaluate("t=>window.__LF.setView(t)", 'reuniao'); dono.wait_for_timeout(3000)

    depois = dono.inner_text('#v-reuniao .saNums')
    caso('o app reiniciou e a Reunião continua com a mesa aberta ("%s" → "%s")' % (antes, depois), 'na mesa' in depois and 'fechada' not in depois)
    caso('a mesma sala (nenhuma sala nova foi criada)', N['sala'] == cod)
    caso('a faixa diz que o Claude está na mesa de novo', 'CLAUDE' in dono.inner_text('#canalFaixa').upper())
    dono.click('[data-act=tvParar]'); dono.wait_for_timeout(1200); dono.goto('http://lafouch-teste:8897/index.html?r=%d#test' % time.time()); dono.wait_for_function('window.__LF', timeout=60000); dono.wait_for_timeout(2500)
    dono.evaluate("t=>window.__LF.setView(t)", 'reuniao'); dono.wait_for_timeout(1500)
    caso('os chamados também voltam (a grade igual)', dono.evaluate("()=>JSON.stringify(window.__LF.S.reuChama||[])") != '[]')
    caso('fechou a mesa e reiniciou: ela NÃO volta (fechada é fechada)', 'fechada' in dono.inner_text('#v-reuniao'))
    bd.close()
print('%d/%d' % (ok, len(casos))); sys.exit(0 if ok == len(casos) else 1)
