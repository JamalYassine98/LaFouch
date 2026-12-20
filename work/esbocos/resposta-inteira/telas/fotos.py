# Fotografa o esboço "a linha nova na conversa" (o balão mostra a quebra de linha · a caixa de escrever tem várias linhas):
#   python3 fotos.py <saida>
# HOJE = a cópia do app de verdade (a base, v757) · PROPOSTA = a base + mudanca.patch. A mesma conversa nas duas; o texto da caixa é
# digitado de verdade (o teclado do navegador), para a foto mostrar o que o campo faz com o Enter.
import sys, os, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw, ImageFont
SAIDA = sys.argv[1]; os.makedirs(SAIDA, exist_ok=True); BASE = open(AQUI + '/base.txt').read().strip()
H = lambda m: '2026-12-20T21:%02d:00.000Z' % m
LISTA = 'Senhor, olhei o boletim agora. As matérias em que mais preciso de reforço são estas:\n- Montar frase 01: 68,8\n- Língua real: 76\n- Situação 01: 79\nAinda sem prova: Montar frase 02 a 05, Situação 02 e 03 e Vontade.'
DONO = 'Quero três coisas:\n1 as matérias fracas\n2 as que faltam prova\n3 a ordem do reforço'
CONVERSA = [{'de': 'dono', 'em': H(2), 'texto': 'Stella, me diga as matérias que você precisa reforçar'}, {'de': 'stella', 'em': H(3), 'texto': LISTA}]
COM_A_MINHA = CONVERSA + [{'de': 'dono', 'em': H(4), 'texto': DONO}]
CAIXA = ['Quero três coisas:', '1 as matérias fracas', '2 as que faltam prova']   # o que o dono digita, com Enter entre as linhas
MUITAS = CAIXA + ['3 a ordem do reforço', '4 quanto tempo leva', '5 quando começamos', '6 e me avise no fim']


def roda(nome, patch, passos):
    www = esboco._monta('/tmp/linha_' + nome, BASE, patch); esboco.serve(www, 8878); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
        c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
        c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
        c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
        pg = c.new_page(); base = 'http://lafouch-teste:8878/'; ER = []; pg.on('pageerror', lambda e: ER.append(str(e)))
        d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
        pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
        pg.add_style_tag(content='*{animation:none!important;transition:none!important}')
        pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(700)
        for foto, conversa, digita in passos:
            pg.evaluate("L=>window.__chatEsboco(L)", conversa); pg.wait_for_timeout(700)
            campo = pg.locator('#chatUnico .tvCx input[type=text], #chatUnico .tvCx textarea').first
            campo.fill('')
            if digita:
                campo.click()
                for i, linha in enumerate(digita):
                    if i: pg.keyboard.press('Enter')   # o Enter do teclado do celular (o dedo: pointer coarse)
                    pg.keyboard.type(linha)
                pg.wait_for_timeout(500)
                pg.evaluate("()=>{var L=document.querySelector('#chatUnico .tvLista'); if(L) L.scrollTop=L.scrollHeight}"); pg.wait_for_timeout(300)
            pg.screenshot(path='%s/%s-%s.png' % (SAIDA, foto, nome)); print(foto, nome, 'valor do campo:', repr(campo.input_value())[:90], flush=True)
            if digita:
                campo.fill(''); pg.wait_for_timeout(200)
        print('erros', ER[:3]); b.close()
    subprocess.run(['fuser', '-k', '8878/tcp'], capture_output=True)


PASSOS = [('1-a-lista-no-balao', CONVERSA, None), ('2-a-minha-fala-com-linhas', COM_A_MINHA, None), ('3-escrevendo-3-linhas', CONVERSA, CAIXA), ('4-escrevendo-7-linhas', CONVERSA, MUITAS)]
roda('hoje', None, PASSOS); roda('proposta', AQUI + '/mudanca.patch', PASSOS)

# UM ARQUIVO POR TELA: Hoje × Proposta lado a lado (regra 11)
def letra(t):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, t)
    return ImageFont.load_default()
for foto, _, _ in PASSOS:
    a, p = (Image.open('%s/%s-%s.png' % (SAIDA, foto, n)).convert('RGB') for n in ('hoje', 'proposta'))
    m, topo = 24, 64; tela = Image.new('RGB', (a.width + p.width + 3 * m, a.height + topo + m), (16, 18, 24)); ds = ImageDraw.Draw(tela)
    for x, im, nome in ((m, a, 'HOJE (v757)'), (2 * m + a.width, p, 'PROPOSTA')):
        ds.text((x, 18), nome, fill=(235, 235, 240), font=letra(28)); tela.paste(im, (x, topo))
    tela.save('%s/%s.jpg' % (AQUI, foto), quality=90)
    for n in ('hoje', 'proposta'): os.remove('%s/%s-%s.png' % (SAIDA, foto, n))
    print('pronto', foto)
