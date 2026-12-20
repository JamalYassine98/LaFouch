# PROVA (regra 12e) — A TELA REAL (dono 09/12 16:39: a tela que a sessão vê "tem que ser no sentido LITERAL a minha tela"; a sessão é
# o técnico que vai à casa dele; dois olhos podem trabalhar juntos na mesma tela). Substitui o caso 1 da prova_comodos (Fila 144).
# No celular do dono simulado (aparelhos.DONO, só escuro, letra 1×). O simulador é só o filtro; a prova de verdade é no celular dele (18b).
#   1. ordem de sessão (view, rola, coleta, toca) é cumprida NA TELA DO DONO, e a resposta diz a tela dele — nenhum cômodo muda;
#   2. o olho de quem mandou anda na tela do dono, um por sessão, com o nome (dois olhos juntos);
#   3. a foto é a da tela do dono (sem APK: a mesma tela pelo motor da WebView), do tamanho dela, e ver não muda a tela;
#   4. ponto → mudança (um toque na tela do dono) → desfaz = o ponto · refaz = o depois; guardado no aparelho;
#   5. a sala terminou → os olhos saem da tela;  6. sem erro na página.
#   python3 work/stella/provas/prova_tela_real.py [<commit>]   → "N/N"   (o commit a montar; sem ele, o HEAD)
import sys, os, json, pathlib, subprocess
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
R = casa.raiz()
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
BASE = sys.argv[1] if len(sys.argv) > 1 else subprocess.run(['git', '-C', R, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
WWW = esboco._monta('/tmp/prova_tela_real', BASE); PORTA = 8896
esboco.serve(WWW, PORTA)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
OK = []
def prova(nome, cond, extra=''):
    OK.append(bool(cond)); print(('ok   ' if cond else 'FALHA') + ' ' + nome + (' · ' + extra if extra else ''))
MESA = "s=>{window.__tvEsboco({estado:'testando',codigo:'123456',vence:Date.now()+3600000,sessoes:s});}"
CHEGARAM = "n=>document.querySelectorAll('#comodos iframe').length===n&&[...document.querySelectorAll('#comodos iframe')].every(f=>f.contentWindow.__lfComodo)"
ORDEM = "o=>window.__tvCumpre(o)"
COMODOS = "()=>Object.fromEntries([...document.querySelectorAll('#comodos iframe')].map(f=>[f.src.split('comodo=')[1].split('#')[0],f.contentWindow.__LF.S.view]))"
OLHOS = "()=>[...document.querySelectorAll('body > .tvOlho')].map(e=>e.querySelector('em').innerText).sort()"
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))   # sem nuvem nenhuma
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % PORTA
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    pg.evaluate("t=>window.__LF.setView(t)", 'estoque'); pg.wait_for_timeout(700)
    pg.evaluate(MESA, ['ESBOCO', 'APP']); pg.wait_for_function(CHEGARAM, arg=2, timeout=30000)
    # 0. sem pedido, a sessão vai e o dono fica: a ordem muda o cômodo dela, não a tela dele
    r0 = pg.evaluate(ORDEM, {'n': 90, 'faz': 'view', 'id': 'clientes', 'sessao': 'ESBOCO'})
    prova('sem puxa: a ordem vai ao cômodo da sessão e a tela do dono fica', r0.get('ok') and r0.get('tela') == 'clientes' and pg.evaluate(COMODOS).get('ESBOCO') == 'clientes' and pg.evaluate("()=>window.__LF.S.view") == 'estoque' and pg.evaluate(OLHOS) == [], json.dumps(r0))
    # a VEZ da tela do dono é de um olho só: a ESBOCO a pega; a APP entra na fila e continua no cômodo dela
    # a VEZ é o dono quem dá: puxa PEDE (o aviso do topo "Pode ›"); sem o sim dele a sessão continua na réplica
    rp0 = pg.evaluate(ORDEM, {'n': 91, 'faz': 'puxa', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(500)
    av = pg.evaluate("()=>{const t=document.querySelector('.lfTopo');return t?[t.innerText,(t.querySelector('button')||{}).innerText]:null}")
    rn = pg.evaluate(ORDEM, {'n': 89, 'faz': 'view', 'id': 'vendas', 'sessao': 'ESBOCO'})
    prova('puxa pede a vez ao dono (aviso do topo com Pode ›) e, sem o sim, a ordem continua na réplica', rp0.get('ok') is False and 'dono' in rp0.get('erro', '') and av and 'posso ir até a sua tela' in av[0].lower() and av[1] == 'Pode ›' and pg.evaluate(COMODOS).get('ESBOCO') == 'vendas' and pg.evaluate("()=>window.__LF.S.view") == 'estoque', '%s · %s' % (rp0.get('erro', ''), av))
    pg.locator('.lfTopo button').first.click(); pg.wait_for_timeout(400)
    prova('o dono deu: o olho de quem entrou aparece na hora na tela dele', pg.evaluate(OLHOS) == ['Claude · ESBOCO'])
    rp = pg.evaluate(ORDEM, {'n': 91, 'faz': 'puxa', 'sessao': 'ESBOCO'}); fx2 = pg.evaluate("()=>document.getElementById('canalFaixa').textContent")
    rq = pg.evaluate(ORDEM, {'n': 92, 'faz': 'puxa', 'sessao': 'APP'}); pg.wait_for_timeout(500)
    prova('o dono deu: a ESBOCO tem a vez e a faixa diz quem está na tela dele; a APP pede e espera', rp.get('ok') and 'ESBOCO NA SUA TELA' in fx2 and rq.get('ok') is False, '%s · %s' % (fx2, rq.get('erro', '')))
    pg.locator('.lfTopo button').first.click(); pg.wait_for_timeout(400)   # o dono dá a vez à APP também: ela entra quando a ESBOCO soltar
    fx = pg.evaluate("()=>{const a=document.getElementById('canalFaixa'),d=document.querySelector('#comodos iframe').contentWindow.document.getElementById('canalFaixa');return [a&&a.textContent,d&&d.textContent,a&&a.className,d&&d.className]}")
    prova('a réplica tem a faixa do canal, com o mesmo texto e a mesma cor da casa', fx[0] and fx[0] == fx[1] and fx[2] == fx[3], json.dumps(fx, ensure_ascii=False))
    rb = pg.evaluate("""()=>{const q=d=>{const e=d.querySelector('.cvz .tvCx'),i=e&&e.querySelector('textarea');if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height),i&&i.placeholder]};
      const f=document.querySelector('#comodos iframe');return {casa:q(document),rep:q(f.contentWindow.document),tam:[parseFloat(f.style.width),parseFloat(f.style.height)],tela:[innerWidth,innerHeight]}}""")
    prova('a réplica tem o tamanho inteiro da tela do dono e a barra da conversa no mesmo lugar', rb['rep'] and rb['rep'] == rb['casa'] and rb['tam'] == rb['tela'], json.dumps(rb, ensure_ascii=False))
    antes = pg.evaluate(COMODOS)
    # 1. com a vez, as ordens são cumpridas na tela do dono
    r1 = pg.evaluate(ORDEM, {'n': 1, 'faz': 'view', 'id': 'ajustes', 'sessao': 'ESBOCO'})
    prova('view: a tela do DONO muda e a resposta diz a tela dele', r1.get('ok') and r1.get('tela') == 'ajustes' and pg.evaluate("()=>window.__LF.S.view") == 'ajustes', json.dumps(r1))
    co = pg.evaluate(ORDEM, {'n': 2, 'faz': 'coleta', 'modo': 'retrato', 'sessao': 'ESBOCO'})
    tit = pg.evaluate("()=>window.__argus.titulo()")
    prova('coleta: o retrato é o da tela do dono', co.get('ok') and co['coleta']['titulo'] == tit and len(co['coleta']['pecas']) > 0, '%s · %d peças' % (tit, len(co.get('coleta', {}).get('pecas', []))))
    prova('só o cômodo de ninguém mudou (a ESBOCO está na tela do dono)', pg.evaluate(COMODOS) == antes, json.dumps(antes))
    # 2. quem está na fila não mexe na tela do dono; a ESBOCO solta → a vez passa sozinha à APP
    r2 = pg.evaluate(ORDEM, {'n': 3, 'faz': 'view', 'id': 'vendas', 'sessao': 'APP'})
    prova('na fila: a ordem da APP vai ao cômodo dela, a tela do dono fica', r2.get('ok') and pg.evaluate(COMODOS).get('APP') == 'vendas' and pg.evaluate("()=>window.__LF.S.view") == 'ajustes' and pg.evaluate(OLHOS) == ['Claude · ESBOCO'], json.dumps(r2))
    pg.evaluate(ORDEM, {'n': 95, 'faz': 'solta', 'sessao': 'ESBOCO'})
    r2 = pg.evaluate(ORDEM, {'n': 96, 'faz': 'view', 'id': 'estoque', 'sessao': 'APP'})
    r3 = pg.evaluate(ORDEM, {'n': 4, 'faz': 'rola', 'y': 300, 'sessao': 'APP'}); pg.wait_for_timeout(600)
    prova('a ESBOCO soltou: a vez passou à APP (a primeira da fila) e a tela do dono rola com ela', r2.get('ok') and r2.get('tela') == 'estoque' and r3.get('ok') and pg.evaluate("()=>scrollY") > 100, 'y %s' % pg.evaluate("()=>scrollY"))
    ol = pg.evaluate(OLHOS)
    prova('um olho só na tela do dono: o de quem tem a vez', ol == ['Claude · APP'], json.dumps(ol, ensure_ascii=False))
    # o dono tira a APP da tela dele (a janela Mesa: Tirar da minha tela) → ninguém tem a vez
    pg.evaluate("()=>window.__LF.ACT.tvVezTira()"); rt = pg.evaluate(ORDEM, {'n': 99, 'faz': 'view', 'id': 'clientes', 'sessao': 'APP'})
    prova('o dono tirou: a APP volta à réplica e o olho dela sai', rt.get('ok') and pg.evaluate(COMODOS).get('APP') == 'clientes' and pg.evaluate(OLHOS) == [] and pg.evaluate("()=>window.__LF.S.view") == 'estoque', json.dumps(rt))
    pg.evaluate(ORDEM, {'n': 98, 'faz': 'puxa', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(400); pg.locator('.lfTopo button').first.click(); pg.wait_for_timeout(400); pg.evaluate(ORDEM, {'n': 98, 'faz': 'puxa', 'sessao': 'ESBOCO'})
    # 3. a foto = a tela do dono
    pg.evaluate("()=>window.scrollTo(0,0)"); v0 = pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY})")
    # a conta do relatório já aberta (de mentira) e a subida anotada: o que a casa levaria ao Storage de teste
    pg.evaluate("""()=>{localStorage.setItem('lf_rel_conta',JSON.stringify({tok:'t',rt:'r',exp:Date.now()+3600000}));const f=window.fetch;
      window.fetch=function(u,o){if(String(u).includes('firebasestorage')&&o&&o.body)window.__subiu=o.body;return f.apply(this,arguments)}}""")
    rf = pg.evaluate(ORDEM, {'n': 5, 'faz': 'foto', 'sessao': 'ESBOCO'})
    prova('foto: sai sem APK e sem cômodo (só falta a nuvem, que aqui não há)', not any(x in rf.get('erro', '') for x in ('cômodo', 'APK', 'senhor')), rf.get('erro', '') or 'ok')
    prova('ver não muda a tela do dono', pg.evaluate("()=>({v:window.__LF.S.view,y:scrollY})") == v0)
    import base64
    corpo = base64.b64decode(pg.evaluate("()=>window.__subiu?new Promise(ok=>{const r=new FileReader();r.onload=()=>ok(r.result.split(',')[1]);r.readAsDataURL(window.__subiu)}):''"))
    jpg = corpo[corpo.find(b'\xff\xd8'):corpo.rfind(b'\r\n--')] if b'\xff\xd8' in corpo else b''
    dim = pg.evaluate("j=>new Promise(ok=>{const i=new Image();i.onload=()=>ok([i.width,i.height]);i.onerror=()=>ok(null);i.src='data:image/jpeg;base64,'+j})", base64.b64encode(jpg).decode())
    prova('a foto que iria à nuvem: JPEG do tamanho da tela do dono (na densidade do aparelho), < 400 KB', dim == [round(W * dpr), round(Hh * dpr)] and len(jpg) < 400 * 1024, '%s px · %.0f KB' % (dim, len(jpg) / 1024))
    open('/tmp/prova_tela_real_foto.jpg', 'wb').write(jpg)
    # 4. o ponto, com a mudança feita por um toque NA TELA DO DONO
    CASA = "()=>JSON.parse(window.__LF.backupDados()).d.items"
    GUARDADO = "()=>JSON.parse(localStorage.getItem('lafouch_demo_v1')).items"
    pg.evaluate("""()=>{const S=window.__LF.S,b=document.createElement('button');b.type='button';b.textContent='Prova muda';b.style.cssText='position:fixed;left:20px;top:200px;z-index:9;min-height:44px';document.body.appendChild(b);
      b.onclick=()=>{S.items[0].q=(+S.items[0].q||0)+1;window.__LF.saveSoon()}}""")
    r = pg.evaluate(ORDEM, {'n': 6, 'faz': 'ponto', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(300); PONTO = pg.evaluate(CASA)
    rm = pg.evaluate(ORDEM, {'n': 7, 'faz': 'toca', 'nome': 'Prova muda', 'sessao': 'ESBOCO'}); pg.wait_for_timeout(900); DEPOIS = pg.evaluate(CASA)
    prova('toca: o toque da sessão na tela do dono muda os dados dele e fica guardado no aparelho', r.get('ok') and rm.get('ok') and DEPOIS != PONTO and pg.evaluate(GUARDADO) == DEPOIS, rm.get('erro', '') or 'ok')
    for n, (faz, alvo) in enumerate((('desfaz', PONTO), ('refaz', DEPOIS), ('desfaz', PONTO))):
        r = pg.evaluate(ORDEM, {'n': 8 + n, 'faz': faz, 'sessao': 'ESBOCO'}); pg.wait_for_timeout(1000)
        prova('%s = %s (a casa e o aparelho)' % (faz, 'o ponto' if alvo is PONTO else 'o depois'), r.get('ok') and pg.evaluate(CASA) == alvo and pg.evaluate(GUARDADO) == alvo, r.get('erro', '') or 'ok')
    # 4c. digita solta o campo ao terminar (o teclado do dono não fica chamado) · a aba numa tela sem a barra: o olho não vai ao canto
    rd = pg.evaluate(ORDEM, {'n': 30, 'faz': 'digita', 'campo': 'Chame pelo nome…', 'texto': 'oi', 'sessao': 'ESBOCO'})
    prova('digita: escreve e solta o campo', rd.get('ok') and pg.evaluate("()=>{const i=document.querySelector('.cvz .tvCx textarea');const r=[i.value,document.activeElement===i];i.value='';return r}") == ['oi', False], json.dumps(rd))
    pg.evaluate(ORDEM, {'n': 31, 'faz': 'view', 'id': 'mesa', 'sessao': 'ESBOCO'}); pg.evaluate(ORDEM, {'n': 32, 'faz': 'aba', 'aba': 2, 'sessao': 'ESBOCO'}); pg.wait_for_timeout(700)
    oc = pg.evaluate("()=>{const e=document.querySelector('body > .tvOlho');return e?e.style.transform:''}")
    prova('aba numa tela sem a barra: a tela troca e o olho não vai ao canto (0,0)', pg.evaluate("()=>window.__LF.S.view") != 'mesa' and 'translate(0px' not in oc.replace(' ', ''), oc)
    # 5. a sala terminou → os olhos saem
    pg.evaluate("()=>window.__tvEsboco({estado:'terminado'})"); pg.wait_for_timeout(500)
    prova('a sala terminou → os olhos saem da tela do dono', pg.evaluate(OLHOS) == [])
    # 6. a ronda não troca nenhum campo da ordem pelo nome do documento (o 'id' do view sumia: "tela não existe" no celular, 09/12)
    fonte = open(R + '/src/nucleo/teste-ao-vivo.js', encoding='utf-8').read()
    prova('a ronda guarda o nome da ordem em o.doc (o id do view fica)', 'o.doc = x.name' in fonte and 'o.id = x.name' not in fonte)
    prova('sem erro na página', not E, '; '.join(E[:3]))
    b.close()
print('%d/%d' % (sum(OK), len(OK)))
sys.exit(0 if all(OK) else 1)
