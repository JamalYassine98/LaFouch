# Filma o esboço "Central Stella = a tela única da Stella" no tamanho do celular do dono.
# uso: python3 filma.py <www> <porta> <saida> hoje|foto|filme
import sys, os, json, subprocess
R = '/home/claude/lafouch-app'
sys.path.insert(0, R + '/work/stella')
for d in subprocess.check_output(['find', R + '/work', '-name', 'aparelhos.py', '-o', '-name', 'loja.py']).decode().split(): sys.path.insert(0, os.path.dirname(d))
sys.path.insert(0, R + '/work/stella/robos/argus/motor'); sys.path.insert(0, R + '/work/kit')
import esboco, loja, aparelhos, sim
from playwright.sync_api import sync_playwright
WWW, PORTA, SAIDA, MODO = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
L = json.load(open('/home/claude/lafouch/work/esbocos/mapa-unico/stella-estudando/linhas-da-aula-real-16-12.json'))
AULA = 'Escrever a fala do cliente do jeito certo'
esboco.serve(WWW, PORTA); W, Hh, dpr, toque = aparelhos.FAIXA[aparelhos.DONO]; os.makedirs(SAIDA, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS + ['--host-resolver-rules=MAP lafouch-teste 127.0.0.1'])
    c = sim.contexto(b, W, Hh, toque=toque, dpr=1.5, lingua='pt-BR', escuro=True, sem_trabalhador=True, fuso=aparelhos.FUSO)
    c.route('**/*.googleapis.com/**', lambda r: r.fulfill(status=404, body='')); c.route('**/esboco.json', lambda r: r.fulfill(status=404, body=''))
    c.add_init_script("try{sessionStorage.setItem('lf_ni','1')}catch(e){}")
    pg = c.new_page(); base = 'http://lafouch-teste:%d/' % PORTA; E = []; pg.on('pageerror', lambda e: E.append(str(e)))
    d = loja.cenario('normal'); pg.goto(base + 'version.json'); pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.evaluate("u=>location.replace(u)", base + 'index.html#test'); pg.wait_for_function('window.__LF', timeout=20000)
    pg.add_style_tag(content='*{animation:none!important}')
    pg.evaluate("()=>window.__LF.setView('central')"); pg.wait_for_timeout(500)
    n = [0]; clip = ['', 0]
    def foto(nome=None):
        pg.evaluate("()=>Promise.all([...document.images].filter(i=>!i.complete).map(i=>i.decode().catch(()=>0)))")
        pg.screenshot(path='%s/%s.jpg' % (SAIDA, nome or 'q%04d' % n[0]), type='jpeg', quality=90)
        if not nome: n[0] += 1
    def poe(fase, k=0, letras=0, livre='desenhando', pc=True, nome=None):
        ls = L[:k]; feitas = k if fase != 'pergunta' else max(0, k - 1)
        e = {'aula': AULA, 'total': 100, 'feitas': feitas, 'certas': sum(1 for x in ls[:feitas] if x['c']), 'linhas': ls, 'fase': fase, 'letras': letras} if k else None
        cena = 'dormindo' if not pc else 'anotando' if fase == 'pergunta' else 'olhando' if fase == 'resposta' else livre
        if cena != clip[0]: clip[0] = cena; clip[1] = 0
        fr = clip[1] % 120 + 1; clip[1] += 1
        pg.evaluate("o=>window.__stellaEsboco(o)", {'pc': pc, 'livre': livre, 'estudo': e, 'quadro': 'fl/%s_%03d.jpg' % (cena, fr)})
        foto(nome)
    if MODO == 'hoje':   # a Central de hoje: abre em Pendências; a outra parte é Máquinas
        pg.evaluate("o=>window.__maqEsboco(o)", {'pc': {'vivo': True}}); foto('hoje-central-pendencias')
        pg.evaluate("()=>{var e=[...document.querySelectorAll('.ctLados .seg')].find(x=>/M.quinas/.test(x.innerText)); e&&e.click()}"); pg.wait_for_timeout(400); foto('hoje-central-maquinas')
    elif MODO == 'foto':
        poe('pergunta', 2, 26, nome='aula-pergunta'); poe('resposta', 2, 99, nome='aula-correcao'); poe('resposta', 3, 99, nome='aula-certo')
        MEDE = "()=>{var v=document.getElementById('v-central'),u=v.lastElementChild.getBoundingClientRect(),z=document.querySelector('.cvz input[type=text]');return {tela:innerHeight,fimDoConteudo:Math.round(u.bottom),caixaDaConversa:z?Math.round(z.getBoundingClientRect().top):null,rola:document.documentElement.scrollHeight>innerHeight}}"
        print('cabe? (aula)', pg.evaluate(MEDE), pg.evaluate("()=>({alturaDaPagina:document.documentElement.scrollHeight,folgaEmbaixo:getComputedStyle(document.getElementById('v-central')).paddingBottom+' '+getComputedStyle(document.body).paddingBottom+' '+getComputedStyle(document.querySelector('main')||document.body).paddingBottom})"))
        for cn in ('rezando', 'biblia', 'lendo', 'desenhando', 'planta', 'estrelas'): clip[0] = ''; poe('livre', 3, 0, livre=cn, nome='livre-' + cn)
        clip[0] = ''; poe('livre', 3, 0, pc=False, nome='dormindo'); print('cabe? (dormindo)', pg.evaluate(MEDE))
    else:
        for _ in range(78): poe('livre')
        for k in (1, 2):
            f = L[k - 1]['f']; N = len(f); t = 0
            while t < max(56, int(N / 1.2) + 18): poe('pergunta', k, min(N, int(t * 1.2))); t += 1
            for _ in range(66 if L[k - 1]['c'] else 96): poe('resposta', k, N)
        for _ in range(84): poe('livre', 2, 0, livre='rezando')
        for _ in range(72): poe('livre', 2, 0, pc=False)
    print(n[0], E); b.close()
subprocess.run(['fuser', '-k', '%d/tcp' % PORTA], capture_output=True)
