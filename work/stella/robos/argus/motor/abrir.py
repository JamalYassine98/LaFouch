import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · a porta para abrir o app e o site (pagina: o que é comum; abre: o app; setor_site/site.py: o site). Tudo passa por work/kit/sim.py (um simulador só).
# Antes de o app carregar entram: a base comum do Argus (js/base.js) e o relógio parado (js/relogio.js) — os mesmos do Android emulado.
# A loja de teste entra pelo armazenamento do app (o caminho de verdade de um usuário).
import os, sys, json, datetime
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz()
sys.path.insert(0, os.path.join(R, 'work', 'kit')); sys.path.insert(0, os.path.join(A, 'motor'))
_argv = sys.argv[:]; import kit; sys.argv[:] = _argv      # kit lê sys.argv ao importar
import sim, aparelhos, loja, mundo, aovivo
from js import js
def _t0(data): return str(int(datetime.datetime.fromisoformat(data).timestamp() * 1000))
def relogio(data=loja.DATA): return js('relogio').replace('__T0__', _t0(data))
def tempo_mentira(data=loja.DATA):
    """Os dois códigos do tempo de mentira da FOTO (motor/js/tempo_mentira.js) — o mesmo no simulador e no Android emulado."""
    return (js('tempo_mentira_lib'), js('tempo_mentira').replace('__T0__', _t0(data)))
