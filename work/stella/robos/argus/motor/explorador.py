# ARGUS · o explorador (Parte 3). Parte das 5 abas e toca em tudo (menos nos botões de perigo) para descobrir cada LUGAR do app:
# tela (título + a tela em que o app diz estar) e janela de baixo aberta. Para cada lugar guarda o caminho (os toques) até ele.
# Junto: erros do app no console a cada toque, e a COBERTURA do código (quais funções do app.js rodaram) para achar código morto.
# Mapa de cobertura: lugar sem retrato aprovado nunca passa.
import os, sys, json, collections
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import abrir, retrato, sim, perigo, dedo
NAV = "(k)=>window.__argus.aba(k)"; NNAV = "()=>window.__argus.nAbas()"   # motor/js/base.js
def _abre(pw, nav, caminho, porta, cobertura):
    cdp = []; erros = []
    def antes(pg):
        pg.on('pageerror', lambda e: erros.append(str(e)[:160]))
        if cobertura is not None:
            s = pg.context.new_cdp_session(pg); s.send('Profiler.enable'); s.send('Profiler.startPreciseCoverage', {'callCount': True, 'detailed': False}); cdp.append(s)
    b, pg = abrir.abre(pw, navegador=nav, porta=porta, antes=antes)
    cdp = cdp[0] if cdp else None
    return b, pg, cdp, erros, anda(pg, caminho)
def anda(pg, caminho):
    """Refaz um caminho achado: aba da barra ou toque de dedo em cada passo. Devolve O QUE O ÚLTIMO TOQUE FEZ (dedo.faz: sai para ·
    abre a janela de baixo · abre ali · nada…) — a seta do mapa; None se o caminho termina numa aba."""
    fez = None
    for k, (tipo, i) in enumerate(caminho):
        if tipo == 'aba': pg.evaluate(NAV, i); pg.wait_for_timeout(950)
        elif k == len(caminho) - 1: fez = dedo.faz(pg, i, 950)   # o mesmo toque e a mesma espera; só passa a dizer o que aconteceu
        else: dedo.toque(pg, i); pg.wait_for_timeout(950)
    return fez
def _junta(cobertura, cdp):
    if cdp is None: return
    r = cdp.send('Profiler.takePreciseCoverage')
    for s in r['result']:
        if not s['url'].endswith('/app.js'): continue
        for f in s['functions']:
            k = (f['functionName'] or '(anônima)', f['ranges'][0]['startOffset'])
            cobertura[k] = cobertura.get(k, 0) + f['ranges'][0]['count']
def _lugar(pg):
    t = pg.evaluate(retrato.TITULO); j = pg.evaluate("()=>{const j=window.__argus.janela();return j&&j.titulo}")
    return t + (' | janela: ' + j if j else '')
def explora(pw, profundidade=2, porta=None, max_toques=400, cobertura=True):
    """Devolve {'lugares': {nome: {'caminho', 'nivel'}}, 'erros': [...], 'cobertura': {(função, início): vezes}, 'toques': n}."""
    nav = sim.navegador(pw); cov = {} if cobertura else None
    lug = collections.OrderedDict(); erros = []; fila = []; n = 0
    b, pg, cdp, er, _ = _abre(pw, nav, [], porta, cov); nabas = pg.evaluate(NNAV); _junta(cov, cdp); b.close()
    for k in range(nabas): fila.append(([('aba', k)], 1, [('aba', k)], None))
    while fila and n < max_toques:
        cam, nivel, passos, de = fila.pop(0)
        b, pg, cdp, er, fez = _abre(pw, nav, cam, porta, cov); nome = _lugar(pg); n += 1
        erros += [(nome, e) for e in er]
        # A SETA DO MAPA (dono 16/12: o mapa é uma melhoria do explorador; "um mapa só"): o botão tocado fica sabendo o que fez e aonde
        # levou — mesmo quando leva a um lugar já conhecido (antes esse toque era jogado fora). É o mesmo dado das ligações dos retratos.
        if de: de.update(faz=fez, para=nome)
        if nome in lug: _junta(cov, cdp); b.close(); continue
        toc = pg.evaluate(retrato.TOCAVEIS) if ' | janela: ' not in nome else []
        # O MAPA VIVO (dono 13/12 14:48): cada lugar guarda também o caminho PELO NOME (o dedo de qualquer aparelho acha o botão pelo
        # nome e a posição é a de lá, na hora) e o que dá para tocar nele — é daqui que o Argus e os olhos navegam sem pensar
        toc = [t for t in toc if not perigo.perigoso(t)]; bot = [{k: t.get(k) for k in ('nome', 'act', 'aba', 'sinal')} for t in toc]
        lug[nome] = {'caminho': cam, 'nivel': nivel, 'passos': passos, 'tocaveis': bot}
        _junta(cov, cdp); b.close()
        if nivel >= profundidade + 1: continue
        for t, x in zip(toc, bot):
            kk = sum(1 for y in toc[:toc.index(t)] if y.get('nome') == t.get('nome'))   # o k-ésimo botão com o mesmo nome (tocaNome)
            fila.append((cam + [('toque', t['i'])], nivel + 1, passos + [('toca', t.get('nome'), kk)], x))
    nav.close()
    return {'lugares': lug, 'erros': erros, 'cobertura': cov, 'toques': n, 'fila_restante': len(fila)}
