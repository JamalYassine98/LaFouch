import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A PESQUISA NA INTERNET, PELO NAVEGADOR DO PC (dono 28/12: "deixa ela clicar então… EU sou quem vai utilizar a Stella" · quer uma busca completa e grátis · "se aparecer o eu não sou robô ela pede MINHA A
# PERMISSÃO para eu tocar" · 29/12 07:16: "faz a melhoria de pesquisa que eu te pedi antes"). Até 29/12 a pesquisa era um programa que pedia a página por baixo (sem navegador): o Google e o DuckDuckGo o
# barravam, o Bing vinha vazio — e ela ficava sem nada para ler. Aqui ela faz como uma pessoa: abre o navegador do PC (o mesmo Chrome dos olhos do Argus: kit/sim), entra no site de busca, clica na caixa,
# escreve, aperta Enter, LÊ o que apareceu e abre a primeira página. Sem disfarce: o navegador se apresenta como é. O site pediu a prova de que não é um robô → ela NÃO toca nem contorna: passa ao
# próximo site e conta; se todos pedirem, diz que precisa do toque do dono.
#   responde(o que procurar) → o texto do que LEU (os resultados com o endereço, e o começo da primeira página), ou a verdade de por que não leu. Nunca completa de cabeça.
import re, urllib.parse
SITES = (('DuckDuckGo', 'https://duckduckgo.com/'), ('Bing', 'https://www.bing.com/'), ('Google', 'https://www.google.com/'))   # na ordem em que ela tenta
CAIXA = 'textarea[name=q], input[name=q]'   # a caixa de busca dos três
PROVA = re.compile(r'captcha|not a robot|n[aã]o sou um rob[oô]|unusual traffic|tr[aá]fego incomum|verify (that )?you( are|.re) (a )?human|confirme que (voc[eê] )?[eé] humano|/sorry/|challenge|bots tamb[eé]m usam|feita por um ser humano|made by a human', re.I)   # a página que pede a prova de que não é um robô
DA_CASA = re.compile(r'\b(clientes?|pedidos?|vendas?|senha|chave|(nossa|minha) loja)\b', re.I)   # o que é da casa não vai para a internet
ESPERA = 12000    # ms que ela espera uma página; a que não vem, ela conta que não veio
ACHADOS, TRECHO, PAGINA = 4, 170, 520   # quantos resultados conta · as letras de cada um · as letras da primeira página (cabe no que uma consulta devolve: ferramentas.TAM)
# o que apareceu: cada título (h2/h3) que é, ou tem, um link para FORA do site de busca, com o texto do bloco dele
LE = r"""(mx)=>{const fora=h=>{try{const u=new URL(h);return /^https?:$/.test(u.protocol)&&!/(duckduckgo|bing|google|microsoft|msn)\./.test(u.hostname)}catch(e){return false}};
  const vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0}; const out=[],vi=new Set();
  for(const h of document.querySelectorAll('h2,h3')){ if(!vis(h)) continue; const a=h.closest('a')||h.querySelector('a')||(h.parentElement&&h.parentElement.closest('a')); if(!a||!fora(a.href)||vi.has(a.href)) continue;
    const t=h.innerText.trim(); if(t.length<4) continue; let b=h,x=''; for(let i=0;i<4&&b.parentElement;i++){b=b.parentElement; x=b.innerText.replace(/\s+/g,' ').trim(); if(x.length>t.length+60) break}
    vi.add(a.href); out.push({t, u:a.href, x:x.replace(t,'').trim()}); if(out.length>=mx) break}
  return out}"""
# o texto de uma página: os parágrafos de verdade (frases), sem menu nem rodapé
TEXTO = r"""()=>{const r=document.querySelector('article')||document.querySelector('main')||document.body; return [...r.querySelectorAll('p')].map(p=>p.innerText.replace(/\s+/g,' ').trim()).filter(t=>t.length>80).slice(0,6).join(' ')}"""


def _abre(pw):
    """o navegador do PC, como ele é (kit/sim: o mesmo dos olhos), numa janela de computador"""
    sys.path.insert(0, casa.kit()); import sim
    b = pw.chromium.launch(executable_path=sim.EXE, args=sim.ARGS); return b, b.new_context(viewport={'width': 1280, 'height': 800}, locale='pt-BR').new_page()


def _casa(u): return urllib.parse.urlparse(u).hostname or u


def procura(pg, nome, site, q):
    """UM site de busca, como uma pessoa: entra, clica na caixa, escreve, Enter, lê → ([{t, u, x}], por que não) — a prova de robô não se toca"""
    pg.goto(site, wait_until='domcontentloaded', timeout=ESPERA)
    if PROVA.search(pg.url) or not pg.locator(CAIXA).count(): return [], 'pediu a prova de que não sou um robô' if PROVA.search(pg.url + ' ' + pg.inner_text('body')[:2000]) else 'não mostrou a caixa de busca'
    c = pg.locator(CAIXA).first; c.click(timeout=ESPERA); c.type(q, delay=35); c.press('Enter')
    try: pg.wait_for_function("()=>document.querySelectorAll('h2 a, a h2, h3 a, a h3').length>2", timeout=ESPERA)
    except Exception: pass
    pg.wait_for_timeout(600); A = pg.evaluate(LE, ACHADOS)
    if A: return A, ''
    return [], 'pediu a prova de que não sou um robô' if PROVA.search(pg.url + ' ' + pg.inner_text('body')[:2000]) else 'não trouxe resultado'


def responde(busca, robo=None, abre=_abre):
    q = ' '.join(str(busca or '').split()).strip(' ?!.,:')[:200]
    if len(q) < 3: return 'NÃO PESQUISEI: faltou dizer o que procurar.'
    if DA_CASA.search(q): return 'NÃO PESQUISEI: isso é assunto da casa, e não vai para a internet.'
    from playwright.sync_api import sync_playwright
    nao = []
    with sync_playwright() as pw:
        b, pg = abre(pw)
        try:
            for nome, site in SITES:
                try: A, porque = procura(pg, nome, site, q)
                except Exception as e: A, porque = [], 'não abriu (%s)' % type(e).__name__
                if not A: nao.append('%s %s' % (nome, porque)); continue
                diz = ['PESQUISEI "%s" no %s, pelo navegador do PC. O QUE APARECEU:' % (q, nome)] + ['%d. %s — %s [%s]' % (i, a['t'][:90], a['x'][:TRECHO], _casa(a['u'])) for i, a in enumerate(A, 1)]
                try:   # e abre a primeira página, para ler o que ela diz de verdade
                    pg.goto(A[0]['u'], wait_until='domcontentloaded', timeout=ESPERA); t = '' if PROVA.search(pg.url) else pg.evaluate(TEXTO)
                    if t: diz.append('ABRI A PRIMEIRA (%s) E LI: %s' % (_casa(A[0]['u']), t[:PAGINA]))
                except Exception: pass
                return '\n'.join(diz)
        finally: b.close()
    return 'NÃO CONSEGUI LER NADA sobre "%s": %s.%s' % (q, '; '.join(nao), ' Não toquei na prova: preciso do toque do senhor para passar.' if any('robô' in n for n in nao) else '')


if __name__ == '__main__': print(responde(' '.join(sys.argv[1:])))
