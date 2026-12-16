# ARGUS · setor App · roda DENTRO do Android emulado (GitHub), ligado ao WebView do APK pelo adb + CDP.
# Usa os MESMOS códigos do simulador (motor/js/: base, relógio, retrato, família, tempo) e a mesma loja de teste.
# Para cada retrato: abre a tela com a loja e o relógio parado, guarda as peças e o print real do Android; na letra 1× mede também
# o tempo com a loja cheia (abrir e cada toque), porque no celular o app é mais lento que no simulador de PC.
import os, sys, json, re, time, subprocess, urllib.request, glob, datetime
B = os.path.dirname(os.path.abspath(__file__)); ARG = os.path.dirname(os.path.dirname(B)); sys.path.insert(0, os.path.join(ARG, 'motor'))
import websocket, loja, perigo, dedo, tempo, mundo
from js import js
OUT, TEMA, LETRA = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(OUT, exist_ok=True)
def adb(*a): return subprocess.run(['adb'] + list(a), capture_output=True, text=True).stdout
def conecta():
    m = []
    for i in range(30):
        pid = adb('shell', 'pidof', 'com.lafouch.app').strip().split(' ')[0]
        socks = re.findall(r'@(webview_devtools_remote_(\d+))', adb('shell', 'cat', '/proc/net/unix'))
        m = [a for a, b in socks if b == pid] or [a for a, b in socks]
        if m: break
        time.sleep(2)
    adb('forward', 'tcp:9222', 'localabstract:' + m[0])
    for i in range(30):
        try:
            ps = [p for p in json.load(urllib.request.urlopen('http://127.0.0.1:9222/json')) if p.get('type') == 'page']
            if ps: return websocket.create_connection(ps[0]['webSocketDebuggerUrl'], timeout=60, suppress_origin=True)
        except Exception: pass
        time.sleep(2)
ws = conecta(); N = [0]
def cdp(m, **p):
    N[0] += 1; ws.send(json.dumps({'id': N[0], 'method': m, 'params': p}))
    while True:
        r = json.loads(ws.recv())
        if r.get('id') == N[0]: return r
def ev(code, arg=None):
    r = cdp('Runtime.evaluate', expression='(' + code + ')(' + (json.dumps(arg) if arg is not None else '') + ')', returnByValue=True, awaitPromise=True)
    if 'exceptionDetails' in r.get('result', {}): return {'_erro': str(r['result']['exceptionDetails'])[:200]}
    return r.get('result', {}).get('result', {}).get('value')
def espera(code, t=40):
    for i in range(t * 4):
        try:
            if ev(code) is True: return True
        except Exception: pass
        time.sleep(.25)
    return False
MAO = dedo.Mao(ev, lambda m, p: cdp(m, **p))   # o dedo de verdade no WebView do APK (motor/dedo.py)
T0 = int(datetime.datetime.fromisoformat(loja.DATA).timestamp() * 1000)
cdp('Page.enable')
# sem internet de fora, como no simulador (o simulador recusa tudo que não é o próprio app): senão o app busca a cotação de verdade e os números mudam
cdp('Network.enable'); cdp('Network.setBlockedURLs', urls=mundo.bloqueio_android())   # a rede do mundo fixo (motor/mundo.py)
for s in (js('base'), js('relogio').replace('__T0__', str(T0))): cdp('Page.addScriptToEvaluateOnNewDocument', source=s)
base = ev("()=>location.href.split('#')[0].split('?')[0]"); ORIGEM = ev("()=>location.origin")
QUIETA = ORIGEM + '/version.json'   # a página quieta da limpeza: da origem do app, mas sem o app (abre)
# o TEMPO DE MENTIRA da foto (dono 30/11 08:30; motor/js/tempo_mentira.js): entra só nas aberturas de FOTO; nas de tempo e toque, sai
_FOTO = [js('tempo_mentira_lib'), js('tempo_mentira').replace('__T0__', str(T0))]; _FOTO_IDS = []
def modo_foto(sim):
    if sim and not _FOTO_IDS: _FOTO_IDS.extend(cdp('Page.addScriptToEvaluateOnNewDocument', source=s)['result']['identifier'] for s in _FOTO)
    if not sim:
        for i in _FOTO_IDS: cdp('Page.removeScriptToEvaluateOnNewDocument', identifier=i)
        del _FOTO_IDS[:]