PASSO_MS = 100   # o tempo de mentira anda em passos de 0,1 s
def anda(pg, ms):
    """FOTO: faz o tempo de mentira andar ms, em passos de 0,1 s; entre um passo e outro espera de verdade o que está chegando pela
    rede (a loja, as letras) — senão a ordem 'chegou × passou o tempo' muda de máquina para máquina. Sem tempo de mentira = espera de verdade."""
    aovivo.vive()   # a câmera de uma conferência ao vivo responde a quem olha enquanto o tempo anda (aovivo.camera; sem câmera, nada)
    if not pg.evaluate("()=>!!window.__argusTempo"): pg.wait_for_timeout(ms); return
    for _ in range(max(1, int(ms // PASSO_MS))):
        aovivo.vive()
        pg.evaluate("(ms)=>window.__argusTempo.avanca(ms)", PASSO_MS)
        for _ in range(150):   # até 3 s de verdade esperando a rede
            if getattr(pg, '_argus_rede', 0) <= 0: break
            pg.wait_for_timeout(20)
    # as animações do CSS andam no relógio de verdade (não no de mentira): no fim de cada trecho elas vão para o mesmo ponto
    # (motor/js/base.js A.parar: a que acaba vai para o fim, a que repete sem fim fica no começo) — senão um botão ainda deslizando conta como fora da tela
    pg.evaluate("()=>window.__argus&&window.__argus.parar()")
_NAVS = {}; _HOJE = {}
def porta_hoje():
    """porta=None = o app de hoje: montado do código do commit atual (motor/esboco.py: hoje), servido uma vez por rodada."""
    import esboco
    if not _HOJE and os.environ.get('ARGUS_PORTA'): _HOJE['porta'] = int(os.environ['ARGUS_PORTA'])   # um olho da fila (motor/fila.py): usa a cópia que a rodada já serve
    if not _HOJE: _HOJE['porta'] = esboco.serve(esboco.hoje(), kit.PA)   # o commit de quando a rodada começou: um commit novo no meio não muda o que se confere
    return _HOJE['porta']
def navegador_de(pw, letras):
    """Um navegador aberto por tipo de letras (o do PC e o do Android), reaproveitado enquanto o Playwright estiver aberto."""
    k = (id(pw), letras)
    if k not in _NAVS or not _NAVS[k].is_connected(): _NAVS[k] = sim.navegador(pw, letras=letras)
    return _NAVS[k]
def pagina(pw, aparelho, navegador=None, escuro=None, lingua='pt-BR', reduzir_movimento=None, scripts=(), data=loja.DATA, letra=1.0, foto=False):
    """A aba do simulador, igual para o app e o site: o aparelho (com as letras do Android no celular), a internet de fora cortada,
    a base do Argus e o relógio parado antes da página, e a letra grande do celular logo antes do fim do <head> (depois de todo o CSS
    da página, antes de ela desenhar). Devolve (o que fechar, contexto, página)."""
    W, H, dpr, toque = aparelhos.FAIXA[aparelho]
    letras = 'android' if toque else None   # tela de celular = as letras do Android (aprovado 25/11 10:07)
    if navegador is not None and getattr(navegador, '_letras', None) != letras: navegador = navegador_de(pw, letras)
    b = navegador or sim.navegador(pw, letras=letras)
    c = sim.contexto(b, W, H, toque=toque, dpr=dpr, lingua=lingua, escuro=escuro, sem_trabalhador=True, fuso=aparelhos.FUSO,
                     movimento=None if reduzir_movimento is None else (not reduzir_movimento))
    c._argus_fora = []   # o que tentou sair para a internet (cortado aqui): (endereço, tipo) — tipo 'document' = a página tentou ir para fora
    c.route('**/*', lambda r: r.continue_() if mundo.dentro(r.request.url) else (c._argus_fora.append((r.request.url, r.request.resource_type)), r.abort()))   # a rede do mundo fixo (motor/mundo.py)
    for s in (js('base'), relogio(data)) + (tempo_mentira(data) if foto else ()) + tuple(scripts): c.add_init_script(s)
    if letra != 1.0:   # MUNDO FIXO · a letra do celular ANTES de o app medir (motor/mundo.py): o que escreve direto na peça cresce no mesmo
        c.add_init_script('(' + js('letra') + ')(' + repr(float(letra)) + ')')   # instante (js/letra.js); a página e o CSS chegam já crescidos
        def com_letra(r):
            t = r.request.resource_type
            if t not in ('document', 'stylesheet'): return r.fallback()
            resp = r.fetch(); h = resp.text()
            r.fulfill(response=resp, body=mundo.letra_html(h, letra) if t == 'document' else mundo.letra_css(h, letra))
        c.route('http://localhost*/**', com_letra)
    pg = c.new_page()
    pg._argus_rede = 0   # pedidos a caminho (o tempo de mentira espera por eles: anda())
    def _mais(r): pg._argus_rede += 1
    def _menos(r): pg._argus_rede -= 1
    pg.on('request', _mais); pg.on('requestfinished', _menos); pg.on('requestfailed', _menos)
    if letras == 'android': c.new_cdp_session(pg).send('Page.setFontFamilies', {'fontFamilies': {'standard': 'Roboto'}})   # a letra-padrão do Android
    return (c if navegador else b), c, pg
def pronta_para_foto(pg):
    """FOTO: o mesmo instante sempre (motor/js/foto.js — o mesmo código no Android emulado)."""
    pg.evaluate(js('foto'))
def mundo_parado(pg, letra=1.0, guardado=None):
    """Confere o MUNDO FIXO desta abertura (motor/mundo.py: base, relógio, sorteio, letra, abertura limpa): se algo quebrou, a rodada
    para aqui — nunca segue conferindo num mundo que anda."""
    q = mundo.confere(pg, letra=letra, guardado=guardado)
    if q: raise SystemExit('mundo fixo quebrado: ' + ' · '.join(q))
def abre(pw, aparelho=aparelhos.DONO, tema='escuro', cenario='normal', sem_internet=False, data=loja.DATA, porta=None, navegador=None, antes=None, reduzir_movimento=None, scripts=(), letra=1.0, foto=False):
    """O APP. porta=None → o app de hoje (montado do código do commit atual); porta=N → uma cópia servida em N (ex.: a cópia de um esboço).
    navegador = um navegador já aberto (para abrir muitas vezes depressa); aí o que volta para fechar é só a aba (contexto).
    scripts = códigos que entram antes do app (ex.: a biometria do setor App). letra = a letra do celular (1,15 · 1,3 no app)."""
    assert tema in aparelhos.MODOS['app']['tema'], 'tema %s não existe no app' % tema
    if porta is None: porta = porta_hoje()
    f, c, pg = pagina(pw, aparelho, navegador, escuro=(tema == 'escuro'), reduzir_movimento=reduzir_movimento, scripts=scripts, data=data, letra=letra, foto=foto)
    if antes: antes(pg)   # ex.: ligar a cobertura do código ANTES de o app carregar
    guardado = None
    if cenario is not None:
        d = cenario if isinstance(cenario, dict) else loja.cenario(cenario)   # um cenário pelo nome, ou uma loja já pronta ({'ls','big'})
        pg.goto('http://localhost:%d/version.json' % porta); guardado = pg.evaluate(loja.POE, [loja.CHAVE, d['ls'], d['big']])
    pg.goto('http://localhost:%d/index.html#test' % porta)
    if foto:   # o app só anda quando o tempo de mentira anda: passo a passo até ele estar pronto (no máximo 20 s de mentira)
        for _ in range(200):
            if pg.evaluate("()=>!!window.__LF"): break
            anda(pg, PASSO_MS)
        else: raise SystemExit('o app não abriu com o tempo de mentira (20 s)')
    else: pg.wait_for_function('window.__LF', timeout=20000)
    anda(pg, 1200); mundo_parado(pg, letra=letra, guardado=guardado)
    if sem_internet:
        c.set_offline(True); pg.evaluate("()=>window.dispatchEvent(new Event('offline'))"); pg.wait_for_timeout(400)
    return f, pg
