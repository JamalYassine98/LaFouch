# ARGUS NOVO · setor App · os ITENS da porta (Fase A2): cada função é o trabalho de UMA tela, feito por um olho da fila (motor/fila.py), com
# o navegador daquele olho. Devolve só o que viu (dados crus, que viram JSON); quem decide falha, aviso ou "do aprovado" continua sendo a
# porta (setor_app/porta.py), depois de juntar todos os itens — num lugar só, como antes.
import os, sys, json
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in ('motor', 'setor_app', 'setor_site'): sys.path.insert(0, os.path.join(A, p))
import retrato, compara, toques, familia, tempo, abrir, loja, dedo, modos, aparelhos, perigo, visao


def retrato_de(pid):
    return json.load(open(os.path.join(retrato.P_APP, pid + '.json')))


def abre_ok(pw, nav, pid):
    return retrato.abre_ok(pw, retrato_de(pid))


def comparador(pw, nav, pid, tema):
    return [list(d) for d in compara.confere(pw, retrato_de(pid), temas=[tema]).get(tema, [])]


def proposto(pw, nav, pid):
    """o que o esboço aprovado traz e a tela ainda não tem"""
    pl, P = retrato_de(pid), {}; compara.confere(pw, pl, temas=modos.TEMAS, navegador=nav, proposto=P)
    return ['%s (%s): %s' % (v, os.path.basename(e), 'falta fazer: ' + ', '.join(f[0] for f in F[:6]) + (' e mais %d' % (len(F) - 6) if len(F) > 6 else '') if F else 'nada a fazer') for L in P.values() for e, v, F in L]


# ── O PASSEIO (porta.passeio, 01/01/2027): cada tela é UM item. Antes o app abria do zero para cada botão (as ligações, as regras e o tempo),
#    para cada aparelho e para cada modo: umas 2.130 vezes numa completa. Agora abre uma vez com a loja de todo dia, uma com a loja cheia, e
#    uma no PC, que tem outras letras e não tem dedo; e só abre de novo quando um toque deixou o app noutro estado.

def passeio(pw, nav, pid, onde, fotos):
    """UMA TELA, DO COMEÇO AO FIM, como uma pessoa testaria: abre, olha, e toca em cada botão com a visão assistindo (motor/toques.py); na
    mesma página, a vê nos outros aparelhos (onde) e modos; e no fim, com a loja cheia. fotos = a pasta das fotos do que a visão viu.
    → {'toques': [[onde, o que]], 'fotos': [os arquivos], 'medidor': [[aparelho, tema, letra, os achados]], 'modos': {o modo: o que se viu},
    'cheia': {'abrir_ms', 'sozinha', 'toques': [[o botão, ms]]}, 'aberturas': quantas vezes abriu o app, 'reabriu': [depois de que botões]}.
    Uma parte que quebra vira “não conferido: …”, e as outras seguem."""
    pl = retrato_de(pid); tela = retrato.tela_de(pl); DONO = aparelhos.DONO; t = toques.Tela(pw, nav, tela); R = {'aberturas': 0}; nome = '%s · %s · letra %s'
    mede = lambda c, onde, reduzido=False: [list(x) for x in familia.mede_tela('%s · %s' % (pl['tela'], onde), c, reduzido)]
    def abre_ali(ap, tema, letra):
        R['aberturas'] += 1; b, pg = retrato._abre_tela(pw, tela, tema, None, aparelho=ap, navegador=nav, letra=letra)
        try: return pg.evaluate(familia.COLETA)
        finally: b.close()
    try:
        M = {(DONO, 'escuro', 1.0): mede(t.ev(familia.COLETA), nome % (DONO, 'escuro', 1.0))}
        R['toques'] = parte(lambda: [list(x) for x in toques.passeia(t, pl)[1]]); R['fotos'] = parte(lambda: [guarda_as_tres(v, os.path.join(fotos, '%s_viu_%d.jpg' % (pid, k + 1))) for k, (v, _) in enumerate(toques.cada_uma(t)[:8])])
        for ap in onde:
            if ap != DONO and aparelhos.FAIXA[ap][3]: M[ap, 'escuro', 1.0] = parte(lambda: mede(noutro(t, lambda: tamanho(t, ap), lambda: tamanho(t, DONO)), nome % (ap, 'escuro', 1.0)))
        R['modos'] = {'reduzir movimento': parte(lambda: mede(noutro(t, lambda: t.pg.emulate_media(reduced_motion='reduce'), lambda: t.pg.emulate_media(reduced_motion='no-preference')), 'reduzir movimento', True)),
                      'sem internet': parte(lambda: mede(noutro(t, lambda: internet(t, False), lambda: internet(t, True)), 'sem internet')), 'erro ao salvar': parte(lambda: nao_salva(t))}
        R['reabriu'] = t.porque; R['aberturas'] += t.abriu
    finally: t.fecha()
    for ap, tema, letra in [(a, tm, f) for tm in modos.TEMAS for f in modos.LETRAS for a in onde]:      # o que não coube na mesma página (o PC, outro tema, outra letra), ou não se deixou medir nela: abre ali
        if not isinstance(M.get((ap, tema, letra)), list): M[ap, tema, letra] = parte(lambda: mede(abre_ali(ap, tema, letra), nome % (ap, tema, letra)))
    R['cheia'] = parte(lambda: cheia(pw, nav, tela)); R['aberturas'] += R['cheia']['aberturas'] if isinstance(R['cheia'], dict) else 1
    return dict(R, medidor=[[*m, x] for m, x in M.items()])