def anda(ms):
    """FOTO: o tempo de mentira anda ms em passos de 0,1 s (o mesmo de motor/abrir.py: anda); sem ele, espera a tela parar."""
    if not ev("()=>!!window.__argusTempo"): return parada()
    for _ in range(max(1, ms // 100)): ev("(ms)=>window.__argusTempo.avanca(ms)", 100); time.sleep(.02)
    ev("()=>window.__argus.parar()")
PASSOS_ERRO = []   # o resultado de cada passo (dono 30/11 08:30): o passo que falha fica gravado — nunca some
def parada():
    """Espera a tela PARAR de mudar (motor/js/base.js: vigia/parou — 150 ms sem mudança, no máximo 15 s), não um tempo fixo."""
    ev("()=>window.__argus.vigia()"); return ev("()=>window.__argus.parou()")
def abre(cen, passos, foto=False):
    del PASSOS_ERRO[:]; modo_foto(foto)
    # começa LIMPO, como o simulador (cada abertura é um contexto novo lá): o WebView do APK guarda tudo entre aberturas — a cotação que
    # o app buscou, a loja cheia das medidas de tempo, o que mudou com o dia — e isso vazava para a tela seguinte (OBRA 01/12: Câmbio,
    # Ajustes, Caixa, Reservas só no escuro, que é o tema das medidas). Apaga tudo da origem do app e põe a loja do retrato.
    # A limpeza é feita numa página QUIETA da mesma origem (um arquivo do app, sem o app rodando): com o app aberto, o que ele grava
    # sozinho depois de abrir (no APK, o lf_boas da atualização ao vivo, PC 06/12) caía depois da limpeza e parecia vazamento.
    d = loja.cenario(cen); cdp('Page.navigate', url=QUIETA); espera("()=>document.readyState==='complete'&&!window.__LF")
    cdp('Storage.clearDataForOrigin', origin=ORIGEM, storageTypes='all')
    guardado = ev(loja.POE, [loja.CHAVE, d['ls'], d['big']]); t = time.time()
    sujo = mundo.confere([True, True, True, 1], guardado=guardado)   # MUNDO FIXO: a abertura não começou limpa = a tela não vale
    if sujo: PASSOS_ERRO.append(sujo[0]); return 0
    cdp('Page.navigate', url=base + '?b=%d#test' % N[0])
    if foto:   # o app só anda quando o tempo de mentira anda
        espera("()=>!!window.__argus&&!!window.__argusTempo")
        for _ in range(200):
            if ev("()=>!!window.__LF"): break
            anda(100)
    if not espera("()=>!!window.__LF&&!!window.__argus"): PASSOS_ERRO.append('o app não abriu em 40 s'); return int((time.time() - t) * 1000)
    ms = int((time.time() - t) * 1000); anda(1200) if foto else parada()
    for k, p in enumerate(passos, 1):
        r = ev(p)
        if isinstance(r, dict) and '_erro' in r: PASSOS_ERRO.append('passo %d de %d falhou: %s' % (k, len(passos), r['_erro'][:160])); break   # tela errada: não segue
        anda(1000) if foto else parada()
    if foto: anda(500); ev(js('foto'))   # pronta para a foto (motor/js/foto.js)
    return ms
pasta = os.environ.get('ARGUS_RETRATOS') or os.path.join(ARG, 'retratos', 'app')
retratos = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(pasta, '*.json')))] or [{'id': 'inicio', 'tela': 'Início', 'passos': [], 'cenario': 'normal'}]
json.dump({'tema': TEMA, 'letra': LETRA, 'tela_css': ev("()=>[innerWidth,innerHeight,screen.width,screen.height,devicePixelRatio]"), 'ua': ev("()=>navigator.userAgent"), 'conectado': ev("()=>navigator.onLine")},
          open(os.path.join(OUT, 'info-%s-%s.json' % (TEMA, LETRA)), 'w'))
for pl in retratos:
    abre(pl.get('cenario') or 'normal', pl['passos'], foto=True)
    if PASSOS_ERRO:   # a tela não chegou onde o retrato diz: grava o motivo e NÃO fotografa a tela errada
        json.dump({'id': pl['id'], 'tela': pl['tela'], 'passos_erro': list(PASSOS_ERRO)}, open(os.path.join(OUT, '%s-%s-%s.json' % (pl['id'], TEMA, LETRA)), 'w'), ensure_ascii=False); print('NÃO ABRE', pl['id'], PASSOS_ERRO[0], flush=True); continue
    r = {'id': pl['id'], 'tela': pl['tela'], 'titulo': ev("()=>window.__argus.titulo()"), 'pecas': ev(js('retrato')), 'familia': ev(js('familia')), 'versao': ev(js('versao'))}
    nome = '%s-%s-%s' % (pl['id'], TEMA, LETRA)
    open(os.path.join(OUT, nome + '.png'), 'wb').write(subprocess.run(['adb', 'exec-out', 'screencap', '-p'], capture_output=True).stdout)   # a foto É desta abertura (antes das de tempo)
    json.dump(r, open(os.path.join(OUT, nome + '.json'), 'w'), ensure_ascii=False)   # já vale, mesmo que o tempo abaixo estoure o prazo
    if LETRA == '1.0' and TEMA == 'escuro':   # tempo no Android, com a loja cheia
        r['tempo'] = {'abrir_ms': abre('cheio', pl['passos']), 'toques': [], 'sozinha': tempo.muda_sozinha(MAO)}
        toc = (ev(js('tocaveis')) or []) if r['tempo']['sozinha'] <= tempo.SOZINHA_MAX else []   # tela que não para (laço): os toques não conferem nada (uma causa, um achado)
        for t in toc:
            if perigo.perigoso(t): continue
            abre('cheio', pl['passos']); r['tempo']['toques'].append((t['nome'], tempo.toque_ms(MAO, t['i'])))
    json.dump(r, open(os.path.join(OUT, nome + '.json'), 'w'), ensure_ascii=False)
    print('ok', nome, flush=True)
