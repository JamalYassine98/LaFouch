"""A ORDEM CHEGA AO CELULAR: o corpo do Argus no app do dono, o LaFouch Teste aberto.

    ◇ o Argus está na sala? (quem o põe lá é central/vigia) → CADA CÂMERA, A SUA FILA: ele na primeira; cada parte que a sessão reparte, numa das outras
    → A ORDEM ENTRA NA SALA: a escuta ao vivo do PC a vê, marca o sinal, e O APP ACORDA
    ◇ é na tela dele? “Posso ir até a sua tela?”: quem diz “Pode” é ele (vem · sai) · não: NO CÔMODO DA CÂMERA, um app só dela, dentro do dele
    ◇ achou a tela ou o botão? O OLHO ANDA E TOCA · não: PARA E DIZ ONDE PAROU

TUDO POR LÓGICA, E NÃO POR TEMPO (dono 21/12): quem espera dorme até algo mudar na sala, e a sala que acaba também responde. São as páginas "A ORDEM CHEGA AO CELULAR" e "O GESTO, E O QUE
ACONTECEU" do circuito."""
import queue, threading
import casa, sala_do_app, tela_ao_vivo

FILAS = {}                       # a câmera → a fila dos gestos dela, enquanto ela está na sala
ENTRADA = []                     # com o Argus na sala: [como uma câmera entra nela, o aviso de que ele saiu]
_ENTRANDO = threading.Lock()     # dois gestos da mesma câmera ao mesmo tempo: uma entrada só


# ── CADA CÂMERA, A SUA FILA ──────────────────────────────────────────────────────────────────────────

def fila(quem, log=None):
    """→ a fila da câmera dele, que entra na sala no primeiro gesto; None = o Argus não está na sala"""
    quem = casa.DO_ARGUS if quem == 'ARGUS' else quem
    return FILAS.get(quem) or (_entra(quem, log or _log()) if quem in casa.OLHOS_TODOS else None)


def _log(): import canal; return canal.LOG[0]


def _entra(quem, log):
    """a câmera entra na sala em que o Argus está, com o crachá dela, e ganha o cômodo dela"""
    with _ENTRANDO:
        if FILAS.get(quem) is not None: return FILAS[quem]
        if not ENTRADA: return None
        entra, saiu = ENTRADA
        try: S = entra(quem)
        except BaseException as e: log('mãos: o %s não entrou na sala (%s)' % (quem, str(e)[:120])); return None
        f = FILAS[quem] = queue.Queue(); threading.Thread(target=na_sala, args=(S, log, saiu, quem, f), daemon=True).start(); return f


def levanta(quem):
    """o trabalho do olho acabou: a câmera dele sai da sala, e o cômodo dela fecha. A do próprio Argus fica com ele"""
    f = FILAS.get(quem)
    if f is not None and quem in casa.OLHOS_TODOS and quem != casa.DO_ARGUS: f.put(None)


def na_sala(S, log, saiu, quem='ARGUS', pedidos=None, entra=None):
    """AS MÃOS DE QUEM, NA SALA: dormem até chegar um gesto, ou o aviso de sair (None na fila: a sala acabou, outra sala chegou, ou o trabalho acabou). Quem ainda esperava na fila ouve
    que o corpo saiu. entra = só o Argus traz: enquanto ele está na sala, as câmeras podem entrar; ele sai, e elas saem com ele"""
    antes = FILAS.get(quem)
    if antes is not None and antes is not pedidos: antes.put(None)      # um corpo só: a sala nova acorda a mão da velha, que sai
    FILAS[quem] = pedidos
    if entra: ENTRADA[:] = [entra, saiu]
    log('mãos: o %s está na sala pelo cômodo dele (o app do dono)' % quem)
    try:
        while not saiu.is_set():
            x = pedidos.get()
            if x is None: break
            gesto, volta = x
            try: volta.put(cumpre(S, gesto))
            except BaseException as e: volta.put('o toque falhou (%s)' % str(e)[:120])      # uma ordem recusada não derruba o corpo
    finally:
        if FILAS.get(quem) is pedidos: FILAS.pop(quem, None)
        while not pedidos.empty():
            x = pedidos.get_nowait()
            if x: x[1].put('não toquei: o meu corpo saiu da sala')
        if entra and ENTRADA[1:] == [saiu]:
            del ENTRADA[:]
            for c in casa.OLHOS_TODOS:
                if FILAS.get(c) is not None: FILAS[c].put(None)
        if quem in casa.OLHOS_TODOS and not saiu.is_set():      # só o trabalho dela acabou: o cômodo fecha no celular
            try: cumpre(S, {'faz': 'fecha'})
            except BaseException: pass
    log('mãos: o %s saiu da sala' % quem)