def parte(f):
    """uma parte do passeio: se quebra, vira “não conferido”, com o motivo, e as outras seguem"""
    try: return f()
    except (Exception, SystemExit) as e: return 'não conferido: %s' % (e if isinstance(e, SystemExit) else '%s: %s' % (type(e).__name__, str(e).split('\n')[0][:300]))


def noutro(t, muda, desmuda):
    """A MESMA TELA NOUTRO APARELHO, OU NOUTRO MODO, sem abrir o app de novo: sai dela, muda, e volta, para ela nascer já ali → o que o medidor colhe. Depois tudo volta a ser como era"""
    t.volta('medir noutro aparelho')
    try: t.redesenha(muda); return t.ev(familia.COLETA)
    finally: desmuda()


def tamanho(t, ap):
    W, H, pontos, _ = aparelhos.FAIXA[ap]; t.m.envia('Emulation.setDeviceMetricsOverride', {'mobile': True, 'width': W, 'height': H, 'screenWidth': W, 'screenHeight': H, 'deviceScaleFactor': pontos, 'screenOrientation': {'angle': 0, 'type': 'portraitPrimary'}})


def internet(t, tem): t.pg.context.set_offline(not tem); t.ev("(x)=>{window.dispatchEvent(new Event(x))}", 'online' if tem else 'offline')


def nao_salva(t):
    """ERRO AO SALVAR: o aparelho recusa guardar (setor_app/js/erro_salvar.js). Vai por último: daqui em diante esta página já não guarda nada → o que o medidor colhe, com os avisos do app"""
    t.volta('salvar'); t.ev(modos.ERRO_SALVAR); t.gesto('salvar', lambda: t.ev("()=>{try{__LF.salvarAgora()}catch(e){}}"))
    return t.ate_certo(lambda: t.ev(familia.COLETA), lambda c: c['estados'], 1.5)


def cheia(pw, nav, tela):
    """COM A LOJA CHEIA (porta.cheia): quanto leva para abrir, se a tela muda sozinha sem parar, e quanto leva cada toque. A visão não assiste: o filme pesa, e aqui só se mede o tempo"""
    t = toques.Tela(pw, nav, dict(tela, cenario='cheio'), visao=False); abriu = t.levou * 1000; T = []
    try:
        s = tempo.muda_sozinha(t.pg)
        for k, l in zip(t.chaves, t.botoes) if s <= tempo.SOZINHA_MAX else ():      # (laço: os toques não conferem nada)
            if perigo.perigoso(l): continue
            T.append([l['nome'], tempo.toque_ms(t.m, t.onde[k]) if k in t.onde else None]); toques.arruma(t, k, l, t.ev(dedo.DEPOIS))
        return {'abrir_ms': abriu, 'sozinha': s, 'toques': T, 'aberturas': t.abriu, 'reabriu': t.porque}
    finally: t.fecha()


def guarda_as_tres(v, arquivo):
    """as três fotos do que a visão viu (visao.tres_fotos) → o arquivo"""
    os.makedirs(os.path.dirname(arquivo), exist_ok=True); visao.tres_fotos(v, aparelhos.FAIXA[aparelhos.DONO][0]).save(arquivo, quality=80); return arquivo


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
