# PROVA (regra 12e) — OS OLHOS E A OBRA (Fila 145, aprovada 08/12 noite: work/esbocos/camera-construindo v2 + v3.1; docs/APP-MAPA.md
# §1 'olhos-e-ponteiro'), no APP DE TESTE de hoje (a reunião nova já entrou; até 13/12 era o montável work/esbocos/reuniao-nova; --patch <mudança> = um esboço por cima), no celular do dono simulado
# (aparelhos.DONO, só escuro, letra 1×). O simulador é só o filtro; a prova de verdade é no celular dele (18b).
#   1. o olho: ao LER (a coleta) é o olho, na cor dos olhos do aro do Argus, a íris anda e ele pisca; nada do ponteiro redondo (.tvRato)
#   2. ao TOCAR vira a SETA, faz a onda antes do toque, e no instante do toque a PONTA está no centro do alvo; depois volta a ser olho
#   3. ao ESCREVER vira a barrinha I, firme (não pisca), andando com as letras (cada letra entra); depois volta a ser olho
#   4. o nome cabe perto da borda (passa para a esquerda) e no meio fica à direita;  5. reduzir movimento: troca sem animar
#   6. a OBRA (a câmera de quem implementa): o andamento do PC abre o cômodo, a tela nasce com as peças de verdade na ordem do desenho
#      até o passo de verdade, a etiqueta e a linha dizem o passo, "testando" = a tela inteira, "pronto" = o aviso "Senhor, venha ver"
#      e Ir › = a visita com a etiqueta; acabou = o cômodo fecha;  7. sem erro na página.
#   python3 work/stella/provas/prova_olhos.py [--patch <mudanca.patch>]   → "N/N"
import sys, os, json, pathlib
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
R = casa.raiz()
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
PATCH = sys.argv[sys.argv.index('--patch') + 1] if '--patch' in sys.argv else None   # a reunião nova JÁ ESTÁ no app (13/12): a prova é no app de hoje
import subprocess; BASE = subprocess.check_output(['git', '-C', R, 'rev-parse', 'origin/app/atualiza-ao-vivo'], text=True).strip()   # o app de TESTE de hoje
WWW = esboco._monta('/tmp/prova_olhos', BASE, os.path.abspath(PATCH) if PATCH else None); PORTA = 8898
esboco.serve(WWW, PORTA)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
OK = []
def prova(nome, cond, extra=''):
    OK.append(bool(cond)); print(('ok   ' if cond else 'FALHA') + ' ' + nome + (' · ' + extra if extra else ''))
