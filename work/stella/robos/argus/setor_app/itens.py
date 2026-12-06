# ARGUS NOVO · setor App · os ITENS da porta (Fase A2): cada função é o trabalho de UMA tela num modo, feito por um olho da fila
# (motor/fila.py), com o navegador daquele olho. Devolve só o que viu (dados crus, que viram JSON); quem decide falha, aviso ou
# "do aprovado" continua sendo a porta (setor_app/porta.py), depois de juntar todos os itens — num lugar só, como antes.
import os, sys, json, time
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in ('motor', 'setor_app', 'setor_site'): sys.path.insert(0, os.path.join(A, p))
import retrato, compara, toques, familia, tempo, abrir, loja, dedo, modos


def retrato_de(pid):
    return json.load(open(os.path.join(retrato.P_APP, pid + '.json')))


def abre_ok(pw, nav, pid):
    return retrato.abre_ok(pw, retrato_de(pid))


def comparador(pw, nav, pid, tema):
    return [list(d) for d in compara.confere(pw, retrato_de(pid), temas=[tema]).get(tema, [])]


def toques_da_tela(pw, nav, pid):
    return [list(x) for x in toques.confere(pw, retrato_de(pid))]


def medidor(pw, nav, pid, aparelho, tema, letra):
    pl = retrato_de(pid); b, pg = retrato._abre_tela(pw, retrato.tela_de(pl), tema, None, aparelho=aparelho, navegador=nav, letra=letra)
    try: return [list(x) for x in familia.mede_tela('%s · %s · %s · letra %s' % (pl['tela'], aparelho, tema, letra), pg.evaluate(familia.COLETA))]
    finally: b.close()


def outro_modo(pw, nav, pid, modo):
    """reduzir movimento · sem internet · erro ao salvar (o aparelho recusa guardar)."""
    pl = retrato_de(pid); tela = retrato.tela_de(pl)
    if modo == 'reduzir movimento':
        b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav, reduzir_movimento=True)
        try: return [list(x) for x in familia.mede_tela('%s · reduzir movimento' % pl['tela'], pg.evaluate(familia.COLETA), True)]
        finally: b.close()
    if modo == 'sem internet':
        b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav, sem_internet=True)
        try: return [list(x) for x in familia.mede_tela('%s · sem internet' % pl['tela'], pg.evaluate(familia.COLETA))]
        finally: b.close()
    if modo == 'erro ao salvar':
        b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav, scripts=(modos.ERRO_SALVAR,))
        try: pg.evaluate("()=>{try{__LF.salvarAgora()}catch(e){}}"); pg.wait_for_timeout(1500); return pg.evaluate(familia.COLETA)
        finally: b.close()
    raise SystemExit('modo desconhecido: %s' % modo)


def trava(pw, nav, cenario):
    """O app abre travado e destrava: com PIN ('bloqueio') e com a digital ('biometria')."""
    b, pg = abrir.abre(pw, navegador=nav, cenario=cenario, scripts=(modos.BIO,) if cenario == 'biometria' else ())
    try:
        trav = pg.evaluate("()=>!document.getElementById('lockScr').hidden")
        if cenario == 'bloqueio':
            for k in loja.PIN: dedo.toca_sel(pg, '#pinKb [data-k="%s"]' % k); pg.wait_for_timeout(120)
        else: dedo.toca_sel(pg, '#pinKb .pkBio')
        pg.wait_for_timeout(2500); return {'travou': trav, 'abriu': pg.evaluate("()=>document.getElementById('lockScr').hidden")}
    finally: b.close()


def tempo_abre(pw, nav, pid):
    """Com a loja cheia: quanto leva para abrir, se a tela muda sozinha sem parar, e QUAIS toques medir (cada toque vira o seu
    item, tempo_toque — uma tela com muitos botões não prende um olho sozinha)."""
    pl = retrato_de(pid); tela = dict(retrato.tela_de(pl), cenario='cheio')
    t = time.time(); b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav); ab = (time.time() - t) * 1000
    n = len(pg.evaluate(retrato.TOCAVEIS)); soz = tempo.muda_sozinha(pg); b.close()
    lig = pl.get('ligacoes') or []
    toques = [[i, (lig[i] if i < len(lig) else {}).get('nome') or str(i)] for i in range(n) if not (lig[i] if i < len(lig) else {}).get('faz', '').startswith('não tocado')]
    return {'abrir_ms': ab, 'sozinha': soz, 'toques': [] if soz > tempo.SOZINHA_MAX else toques}   # laço: os toques não conferem nada


def tempo_toque(pw, nav, pid, i):
    pl = retrato_de(pid); tela = dict(retrato.tela_de(pl), cenario='cheio')
    b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav)
    try: return tempo.toque_ms(pg, i)
    finally: b.close()


def mapa_da_tela(pw, nav, pid):
    """CONFERÊNCIA INTELIGENTE · parte 1 (dono 06/12 20:22): as linhas de src/ que rodam ao abrir esta tela e as do CSS que ela usa."""
    import esboco, mapa_telas
    return mapa_telas.da_tela(pw, retrato_de(pid), esboco.hoje(), porta=abrir.porta_hoje(), navegador=nav)

