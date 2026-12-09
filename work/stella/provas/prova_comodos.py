# PROVA (regra 12e) — A REUNIÃO NOVA, os CÔMODOS (Fila 144, work/esbocos/reuniao-nova): no app montável (base + mudanca.patch), no
# celular do dono simulado (aparelhos.DONO, só escuro, letra 1×). O simulador é só o filtro; a prova de verdade é no celular dele (18b).
#   1. ordem de sessão (view, aba, toca, rola, digita) NÃO muda a tela do dono (S.view, a rolagem) — muda o cômodo dela;
#   2. a câmera mostra o cômodo (o iframe à vista, em miniatura, sobre a vaga do cartão; a etiqueta diz a tela do cômodo);
#   3. 'chama' → o aviso do topo "Senhor, venha ver: <tela> › <botão>" · Ir › → entra no cômodo (a visita, o dedo entra) · ‹ volta à
#      tela de antes;  4. B (dono 09/12): a foto é a do CÔMODO, tirada por ele (sem mexer na tela do dono) e fiel à tela (pixel a
#      pixel, na visita); a do aparelho (a tela do dono) a qualquer hora, sem puxá-lo;  5. D (dono 09/12): o cômodo GUARDA de verdade (pela casa: o aparelho,
#      os outros cômodos; a chave do dono fica) e ponto → mudança → desfaz = o ponto · refaz = o depois, 3 vezes seguidas;
#   6. reduzir movimento: a visita entra sem animar;  7. a memória com 3 cômodos (JS heap do app + dos 3 cômodos).
#   python3 work/stella/provas/prova_comodos.py [--patch <mudanca.patch>]   → "N/N" e os números
import sys, os, json, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
R = casa.raiz()
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
PATCH = sys.argv[sys.argv.index('--patch') + 1] if '--patch' in sys.argv else R + '/work/esbocos/reuniao-nova/mudanca.patch'
BASE = open(R + '/work/esbocos/reuniao-nova/base.txt').read().strip()
WWW = esboco._monta('/tmp/prova_comodos', BASE, os.path.abspath(PATCH)); PORTA = 8897
esboco.serve(WWW, PORTA)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
OK = []
def prova(nome, cond, extra=''):
    OK.append(bool(cond)); print(('ok   ' if cond else 'FALHA') + ' ' + nome + (' · ' + extra if extra else ''))
def abre(pw, reduz=False):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--enable-precise-memory-info'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO, movimento=False if reduz else None)
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))   # sem nuvem nenhuma (nem o login nem a subida da foto)
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % PORTA
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    return b, pg, E
# a mesa aberta com 3 sessões (sem a nuvem: o mesmo estado que a ronda põe) e os cômodos chegando
MESA = "s=>{window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000,sessoes:s});}"
CHEGARAM = "n=>document.querySelectorAll('#comodos iframe').length===n&&[...document.querySelectorAll('#comodos iframe')].every(f=>f.contentWindow.__lfComodo)"
ORDEM = "o=>window.__tvCumpre(o)"
def tela(pg, v): pg.evaluate("t=>window.__LF.setView(t)", v); pg.wait_for_timeout(700)
def cam(pg, ses):   # a câmera da sessão: o iframe à vista, sobre a vaga, em miniatura
    return pg.evaluate("""s=>{const f=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo='+s)),v=[...document.querySelectorAll('.cmdVaga[data-cmd="'+s+'"]')].find(x=>x.getClientRects().length);
      if(!f||!v)return null;const a=f.getBoundingClientRect(),b=v.getBoundingClientRect(),e=v.closest('.saMon')&&v.closest('.saMon').querySelector('.saEt');
      return {vis:getComputedStyle(f).visibility,dentro:a.left>=b.left-1&&a.right<=b.right+1&&a.top>=b.top-1&&a.bottom<=b.bottom+1,esc:a.width/innerWidth,et:e?e.innerText:'',view:f.contentWindow.__LF.S.view}}""", ses)