sys.path.insert(0, os.path.join(A, '..', '..', 'cerebro')); from fonte import caminhos   # o endereço do mapa vivo é um só: caminhos.VIVO (13/12)


def grava_mapa(X, versao):
    """O MAPA VIVO DO APP (dono 13/12 14:48: "uma melhoria do mapa (ele sempre é atualizado) e permite vocês saberem a navegação
    perfeita da minha tela e do simulador"): o passeio do explorador numa versão → {versao, lugares: {nome: {passos, tocaveis}}}. Um mapa
    só para a tela do dono e a réplica (o mesmo app); quem anda por ele é o código (cerebro/fonte/caminhos.py), não a IA."""
    M = {'versao': versao, 'feito': __import__('time').strftime('%Y-%m-%d %H:%M'),
         'lugares': {n: {'passos': v['passos'], 'tocaveis': v.get('tocaveis') or []} for n, v in X['lugares'].items() if v.get('passos')}}
    if not M['lugares']: raise SystemExit('o passeio não achou lugar nenhum: o mapa vivo não é trocado por um vazio')
    caminhos.grava_vivo(versao, M['lugares'], M['feito'])   # na casa da Stella, pela guarda (14/12): o PC e a nuvem leem o mesmo
    return M


def morto(cov):
    """Funções do app.js que nunca rodaram no passeio inteiro (candidatas a código morto; a regra 12d manda conferir rodando)."""
    return sorted(k[0] for k, v in cov.items() if v == 0)
def mapa(lugares, retratos_dir):
    """Cada lugar achado × os retratos guardados (pelo nome da tela). Sem retrato aprovado = trava."""
    pl = {}
    for f in os.listdir(retratos_dir) if os.path.isdir(retratos_dir) else []:
        if f.endswith('.json'):
            x = json.load(open(os.path.join(retratos_dir, f))); pl[x.get('titulo') or ''] = (f, retrato.valida(x))
    return {nome: (pl.get(nome) or (None, 'sem retrato')) for nome in lugares}


def publicado():
    """O APP DO PASSEIO É O DO APARELHO DO ARGUS (dono 16/12 02:05: "o Argus neste caso não precisa pensar, só roda o programa"; "no PC e
    na nuvem"): o pacote publicado do Teste — o mesmo do celular do dono, baixado e conferido pela soma (cerebro/maos/aparelho.baixa) —
    servido numa porta livre desta máquina (nunca a do aparelho vivo da mesa: servir derruba quem está na porta). → (porta, versão).
    Até 16/12 o passeio era um pedido em texto ao Argus no PC (git worktree + servidor à mão): parava sempre na permissão."""
    import socket
    sys.path.insert(0, caminhos.casa.maos()); import aparelho, esboco   # a casa da Stella diz onde moram as mãos
    www, v = aparelho.baixa()
    if not str(v.get('v', '')).isdigit(): raise SystemExit('o Teste não respondeu agora: sem a versão confirmada não há mapa novo')
    s = socket.socket(); s.bind(('127.0.0.1', 0)); porta = s.getsockname()[1]; s.close()
    return esboco.serve(www, porta), str(v['v'])


if __name__ == '__main__':   # python3 explorador.py mapa-vivo [<porta> <versão>] — o passeio só para o mapa vivo (longo). Sem porta: o app publicado do Teste
    if sys.argv[1:2] == ['mapa-vivo']:
        import subprocess
        from playwright.sync_api import sync_playwright
        minha = not sys.argv[2:]; porta, versao = publicado() if minha else (int(sys.argv[2]), sys.argv[3])
        try:
            with sync_playwright() as pw: X = explora(pw, profundidade=2, max_toques=400, porta=porta, cobertura=False)
        finally:
            if minha: subprocess.run(['fuser', '-k', '%d/tcp' % porta], capture_output=True)   # o servidor que este passeio subiu sai com ele
        M = grava_mapa(X, versao); print('mapa vivo: %d lugares (versão %s) → %s/%s' % ((len(M['lugares']), versao) + caminhos.VIVO))
