import sys, json, time, urllib.request
sys.path[:0] = ['/home/claude/lafouch/work/kit', '/home/claude/lafouch/work/argus/motor']
import kit, esboco
from playwright.sync_api import sync_playwright
esboco.serve('/home/claude/lafouch/www', 8898)
FS = 'http://127.0.0.1:8080/v1/projects/lafouch-teste/databases/(default)/documents'
def adm(metodo, cam, corpo=None):
    r = urllib.request.Request(FS + cam, data=json.dumps(corpo).encode() if corpo else None, method=metodo, headers={'Content-Type': 'application/json', 'Authorization': 'Bearer owner'})
    try: return json.load(urllib.request.urlopen(r))
    except urllib.error.HTTPError as e: return {'http': e.code, 'msg': e.read()[:200].decode()}
def fs(v):
    if isinstance(v, bool): return {'booleanValue': v}
    if isinstance(v, int): return {'integerValue': str(v)}
    return {'stringValue': v}
def rota(r):
    u = r.request.url
    if u.startswith('https://firestore.googleapis.com/'): return r.fulfill(response=r.fetch(url=u.replace('https://firestore.googleapis.com', 'http://127.0.0.1:8080')))
    if u.startswith(('https://identitytoolkit.googleapis.com/', 'https://securetoken.googleapis.com/')): return r.fulfill(response=r.fetch(url=u.replace('https://', 'http://127.0.0.1:9099/')))
    if u.startswith('https://firebasestorage.googleapis.com/'): return r.fulfill(response=r.fetch(url=u.replace('https://firebasestorage.googleapis.com', 'http://127.0.0.1:9199')))
    if u.startswith(('http://localhost', 'http://127.', 'http://lafouch-teste', 'data:')): return r.continue_()
    return r.abort()
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=kit.sim.EXE, args=kit.sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = kit.sim.contexto(b, 407, 832, toque=True, dpr=2, lingua='pt-BR', escuro=True, sem_trabalhador=True)
    c.route('**/*', rota); c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    # o plugin nativo LfFoto só existe no APK: aqui, um de mentira que devolve um JPEG de verdade (desenhado num canvas)
    c.add_init_script("window.Capacitor=window.Capacitor||{};window.Capacitor.Plugins=Object.assign(window.Capacitor.Plugins||{},{LfFoto:{tela:()=>{const v=document.createElement('canvas');v.width=540;v.height=1100;const x=v.getContext('2d');x.fillStyle='#0f1216';x.fillRect(0,0,540,1100);x.fillStyle='#fff';x.font='40px sans-serif';x.fillText('LaFouch Teste',40,80);return Promise.resolve({jpg:v.toDataURL('image/jpeg',0.8).split(',')[1],largura:540,altura:1100})}}})")
    pg = c.new_page(); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    pg.goto('http://lafouch-teste:8898/index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(1200)
    pg.evaluate("()=>__LF.ACT.view('ajustes')"); pg.wait_for_timeout(600)
    linha = pg.evaluate("()=>{const r=document.querySelector('[data-k=tv]');return r?r.innerText.replace(/\\s+/g,' '):null}")
    pg.evaluate("()=>__LF.ACT.tvTeste()"); pg.wait_for_timeout(2500)
    cod = pg.evaluate("()=>{const t=document.querySelector('.tvCod');return t?t.textContent.replace(/\\s/g,''):''}")
    sala = adm('GET', '/salas/' + cod)
    print('linha:', linha, '| código:', cod, '| sala:', {k: list(v.values())[0] for k, v in sala.get('fields', {}).items()} if 'fields' in sala else sala)
    # a sessão (aqui, o dono do emulador) liga a sala, como a porta salaEntra faria
    print('liga:', 'http' not in adm('PATCH', '/salas/%s?updateMask.fieldPaths=estado' % cod, {'fields': {'estado': fs('ligada')}}))
    pg.evaluate("()=>__LF.setView('inicio')"); pg.wait_for_timeout(500); NOME = pg.evaluate("()=>{const a=document.createElement('script');return [...document.querySelectorAll('#v-inicio [data-act]')].map(e=>(e.getAttribute('aria-label')||e.innerText||'').replace(/\\s+/g,' ').trim().slice(0,60)).filter(Boolean)[0]}"); print('toca em:', NOME)
    ORD = [{'faz': 'view', 'id': 'inicio'}, {'faz': 'coleta', 'modo': 'retrato'}, {'faz': 'toca', 'nome': NOME}, {'faz': 'eval', 'texto': 'alert(1)'},
           {'faz': 'espera', 'ms': 300}, {'faz': 'foto'}, {'faz': 'fim', 'total': 7, 'difs': 1}]
    for i, o in enumerate(ORD, 1):
        f = {k: fs(v) for k, v in o.items()}; f['n'] = fs(i)
        adm('PATCH', '/salas/%s/ordens/%04d' % (cod, i), {'fields': f})
    for _ in range(30):
        pg.wait_for_timeout(1000)
        rs = adm('GET', '/salas/%s/respostas' % cod).get('documents', [])
        if len(rs) == len(ORD): break
    for d in rs:
        F = d['fields']; v = {k: list(x.values())[0] for k, x in F.items() if k != 'coleta'}
        if 'coleta' in F: v['coleta'] = 'pecas=%d titulo=%s' % (len(F['coleta']['mapValue']['fields']['pecas']['arrayValue'].get('values', [])), F['coleta']['mapValue']['fields']['titulo']['stringValue'])
        print('  resposta', v)
    sala = adm('GET', '/salas/' + cod)
    print('sala no fim:', {k: list(v.values())[0] for k, v in sala['fields'].items() if k in ('estado', 'passo', 'total', 'difs', 'agora')})
    print('faixa:', pg.evaluate("()=>{const f=document.getElementById('canalFaixa');return [f.textContent,f.className]}"), '| tela:', pg.evaluate("()=>__LF.S.view"))
    pg.evaluate("()=>__LF.ACT.view('ajustes')"); pg.wait_for_timeout(500); print('linha no fim:', pg.evaluate("()=>document.querySelector('[data-k=tv]').innerText.replace(/\\s+/g,' ')"))
    # Novo código apaga a sala velha
    pg.evaluate("()=>__LF.ACT.tvNovo()"); pg.wait_for_timeout(2500); cod2 = pg.evaluate("()=>document.querySelector('.tvCod').textContent.replace(/\\s/g,'')")
    print('novo código:', cod2 != cod, '| a velha some:', adm('GET', '/salas/' + cod).get('http') == 404, '| a nova existe:', 'fields' in adm('GET', '/salas/' + cod2))
    print('erros:', E[:3]); b.close()
    # o oficial (localhost) não tem nada disso
    b = pw.chromium.launch(executable_path=kit.sim.EXE, args=kit.sim.ARGS); c = kit.sim.contexto(b, 407, 832, toque=True, dpr=2, lingua='pt-BR', escuro=True, sem_trabalhador=True)
    c.route('**/*', rota); pg = c.new_page(); pg.goto('http://localhost:8898/index.html#test'); pg.wait_for_function('window.__LF', timeout=20000); pg.wait_for_timeout(800)
    pg.evaluate("()=>__LF.ACT.view('ajustes')"); pg.wait_for_timeout(500)
    print('oficial:', pg.evaluate("()=>[!!document.querySelector('[data-k=tv]'), typeof __LF.ACT.tvTeste, typeof window.__argus]")); b.close()