def abre(pw, reduz=False):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO, movimento=False if reduz else None)
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.route('**/open.er-api.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/lamoneda.com.py/**', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % PORTA
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, pg, E
MESA = "s=>{window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000,sessoes:s});}"
CHEGARAM = "n=>document.querySelectorAll('#comodos iframe').length===n&&[...document.querySelectorAll('#comodos iframe')].every(f=>f.contentWindow.__lfComodo)"
ORDEM = "o=>window.__tvCumpre(o)"
def tela(pg, v): pg.evaluate("t=>window.__LF.setView(t)", v); pg.wait_for_timeout(700)
def comodo(pg, ses): return next(f for f in pg.frames if 'comodo=' + ses in f.url)
# o GRAVADOR do olho, dentro do cômodo: a cada 30 ms o jeito, o lugar, a íris, a barrinha; e, no instante de cada toque (o click),
# onde estava a ponta e onde era o centro do alvo
GRAVA = """()=>{window.__G={q:[],cliques:[]};const olho=()=>document.querySelector('.tvOlho');
  const pos=o=>{const m=new DOMMatrix(getComputedStyle(o).transform);return [m.m41,m.m42]};
  clearInterval(window.__Gt);window.__Gt=setInterval(()=>{const o=olho();if(!o)return;const ib=o.querySelector('.ib'),cs=getComputedStyle(ib),io=getComputedStyle(o.querySelector('.o'),'::after');
    const em=o.querySelector('em').getBoundingClientRect();__G.q.push({c:o.className,p:pos(o),em:[em.left,em.right],ix:o.style.getPropertyValue('--ix'),ib:+cs.opacity,iba:cs.animationName,st:+getComputedStyle(o.querySelector('.st')).opacity,oo:+getComputedStyle(o.querySelector('.o')).opacity})},30);
  document.addEventListener('click',e=>{const o=olho();if(!o||!e.isTrusted&&!e.target)return;const q=e.target.getBoundingClientRect(),st=o.querySelector('.st').getBoundingClientRect();
    __G.cliques.push({c:o.className,ponta:[st.left+2*st.width/22,st.top+2*st.height/26],centro:[q.left+q.width/2,q.top+q.height/2],onda:__G.q.some(x=>/\\btoque\\b/.test(x.c))})},true)}"""
with sync_playwright() as pw:
    b, pg, E = abre(pw)
    tela(pg, 'estoque')
    pg.evaluate(MESA, ['ESBOCO', 'RETRATOS']); pg.wait_for_function(CHEGARAM, arg=2, timeout=30000)
    es = comodo(pg, 'ESBOCO')
    # 1. LER: a coleta em Ajustes
    pg.evaluate(ORDEM, {'n': 1, 'faz': 'view', 'id': 'ajustes', 'sessao': 'ESBOCO'})
    es.evaluate(GRAVA)
    co = pg.evaluate(ORDEM, {'n': 2, 'faz': 'coleta', 'modo': 'retrato', 'sessao': 'ESBOCO'})
    g = es.evaluate("()=>__G.q"); es.evaluate("()=>{__G.q=[]}")
    ol = es.evaluate("""()=>{const o=document.querySelector('.tvOlho');if(!o)return null;const a=getComputedStyle(o.querySelector('.o')),i=getComputedStyle(o.querySelector('.o'),'::after');
      return {cls:o.className,borda:a.borderTopColor,iris:i.backgroundImage,nome:o.querySelector('em').innerText,nomeCor:getComputedStyle(o.querySelector('em')).backgroundColor,rato:document.querySelectorAll('.tvRato').length}}""")
    prova('ler: a coleta foi cumprida no cômodo', co.get('ok'), str(co.get('erro', '')))
    prova('ler: é o OLHO (nem seta nem barrinha) o tempo todo', g and all('seta' not in x['c'] and 'texto' not in x['c'] and x['oo'] > 0.9 for x in g), '%d quadros' % len(g))
    prova('ler: a íris anda (olha para onde vai)', len(set(x['ix'] for x in g)) >= 2, str(sorted(set(x['ix'] for x in g))[:6]))
    prova('ler: o olho pisca no fim', any('pisca' in x['c'] for x in g))
    prova('ler: o olho anda pelas peças da tela', len(set(tuple(round(v) for v in x['p']) for x in g)) >= 3)
    prova('os olhos são os do aro do Argus (contorno #a9cde0, íris de luz #8fdcff, o nome na mesma cor)', ol and ol['borda'] == 'rgb(169, 205, 224)' and '143, 220, 255' in ol['iris'] and ol['nomeCor'] == 'rgb(169, 205, 224)', json.dumps(ol, ensure_ascii=False))
    prova('o nome é o da sessão', ol and ol['nome'] == 'Claude · ESBOCO', ol and ol['nome'])
    prova('saiu o ponteiro redondo (.tvRato) — no cômodo, na casa e no CSS', ol and ol['rato'] == 0 and pg.evaluate("()=>document.querySelectorAll('.tvRato').length") == 0
          and not pg.evaluate("()=>[...document.styleSheets].some(s=>{try{return [...s.cssRules].some(r=>(r.selectorText||'').includes('tvRato'))}catch(e){return false}})"))
    # 2. TOCAR: a seta, a onda, a ponta no centro do alvo, e volta a ser olho
    nomes = es.evaluate("()=>window.__argus.tocaveis().map(e=>window.__argus.nome(e))")
    alvo = next((n for n in nomes if 'incroniza' in n), nomes[0] if nomes else '')
    rt = pg.evaluate(ORDEM, {'n': 3, 'faz': 'toca', 'nome': alvo, 'sessao': 'ESBOCO'}); pg.wait_for_timeout(400)
    g = es.evaluate("()=>__G.q"); k = es.evaluate("()=>__G.cliques"); es.evaluate("()=>{__G.q=[];__G.cliques=[]}")
    prova('tocar: cumprido no cômodo', rt.get('ok'), '"%s" %s' % (alvo[:30], rt.get('erro', '')))
    prova('tocar: o olho vira a SETA (a amêndoa some, a seta aparece)', any('seta' in x['c'] and x['st'] > 0.9 and x['oo'] < 0.1 for x in g))
    c0 = k[0] if k else None
    prova('tocar: no instante do toque é a seta, depois da onda', c0 and 'seta' in c0['c'] and c0['onda'], json.dumps(c0))
    d = c0 and max(abs(c0['ponta'][0] - c0['centro'][0]), abs(c0['ponta'][1] - c0['centro'][1]))
    prova('tocar: a PONTA da seta no centro do alvo (≤ 1 px)', c0 and d <= 1, 'distância %.2f px' % (d or -1))
    fim = es.evaluate("()=>document.querySelector('.tvOlho').className")
    prova('tocar: volta a ser olho', 'seta' not in fim and 'texto' not in fim, fim)
    # 3. ESCREVER: a busca do Inventário
    pg.evaluate(ORDEM, {'n': 4, 'faz': 'view', 'id': 'estoque', 'sessao': 'ESBOCO'})
    campo = es.evaluate("()=>{const i=[...document.querySelectorAll('#v-estoque input')].find(x=>x.type!=='file'&&x.offsetParent);return i?(i.placeholder||i.getAttribute('aria-label')||i.name||i.id):''}")
    es.evaluate("()=>{window.__In=0;document.addEventListener('input',()=>__In++,true)}")
    TX = 'Kazwini'
    rd = pg.evaluate(ORDEM, {'n': 5, 'faz': 'digita', 'campo': campo, 'texto': TX, 'sessao': 'ESBOCO'}); pg.wait_for_timeout(300)
    g = es.evaluate("()=>__G.q"); es.evaluate("()=>{__G.q=[]}")
    vv = es.evaluate("()=>({v:[...document.querySelectorAll('#v-estoque input')].find(x=>x.type!=='file'&&x.offsetParent).value,n:__In,c:document.querySelector('.tvOlho').className})")
    tx = [x for x in g if 'texto' in x['c']]
    prova('escrever: cumprido, o campo com o texto', rd.get('ok') and vv['v'] == TX, '"%s" → %s %s' % (campo, vv['v'], rd.get('erro', '')))
    prova('escrever: vira a BARRINHA I', tx and any(x['ib'] > 0.9 for x in tx), '%d quadros' % len(tx))
    prova('escrever: a barrinha é FIRME (não pisca)', tx and all(x['iba'] == 'none' for x in tx) and min(x['ib'] for x in tx[2:-2] or tx) > 0.9, str(sorted(set(round(x['ib'], 2) for x in tx))))
    xs = [round(x['p'][0]) for x in tx]
    prova('escrever: a barrinha anda com as letras (cada letra entra)', len(set(xs)) >= 4 and xs == sorted(xs) and vv['n'] >= len(TX), 'x %s · %d input' % (sorted(set(xs))[:8], vv['n']))
    prova('escrever: volta a ser olho', 'texto' not in vv['c'] and 'seta' not in vv['c'], vv['c'])
    # 4. o nome cabe perto da borda: a sessão de nome mais longo ("Claude · RETRATOS") toca a última aba (na borda direita) e a primeira
    rp = comodo(pg, 'RETRATOS'); rp.evaluate(GRAVA)
    na = rp.evaluate("()=>document.querySelectorAll('#mainnav .mn').length")
    pg.evaluate(ORDEM, {'faz': 'aba', 'aba': na - 1, 'sessao': 'RETRATOS'}); pg.wait_for_timeout(300)
    g = rp.evaluate("()=>__G.q"); rp.evaluate("()=>{__G.q=[]}")
    perto = [x for x in g if x['p'][0] > W * 0.75]
    prova('perto da borda direita o nome passa para a esquerda e cabe inteiro (olho e seta)', perto and all('esq' in x['c'] and x['em'][0] >= 0 and x['em'][1] <= W for x in perto) and any('seta' in x['c'] for x in perto),
          '%d quadros perto · em %s' % (len(perto), perto[-1]['em'] if perto else None))
    pg.evaluate(ORDEM, {'faz': 'aba', 'aba': 0, 'sessao': 'RETRATOS'}); pg.wait_for_timeout(300)
    g = rp.evaluate("()=>__G.q"); longe = [x for x in g if x['p'][0] < W * 0.3]
    prova('longe da borda o nome fica à direita do olho, inteiro', longe and all('esq' not in x['c'] and x['em'][0] > x['p'][0] and x['em'][1] <= W for x in longe), '%d quadros' % len(longe))
    prova('a tela do dono não mudou com nada disto', pg.evaluate("()=>window.__LF.S.view") == 'estoque')
    # 6. A OBRA — o dono no escritório do Argus; o PC conta: APP construindo Ajustes, passo 2 de 5
    pg.evaluate("()=>window.__tvEsboco({estado:'desligado',codigo:''})"); pg.wait_for_timeout(500)
    tela(pg, 'argus')
    OBRA = "o=>window.__olhosPC(o)"
    pg.evaluate(OBRA, {'APP': {'faz': 'Fila 145', 'tela': 'ajustes', 'nome': 'Ajustes', 'passo': 2, 'de': 5, 'estado': 'construindo'}})
    pg.wait_for_function(CHEGARAM, arg=1, timeout=30000); pg.wait_for_timeout(2500)
    MEDE = """()=>{const f=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo=APP'));if(!f)return null;const w=f.contentWindow,d=w.document;
      const P=[...d.querySelectorAll('.obEsc,.obLin')],on=P.map(e=>e.classList.contains('obOn')),vis=P.map(e=>+w.getComputedStyle(e).opacity);
      const c=[...document.querySelectorAll('.saMon.obra')].find(x=>x.getClientRects().length),et=c&&c.querySelector('.saEt'),ln=c&&c.querySelector('.obLinha i');
      return {view:w.__LF.S.view,n:P.length,on:on.filter(Boolean).length,prefixo:on.indexOf(false)<0||on.slice(on.indexOf(false)).every(x=>!x),
        marca:P[0]&&P[0].classList.contains('brand'),apagadas:P.filter((e,i)=>!on[i]).every((e,i)=>true),et:et?et.innerText:'',linha:ln?ln.style.transform:'',
        vis:getComputedStyle(f).visibility,cartao:!!c,cabe:et?et.scrollWidth<=et.clientWidth+1:false}}"""
    m2 = pg.evaluate(MEDE)
    prova('obra: o andamento do PC abre o cômodo de quem implementa, na tela dele', m2 and m2['view'] == 'ajustes' and m2['cartao'] and m2['vis'] == 'visible', json.dumps(m2, ensure_ascii=False))
    prova('obra: a tela nasce com as peças de verdade, a marca primeiro', m2 and m2['n'] >= 8 and m2['marca'], m2 and '%d peças' % m2['n'])
    prova('obra: até o passo de verdade (2 de 5 ≈ 40% das peças), na ordem do desenho', m2 and abs(m2['on'] - round(m2['n'] * 2 / 5)) <= 1 and m2['prefixo'], m2 and '%d de %d acesas' % (m2['on'], m2['n']))
    prova('obra: a câmera diz "APP · 2 de 5" e a linha do andamento em 40%', m2 and m2['et'] == 'APP · 2 de 5' and m2['linha'] in ('scaleX(0.4)', 'scaleX(0.400)'), m2 and '%s · %s' % (m2['et'], m2['linha']))
    prova('obra: a etiqueta da câmera na fila cabe inteira (L4: a letra desce, nunca corta)', m2 and m2['cabe'], m2 and m2['et'])
    pg.evaluate(OBRA, {'APP': {'faz': 'Fila 145', 'tela': 'ajustes', 'nome': 'Ajustes', 'passo': 4, 'de': 5, 'estado': 'construindo'}}); pg.wait_for_timeout(2500)
    m4 = pg.evaluate(MEDE)
    prova('obra: o passo anda (4 de 5) → mais peças, as de antes ficam', m4 and m4['on'] > m2['on'] and abs(m4['on'] - round(m4['n'] * 4 / 5)) <= 1 and m4['prefixo'], m4 and '%d de %d' % (m4['on'], m4['n']))
    pg.evaluate(OBRA, {'APP': {'faz': 'Fila 145', 'tela': 'ajustes', 'nome': 'Ajustes', 'passo': 5, 'de': 5, 'estado': 'testando'}}); pg.wait_for_timeout(2500)
    mt = pg.evaluate(MEDE)
    prova('obra: "testando" = a tela inteira, a câmera diz "APP · testando"', mt and mt['on'] == mt['n'] and mt['et'] == 'APP · testando', mt and '%d/%d %s' % (mt['on'], mt['n'], mt['et']))
    prova('obra: ainda sem aviso enquanto testa', not pg.evaluate("()=>!!document.querySelector('.lfTopo:not(.sai)')"))
    pg.evaluate(OBRA, {'APP': {'faz': 'Fila 145', 'tela': 'ajustes', 'nome': 'Ajustes', 'passo': 5, 'de': 5, 'estado': 'pronto'}}); pg.wait_for_timeout(900)
    av = pg.evaluate("()=>{const t=document.querySelector('.lfTopo');return t?{tx:t.innerText,bt:(t.querySelector('button')||{}).innerText}:null}")
    prova('obra: pronto → o aviso "Senhor, venha ver: Ajustes" com Ir ›', av and 'Senhor, venha ver: Ajustes' in av['tx'] and av['bt'] == 'Ir ›', json.dumps(av, ensure_ascii=False))
    pg.locator('.lfTopo button').click(); pg.wait_for_timeout(1200)
    vi = pg.evaluate("()=>{const e=document.querySelector('#v-reucam .obEt'),f=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo=APP')).getBoundingClientRect();return {view:window.__LF.S.view,et:e?e.innerText.replace(/\\s+/g,' '):'',w:f.width,cabe:e?[...e.querySelectorAll('b')].every(b=>b.scrollWidth<=b.clientWidth+1):false}}")
    prova('obra: Ir › = a visita à obra, com a etiqueta "APP · testando" (cabe)', vi['view'] == 'reucam' and 'APP · testando' in vi['et'] and abs(vi['w'] - W) < 2 and vi['cabe'], json.dumps(vi, ensure_ascii=False))
    pg.evaluate(OBRA, {'APP': {'faz': 'Fila 145', 'tela': 'ajustes', 'nome': 'Escritório do Argus', 'passo': 13, 'de': 14, 'estado': 'construindo'}}); pg.wait_for_timeout(1500)
    lg = pg.evaluate("()=>{const e=document.querySelector('#v-reucam .obEt');return e?{t:e.innerText.replace(/\\s+/g,' '),cabe:[...e.querySelectorAll('b')].every(b=>b.scrollWidth<=b.clientWidth+1),k:e.getAttribute('data-cabe')}:null}")
    prova('obra: um nome de tela comprido cabe na etiqueta (a letra desce, L4)', lg and lg['cabe'] and 'passo 13 de 14' in lg['t'], json.dumps(lg, ensure_ascii=False))
    pg.evaluate(OBRA, {}); pg.wait_for_timeout(900)
    prova('obra: acabou → o cômodo fecha', pg.evaluate("()=>document.querySelectorAll('#comodos iframe').length") == 0)
    prova('sem erro na página', not E, '; '.join(E[:3]))
    b.close()
    # 5. REDUZIR MOVIMENTO: troca de jeito e de lugar sem animar
    b, pg, E = abre(pw, reduz=True)
    tela(pg, 'estoque'); pg.evaluate(MESA, ['ESBOCO']); pg.wait_for_function(CHEGARAM, arg=1, timeout=30000)
    es = comodo(pg, 'ESBOCO'); pg.evaluate(ORDEM, {'n': 1, 'faz': 'view', 'id': 'ajustes', 'sessao': 'ESBOCO'}); es.evaluate(GRAVA)
    nomes = es.evaluate("()=>window.__argus.tocaveis().map(e=>window.__argus.nome(e))"); alvo = next((n for n in nomes if 'incroniza' in n), nomes[0])
    rr = pg.evaluate(ORDEM, {'n': 2, 'faz': 'toca', 'nome': alvo, 'sessao': 'ESBOCO'})
    tr = es.evaluate("()=>{const o=document.querySelector('.tvOlho');return {t:getComputedStyle(o).transitionDuration,o:getComputedStyle(o.querySelector('.o')).transitionDuration,s:getComputedStyle(o.querySelector('.st')).transitionDuration,a:getComputedStyle(o.querySelector('.w')).animationName}}")
    k = es.evaluate("()=>__G.cliques")
    sem = lambda d: float(d.rstrip('ms') or 0) / (1000 if d.endswith('ms') else 1) <= 0.001   # a regra única do app: .001 ms
    prova('reduzir movimento: o olho, a seta e a onda sem animar (a regra única do app)', sem(tr['t']) and sem(tr['o']) and sem(tr['s']), json.dumps(tr))
    prova('reduzir movimento: o toque na hora (só a folga de 300 ms da resposta), ainda com a ponta no centro', rr.get('ok') and rr.get('ms', 9999) < 400 and k and max(abs(k[0]['ponta'][0] - k[0]['centro'][0]), abs(k[0]['ponta'][1] - k[0]['centro'][1])) <= 1, '%s ms · %s' % (rr.get('ms'), json.dumps(k[:1])))
    pg.evaluate("()=>window.__tvEsboco({estado:'desligado',codigo:''})"); tela(pg, 'argus')
    pg.evaluate("o=>window.__olhosPC(o)", {'APP': {'faz': 'Fila 145', 'tela': 'ajustes', 'nome': 'Ajustes', 'passo': 2, 'de': 5, 'estado': 'construindo'}})
    pg.wait_for_function(CHEGARAM, arg=1, timeout=30000); pg.wait_for_timeout(600)
    ob = pg.evaluate("()=>{const w=[...document.querySelectorAll('#comodos iframe')].find(x=>x.src.includes('comodo=APP')).contentWindow,P=[...w.document.querySelectorAll('.obEsc,.obLin')];return {t:P.length?w.getComputedStyle(P[0]).transitionDuration:'',on:P.filter(e=>e.classList.contains('obOn')).length,n:P.length}}")
    prova('reduzir movimento: a obra já mostra as peças do passo, sem animar', sem(ob['t']) and ob['n'] and abs(ob['on'] - round(ob['n'] * 2 / 5)) <= 1, json.dumps(ob))
    prova('sem erro na página (reduzir movimento)', not E, '; '.join(E[:3]))
    b.close()
print('%d/%d' % (sum(OK), len(OK)))
sys.exit(0 if all(OK) else 1)
