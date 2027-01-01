"""O ARGUS NA SALA do app do dono, só como corpo: as mãos e os olhos. Ele não conversa nela: toda fala vai pelo chat, onde a leitura decide quem responde.

    o app do Teste, aberto, abre a sala e manda o código dela (central_stella) → o Argus entra, com o crachá dele (liga) → enquanto ela viver, as mãos esperam os gestos (maos/no_celular), e as
    câmeras podem entrar → ela acaba, ou o app abre outra: ele sai

TUDO POR LÓGICA, E NÃO POR TEMPO (dono 21/12): quem diz que o celular respondeu, e que a sala acabou, é a escuta ao vivo do PC (presenca.mjs → ponte_stella.MAOS). É o losango “o Argus está na sala?”,
da página "A ORDEM CHEGA AO CELULAR" do circuito."""
import json, os, queue, threading, urllib.error
import casa, cracha, pedido_do_app, saude, valores

QUEM = 'ARGUS'
NA_SALA = {}                     # o código da sala → a linha do corpo que entrou nela
AGORA = {}                       # a sala em que ele está: {'S'}


def vivo(codigo):
    """◇ o corpo está nesta sala?"""
    linha = NA_SALA.get(str(codigo)); return bool(linha and linha.is_alive())


def ultima_arq(CX): return os.path.join(CX, 'sala', 'ultima.json')      # a sala mais nova dele: {codigo, fechada?}


def ultima(CX):
    try: return json.load(open(ultima_arq(CX), encoding='utf-8'))
    except Exception: return {}


def abre_sala(codigo, quem=QUEM): import sala_do_app; return sala_do_app.SalaNuvem(codigo, sessao=quem)


def liga(codigo, CX):
    """ELE ENTRA, numa linha só dele; o que acontecer fica no sala/vigia.log da caixa"""
    S = abre_sala(codigo)
    log = lambda t: saude.anota(os.path.join(CX, 'sala', 'vigia.log'), t)
    def corre():
        try: S.entra(); _fica(S, log)
        except BaseException as e: log('vigia: parou com erro: %s: %s' % (type(e).__name__, str(e)[:300])); raise
    linha = NA_SALA[codigo] = threading.Thread(target=corre, daemon=True); linha.start(); return linha


def _fica(S, log):
    """O CORPO NA SALA, até ela acabar ou outra chegar"""
    import no_celular, ponte_stella as ponte
    if not ponte.escuta()['proc']: log('vigia: sem a escuta ao vivo aqui (presenca.mjs) o corpo não entra — esperar o celular seria relógio'); return
    M, saiu, pedidos = ponte.MAOS, threading.Event(), queue.Queue()
    with M['cond']: M['sala'], M['fim'] = S.codigo, ''
    ponte.diz_a_escuta('argus', sala=S.codigo)
    def espera(vez):
        """dorme até algo mudar na sala depois desta vez → '' ou por que ela acabou"""
        with M['cond']: M['cond'].wait_for(lambda: M['v'] != vez or M['fim'] or M['sala'] != S.codigo); return M['fim'] or ('outra sala' if M['sala'] != S.codigo else '')
    def ate_acabar():
        while not espera(M['v']): pass
        saiu.set(); pedidos.put(None)
    def camera_entra(quem): C = abre_sala(S.codigo, quem); C.entra(); C.vez, C.espera = S.vez, S.espera; return C
    S.vez, S.espera = (lambda: M['v']), espera; AGORA['S'] = S
    log('vigia: o corpo do Argus entrou na sala'); threading.Thread(target=ate_acabar, daemon=True).start()
    try: no_celular.na_sala(S, log, saiu, QUEM, pedidos, camera_entra)
    finally:
        saiu.set(); log('vigia: o corpo saiu da sala')
        if AGORA.get('S') is S: AGORA.pop('S')


# ── A MESA DO CLAUDINHO, na mesma sala ─────────────────────────────────────────────────────────────────

def _nela(sala): return casa.SESSAO in ((sala or {}).get('sessoes') or {})


def claudinho_na_mesa():
    """ele está na sala agora? quem diz é a própria sala"""
    S = AGORA.get('S')
    try: return bool(S) and _nela(S.sala())
    except BaseException: return False


def ao_claudinho(texto):
    """a fala que a leitura disse ser para ele, ou o recado do dono, vai à mesa com o nome dele no começo: é isso que a escuta dele ouve (tools/mesa.py). Ele não está nela: nada se manda,
    e quem chamou fica sabendo"""
    S = AGORA.get('S') if claudinho_na_mesa() else _pela_nuvem() if casa.na_nuvem() else None
    if not S: raise ValueError('o Claudinho não está na mesa')
    S.fala('%s, o senhor disse: %s' % (casa.SESSAO, texto))


def _pela_nuvem():
    """A NUVEM NÃO TEM CORPO NA SALA: acha a que o dono abriu por último (o pedido sala_entra dele) e, se o Claudinho está nela, entra só para falar; senão, None"""
    P = pedido_do_app; abriu = (P.busca(P.ROBO, acao='sala_entra') or [{}])[-1]; codigo = str((abriu.get('dados') or {}).get('codigo') or '')
    try: sala = valores.do_documento(cracha.chama('GET', '%s/salas/%s' % (P.FS, codigo), robo=P.ROBO)) if codigo else {}
    except urllib.error.HTTPError: return None      # (ela acabou)
    if sala.get('estado') != 'ligada' or not _nela(sala): return None
    S = abre_sala(codigo); S.entra(); return S
