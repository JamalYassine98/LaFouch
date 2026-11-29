# ARGUS · setor App · a PORTA do app. Roda tudo o que o app precisa passar antes de publicar e decide: selo ou trava.
#   python3 work/argus/setor_app/porta.py rapida     (a cada passo da implementadora: o que mudou + autoprova)
#   python3 work/argus/setor_app/porta.py completa   (antes de publicar: tudo, e só ela dá o selo)
# Etapas: autoprova · lógica (tests/run.py) · retratos válidos · comparador · toques · medidor nos modos do app · tempo com a loja
# cheia · mapa (lugar sem retrato) e código morto (completa) · segurança (provas da NUVEM) · selo.
import os, sys, json, subprocess, time
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.dirname(os.path.dirname(A))
sys.path.insert(0, os.path.join(A, 'motor')); sys.path.insert(0, os.path.join(A, 'setor_app')); sys.path.insert(0, os.path.join(A, 'setor_nuvem'))
import anota, mapa, versao, conhecidos, relatorio, retrato, compara, toques, familia, explorador, autoprova, tempo, selo, abrir, aparelhos, modos, sim, migracao, origem, loja, emulador, dedo, seguranca
APARELHOS = [aparelhos.DONO, 'celular 320', 'celular 430', 'tablet 768', 'PC 1440']
def _etapa(E, nome, estado, itens=()):
    E.append({'etapa': nome, 'estado': estado, 'itens': list(itens)}); print(('%-14s' % estado) + nome + ('  (%d)' % len(itens) if itens else ''), flush=True)
def retratos_validos():
    P = []
    for f in sorted(os.listdir(retrato.P_APP)) if os.path.isdir(retrato.P_APP) else []:
        if f.endswith('.json'): x = json.load(open(os.path.join(retrato.P_APP, f))); P.append((x, retrato.valida(x)))
    return P
def modos_quer(completa):
    """Os modos do app que a rodada TEM de passar (o que não rodou vira "não conferido")."""
    return {(a, t, f) for a in (APARELHOS if completa else [aparelhos.DONO]) for t in modos.TEMAS for f in (modos.LETRAS if completa else [1.0])} | {'reduzir movimento', 'sem internet', 'bloqueio', 'biometria', 'erro ao salvar'}
