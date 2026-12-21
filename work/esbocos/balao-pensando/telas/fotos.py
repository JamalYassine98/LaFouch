# Fotografa o esboço "o balão pensando" (um balão por quem pensa · o PC diz quem responde assim que a leitura decide):
#   python3 fotos.py <saida>            (as telas 1 a 6)
#   python3 fotos.py <saida> vontade    (só a tela 7: quem entra na conversa por vontade — Hoje = o app v762 com o PC de hoje)
# HOJE = a cópia do app de verdade (a base, v760) · PROPOSTA = a base + mudanca.patch. Nas duas, a conversa é ENVIADA DE VERDADE pela caixa
# (digitar e tocar em Enviar): o código do app cria os balões. Só a NUVEM é de mentira — o pedido nasce, e o que o PC escreveria nele
# (o estado, quem responde, a resposta) é dado aqui, passo a passo. HOJE: o PC não escreve `quem` (ele não faz isso hoje). PROPOSTA: escreve.
import sys, os, json, subprocess, datetime
AQUI = os.path.dirname(os.path.abspath(__file__)); R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella'); sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
SAIDA = sys.argv[1]; os.makedirs(SAIDA, exist_ok=True); BASE = open(AQUI + '/base.txt').read().strip()
AGORA = datetime.datetime.now(datetime.timezone.utc)
H = lambda s: (AGORA - datetime.timedelta(seconds=s)).strftime('%Y-%m-%dT%H:%M:%S.000Z')
ANTES = [{'de': 'dono', 'em': H(120), 'texto': 'Stella, bom dia'}, {'de': 'stella', 'em': H(110), 'texto': 'Bom dia, senhor. Estou aqui.'}]   # a última a falar foi a Stella
FALAS = ['Argus, confere o estoque das armações', 'vê também as lentes', 'e me diz o que falta comprar']
FOTOS = ['1-tres-falas-seguidas', '2-a-leitura-disse-quem-responde', '3-as-falas-foram-juntadas', '4-o-cartao-fechado', '5-fala-para-outro-enquanto-um-pensa', '6-falou-com-os-dois']


SO_VONTADE = sys.argv[2:3] == ['vontade']


