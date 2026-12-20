# Fotografa o esboço "a entrega única na conversa" (a imagem, o vídeo, o PDF, a planilha, o texto longo): python3 fotos.py <saida> <video.webm> <imagem.jpg>
# A cópia do app de verdade (a base) + mudanca.patch (a proposta inteira do app: o balão mostra conforme o tipo). O que viria da nuvem entra
# pelo gancho de esboço (__chatArqEsboco). O vídeo da foto é WebM porque o navegador sem janela não toca MP4; no celular a entrega é MP4.
import sys, os, subprocess, base64
AQUI = os.path.dirname(os.path.abspath(__file__)); R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
SAIDA = sys.argv[1]; os.makedirs(SAIDA, exist_ok=True); BASE = open(AQUI + '/base.txt').read().strip()
b64 = lambda p, m: 'data:%s;base64,' % m + base64.b64encode(open(p, 'rb').read()).decode()
VID, IMG = b64(sys.argv[2], 'video/webm'), b64(sys.argv[3], 'image/jpeg')
H = lambda m: '2026-12-20T21:%02d:00.000Z' % m; C = lambda e: 'stellaFotos/r-argus-1220-180200-001.' + e
A = lambda tipo, nome, tam, seg=0: {'cam': C(nome.split('.')[-1]), 'tipo': tipo, 'nome': nome, 'tam': tam, 'seg': seg}
PEDE = {'de': 'dono', 'em': H(2), 'texto': 'Argus, me manda o vídeo da animação do circuito'}
HOJE = [PEDE, {'de': 'argus', 'em': H(3), 'texto': 'Gravei o vídeo, senhor. Daqui só consigo mandar texto e imagem; ele ficou no PC, na pasta do projeto.'}]
VIDEO = [PEDE, {'de': 'argus', 'em': H(3), 'texto': 'Aqui está a animação do circuito, senhor.', 'arquivo': A('video', 'circuito-da-stella.mp4', 2202009, 8)}]
PDF = [{'de': 'dono', 'em': H(2), 'texto': 'Stella, me manda o boletim de hoje em PDF'}, {'de': 'stella', 'em': H(3), 'texto': 'Aqui está o boletim, senhor.', 'arquivo': A('doc', 'boletim-20-12.pdf', 245760)}]
XLS = [{'de': 'dono', 'em': H(2), 'texto': 'Stella, quero a Fila numa planilha'}, {'de': 'stella', 'em': H(3), 'texto': 'A Fila inteira, senhor: 308 itens.', 'arquivo': A('doc', 'fila-do-status.xlsx', 38912)}]
TXT = [{'de': 'dono', 'em': H(2), 'texto': 'Stella, me explica o circuito inteiro, com detalhe'}, {'de': 'stella', 'em': H(3), 'texto': 'A explicação ficou longa, senhor: vai inteira no arquivo. Em resumo: a frase passa pela memória e só sobe à cabeça o que ela não sabe.', 'arquivo': A('doc', 'o-circuito-explicado.txt', 6144)}]
FOTO = [{'de': 'dono', 'em': H(2), 'texto': 'Argus, me passa o circuito da Stella'}, {'de': 'argus', 'em': H(3), 'texto': 'Aqui está o circuito da Stella, senhor.', 'arquivo': A('imagem', 'circuito.jpg', 0)}]
def roda(passos):
    www = esboco._monta('/tmp/entrega_prop', BASE, AQUI + '/mudanca.patch'); esboco.serve(www, 8877); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--autoplay-policy=no-user-gesture-required'])
        c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
        c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
        c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
        pg = c.new_page(); base = 'http://lafouch-teste:8877/'; ER = []; pg.on('pageerror', lambda e: ER.append(str(e)))
        d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
        pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
        pg.add_style_tag(content='*{animation:none!important;transition:none!important}')
        pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(700)
        for foto, conversa, url, faz in passos:
            cam = next((m['arquivo']['cam'] for m in conversa if m.get('arquivo')), '')
            pg.evaluate("([L,c,u,poe])=>{ if (poe) window.__chatArqEsboco(c,u); window.__chatEsboco(L); }", [conversa, cam, url, url != 'nada']); pg.wait_for_timeout(900)
            for sel in faz: pg.click(sel); pg.wait_for_timeout(1500)
            pg.screenshot(path='%s/%s.jpg' % (SAIDA, foto), type='jpeg', quality=92); print(foto, flush=True)
            if faz: pg.mouse.click(8, 8); pg.wait_for_timeout(400)
        print('erros', ER[:3]); b.close()
    subprocess.run(['fuser', '-k', '8877/tcp'], capture_output=True)
roda([('0-hoje', HOJE, 'nada', []), ('1-video', VIDEO, 'nada', []), ('3-pdf', PDF, 'nada', []), ('4-planilha', XLS, 'nada', []), ('5-texto-longo', TXT, 'nada', []),
      ('6-baixando', VIDEO, 0, []), ('7-nao-carregou', VIDEO, None, []), ('8-imagem-como-hoje', FOTO, IMG, []), ('2-tocar-abre-o-video', VIDEO, VID, ['[data-arq]'])])