def modos_faltando(quer, rodou): return sorted(str(m) for m in quer - rodou)
def roda(modo='rapida', so_telas=None):
    completa = modo == 'completa'; E = []; t0 = time.time()
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        nav = sim.navegador(pw)
        # 0 autoprova: se o Argus não enxerga, nada do resto vale
        ok, ap = autoprova.roda(pw, nav, antiga=completa)
        _etapa(E, 'autoprova (o Argus ainda enxerga)', 'ok' if ok else 'FALHA', ['%s: %s' % (n, 'visto' if v else 'NÃO VISTO') for n, v in ap])
        # 1 lógica
        r = subprocess.run(['python3', 'tests/run.py'], cwd=R, capture_output=True, text=True, timeout=3600) if completa else None; TESTES = None
        if r is None: _etapa(E, 'lógica do app (tests/run.py)', 'não rodou', ['só na rodada completa'])
        else:
            fim = (r.stdout.strip().splitlines() or ['?'])[-1]
            import re as _re; _m = _re.search(r'/(\d+) testes', fim); TESTES = int(_m.group(1)) if _m else None   # o total, para a catraca dos testes (limpeza FASE 2)
            _etapa(E, 'lógica do app (tests/run.py)', 'ok' if r.returncode == 0 else 'FALHA', [fim])
        # 1b a versão montada: um número nos 4 lugares e o build em dia (D00, 29/11) — rápida e completa
        ver = versao.confere(R)
        _etapa(E, 'versão montada (app.js = sw.js = version.json = novidades.json, build em dia)', 'FALHA' if ver else 'ok', ver)
        # 1c bordas inteiras (dono 30/11 07:30): borda/contorno/anel com px quebrado — a nova trava, a de 30/11 avisa até a Fila 125
        import limpeza
        bn, bk = limpeza.confere_bordas([os.path.join(R, 'www', 'style.css')])
        _etapa(E, 'bordas inteiras (nenhuma borda com meio pixel)', 'FALHA' if bn else ('aviso' if bk else 'ok'),
               ['NOVA: %s · %s { %s }' % x for x in bn] + ['conhecida (Fila 125): %s { %s }' % x[1:] for x in bk])
        # 1d palavras aposentadas (dono 30/11 09:16): a palavra velha não volta no que é vivo — Retrato e Projeto
        pa = limpeza.palavras_aposentadas(); _etapa(E, 'palavras aposentadas (Retrato e Projeto, dono 30/11)', 'FALHA' if pa else 'ok', ['%s:%d "%s" — %s' % x for x in pa[:30]])
        # 2 retratos
        P = retratos_validos(); inval = [x['id'] for x, v in P if v.startswith('INVÁLIDA')]
        apr = [x for x, v in P if v == 'aprovada' and (not so_telas or x['tela'] in so_telas)]
        _etapa(E, 'retratos válidos (aprovação na lista viva)', 'FALHA' if inval else 'ok', ['%s: %s' % (x['id'], v) for x, v in P])
        if not apr: _etapa(E, 'retratos aprovados para conferir', 'FALHA', ['nenhuma retrato aprovado ainda (Parte 6)'])
        iguais, difs = set(), set()
        # 3 comparador — antes, cada tela precisa ABRIR pelos passos do retrato; a que não abre é FALHA dela e sai das outras etapas
        it = []; nao = [(pl, retrato.abre_ok(pw, pl)) for pl in apr]
        it += ['%s: %s' % (pl['tela'], m) for pl, m in nao if m]; apr = [pl for pl, m in nao if not m]
        for pl in apr:
            for tema, D in compara.confere(pw, pl).items():
                it += ['%s (%s): %s %s' % (pl['tela'], tema, a, b) for a, b, *_ in D]
                if not D: iguais.add((pl['id'], tema))
                else: difs.add((pl['id'], tema))
        _etapa(E, 'comparador (app × retrato)', 'FALHA' if it else 'ok', it)
        # 3b o MAPA dos aprovados (docs/APP-MAPA.md §6): retrato com desvio D aberto guardou o erro de 26/11 — só AVISO aqui;
        #    a diferença dela continua FALHA acima até a ESBOCO conferir com o esboço e regravar o retrato (dono 29/11 15:07)
        av_m = mapa.avisos([x for x, _ in P], difs)
        _etapa(E, 'desvios abertos no mapa dos aprovados', 'aviso' if av_m else 'ok', av_m)
        REL = os.path.join('/tmp/argus/relatorio', 'app'); fotos = []   # relatório: foto marcada de cada tela diferente (hoje × retrato)
        for pl in apr:
            for tm in [t for (i, t) in sorted(difs) if i == pl['id']][:2]:
                f, _ = relatorio.tela(pw, pl, tm, REL, navegador=nav)
                if f: fotos.append(f)
        if fotos: _etapa(E, 'relatório: fotos marcadas (hoje × retrato)', 'aviso', fotos)
        # 4 toques — na RÁPIDA (a cada passo): as telas que o comparador achou diferentes + 3 outras que giram por dia (todas
        # passam em ~9 dias); na COMPLETA, todas (28/11: com os 26 retratos a rápida não cabia nos 10 min)
        dia = int(time.time() // 86400); giro = [pl for k, pl in enumerate(apr) if (k - dia * 3) % len(apr) < 3] if apr else []
        apr_t = apr if completa else [pl for pl in apr if any(i == pl['id'] for i, _ in difs)] + [pl for pl in giro if not any(i == pl['id'] for i, _ in difs)]
        it = []
        for pl in apr_t: it += ['%s: %s%s %s' % (pl['tela'], conhecidos.CONHECIDO if conhecidos.tem(pl, 'toques', a, b) else '', a, b) for a, b in toques.confere(pw, pl)]
        av = [x for x in it if toques.APROVADO in x or conhecidos.CONHECIDO in x]; it = [x for x in it if toques.APROVADO not in x and conhecidos.CONHECIDO not in x]
        _etapa(E, 'toques (ligações e regras)', 'FALHA' if it else 'ok', it)
        vids = []   # relatório: vídeo (MP4) de cada botão que falhou, com o dedo de verdade
        for pl in apr:
            for x in it:
                if not x.startswith(pl['tela'] + ': botão "'): continue
                v = relatorio.video(pw, pl, x.split('botão "', 1)[1].split('"', 1)[0], REL, navegador=nav)
                if v and v not in vids: vids.append(v)
        if vids: _etapa(E, 'relatório: vídeos dos toques que falharam', 'aviso', vids)
        if av: _etapa(E, 'toques: regra × aprovado (o dono decide; não trava)', 'aviso', av)
        # 5 medidor nos modos do app: aparelhos × claro/escuro × 3 letras; onde o app é igual ao retrato, o achado é do APROVADO
        fal, conf = [], []; rodou = set()
        # o que aparece igual no modo do retrato (celular do dono, letra 1×) e o app é igual ao retrato = está no APROVADO; nos outros
        # modos, o MESMO achado (mesma regra, mesma peça) também é do aprovado — só o que é novo naquele modo é falha
        base = set()
        for pl in apr_t:
            tela = retrato.tela_de(pl)
            for apar in (APARELHOS if completa else [aparelhos.DONO]):
                for tema in modos.TEMAS:
                    for f in (modos.LETRAS if completa else [1.0]):
                        b, pg = retrato._abre_tela(pw, tela, tema, None, aparelho=apar, navegador=nav, letra=f)
                        rodou.add((apar, tema, f))
                        for x in familia.mede_tela('%s · %s · %s · letra %s' % (pl['tela'], apar, tema, f), pg.evaluate(familia.COLETA)):
                            txt = '%s · %s · %s %s' % (x[1], x[0], x[2], x[3] if len(x) > 3 else ''); k = (pl['id'], tema, x[0], x[2], x[3] if len(x) > 3 else '')
                            if (pl['id'], tema) in iguais and apar == aparelhos.DONO and f == 1.0: base.add(k); conf.append(txt)
                            elif k in base: conf.append(txt)
                            elif conhecidos.tem(pl, 'medidor', x[0], x[2], x[3] if len(x) > 3 else ''): conf.append(conhecidos.CONHECIDO + txt)
                            else: fal.append(txt)
                        b.close()
        # outros modos do app: reduzir movimento, sem internet, com PIN e com biometria
        for pl in apr_t:
            tela = retrato.tela_de(pl)
            b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav, reduzir_movimento=True)
            for x in familia.mede_tela('%s · reduzir movimento' % pl['tela'], pg.evaluate(familia.COLETA), True):
                if x[0].startswith('mexe'): (conf.append(conhecidos.CONHECIDO + '%s · %s · %s' % (x[1], x[0], x[2])) if conhecidos.tem(pl, 'modos', 'reduzir', x[0], x[2]) else fal.append('%s · %s · %s' % (x[1], x[0], x[2])))
            b.close(); rodou.add('reduzir movimento')
            b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav, sem_internet=True)
            for x in familia.mede_tela('%s · sem internet' % pl['tela'], pg.evaluate(familia.COLETA)):
                if (pl['id'], x[0], x[2]) in {(pl['id'], k[2], k[3]) for k in base}: continue
                (conf.append(conhecidos.CONHECIDO + '%s · %s · %s' % (x[1], x[0], x[2])) if conhecidos.tem(pl, 'modos', 'sem internet', x[0], x[2]) else fal.append('%s · %s · %s' % (x[1], x[0], x[2])))
            b.close(); rodou.add('sem internet')
        for cen, scripts in (('bloqueio', ()), ('biometria', (modos.BIO,))):
            b, pg = abrir.abre(pw, navegador=nav, cenario=cen, scripts=scripts)
            trav = pg.evaluate("()=>!document.getElementById('lockScr').hidden")
            if cen == 'bloqueio':
                for k in loja.PIN: dedo.toca_sel(pg, '#pinKb [data-k="%s"]' % k); pg.wait_for_timeout(120)
            else: dedo.toca_sel(pg, '#pinKb .pkBio')
            pg.wait_for_timeout(2500); ab = pg.evaluate("()=>document.getElementById('lockScr').hidden"); b.close(); rodou.add(cen)
            if not (trav and ab): fal.append('%s: o app %s' % ('com PIN' if cen == 'bloqueio' else 'com biometria', 'não abriu travado' if not trav else 'não destravou'))
        # estados (regra 17): o aparelho recusa guardar → o app TEM de avisar, e o aviso é igual em todas as telas
        est = {}
        for pl in apr:
            tela = retrato.tela_de(pl)
            b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav, scripts=(modos.ERRO_SALVAR,))
            pg.evaluate("()=>{try{__LF.salvarAgora()}catch(e){}}"); pg.wait_for_timeout(1500); d = pg.evaluate(familia.COLETA); b.close(); rodou.add('erro ao salvar')
            if not d['estados']: fal.append('%s · erro ao salvar: o app não avisa nada' % pl['tela'])
            est[pl['tela'] + ' (erro ao salvar)'] = d
        fal += ['%s · %s · %s %s' % (x[1], x[0], x[2], x[3]) for x in familia.familia_inteira(est) if x[0].startswith('família: estado')]
        _etapa(E, 'medidor de família nos modos do app', 'FALHA' if fal else 'ok', fal)
        # modo da lista que não rodou = não conferido (trava)
        quer = modos_quer(completa)
        falta = modos_faltando(quer, rodou)
        _etapa(E, 'todos os modos da lista rodaram', 'FALHA' if (falta and apr) else 'ok', ['não conferido: ' + m for m in falta] if apr else ['sem retratos aprovados'])
        if conf: _etapa(E, 'regra × aprovado (o dono decide; não trava)', 'aviso', conf)
        # 6 tempo com a loja cheia
        it = []; av_t = []
        for pl in apr:
            tela = dict(retrato.tela_de(pl), cenario='cheio')
            t = time.time(); b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav); ab = (time.time() - t) * 1000
            n = len(pg.evaluate(retrato.TOCAVEIS)); soz = tempo.muda_sozinha(pg); b.close()
            lento, txt = tempo.abrir_confere(pw, tela, nav, ab, tempo.ABRIR_MS + 1000 * len(pl['passos']) + 2500)   # motor/tempo.py
            if txt: (it if lento else av_t).append('%s: %s' % (pl['tela'], txt))
            if soz > tempo.SOZINHA_MAX and conhecidos.tem(pl, 'tempo', 'muda sozinha'): av_t.append('%s: %sa tela muda sozinha sem parar (%d/s)' % (pl['tela'], conhecidos.CONHECIDO, soz)); continue
            if soz > tempo.SOZINHA_MAX: it.append('%s: a tela muda sozinha sem parar (%d mudanças em 1 s, parada) — laço; tempos de toque não conferidos' % (pl['tela'], soz)); continue
            for i in range(n):
                l = (pl.get('ligacoes') or [{}] * n)[i] if i < len(pl.get('ligacoes') or []) else {}
                if l.get('faz', '').startswith('não tocado'): continue
                b, pg = retrato._abre_tela(pw, tela, 'escuro', None, navegador=nav); ms = tempo.toque_ms(pg, i); b.close()
                if ms >= 15000: it.append('%s: toque em "%s": a tela não parou de mudar em 15 s (limite %d ms)' % (pl['tela'], (l.get('nome') or str(i))[:30], tempo.TOQUE_MS))
                elif ms > tempo.TOQUE_MS: it.append('%s: toque em "%s" levou %d ms (limite %d)' % (pl['tela'], (l.get('nome') or str(i))[:30], ms, tempo.TOQUE_MS))
        _etapa(E, 'tempo com a loja cheia', 'FALHA' if it else 'ok', it + av_t)
        # 7 mapa e código morto (completa)
        if completa:
            X = explorador.explora(pw, profundidade=2, max_toques=400)
            M = explorador.mapa(X['lugares'], retrato.P_APP); sem = [n for n, v in M.items() if v[1] != 'aprovada']
            # os lugares que já existiam em 28/11 (passeio da FASE 1) e ficaram fora do mapa aprovado são aviso; lugar NOVO sem retrato é falha
            hoje = set(json.load(open(os.path.join(A, 'retratos', 'lotes', 'lote2_lugares.json'))))
            novos = [n for n in sem if n not in hoje]
            _etapa(E, 'mapa: lugar sem retrato aprovado', 'FALHA' if novos else 'ok', novos + ['lugar de 28/11 fora do mapa aprovado (sem retrato, aviso): ' + n for n in sem if n in hoje])
            _etapa(E, 'erros do app durante o passeio', 'FALHA' if X['erros'] else 'ok', ['%s: %s' % e for e in X['erros']])
            mor = explorador.morto(X['cobertura'])
            import limpeza; limpeza.guarda_cobertura({k[0] for k, v in X['cobertura'].items() if v > 0 and k[0] != '(anônima)'}, selo.commit('app'))   # o que RODOU neste commit (relógio de verdade): a FASE 2 da limpeza usa a do publicado
            _etapa(E, 'código morto (para o dono ver; não trava)', 'aviso' if mor else 'ok', ['%d de %d funções nunca rodaram no passeio' % (len(mor), len(X['cobertura']))] + mor[:50])
        else: _etapa(E, 'mapa, erros do passeio e código morto', 'não rodou', ['só na rodada completa'])
        if completa:
            # onde cada diferença com o retrato NASCEU (a primeira versão que já tinha a diferença)
            it = []
            for pl in apr:
                if (pl['id'], 'escuro') in iguais: continue
                v, ant = origem.nasceu(pw, pl)
                it.append('%s: %s' % (pl['tela'], ('nasceu em %s (antes: %s)' % (v, ant)) if v else ant))
            _etapa(E, 'onde a diferença nasceu', 'aviso' if it else 'ok', it)
            # os dados guardados pela versão publicada abrem iguais na versão nova
            D, velha = migracao.confere(pw)
            _etapa(E, 'dados de hoje abrem na versão nova (desde %s)' % velha[:9], 'FALHA' if D else 'ok', ['%s: %s na publicada → %s na nova' % x for x in D])
        nav.close()
    # 7b limpeza (FASE 1, 28/11): função/ação 2×, "!important", arquivo fora de família, cor/px soltos, UMA REGRA SÓ POR ASSUNTO — nada pode piorar
    import limpeza
    try:
        P, rl, mel = limpeza.confere(); _etapa(E, 'limpeza: nada pode piorar', 'FALHA' if P else 'ok', P + ['hoje: ' + ', '.join('%s %d' % kv for kv in rl.items()) + (' (melhorou: a foto desceu)' if mel and not P else '')])
    except Exception as e: _etapa(E, 'limpeza: nada pode piorar', 'FALHA', ['não rodou: %s' % e])
    # 7c limpeza FASE 2 (dono 30/11 09:32, Parte 11a): o que este commit APAGA × o que roda, a lista de cortes do dono, o backup, os Retratos e os testes
    try:
        F2, C2 = limpeza.confere_fase2('app', testes=TESTES)
        _etapa(E, 'limpeza FASE 2: o que o commit apaga', 'FALHA' if F2 else 'ok', F2 + ['apagado desde o publicado: %d funções, %d seletores, %d arquivos, %d linhas' % (len(C2['funcoes']), len(C2['seletores']), len(C2['arquivos']), C2['linhas'])])
    except Exception as e: _etapa(E, 'limpeza FASE 2: o que o commit apaga', 'FALHA', ['não rodou: %s' % e])
    # 8 segurança: o setor NUVEM (na completa também o emulador do Firebase no GitHub) — o mesmo da porta do site
    try:
        aqui = seguranca.funcoes_aqui(); gh = seguranca.no_github() if completa else None; F, AV = seguranca.resumo(aqui, gh)
        _etapa(E, 'segurança (setor NUVEM%s)' % (': emulador do Firebase + funções' if completa else ': funções, aqui'), 'FALHA' if F else 'ok', F + AV)
    except SystemExit as e: _etapa(E, 'segurança (setor NUVEM)', 'FALHA', ['não rodou: %s' % e])
    pasta = os.path.relpath(retrato.P_APP, R) if os.path.abspath(retrato.P_APP).startswith(R + os.sep) else None
    if completa and apr and not pasta: _etapa(E, 'Android emulado', 'FALHA', ['não conferido: os retratos não estão no repositório'])
    elif completa and apr:   # 9 o Android emulado (GitHub): a MESMA versão, no tamanho do celular do dono, letras de verdade, claro e escuro
        try:
            ref, c = emulador.sobe_versao(); rid = emulador.dispara(pasta, ref); fim = emulador.espera(rid)
            r = emulador.compara_tudo(emulador.busca(), retrato.P_APP)
            from playwright.sync_api import sync_playwright
            with sync_playwright() as pw: let = emulador.letra_igual(pw, emulador.busca(), retrato.P_APP)   # a letra grande do simulador = a do Android
            ruim = r['comparador'] + r['medidor'] + r['tempo'] + ['letra (Android × simulador): ' + x for x in let] + ['não conferido: ' + x for x in r['faltou']]
            _etapa(E, 'Android emulado (%s)' % fim, 'FALHA' if ruim or fim != 'success' else 'ok', ruim + r['barras'][:1] + r.get('conhecidos', []))
            if r['tempo_aviso']: _etapa(E, 'Android: tempo com a loja cheia (só aviso — o emulador não é o celular do dono)', 'aviso', r['tempo_aviso'])
        except SystemExit as e: _etapa(E, 'Android emulado', 'FALHA', ['não rodou: %s' % e])
    falhas = [e for e in E if e['estado'] == 'FALHA']
    res = {'setor': 'app', 'modo': modo, 'completa': completa, 'commit': selo.commit(), 'falhas': len(falhas), 'autoprova_ok': ok,
           'etapas': E, 'minutos': round((time.time() - t0) / 60, 1), 'resumo': '%d etapas, %d com falha' % (len(E), len(falhas))}
    s = selo.grava('app', res)
    res['selo'] = bool(s); res['data'] = time.strftime('%Y-%m-%d %H:%M')
    print('\n' + ('SELO DADO: ' + s['commit'][:9] if s else 'SEM SELO: %s' % ('rodada rápida não dá selo' if not completa else '%d etapa(s) com falha' % len(falhas))))
    return res
if __name__ == '__main__':
    res = roda(sys.argv[1] if len(sys.argv) > 1 else 'rapida')
    os.makedirs('/tmp/argus', exist_ok=True); json.dump(res, open('/tmp/argus/porta_app.json', 'w'), ensure_ascii=False, indent=1)
    print('STATUS:', *anota.anota(res))   # o resultado entra sozinho na Fila do docs/STATUS.md (motor/anota.py)