def roda(nome, patch, pc_diz_quem):
    www = esboco._monta('/tmp/balao_' + nome, BASE, patch); esboco.serve(www, 8879); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
    PED = {}; ORDEM = []   # os pedidos na "nuvem": id → campos
    def nuvem(rota):
        q = rota.request; u = q.url
        if 'securetoken' in u: return rota.fulfill(status=200, content_type='application/json', body=json.dumps({'id_token': 'cracha', 'refresh_token': 'chave', 'expires_in': '3600'}))
        if u.endswith(':commit'):
            n = json.loads(q.post_data)['writes'][0]['update']; i = n['name'].split('/')[-1]; PED[i] = dict(n['fields'], estado={'stringValue': 'recebido'}); ORDEM.append(i)
            return rota.fulfill(status=200, content_type='application/json', body='{}')
        i = u.split('/stellaPedidos/')[-1].split('?')[0]
        if '/stellaPedidos/' in u and i in PED: return rota.fulfill(status=200, content_type='application/json', body=json.dumps({'fields': PED[i]}))
        return rota.fulfill(status=404, body='')
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
        c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
        c.route('**/*.googleapis.com/**', nuvem); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
        c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
        pg = c.new_page(); base = 'http://lafouch-teste:8879/'; ER = []; pg.on('pageerror', lambda e: ER.append(str(e)))
        d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
        pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
        pg.add_style_tag(content='*{animation:none!important;transition:none!important}')
        pg.evaluate("()=>{window.__LF.S.nuvem.rt='chave'; window.__LF.setView('central')}"); pg.wait_for_timeout(700)
        campo = pg.locator('#chatUnico .tvCx textarea').first
        def envia(t): campo.fill(t); pg.locator('#chatUnico .tvEnv').click(); pg.wait_for_timeout(500)
        def sinal(): pg.evaluate("()=>window.dispatchEvent(new Event('online'))"); pg.wait_for_timeout(600)   # o app relê os pedidos (o mesmo que o sinal da nuvem faz)
        def foto(n):
            pg.evaluate("()=>{var L=document.querySelector('#chatUnico .tvLista'); if(L) L.scrollTop=L.scrollHeight}"); pg.wait_for_timeout(250)
            pg.screenshot(path='%s/%s-%s.png' % (SAIDA, n, nome))
            print(n, nome, '| balões pensando:', pg.evaluate("()=>window.__LF.S.chat.filter(m=>m.pensando).map(m=>m.de)"), '| título:', pg.evaluate("()=>document.querySelector('#chatUnico .cvEst').textContent"), flush=True)
        def diz(i, **campos): PED[ORDEM[i]].update({k: {'stringValue': v} for k, v in campos.items()})
        if SO_VONTADE:   # D — o dono fala com a mesa ("bom dia, pessoal"): a Stella responde e o Argus, que tem vontade, entra
            pg.evaluate("L=>window.__chatEsboco(L)", ANTES); pg.wait_for_timeout(500)
            envia('Bom dia, pessoal. Como vocês estão hoje?'); sinal(); foto('7-hoje')            # o PC de hoje: só conta o nome de quem entrou junto com a fala dele
            diz(0, quem='stella,argus'); sinal(); foto('7-proposta')                              # a proposta: conta quando a vontade decide (a fala dele ainda está sendo montada)
            diz(0, estado='feito', resposta=json.dumps({'texto': 'Bom dia, senhor. Estou bem e pronta.', 'de': 'stella', 'mais': [{'de': 'argus', 'texto': 'Bom dia, meu senhor. Tudo em ordem por aqui.'}]})); sinal()
            print('  depois de os dois responderem | pensando:', pg.evaluate("()=>window.__LF.S.chat.filter(m=>m.pensando).map(m=>m.de)"), '| últimas:', pg.evaluate("()=>window.__LF.S.chat.slice(-2).map(m=>m.de+':'+m.texto.slice(0,24))"))
            print('erros', ER[:3]); b.close(); subprocess.run(['fuser', '-k', '8879/tcp'], capture_output=True); return
        # A — três falas seguidas para o Argus (a última a falar tinha sido a Stella)
        pg.evaluate("L=>window.__chatEsboco(L)", ANTES); pg.wait_for_timeout(500)
        for t in FALAS: envia(t)
        foto(FOTOS[0])                                      # 1: antes de a leitura terminar
        if pc_diz_quem:
            for i in range(3): diz(i, quem='argus')         # a leitura de cada fala disse: quem responde é o Argus
        sinal(); foto(FOTOS[1])                             # 2: a leitura terminou
        for i in (0, 1): diz(i, estado='feito', resposta=json.dumps({'texto': '', 'junto': ORDEM[2]}))   # o PC juntou as três: as duas primeiras fecham
        sinal(); foto(FOTOS[2])                             # 3: juntadas
        pg.keyboard.press('Escape'); pg.wait_for_timeout(500); foto(FOTOS[3])   # 4: a janela fechada — o cartão
        # B — o Argus ainda pensa (a fala dele subiu à cabeça) e o dono fala com a Stella
        pg.evaluate("L=>window.__chatEsboco(L)", ANTES); pg.wait_for_timeout(500); n0 = len(ORDEM)
        envia('Argus, confere o estoque das armações')
        if pc_diz_quem: diz(n0, quem='argus')
        sinal(); envia('Stella, que horas são?')
        if pc_diz_quem: diz(n0 + 1, quem='stella')
        sinal(); foto(FOTOS[4])                             # 5
        diz(n0 + 1, estado='feito', resposta=json.dumps({'texto': 'São 9 e 20, senhor.', 'de': 'stella'})); sinal()
        print('  depois de a Stella responder | pensando:', pg.evaluate("()=>window.__LF.S.chat.filter(m=>m.pensando).map(m=>m.de)"), '| últimas:', pg.evaluate("()=>window.__LF.S.chat.slice(-3).map(m=>m.de+':'+(m.pensando?'…':m.texto.slice(0,20)))"))
        diz(n0, estado='feito', resposta=json.dumps({'texto': 'Conferi, senhor: faltam 4 armações.', 'de': 'argus'})); sinal()
        print('  depois de o Argus responder  | pensando:', pg.evaluate("()=>window.__LF.S.chat.filter(m=>m.pensando).map(m=>m.de)"), '| últimas:', pg.evaluate("()=>window.__LF.S.chat.slice(-3).map(m=>m.de+':'+(m.pensando?'…':m.texto.slice(0,20)))"))
        # C — o dono fala com os dois de uma vez: a leitura diz quem responde (o Argus) e quem mais (a Stella)
        pg.evaluate("L=>window.__chatEsboco(L)", ANTES); pg.wait_for_timeout(500); n1 = len(ORDEM)
        envia('Muito bem! Stella e Argus, parabéns pelo trabalho de hoje')
        if pc_diz_quem: diz(n1, quem='argus,stella')
        sinal(); foto(FOTOS[5])                             # 6
        diz(n1, estado='feito', resposta=json.dumps({'texto': 'Obrigado, senhor.', 'de': 'argus', 'mais': [{'de': 'stella', 'texto': 'Fico feliz, senhor.'}]})); sinal()
        print('  depois de os dois responderem | pensando:', pg.evaluate("()=>window.__LF.S.chat.filter(m=>m.pensando).map(m=>m.de)"), '| últimas:', pg.evaluate("()=>window.__LF.S.chat.slice(-3).map(m=>m.de+':'+(m.pensando?'…':m.texto.slice(0,20)))"))
        print('erros', ER[:3]); b.close()
    subprocess.run(['fuser', '-k', '8879/tcp'], capture_output=True)


if SO_VONTADE:
    roda('v762', AQUI + '/mudanca.patch', True); FOTOS, PAR, TIT = ['7-quem-entra-por-vontade'], [('7-hoje', 'v762'), ('7-proposta', 'v762')], 'HOJE (v762)'
else:
    roda('hoje', None, False); roda('proposta', AQUI + '/mudanca.patch', True); PAR, TIT = None, 'HOJE (v760)'

# UM ARQUIVO POR TELA: Hoje × Proposta lado a lado (regra 11)
def letra(t):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, t)
    return ImageFont.load_default()
for foto in FOTOS:
    L = PAR or [(foto, 'hoje'), (foto, 'proposta')]
    a, p = (Image.open('%s/%s-%s.png' % (SAIDA, f_, n)).convert('RGB') for f_, n in L)
    m, topo = 24, 64; tela = Image.new('RGB', (a.width + p.width + 3 * m, a.height + topo + m), (16, 18, 24)); ds = ImageDraw.Draw(tela)
    for x, im, nome in ((m, a, TIT), (2 * m + a.width, p, 'PROPOSTA')):
        ds.text((x, 18), nome, fill=(235, 235, 240), font=letra(28)); tela.paste(im, (x, topo))
    tela.save('%s/%s.jpg' % (AQUI, foto), quality=90)
    for f_, n in L: os.remove('%s/%s-%s.png' % (SAIDA, f_, n))
    print('pronto', foto)
