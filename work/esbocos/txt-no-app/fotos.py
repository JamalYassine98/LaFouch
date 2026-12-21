# ESBOÇO 21/12 — O .TXT ABRE DENTRO DO APP (proposta do dono no chat: "quando o arquivo é .txt que vocês enviam aqui, ele abre aqui
# dentro do app em vez de abrir num navegador externo"). HOJE × PROPOSTA no celular do dono (simulado), app só escuro, letra 1×.
# Hoje = o laboratório sem a mudança (app.js e style.css do commit base); Proposta = o laboratório com mudanca.patch (www/ montado).
# Uso (na pasta do projeto, no ramo do laboratório com o patch aplicado e `node build.js` rodado):
#   python3 work/esbocos/txt-no-app/fotos.py <commit base>
import sys, os, json, time, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); OUT = D + '/fotos'; os.makedirs(OUT, exist_ok=True)
BASE = sys.argv[1]
HOJE = {f: subprocess.run(['git', 'show', '%s:www/%s' % (BASE, f)], cwd=R, capture_output=True).stdout for f in ('app.js', 'style.css')}
esboco.serve(R + '/www', 8893)
W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
AG = lambda s: time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime(time.time() - s))
TXT = ('Conferência da tela Peças — 21/12\n\n'
       'O que foi olhado:\n- a lista das peças, aberta e fechada\n- o botão + ao lado do título\n- a busca, com e sem resultado\n\n'
       'O que está certo:\n1. o título e o + no mesmo eixo\n2. os preços em G$ com o ponto de milhar (G$ 25.000)\n3. a linha de cada peça com 44 px ou mais\n\n'
       'O que falta:\n- o celular do senhor (teste de verdade)\n\n' + ''.join('Peça %d: conferida, sem diferença.\n' % n for n in range(1, 31)) + '\nLinha comprida para ver a quebra: ' + 'conferido, ' * 12 + 'fim.\n')
CAM = 'stellaFotos/r-esboco.txt'
MSGS = [{'de': 'dono', 'texto': 'Argus, como ficou a conferência das Peças?', 'em': AG(300)},
        {'de': 'argus', 'texto': 'Conferida. O resumo: tudo certo, falta o seu celular. A resposta inteira está no arquivo.', 'em': AG(240),
         'arquivo': {'cam': CAM, 'tipo': 'doc', 'nome': 'conferencia-pecas.txt', 'tam': len(TXT.encode())}}]
def abre(pw, hoje):
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=dpr, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/firestore.googleapis.com/**', lambda r: r.fulfill(status=404, body=''))
    c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    if hoje:
        serve = lambda corpo, tipo: (lambda r: r.fulfill(status=200, body=corpo, content_type=tipo))
        for f, corpo in HOJE.items(): c.route('**/' + f + '*', serve(corpo, 'text/css' if f.endswith('css') else 'application/javascript'))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:8893/'
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    return b, c, pg
def conversa(pg):
    pg.wait_for_timeout(800); pg.evaluate("L=>window.__chatEsboco(L)", MSGS); pg.wait_for_timeout(900)
    # o arquivo que viria da nuvem: o texto, num endereço local (o mesmo que o bfBaixa devolve)
    pg.evaluate("([c,t])=>window.__chatArqEsboco(c, URL.createObjectURL(new Blob([t],{type:'text/plain'})))", [CAM, TXT]); pg.wait_for_timeout(400)
out = {}
with sync_playwright() as pw:
    for nome, hoje in (('hoje', True), ('proposta', False)):
        b, c, pg = abre(pw, hoje); E = []; pg.on('pageerror', lambda e: E.append(str(e)))
        conversa(pg); pg.screenshot(path=OUT + '/%s-1-cartao.png' % nome)
        fora = []; c.on('page', lambda p: fora.append(p.url))
        pg.evaluate("()=>{window.__abriuFora=[];const o=window.open;window.open=function(u){window.__abriuFora.push(String(u));return null}}")
        pg.click('#chatUnico [data-arq]'); pg.wait_for_timeout(900)
        r = {'erros': E, 'abriu_fora': pg.evaluate("()=>window.__abriuFora"),
             'texto_no_app': pg.evaluate("()=>{const e=document.querySelector('.fotoGrande .fgTexto');if(!e)return null;const s=getComputedStyle(e),b=e.getBoundingClientRect();return {letra:s.fontFamily,tam:s.fontSize,fundo:s.backgroundColor,cor:s.color,rola:e.scrollHeight>e.clientHeight||s.overflowY,larg:b.width,alt:b.height,igual:e.textContent.length}}")}
        pg.screenshot(path=OUT + '/%s-2-tocou.png' % nome)
        if not hoje:
            pg.evaluate("()=>{const e=document.querySelector('.fgTexto');e.scrollTop=e.scrollHeight}"); pg.wait_for_timeout(300)
            pg.screenshot(path=OUT + '/proposta-3-rolou.png')
            pg.click('.fgTexto'); pg.wait_for_timeout(300); r['tocar_no_texto_fecha'] = not pg.evaluate("()=>!!document.querySelector('.fotoGrande')")
            pg.mouse.click(4, 4); pg.wait_for_timeout(300); r['tocar_fora_fecha'] = not pg.evaluate("()=>!!document.querySelector('.fotoGrande')")
            pg.screenshot(path=OUT + '/proposta-4-fechou.png')
        out[nome] = r; b.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
F = [('hoje-1-cartao', 'HOJE · o cartão do .txt'), ('hoje-2-tocou', 'HOJE · tocou: vai ao navegador'),
     ('proposta-2-tocou', 'PROPOSTA · tocou: abre aqui'), ('proposta-3-rolou', 'PROPOSTA · rola até o fim'),
     ('proposta-4-fechou', 'PROPOSTA · tocou fora: volta')]
# a folha Hoje × Proposta, montada pelo próprio navegador (as quatro fotos lado a lado, o título em cima de cada uma)
import base64
col = ''.join('<figure><figcaption>%s</figcaption><img src="data:image/png;base64,%s"></figure>' % (t, base64.b64encode(open(OUT + '/%s.png' % f, 'rb').read()).decode()) for f, t in F)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS); pg = b.new_page(viewport={'width': len(F) * (W + 20) + 20, 'height': Hh + 80})
    pg.set_content('<style>body{margin:0;padding:10px;background:#1c1c20;display:flex;gap:20px;font:bold 18px sans-serif;color:#eee}figure{margin:0}figcaption{height:40px}img{width:%dpx;display:block}</style>%s' % (W, col))
    pg.wait_for_timeout(300); pg.screenshot(path=D + '/esboco_txt_no_app.jpg', type='jpeg', quality=85, full_page=True); b.close()
