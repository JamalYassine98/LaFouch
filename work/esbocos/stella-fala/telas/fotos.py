# Fotografa o esboço "a Stella na conversa prepara a aula" (o chat único, v746): python3 fotos.py <saida>
# Monta DUAS cópias do app de verdade (hoje = a base; proposta = a base + mudanca.patch) e fotografa a conversa: hoje × proposta, o cartão da
# aula, a janela de ler e aprovar, o ajuste pedido e a aula aprovada. A conversa vem de window.__chatEsboco (só em #test).
import sys, os, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
SAIDA = sys.argv[1]; os.makedirs(SAIDA, exist_ok=True); BASE = open(AQUI + '/base.txt').read().strip()
H = lambda m: '2026-12-20T15:%02d:00.000Z' % m
AULA = {'titulo': 'Explicar a piada que contei', 'situacao': 'O dono não entendeu a piada do Argus e pede a explicação.', 'quem': 'Argus, para o dono', 'estado': 'rascunho',
        'jeitos': ['não entendi', 'me explica?', 'como assim kkk', 'qual a graça?', 'explica essa', 'não peguei'],
        'respostas': ['Explico, senhor: a graça está no duplo sentido da palavra.', 'Era um trocadilho, senhor. Explicado perde a graça, mas eu explico.', 'Perdão, senhor, meu humor é técnico. O sentido era este:']}
AULA2 = dict(AULA, jeitos=AULA['jeitos'] + ['hã?', 'que?'], respostas=AULA['respostas'] + ['Foi piada de conferente, senhor: só faz rir quem já fechou um caixa.'])
D = lambda m, t: {'de': 'dono', 'em': H(m), 'texto': t}
S_ = lambda m, t, **k: dict({'de': 'stella', 'em': H(m), 'texto': t}, **k)
PEDE = [D(1, 'Stella, quero uma aula para o Argus explicar a piada quando eu não entender')]
C1 = PEDE + [S_(2, 'Preparei o rascunho, senhor. Leia e me diga o que mudar.', aula=AULA)]
C2 = C1 + [D(4, 'Stella, acrescenta "hã?" e "que?" nos jeitos e mais uma resposta com humor seco'), S_(5, 'Acrescentei, senhor. O rascunho novo:', aula=AULA2)]
C3 = C1 + [D(4, 'Stella, acrescenta "hã?" e "que?" nos jeitos e mais uma resposta com humor seco'), S_(5, 'Acrescentei, senhor. O rascunho novo:', aula=dict(AULA2, estado='aprovada')), S_(6, 'A aula entrou na memória, senhor.')]
HOJE = PEDE + [{'de': 'argus', 'em': H(2), 'texto': 'Diga o que precisa, senhor, e tento ajudar.'}]
def roda(nome, www, porta, passos):
    esboco.serve(www, porta); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1', '--autoplay-policy=no-user-gesture-required'])
        c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
        c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/*.firebaseio.com/**', lambda r: r.abort())
        c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
        pg = c.new_page(); base = 'http://lafouch-teste:%d/' % porta; ER = []; pg.on('pageerror', lambda e: ER.append(str(e)))
        d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
        pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
        pg.add_style_tag(content='*{animation:none!important;transition:none!important}')
        pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(700)
        for foto, conversa, faz in passos:
            pg.evaluate("L=>{ if (window.__chatEsboco) window.__chatEsboco(L) }", conversa); pg.wait_for_timeout(700)
            for sel in faz: pg.click(sel); pg.wait_for_timeout(600)
            pg.screenshot(path='%s/%s-%s.jpg' % (SAIDA, nome, foto), type='jpeg', quality=92)
            print(nome, foto, pg.evaluate("()=>{const j=document.querySelector('.cvAulaJn')||document.querySelector('#chatUnico');return j?j.innerText.replace(/\\n+/g,' | ').slice(0,260):'(nada)'}"), flush=True)
            pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        print(nome, 'erros', ER[:3]); b.close()
    subprocess.run(['fuser', '-k', '%d/tcp' % porta], capture_output=True)
prop = esboco._monta('/tmp/stfala_prop', BASE, AQUI + '/mudanca.patch')
roda('prop', prop, 8874, [('1-o-rascunho', C1, []), ('2-ler-e-aprovar', C1, ['.cvAula']), ('3-o-ajuste', C2, []), ('4-aprovada', C3, [])])
hoje = esboco._monta('/tmp/stfala_hoje', BASE)
roda('hoje', hoje, 8875, [('0-hoje', HOJE, [])])
