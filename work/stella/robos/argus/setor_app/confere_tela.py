"""CONFERIR UMA TELA, no navegador do PC: o app de hoje com o retrato que o dono aprovou, peça por peça.

    alguém pede (gestos.pede) → O NAVEGADOR DO PC abre na câmera que confere, e é filmado → O OLHO APONTA: lê a tela, passa por cada diferença, e fica parado em cima da primeira
    → o que está diferente, em palavras

O dono vê tudo pela câmera: o app pede o vídeo de quem aparece em estado(). Fecha sozinho, quando passam cinco minutos sem trabalho e sem ninguém olhando: dá tempo de ele ler o aviso e abrir a
câmera."""
import os, queue, threading, time
import casa, navegador_do_pc

SOBRA = 300                      # segundos
FECHA = threading.RLock()        # fechar e pedir nunca acontecem ao mesmo tempo
ABERTOS = {}                     # a câmera → {pedidos: a fila dela · tela: o que mostra · faz: o que confere agora · visto: quando trabalhou, ou foi olhada}


class Fila(queue.Queue):
    """os pedidos de uma câmera. Quem pede no instante em que o navegador fecha não fica esperando: o pedido abre outro"""
    def __init__(self, quem, log): super().__init__(); self.quem, self.log, self.fechou = quem, log, False

    def put(self, item, *a, **k):
        with FECHA:
            if not self.fechou: return super().put(item, *a, **k)
        f = fila(self.quem, self.log); f.put(item) if f else item[1].put('o aparelho de %s não abriu agora' % self.quem)

    def fecha(self, so_vazia=False):
        """→ fechou? só quando não há pedido; se o navegador caiu, quem esperava fica sabendo"""
        with FECHA:
            if so_vazia and not self.empty(): return False
            self.fechou = True; ABERTOS.pop(self.quem, None) if (ABERTOS.get(self.quem) or {}).get('pedidos') is self else None
            while not self.empty(): self.get()[1].put('o aparelho de %s fechou antes de conferir' % self.quem)
            return True


def fila(quem, log=None):
    """→ a fila do navegador dele, que abre se não estava aberto; None = não abriu, e o registro diz por quê"""
    import canal
    quem = casa.DO_ARGUS if quem == 'ARGUS' else quem
    with FECHA:
        e = ABERTOS.get(quem)
        if e is None: log = log or canal.LOG[0]; e = ABERTOS[quem] = {'pedidos': Fila(quem, log), 'tela': None, 'faz': None, 'visto': time.time()}; threading.Thread(target=_trabalha, args=(quem, e, log), daemon=True).start()
    t0 = time.time()
    while time.time() - t0 < 60 and ABERTOS.get(quem) is e:
        if e['tela']: return e['pedidos']
        time.sleep(0.3)
    return None


def estado():
    """as câmeras com o navegador aberto, e o que cada uma faz, para o app → {câmera: {faz}}"""
    def faz(e): t = e['tela'].get('textos') or []; return e['faz'] or 'em ' + (t[0] if t else e['tela'].get('tela') or 'o app')
    return {quem: {'faz': faz(e)[:80]} for quem, e in list(ABERTOS.items()) if e['tela']}


def _porta(quem, da_conferencia=False): return navegador_do_pc.PORTA + (42 if da_conferencia else 32) + casa.OLHOS_TODOS.index(quem)      # cada câmera na sua: duas ao mesmo tempo não se derrubam


def _trabalha(quem, e, log):
    """a linha do navegador de uma câmera: abre, atende a fila dela, e fecha"""
    from playwright.sync_api import sync_playwright
    import aparelhos, olhos, video
    cadeira = olhos.senta([quem])      # a dele, no grupo dos oito; None = ele já está nela, a serviço da cabeça
    try:
        www, v = navegador_do_pc.baixa(); W, H = aparelhos.FAIXA[aparelhos.DONO][:2]
        with sync_playwright() as pw:
            A = navegador_do_pc.Aparelho(pw).abre(www, _porta(quem)); log('aparelho de %s: no Início' % quem)
            filme = video.Transmissor(A.ctx, A.pg, video.SinalEscritorio(quem), W, H, navegador_do_pc.DPR, log)
            try:
                while time.time() - e['visto'] < SOBRA or not e['pedidos'].fecha(so_vazia=True):
                    filme.volta(); e['tela'] = A.olha()
                    if filme.filmando: e['visto'] = time.time()
                    while not e['pedidos'].empty():
                        gesto, volta = e['pedidos'].get(); tela = gesto.get('tela'); e['faz'] = 'conferindo %s' % str(tela or '')[:60]
                        try: volta.put(confere(A, www, v.get('v') or v.get('versao') or '?', tela, quem, filme, log))
                        except (Exception, SystemExit) as x: volta.put('o gesto falhou (%s: %s)' % (type(x).__name__, str(x)[:120]))
                        e['faz'] = None; e['visto'] = time.time()
                    filme.tx.wait_for_timeout(1000)      # a espera atende o Chrome: sem isso ele segura o filme, um quadro por segundo
            finally: filme.fecha(); A.fecha()
    except (Exception, SystemExit) as x: log('aparelho de %s: %s: %s' % (quem, type(x).__name__, str(x)[:160]))
    finally: olhos.levanta(cadeira); e['pedidos'].fecha(); log('aparelho de %s: fechou (sem trabalho e ninguém olhando)' % quem)


def confere(A, www, versao, busca, quem, filme, log=print):
    """O OLHO APONTA: a comparação é a mesma do selo (robos/argus/motor/compara), numa aba em que o relógio e a loja são sempre os mesmos; a câmera a segue, e a aba fica sendo a tela dele. O certo é o
    retrato com o carimbo do dono; e, se há um esboço aprovado e ainda não feito, também ele"""
    import abrir, aovivo, aparelhos, compara, esboco, mapa_do_app, retrato as retratos
    R = mapa_do_app.aprovados(busca); C = [r for r in R if retratos.valida(r) == 'aprovada']
    if not C: return 'o retrato de "%s" não tem o carimbo do senhor: não serve de certo' % R[0]['tela'] if R else 'não há retrato aprovado de "%s"' % busca
    retrato, ficou, proposto = C[0], [], {}; porta = esboco.serve(www, _porta(quem, True)); navegador = abrir.navegador_de(A.pw, 'android' if aparelhos.FAIXA[aparelhos.DONO][3] else None)
    with aovivo.camera(retrato, quem, filme, log=log) as acabou:
        D = compara.confere(A.pw, retrato, porta, temas=['escuro'], navegador=navegador, olha=lambda pg, D: aovivo.olha(pg, D, quem), fica=lambda fecha, pg: ficou.append((fecha, pg)), proposto=proposto).get('escuro') or []; acabou(D)
    if ficou: A.mostra(*ficou[0])
    conferi = 'a tela "%s" do app de hoje (versão %s) × o retrato aprovado (%s)' % (retrato['tela'], versao, (retrato.get('aprovacao') or '?')[:16])
    falta = ['\nO esboço aprovado %s: a tela é %s%s' % (os.path.basename(e), v, ('; falta fazer %d coisa(s): ' % len(F) + ', '.join(f[0] for f in F[:4])) if F else '') for e, v, F in proposto.get('escuro', [])]
    return conferi + (': %d diferença(s):\n' % len(D) + '\n'.join('- %s: %s' % (d[0], compara.frase(d)) for d in D) if D else ': IGUAL, nenhuma diferença.') + ''.join(falta)