with sync_playwright() as pw:
    b, pg, E = abre(pw)
    tela(pg, 'estoque'); pg.evaluate("()=>window.scrollTo(0,300)"); y0 = pg.evaluate("()=>scrollY")
    cdp = pg.context.new_cdp_session(pg); cdp.send('Performance.enable')
    def medida():   # a memória do aparelho inteiro (o app e os cômodos moram no mesmo heap: a mesma origem), depois da coleta de lixo
        cdp.send('HeapProfiler.collectGarbage'); pg.wait_for_timeout(300)
        m = {x['name']: x['value'] for x in cdp.send('Performance.getMetrics')['metrics']}; return m['JSHeapUsedSize'] / 1e6, int(m['Nodes']), int(m['Documents'])
    m0 = medida()
    pg.evaluate(MESA, ['ARGUS', 'ESBOCO', 'APP']); pg.wait_for_function(CHEGARAM, arg=3, timeout=30000)
    # 1. as ordens vão para o cômodo de quem mandou
    r1 = pg.evaluate(ORDEM, {'n': 1, 'faz': 'view', 'id': 'ajustes', 'sessao': 'ESBOCO'})
    r2 = pg.evaluate(ORDEM, {'n': 2, 'faz': 'view', 'id': 'vendas', 'sessao': 'APP'})
    r3 = pg.evaluate(ORDEM, {'n': 3, 'faz': 'rola', 'y': 400, 'sessao': 'ESBOCO'})
    co = pg.evaluate(ORDEM, {'n': 4, 'faz': 'coleta', 'modo': 'retrato', 'sessao': 'ESBOCO'})   # o retrato é do cômodo (Ajustes)
    nomes = pg.evaluate("()=>{const w=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo=ESBOCO')).contentWindow;return w.__argus.tocaveis().map(e=>w.__argus.nome(e))}")
    alvo = next((n for n in nomes if 'Sincroniza' in n), nomes[0] if nomes else '')
    r4 = pg.evaluate(ORDEM, {'n': 5, 'faz': 'toca', 'nome': alvo, 'sessao': 'ESBOCO'})
    pg.evaluate(ORDEM, {'n': 5, 'faz': 'view', 'id': 'ajustes', 'sessao': 'ESBOCO'})
    prova('coleta e toca cumpridos no cômodo', co.get('ok') and r4.get('ok'), 'toca "%s": %s' % (alvo[:30], r4.get('erro', 'ok')))
    dono = pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY})")
    sv = pg.evaluate("()=>Object.fromEntries([...document.querySelectorAll('#comodos iframe')].map(f=>[f.src.split('comodo=')[1].split('#')[0],(f.contentWindow.__LF?f.contentWindow.__LF.S.view:'SEM:'+f.contentWindow.location.href)]))")
    prova('ordem de sessão não muda S.view do dono', dono['v'] == 'estoque', 'dono em %s · cômodos %s' % (dono['v'], sv))
    prova('ordem de sessão não rola a tela do dono', abs(dono['y'] - y0) < 2, 'y %s → %s' % (y0, dono['y']))
    prova('a ordem mudou o cômodo de quem mandou', sv.get('ESBOCO') == 'ajustes' and sv.get('APP') == 'vendas' and sv.get('ARGUS') != 'ajustes', json.dumps(sv))
    prova('a resposta diz a tela do cômodo', r1.get('ok') and r1.get('tela') == 'ajustes' and r2.get('tela') == 'vendas', '%s %s' % (r1, r2))
    rx = pg.evaluate(ORDEM, {'n': 50, 'faz': 'view', 'id': 'ajustes', 'sessao': ''})
    prova('ordem sem sessão é recusada (não cai na tela do dono)', rx.get('ok') is False and pg.evaluate("()=>window.__LF.S.view") == 'estoque', rx.get('erro', ''))
    # 2. a câmera mostra o cômodo (o escritório do Argus e a sala de reunião)
    tela(pg, 'argus'); pg.wait_for_timeout(600); c = cam(pg, 'ESBOCO')
    prova('a câmera do escritório mostra o cômodo ao vivo', c and c['vis'] == 'visible' and c['dentro'] and c['esc'] < 0.5 and c['view'] == 'ajustes', json.dumps(c, ensure_ascii=False))
    tela(pg, 'mesa'); pg.evaluate("()=>document.querySelector('.reuGrade').scrollIntoView({block:'center'})"); pg.wait_for_timeout(600); cg = cam(pg, 'ESBOCO')
    prova('a câmera da sala de reunião mostra o cômodo e a etiqueta diz a tela dele', cg and cg['vis'] == 'visible' and cg['dentro'] and ' em ' in cg['et'], json.dumps(cg, ensure_ascii=False))
    tela(pg, 'argus')
    pg.evaluate(ORDEM, {'n': 6, 'faz': 'view', 'id': 'clientes', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(400); c2 = cam(pg, 'ESBOCO')
    prova('a câmera acompanha a ordem (ao vivo, sem foto)', c2 and c2['view'] == 'clientes' and pg.evaluate("()=>!document.querySelector('.saMon img[src^=blob], .saMon video')"), c2 and c2['et'])
    pg.evaluate(ORDEM, {'n': 7, 'faz': 'view', 'id': 'ajustes', 'sessao': 'ESBOCO'})
    # 4. B (dono 09/12): o cômodo tira a PRÓPRIA foto, sem chamar o dono e sem mexer na tela dele
    tela(pg, 'estoque'); pg.evaluate("()=>window.scrollTo(0,300)"); antes = pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY,t:document.querySelector('.lfTopo')?1:0})")
    rf = pg.evaluate(ORDEM, {'n': 8, 'faz': 'foto', 'sessao': 'ESBOCO'})   # a casa leva à nuvem: aqui sem nuvem, então a falha só pode ser a da subida
    depois = pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY,t:document.querySelector('.lfTopo')?1:0})")
    prova('a ordem foto fotografa o cômodo (a porta não pede o dono nem o APK; só falta a nuvem, que aqui não há)', not any(x in rf.get('erro', '') for x in ('cômodo', 'APK', 'senhor')), rf.get('erro', '') or 'ok')
    prova('a foto do cômodo não mexe na tela do dono (a tela, a rolagem, nenhum aviso)', antes == depois, '%s → %s' % (antes, depois))
    ra = pg.evaluate(ORDEM, {'n': 9, 'faz': 'foto', 'aparelho': True, 'sessao': 'ESBOCO'})
    depois2 = pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY,t:document.querySelector('.lfTopo')?1:0})")
    prova('foto do aparelho com o dono FORA do cômodo = a tela dele (passa da porta: só falta o APK), a tela não muda (ver nunca puxa)', 'APK' in ra.get('erro', '') and 'chama' not in ra.get('erro', '') and depois2 == antes, '%s · %s → %s' % (ra.get('erro', ''), antes, depois2))
    FOTO = "s=>[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo='+s)).contentWindow.__lfComodo.retrata().then(r=>r.jpg)"
    jpg = pg.evaluate(FOTO, 'ESBOCO')
    dim = pg.evaluate("j=>new Promise(ok=>{const i=new Image();i.onload=()=>ok([i.width,i.height]);i.src='data:image/jpeg;base64,'+j})", jpg)
    ch = pg.evaluate("()=>{const f=document.querySelector('#comodos iframe');return [Math.round(parseFloat(f.style.width)*devicePixelRatio),Math.round(parseFloat(f.style.height)*devicePixelRatio)]}")
    prova('a foto do cômodo: JPEG do tamanho da tela dele (na densidade do aparelho), < 400 KB', dim == ch and len(jpg) * 3 / 4 < 400 * 1024, '%s px (cômodo %s) · %.0f KB' % (dim, ch, len(jpg) * 3 / 4 / 1024))
    # 3. chama → aviso → Ir › → entra → ‹ volta
    tela(pg, 'estoque')
    rc = pg.evaluate(ORDEM, {'n': 9, 'faz': 'chama', 'tela': 'Ajustes', 'nome': 'Sincronização', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(700)
    av = pg.evaluate("()=>{const t=document.querySelector('.lfTopo');return t?{tx:t.innerText,bt:(t.querySelector('button')||{}).innerText}:null}")
    prova('chama → o aviso do topo', rc.get('ok') and av and 'Senhor, venha ver: Ajustes › Sincronização' in av['tx'] and av['bt'] == 'Ir ›', json.dumps(av, ensure_ascii=False))
    prova('chama não muda a tela do dono', pg.evaluate("()=>window.__LF.S.view") == 'estoque')
    pg.wait_for_timeout(5000)
    prova('o chamado fica até o senhor tocar', pg.evaluate("()=>!!document.querySelector('.lfTopo:not(.sai)')"))
    pg.locator('.lfTopo button').click(); pg.wait_for_timeout(900)
    vi = pg.evaluate("""()=>{const f=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo=ESBOCO')),a=f.getBoundingClientRect(),v=document.querySelector('#v-reucam .nvVs');
      return {view:window.__LF.S.view,vez:window.__LF.S.reuVez,w:a.width,left:a.left,top:a.top,dentro:getComputedStyle(f).pointerEvents,volta:v?v.innerText:'',cv:f.contentWindow.__LF.S.view}}""")
    prova('Ir › entra no cômodo de quem chamou (a tela inteira, o dedo entra)', vi['view'] == 'reucam' and vi['vez'] == 'ESBOCO' and abs(vi['w'] - W) < 2 and abs(vi['top']) < 1 and vi['dentro'] == 'auto' and vi['cv'] == 'ajustes', json.dumps(vi, ensure_ascii=False))
    prova('o ‹ diz de onde o dono veio', vi['volta'].replace(' ', '') not in ('', '‹Início'), vi['volta'])
    # B: a foto do cômodo é FIEL à tela: com o senhor no cômodo (a tela inteira, escala 1), o que o aparelho mostra × a foto que o
    # cômodo tirou de si — pixel a pixel (a do simulador; no celular a mesma conta, com a foto do aparelho: foto {aparelho:true})
    pg.wait_for_timeout(900)
    rq = pg.evaluate("()=>{const r=document.querySelector('#comodos iframe[src*=\"comodo=ESBOCO\"]').getBoundingClientRect();return {x:r.left,y:r.top,width:r.width,height:r.height}}")
    import base64
    tela_png = base64.b64encode(pg.screenshot(clip=rq)).decode(); jpg2 = pg.evaluate(FOTO, 'ESBOCO')
    fiel = pg.evaluate("""([a,b])=>Promise.all([a,b].map(u=>new Promise(ok=>{const i=new Image();i.onload=()=>ok(i);i.src=u}))).then(([x,y])=>{
      const W=x.width,H=x.height,c=new OffscreenCanvas(W,H).getContext('2d');c.drawImage(x,0,0);const A=c.getImageData(0,0,W,H).data;c.drawImage(y,0,0,W,H);const B=c.getImageData(0,0,W,H).data;
      let fora=0,soma=0;for(let i=0;i<A.length;i+=4){const d=Math.max(Math.abs(A[i]-B[i]),Math.abs(A[i+1]-B[i+1]),Math.abs(A[i+2]-B[i+2]));soma+=d;if(d>40)fora++}
      return {px:W*H,fora:fora/(W*H),media:soma/(W*H)}})""", ['data:image/png;base64,' + tela_png, 'data:image/jpeg;base64,' + jpg2])
    open('/tmp/prova_comodos_tela.png', 'wb').write(base64.b64decode(tela_png)); open('/tmp/prova_comodos_foto.jpg', 'wb').write(base64.b64decode(jpg2))
    prova('a foto do cômodo bate com a tela (≥ 98%% dos pixels iguais; diferença média < 6 de 255)', fiel['fora'] < 0.02 and fiel['media'] < 6,
          '%.2f%% dos pixels diferentes · média %.1f (fotos: /tmp/prova_comodos_tela.png × /tmp/prova_comodos_foto.jpg)' % (fiel['fora'] * 100, fiel['media']))
    rf2 = pg.evaluate(ORDEM, {'n': 10, 'faz': 'foto', 'aparelho': True, 'sessao': 'ESBOCO'})
    prova('com o dono no cômodo, a foto do aparelho passa da porta (a dele: precisa do APK)', 'APK' in rf2.get('erro', ''), rf2.get('erro', ''))
    # o dedo do dono dentro do cômodo: tocar em algo lá muda o cômodo, não a casa dele
    pg.locator('#v-reucam .nvVs').click(); pg.wait_for_timeout(900)
    dv = pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY})")
    prova('‹ volta à tela de antes', dv['v'] == 'estoque', json.dumps(dv))
    # 5. D (dono 09/12): o cômodo GUARDA de verdade (pela casa) e o PONTO: ponto → mudança → desfaz = o ponto · refaz = o depois, 3 vezes
    pg.evaluate("()=>{window.__LF.S.nuvem={rt:'chave-do-dono'};window.__LF.salvarAgora()}"); pg.wait_for_timeout(600)
    sv2 = pg.evaluate("()=>[...document.querySelectorAll('#comodos iframe')].map(f=>f.contentWindow.__LF.S.nuvem&&f.contentWindow.__LF.S.nuvem.rt||'')")
    prova('o cômodo não tem as chaves da nuvem do dono', all(x == '' for x in sv2))
    CASA = "()=>JSON.parse(window.__LF.backupDados()).d"
    def no_comodo(s): return "()=>JSON.parse([...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo=" + s + "')).contentWindow.__LF.backupDados()).d"
    GUARDADO = "()=>{const d=JSON.parse(localStorage.getItem('lafouch_demo_v1'));return {items:d.items,nuvem:d.nuvem}}"
    # a MUDANÇA, feita pela sessão no cômodo dela por uma ORDEM (toca): um botão como os do app (mexe nos dados e saveSoon), inclusive
    # uma foto — o cômodo leva à casa o que a ordem mudou
    BOTAO = """([s,i])=>{const w=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo='+s)).contentWindow,d=w.document,S=w.__LF.S;
      let b=d.getElementById('provaMuda');if(!b){b=d.createElement('button');b.id='provaMuda';b.type='button';b.textContent='Prova muda';b.style.cssText='position:fixed;left:20px;top:200px;z-index:9;min-height:44px';d.body.appendChild(b)}
      b.onclick=()=>{S.items[0].q=(+S.items[0].q||0)+i;S.items.push(Object.assign({},S.items[1],{ref:'PROVA'+i}));S.fotos['PROVA'+i+'|x']='data:image/jpeg;base64,AAAA';w.__LF.saveSoon()}}"""
    def MUDA_(volta):
        global n
        pg.evaluate(BOTAO, ['ESBOCO', volta]); r = pg.evaluate(ORDEM, {'n': n, 'faz': 'toca', 'nome': 'Prova muda', 'sessao': 'ESBOCO'}); n += 1; return r
    r = pg.evaluate(ORDEM, {'n': 20, 'faz': 'desfaz', 'sessao': 'ESBOCO'})
    prova('desfaz sem ponto é recusado (diz o que fazer)', r.get('ok') is False and 'ponto' in r.get('erro', ''), r.get('erro', ''))
    r = pg.evaluate(ORDEM, {'n': 21, 'faz': 'ponto', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(300)
    PONTO = pg.evaluate(CASA)
    prova('ponto marcado (e guardado no aparelho: IndexedDB estado/ponto:ESBOCO)', r.get('ok') and pg.evaluate("()=>new Promise(ok=>{const q=indexedDB.open('lafouch-fotos');q.onsuccess=()=>{const g=q.result.transaction('estado').objectStore('estado').get('ponto:ESBOCO');g.onsuccess=()=>ok(!!(g.result&&g.result.antes))}})"), r.get('erro', ''))
    r = pg.evaluate(ORDEM, {'n': 22, 'faz': 'refaz', 'sessao': 'ESBOCO'})
    prova('refaz sem desfaz antes é recusado', r.get('ok') is False and 'desfa' in r.get('erro', ''), r.get('erro', ''))
    n = 23
    for volta in (1, 2, 3):
        rm = MUDA_(volta); pg.wait_for_timeout(900)   # a casa guarda em 400 ms (saveSoon) e passa aos cômodos
        if not rm.get('ok'): print('toca Prova muda:', rm)
        DEPOIS = pg.evaluate(CASA); g = pg.evaluate(GUARDADO)
        prova('%dª volta · a mudança do cômodo foi GUARDADA de verdade (a casa e o aparelho) e chegou ao outro cômodo; a chave do dono ficou' % volta,
              DEPOIS != PONTO and DEPOIS['items'] == pg.evaluate(no_comodo('ESBOCO'))['items'] and g['items'] == DEPOIS['items'] and pg.evaluate(no_comodo('APP'))['items'] == DEPOIS['items'] and g['nuvem'].get('rt') == 'chave-do-dono',
              '%d → %d peças · aparelho %d · APP %d · chave %s' % (len(PONTO['items']), len(DEPOIS['items']), len(g['items']), len(pg.evaluate(no_comodo('APP'))['items']), g['nuvem'].get('rt')))
        for faz, alvo in (('desfaz', PONTO), ('refaz', DEPOIS), ('desfaz', PONTO)):
            r = pg.evaluate(ORDEM, {'n': n, 'faz': faz, 'sessao': 'ESBOCO'}); n += 1; pg.wait_for_timeout(1000)
            casa, g, co = pg.evaluate(CASA), pg.evaluate(GUARDADO), pg.evaluate(no_comodo('ESBOCO'))
            prova('%dª volta · %s = %s (a casa, o aparelho e o cômodo; as fotos exatas)' % (volta, faz, 'o ponto' if alvo is PONTO else 'o depois'),
                  r.get('ok') and casa == alvo and g['items'] == alvo['items'] and co == alvo and g['nuvem'].get('rt') == 'chave-do-dono',
                  r.get('erro', '') or '%d peças · %d fotos' % (len(casa['items']), len(casa.get('fotos', {}))))
    prova('a tela do dono não mudou com o ponto (a mesma tela)', pg.evaluate("()=>window.__LF.S.view") == 'estoque')
    pg.evaluate("()=>{const w=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo=ESBOCO')).contentWindow;w.__LF.S.items[0].q=999;w.__LF.saveSoon()}"); pg.wait_for_timeout(1000)
    prova('o que muda SOZINHO no cômodo (sem ordem: o relógio do app) não vai à casa nem ao aparelho', pg.evaluate(CASA)['items'][0].get('q') != 999 and pg.evaluate(GUARDADO)['items'][0].get('q') != 999)
    # 7. memória com 3 cômodos (o app do dono sozinho × com os 3 cômodos abertos × depois de fechar a mesa)
    m3 = medida()
    pg.evaluate("()=>window.__tvEsboco({estado:'terminado'})"); pg.wait_for_timeout(500)
    prova('a mesa fechou → os cômodos fecham', pg.evaluate("()=>document.querySelectorAll('#comodos iframe').length") == 0)
    pg.wait_for_timeout(3000); medida(); pg.wait_for_timeout(2000); mf = medida()
    print('MEMÓRIA (JS heap depois da coleta, MB · nós · documentos): sem cômodos %.1f · %d · %d | com 3 cômodos %.1f · %d · %d (+%.1f MB, ~%.1f MB por cômodo) | mesa fechada %.1f · %d · %d'
          % (m0 + m3 + (m3[0] - m0[0], (m3[0] - m0[0]) / 3) + mf))
    prova('fechar a mesa devolve a memória (os documentos dos cômodos saem; o heap volta a menos da metade do que eles ocupavam)', mf[2] <= m0[2] + 1 and mf[0] - m0[0] < (m3[0] - m0[0]) / 2, '%.1f → %.1f → %.1f MB · documentos %d → %d → %d' % (m0[0], m3[0], mf[0], m0[2], m3[2], mf[2]))
    prova('sem erro na página', not E, '; '.join(E[:3]))
    b.close()
    # 6. reduzir movimento: a visita entra sem animar
    b, pg, E = abre(pw, reduz=True)
    pg.evaluate(MESA, ['ARGUS', 'ESBOCO']); pg.wait_for_function(CHEGARAM, arg=2, timeout=30000)
    tela(pg, 'argus'); pg.wait_for_timeout(500)
    pg.evaluate("()=>window.__LF.ACT.reuCam('ESBOCO')"); pg.wait_for_timeout(60)
    an = pg.evaluate("()=>({anda:document.getElementById('comodos').classList.contains('anda'),tr:getComputedStyle(document.querySelector('#comodos iframe')).transitionDuration,w:document.querySelector('#comodos iframe').getBoundingClientRect().width})")
    prova('reduzir movimento: a visita entra sem animar', not an['anda'] and an['w'] > W - 2, json.dumps(an))
    prova('sem erro na página (reduzir movimento)', not E, '; '.join(E[:3]))
    b.close()
print('%d/%d' % (sum(OK), len(OK)))
sys.exit(0 if all(OK) else 1)