# ── O GESTO, E O QUE ACONTECEU ─────────────────────────────────────────────────────────────────────────

def cumpre(S, gesto):
    """UM gesto na sala S (o cômodo de quem o manda ou, com a vez, a tela do dono) → o que aconteceu, em palavras"""
    faz, alvo = (gesto or {}).get('faz'), str((gesto or {}).get('texto') or '').strip()
    if faz == 'olha': return _olha(S)
    if faz == 'vai': return _vai(S, gesto.get('tela'))
    if faz == 'toca' and alvo: return _toca(S, alvo)
    if faz == 'foto': return _foto(S)
    if faz == 've_dono': return tela_ao_vivo.agora(S, _ordem)   # a tela do dono, ao vivo, sem pedir a vez
    if faz == 'assiste': return tela_ao_vivo.agora(S, _ordem, sala_do_app.FILME_MAX // 2)      # o mesmo, à espera da próxima coisa que acontecer nela
    if faz == 'vem': r = _ordem(S, 'puxa'); S.na_dele = bool(r.get('ok')); return 'cheguei na sua tela (%s)' % r.get('tela', '') if r.get('ok') else 'não fui à sua tela (%s)' % r.get('erro')      # a resposta é o “Pode” dele
    if faz == 'sai': r = _ordem(S, 'solta'); S.na_dele = False; return 'saí da sua tela' if r.get('ok') else 'não saí (%s)' % r.get('erro')
    if faz == 'fecha': r = _ordem(S, 'fecha'); return 'fechei o meu cômodo' if r.get('ok') else 'não fechei (%s)' % r.get('erro')
    return 'não entendi o gesto pedido'


def _ordem(S, faz, **mais):
    """UMA ORDEM ENTRA NA SALA → o que o celular respondeu, ou que a sala acabou"""
    S._n = n = max(getattr(S, '_n', 0), getattr(S, 'inicio', 0)) + 1; v = S.vez(); S.manda(n, {'faz': faz, **mais})
    while True:
        r = S.resposta(n)
        if r: return r
        acabou = S.espera(v)
        if acabou: return {'ok': False, 'erro': 'a sala acabou (%s)' % acabou}
        v = S.vez()


def _olha(S):
    """o nome da tela, e o que está escrito nela"""
    r = _ordem(S, 'coleta', modo='retrato'); c = r.get('coleta') or {}; L = [str((p or {}).get('texto') or '').strip() for p in c.get('pecas') or []]
    return {'tela': r.get('tela', ''), 'textos': ([c['titulo']] if c.get('titulo') else []) + [t[:60] for t in dict.fromkeys(L) if t][:30]}


def _vai(S, tela):
    """passo a passo, pelo mapa: para no primeiro que não deu, e diz onde"""
    import mapa_do_app as mapa
    p = mapa.plano(tela or ''); fiz = []
    if not p: return 'não conheço o caminho para "%s" (sei: %s)' % (tela, ', '.join(mapa.telas()))
    for tipo, alvo in p['passos']:
        r = _ordem(S, 'aba', aba=mapa.ABAS.index(alvo)) if tipo == 'aba' else _ordem(S, 'toca', nome=alvo)
        if not r.get('ok'): return 'parei antes de "%s": %s (fiz: %s)' % (alvo, r.get('erro'), ' → '.join(fiz) or 'nada')
        fiz.append((alvo.split(' ')[0] if tipo == 'toca' else alvo) + _viu(S))
    return 'cheguei em %s: %s' % (p['tela'], ' → '.join(fiz))


def _viu(S):
    """na tela dele, a visão assiste a cada gesto → ' · VI: piscou em …' ou nada"""
    V = tela_ao_vivo.agora(S, _ordem) if getattr(S, 'na_dele', False) else {}; return ' · VI: ' + '; '.join(V['viu']) if V.get('tres') else ''


def _toca(S, alvo):
    """não está à vista, mas é o nome de uma tela? Ele vai até ela, como uma pessoa faria"""
    import mapa_do_app
    r = _ordem(S, 'toca', nome=alvo)
    if r.get('ok'): return 'toquei em "%s": fiquei em %s%s' % (alvo, r.get('tela', ''), _viu(S))
    return _vai(S, alvo) if mapa_do_app.plano(alvo) else 'não achei "%s" (%s)' % (alvo, r.get('erro'))


def _foto(S):
    """o celular sobe a foto, e a mão a baixa → {'jpg', 'tela'}, ou {'erro'}"""
    r = _ordem(S, 'foto')
    if not r.get('ok') or not r.get('foto'): return {'erro': r.get('erro') or 'o celular não tirou a foto'}
    b = S.baixa(r['foto']); return {'jpg': b, 'tela': r.get('tela', '')} if b else {'erro': 'a foto não chegou'}
