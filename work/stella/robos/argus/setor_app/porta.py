import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · setor App · a PORTA do app. Roda tudo o que o app precisa passar antes de publicar e decide: selo ou trava.
#   python3 work/stella/robos/argus/setor_app/porta.py rapida     (a cada passo da implementadora: o que mudou + autoprova)
#   python3 work/stella/robos/argus/setor_app/porta.py completa   (antes de publicar: tudo, e só ela dá o selo)
#   python3 work/stella/robos/argus/setor_app/porta.py rapida --pedido <item da Fila> | --telas "Início, Peças"   (parte 2: as telas do pedido)
#   python3 work/stella/robos/argus/setor_app/porta.py inteligente --pedido <item>   (parte 3: a completa só nessas telas → o selo inteligente)
# Etapas: autoprova · lógica (tests/run.py) · retratos válidos · comparador · toques · medidor nos modos do app · tempo com a loja
# cheia · mapa (lugar sem retrato) e código morto (completa) · segurança (provas da NUVEM) · selo.
import os, re, sys, json, subprocess, time
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz()
sys.path.insert(0, os.path.join(A, 'motor')); sys.path.insert(0, os.path.join(A, 'setor_app')); sys.path.insert(0, os.path.join(A, 'setor_nuvem'))
import rodada, pede_stella, fila, escolha, plantao, anota, mapa, versao, conhecidos, relatorio, retrato, toques, familia, explorador, autoprova, tempo, selo, abrir, aparelhos, modos, sim, migracao, origem, emulador, seguranca, aovivo
APARELHOS = [aparelhos.DONO, 'celular 320', 'celular 430', 'tablet 768', 'PC 1440']
# A e B (dono 02/12 15:56–16:02): o que não precisa dos olhos daqui começa NO COMEÇO, em paralelo, e é juntado na sua etapa —
# a lógica (tests/run.py) e o passeio do explorador em processos próprios; o Android no GitHub ("a máquina de lavar").
# Conferem exatamente o mesmo de antes; só deixam de esperar a vez. Processo próprio = nada de navegador dividido entre linhas.
def _fundo(nome, cmd):
    os.makedirs('/tmp/argus', exist_ok=True); out = '/tmp/argus/fundo_app_%s.txt' % nome
    return subprocess.Popen(cmd, cwd=R, stdout=open(out, 'w'), stderr=subprocess.STDOUT, text=True), out
PASSEIO = ("import sys, json; sys.path[:0] = [%r, %r]; import explorador; from playwright.sync_api import sync_playwright\n"
           "with sync_playwright() as pw: X = explorador.explora(pw, profundidade=2, max_toques=400, porta=int(sys.argv[1]))\n"
           "X['cobertura'] = [[list(k), v] for k, v in X['cobertura'].items()]; json.dump(X, open(sys.argv[2], 'w'), ensure_ascii=False)")
def _passeio_fim(p, out, js):
    p.wait()
    if not os.path.exists(js): raise SystemExit('o passeio não terminou: ' + open(out).read()[-300:])
    X = json.load(open(js)); X['cobertura'] = {tuple(k): v for k, v in X['cobertura']}; X['erros'] = [tuple(e) for e in X['erros']]; return X
def retratos_validos():
    P = []
    for f in sorted(os.listdir(retrato.P_APP)) if os.path.isdir(retrato.P_APP) else []:
        if f.endswith('.json'): x = json.load(open(os.path.join(retrato.P_APP, f))); P.append((x, retrato.valida(x)))
    return P
def modos_quer(completa):
    """Os modos do app que a rodada TEM de passar (o que não rodou vira "não conferido")."""
    return {(a, t, f) for a in (APARELHOS if completa else [aparelhos.DONO]) for t in modos.TEMAS for f in (modos.LETRAS if completa else [1.0])} | {'reduzir movimento', 'sem internet', 'bloqueio', 'biometria', 'erro ao salvar'}
def modos_faltando(quer, rodou): return sorted(str(m) for m in quer - rodou)
def _r(res, chave, vazio=None):
    """O resultado de um item da fila: o que ele viu, ou a frase 'não conferido: …' (o item quebrou — vira FALHA de quem usa)."""
    x = res.get(json.dumps(chave, ensure_ascii=False))
    if x is None: return 'não conferido: o item não rodou (rodada pausada ou caiu — rode de novo, ela continua daqui)'
    return x['resultado'] if x.get('ok') else x.get('erro', 'não conferido')
def roda(modo='rapida', so_telas=None, pedido=None):
    inteligente = modo == 'inteligente'; sobre = None   # PARTE 3 (dono 08/12): a completa SÓ nas telas do pedido, com o selo inteligente
    completa = modo in ('completa', 'inteligente'); RD = rodada.Rodada('app', modo); t0 = RD.t0   # a rodada: anota na hora, nunca cai no meio (motor/rodada.py)
    if inteligente:
        import mapa_telas
        M = mapa_telas.le(); pedidas = pedido if isinstance(pedido, list) else escolha.telas_do_pedido(pedido or '')
        lin, novos, build = escolha.mexidas(M['commit'], R) if M and M.get('commit') else ({}, [], [])
        E = escolha.pelo_pedido(pedidas, M, lin, novos, build)
        if not E['completa'] and M.get('commit') != selo.ultimo_completo('app'): E['completa'] = 'o mapa não é do último selo completo'
        if E['completa']:   # a escolha manda a completa: vira a completa de verdade (o selo de sempre)
            inteligente = False; modo = 'completa'
            RD.etapa('a escolha pelo pedido (conferência inteligente, parte 3)', 'aviso', ['vira a COMPLETA: %s' % E['completa']])
        else:
            so_telas, sobre = E['telas'], M['commit']
            RD.etapa('a escolha pelo pedido (conferência inteligente, parte 3)', 'aviso' if E['alem'] else 'ok',
                     ['pedidas: %s' % ', '.join(pedidas), 'conferidas com a força da completa: %s' % ', '.join(E['telas']),
                      'sobre o selo completo %s' % sobre[:9]] + (['mexeu além do pedido: %s' % ', '.join(E['alem'])] if E['alem'] else []))
    if pedido is not None and not completa:   # CONFERÊNCIA INTELIGENTE · PARTE 2 (dono 08/12): as telas vêm do PEDIDO; o mapa confere
        import mapa_telas
        M = mapa_telas.le(); pedidas = pedido if isinstance(pedido, list) else escolha.telas_do_pedido(pedido)
        lin, novos, build = escolha.mexidas(M['commit'], R) if M and M.get('commit') else ({}, [], [])
        E = escolha.pelo_pedido(pedidas, M, lin, novos, build)
        if E['completa']:
            RD.etapa('a escolha pelo pedido (conferência inteligente, parte 2)', 'aviso', ['esta mudança pede a COMPLETA: %s — a rápida segue como sempre' % E['completa']])
        else:
            so_telas = E['telas']
            RD.etapa('a escolha pelo pedido (conferência inteligente, parte 2)', 'aviso' if E['alem'] else 'ok',
                     ['pedidas: %s' % ', '.join(pedidas), 'conferidas: %s' % ', '.join(E['telas'])]
                     + (['mexeu além do pedido: %s' % ', '.join(E['alem'])] if E['alem'] else [])
                     + (['linhas que nenhuma tela roda (não puxam tela): %s' % ', '.join(E['linhas_fora'][:8])] if E['linhas_fora'] else []))
    ok, apr, pasta, FUNDO, TESTES = False, [], None, {}, None   # o que vem depois do navegador existe mesmo se ele quebrar
    com = selo.commit()[:12] + '-' + fila.versao_argus()   # o commit E o Argus que confere
    from playwright.sync_api import sync_playwright
    with RD.bloco('a rodada no navegador'):   # quebrou = FALHA com o motivo; a limpeza, a segurança e o resultado seguem
        with sync_playwright() as pw:
            nav = sim.navegador(pw)
            # 0 autoprova: se o Argus não enxerga, nada do resto vale
            with RD.bloco('autoprova (o Argus ainda enxerga)'):   # 02/12: ela quebrou e derrubou a rodada inteira
                ok, ap = autoprova.roda(pw, nav, antiga=completa)
                RD.etapa('autoprova (o Argus ainda enxerga)', 'ok' if ok else 'FALHA', ['%s: %s' % (n, 'visto' if v else 'NÃO VISTO') for n, v in ap])
            # 1 a lógica e o passeio começam aqui, em paralelo (A·B); o Android também
            pasta = os.path.relpath(retrato.P_APP, R) if os.path.abspath(retrato.P_APP).startswith(R + os.sep) else None
            if completa:
                FUNDO['logica'] = _fundo('logica', ['python3', 'tests/run.py'])
            if completa and not inteligente:
                jp = '/tmp/argus/fundo_app_passeio.json'
                if os.path.exists(jp): os.remove(jp)
                FUNDO['passeio'] = _fundo('passeio', [sys.executable, '-c', PASSEIO % (os.path.join(A, 'motor'), os.path.join(A, 'setor_app')), str(abrir.porta_hoje()), jp]) + (jp,)
                if pasta and any(v == 'aprovada' for _, v in retratos_validos()):
                    try: ref, c = emulador.sobe_versao(); FUNDO['android'] = emulador.dispara(pasta, ref)
                    except SystemExit as e: FUNDO['android_erro'] = str(e)
            # 1b a versão montada: um número nos 4 lugares e o build em dia (D00, 29/11) — rápida e completa
            ver = versao.confere(R)
            RD.etapa('versão montada (app.js = sw.js = version.json = novidades.json, build em dia)', 'FALHA' if ver else 'ok', ver)
            # 1c bordas inteiras (dono 30/11 07:30): borda/contorno/anel com px quebrado — a nova trava, a de 30/11 avisa até a Fila 125
            import limpeza
            bn, bk = limpeza.confere_bordas([os.path.join(R, 'www', 'style.css')])
            RD.etapa('bordas inteiras (nenhuma borda com meio pixel)', 'FALHA' if bn else ('aviso' if bk else 'ok'),
                   ['NOVA: %s · %s { %s }' % x for x in bn] + ['conhecida (Fila 125): %s { %s }' % x[1:] for x in bk])
            # 1d palavras aposentadas (dono 30/11 09:16): a palavra velha não volta no que é vivo — Retrato e Projeto
            pa = limpeza.palavras_aposentadas(); RD.etapa('palavras aposentadas (Retrato e Projeto, dono 30/11)', 'FALHA' if pa else 'ok', ['%s:%d "%s" — %s' % x for x in pa[:30]])
            # 2 retratos
            P = retratos_validos(); inval = [x['id'] for x, v in P if v.startswith('INVÁLIDA')]
            apr = [x for x, v in P if v == 'aprovada' and (not so_telas or x['tela'] in so_telas)]
            RD.etapa('retratos válidos (aprovação na lista viva)', 'FALHA' if inval else 'ok', ['%s: %s' % (x['id'], v) for x, v in P])
            if not apr: RD.etapa('retratos aprovados para conferir', 'FALHA', ['nenhuma retrato aprovado ainda (Parte 6)'])
            iguais, difs = set(), set()
            # 3–6 A FILA (Argus novo, Fase A2/A3): cada tela em cada modo é um ITEM; até 8 olhos trabalham ao mesmo tempo (motor/fila.py)
            #    e cada item pronto fica gravado com o commit — se a rodada cair, rodar de novo continua de onde parou. Os itens só
            #    VEEM; o que é falha, aviso ou "do aprovado" é decidido aqui embaixo, como sempre.
            env = {'ARGUS_PORTA': str(abrir.porta_hoje())}
            F = lambda itens: fila.roda('app', com, itens, env=env, pausa=plantao.pausado)
            r = F([(['abre', pl['id']], 'itens:abre_ok', [pl['id']]) for pl in apr])
            nao = [(pl, _r(r, ['abre', pl['id']])) for pl in apr]
            it = ['%s: %s' % (pl['tela'], m) for pl, m in nao if m]; apr = [pl for pl, m in nao if not m]
            # o comparador primeiro (a rápida escolhe as telas dos toques e do medidor pelo que ele achar); o que mais quebrou antes vai na frente
            apr = escolha.ordena('app', apr)
            r = F([(['compara', pl['id'], tm], 'itens:comparador', [pl['id'], tm]) for pl in apr for tm in pl['temas'] if tm in modos.TEMAS])   # C: só os temas que o app tem
            for pl in apr:
                for tm in [t for t in pl['temas'] if t in modos.TEMAS]:
                    D = _r(r, ['compara', pl['id'], tm], [])
                    if isinstance(D, str): it.append('%s (%s): %s' % (pl['tela'], tm, D)); difs.add((pl['id'], tm)); continue
                    it += ['%s (%s): %s %s' % (pl['tela'], tm, a, b) for a, b, *_ in D]
                    (difs if D else iguais).add((pl['id'], tm))
            RD.etapa('comparador (app × retrato)', 'FALHA' if it else 'ok', it)
            # 3a o MAPA das telas (conferência inteligente, parte 1 — dono 06/12 20:22): só na completa; só GRAVA (nunca FALHA)
            if completa and not inteligente:
                import mapa_telas
                r = F([(['mapa', pl['id']], 'itens:mapa_da_tela', [pl['id']]) for pl in apr])
                M = {pl['id']: dict(_r(r, ['mapa', pl['id']], {}), tela=pl['tela']) for pl in apr if isinstance(_r(r, ['mapa', pl['id']], None), dict)}
                arq = mapa_telas.grava(selo.commit(), M)
                # B4 (dono 08/12): os conhecimentos que saem do app (os caminhos e os defeitos conhecidos) se refazem junto com o mapa
                subprocess.run([sys.executable, casa.raiz() + '/work/stella/memoria/conhecimentos/gera.py'], capture_output=True, timeout=120)
                RD.etapa('mapa das telas (conferência inteligente, parte 1)', 'ok' if len(M) == len(apr) else 'aviso',
                         ['%d de %d telas no mapa → %s' % (len(M), len(apr), os.path.relpath(arq, R))] + ['sem mapa: %s' % pl['tela'] for pl in apr if pl['id'] not in M])
            # 3b o MAPA dos aprovados (docs/APP-MAPA.md §6): retrato com desvio D aberto guardou o erro de 26/11 — só AVISO aqui;
            #    a diferença dela continua FALHA acima até a ESBOCO conferir com o esboço e regravar o retrato (dono 29/11 15:07)
            av_m = mapa.avisos([x for x, _ in P], difs)
            RD.etapa('desvios abertos no mapa dos aprovados', 'aviso' if av_m else 'ok', av_m)
            REL = os.path.join('/tmp/argus/relatorio', 'app'); fotos = []   # relatório: foto marcada de cada tela diferente (hoje × retrato)
            for pl in apr:
                for tm in [t for (i_, t) in sorted(difs) if i_ == pl['id']][:2]:
                    f, Dm = RD.enfeite('foto %s (%s)' % (pl['tela'], tm), relatorio.tela, pw, pl, tm, REL, navegador=nav, padrao=(None, None))
                    if f: fotos.append((f, Dm))
            if fotos: RD.etapa('relatório: fotos marcadas (hoje × retrato)', 'aviso', [f for f, _ in fotos])
            # a STELLA olha cada foto marcada (o cérebro, dono 05/12 14:33): diz número por número se parece defeito ou igual, com o motivo.
            #   Só explica — a FALHA do comparador continua FALHA (regra 18); só os degraus grátis (regra 23); fora do ar = não olhou (enfeite).
            olhou = []
            for f, Dm in fotos[:6]:
                r = RD.enfeite('a Stella olhando %s' % os.path.basename(f), pede_stella.olha_foto, f, ['%d · %s · %s' % (n + 1, x[0], x[1]) for n, x in enumerate(Dm or [])])
                if r: olhou += ['%s · %s' % (os.path.basename(f), pede_stella.frase(x, r['degrau'])) for x in r['itens']] or ['%s · a Stella não respondeu (%s)' % (os.path.basename(f), ' | '.join(r['caminho']))]
            if olhou: RD.etapa('a Stella olhou as diferenças (explica; não decide)', 'aviso', olhou)
            # 4 toques — na RÁPIDA (escolha inteligente, A4): as telas que o commit mexeu + as que o comparador achou diferentes + 3 que
            #   giram por dia; na COMPLETA, todas
            apr_t = apr if completa else escolha.rapida('app', apr, difs)
            r = F([(['toques', pl['id']], 'itens:toques_da_tela', [pl['id']]) for pl in apr_t])
            it = []
            for pl in apr_t:
                T = _r(r, ['toques', pl['id']], [])
                if isinstance(T, str): it.append('%s: %s' % (pl['tela'], T)); continue
                it += ['%s: %s%s %s' % (pl['tela'], conhecidos.CONHECIDO if conhecidos.tem(pl, 'toques', a, b) else '', a, b) for a, b in T]
            av = [x for x in it if toques.APROVADO in x or conhecidos.CONHECIDO in x]; it = [x for x in it if toques.APROVADO not in x and conhecidos.CONHECIDO not in x]
            RD.etapa('toques (ligações e regras)', 'FALHA' if it else 'ok', it)
            vids = []   # relatório: vídeo (MP4) de cada botão que falhou, com o dedo de verdade
            for pl in apr:
                for x in it:
                    if not x.startswith(pl['tela'] + ': botão "'): continue
                    v = RD.enfeite('vídeo %s' % pl['tela'], relatorio.video, pw, pl, x.split('botão "', 1)[1].split('"', 1)[0], REL, navegador=nav)
                    if v and v not in vids: vids.append(v)
            if vids: RD.etapa('relatório: vídeos dos toques que falharam', 'aviso', vids)
            if av: RD.etapa('toques: regra × aprovado (o dono decide; não trava)', 'aviso', av)
            # 5 medidor nos modos do app (aparelhos × claro/escuro × letra 1×) e os outros modos (reduzir movimento, sem internet, erro ao
            #   salvar, PIN, biometria) — tudo na fila. Onde o app é igual ao retrato, o achado é do APROVADO (mesma regra, mesma peça)
            fal, conf = [], []; rodou = set(); base = set()
            MD = [(pl, apar, tema, f) for pl in apr_t for apar in (APARELHOS if completa else [aparelhos.DONO]) for tema in modos.TEMAS for f in (modos.LETRAS if completa else [1.0])]
            OM = [(pl, m) for pl in apr_t for m in ('reduzir movimento', 'sem internet')] + [(pl, 'erro ao salvar') for pl in apr]
            r = F([(['medidor', pl['id'], apar, tema, f], 'itens:medidor', [pl['id'], apar, tema, f]) for pl, apar, tema, f in MD] +
                  [(['modo', pl['id'], m], 'itens:outro_modo', [pl['id'], m]) for pl, m in OM] +
                  [(['trava', cen], 'itens:trava', [cen]) for cen in ('bloqueio', 'biometria')])
            # o modo do retrato (celular do dono, letra 1×) primeiro: o que ele acha numa tela igual ao retrato é a BASE do aprovado
            for pl, apar, tema, f in sorted(MD, key=lambda m: not (m[1] == aparelhos.DONO and m[3] == 1.0)):
                X = _r(r, ['medidor', pl['id'], apar, tema, f], [])
                if isinstance(X, str): fal.append('%s · %s · %s · letra %s: %s' % (pl['tela'], apar, tema, f, X)); continue
                rodou.add((apar, tema, f))
                for x in X:
                    txt = '%s · %s · %s %s' % (x[1], x[0], x[2], x[3] if len(x) > 3 else ''); k = (pl['id'], tema, x[0], x[2], x[3] if len(x) > 3 else '')
                    if (pl['id'], tema) in iguais and apar == aparelhos.DONO and f == 1.0: base.add(k); conf.append(txt)
                    elif k in base: conf.append(txt)
                    elif conhecidos.tem(pl, 'medidor', x[0], x[2], x[3] if len(x) > 3 else ''): conf.append(conhecidos.CONHECIDO + txt)
                    else: fal.append(txt)
            est = {}
            for pl, m in OM:
                X = _r(r, ['modo', pl['id'], m], [])
                if isinstance(X, str): fal.append('%s · %s: %s' % (pl['tela'], m, X)); continue
                rodou.add(m)
                if m == 'erro ao salvar':
                    if not X['estados']: fal.append('%s · erro ao salvar: o app não avisa nada' % pl['tela'])
                    est[pl['tela'] + ' (erro ao salvar)'] = X; continue
                for x in X:
                    if m == 'reduzir movimento':
                        if x[0].startswith('mexe'): (conf.append(conhecidos.CONHECIDO + '%s · %s · %s' % (x[1], x[0], x[2])) if conhecidos.tem(pl, 'modos', 'reduzir', x[0], x[2]) else fal.append('%s · %s · %s' % (x[1], x[0], x[2])))
                    else:
                        if (pl['id'], x[0], x[2]) in {(pl['id'], k[2], k[3]) for k in base}: continue
                        (conf.append(conhecidos.CONHECIDO + '%s · %s · %s' % (x[1], x[0], x[2])) if conhecidos.tem(pl, 'modos', 'sem internet', x[0], x[2]) else fal.append('%s · %s · %s' % (x[1], x[0], x[2])))
            for cen in ('bloqueio', 'biometria'):
                T = _r(r, ['trava', cen], {})
                if isinstance(T, str): fal.append('%s: %s' % (cen, T)); continue
                rodou.add(cen)
                if not (T['travou'] and T['abriu']): fal.append('%s: o app %s' % ('com PIN' if cen == 'bloqueio' else 'com biometria', 'não abriu travado' if not T['travou'] else 'não destravou'))
            fal += ['%s · %s · %s %s' % (x[1], x[0], x[2], x[3]) for x in familia.familia_inteira(est) if x[0].startswith('família: estado')]
            RD.etapa('medidor de família nos modos do app', 'FALHA' if fal else 'ok', fal)
            # modo da lista que não rodou = não conferido (trava)
            quer = modos_quer(completa)
            falta = modos_faltando(quer, rodou)
            RD.etapa('todos os modos da lista rodaram', 'FALHA' if (falta and apr) else 'ok', ['não conferido: ' + m for m in falta] if apr else ['sem retratos aprovados'])
            if conf: RD.etapa('regra × aprovado (o dono decide; não trava)', 'aviso', conf)
            # 6 tempo com a loja cheia (na fila também)
            r = F([(['tempo', pl['id']], 'itens:tempo_abre', [pl['id']]) for pl in apr])
            T0 = {pl['id']: _r(r, ['tempo', pl['id']], None) for pl in apr}
            r2 = F([(['toque', pid, i], 'itens:tempo_toque', [pid, i]) for pid, T in T0.items() if isinstance(T, dict) for i, _ in T['toques']])   # cada toque é um item
            it = []; av_t = []
            for pl in apr:
                T = T0[pl['id']]
                if isinstance(T, str) or T is None: it.append('%s: tempo %s' % (pl['tela'], T or 'não conferido')); continue
                if T['abrir_ms'] > tempo.ABRIR_MS + 1000 * len(pl['passos']) + 2500: it.append('%s: abrir com a loja cheia levou %d ms' % (pl['tela'], T['abrir_ms']))
                soz = T['sozinha']
                if soz > tempo.SOZINHA_MAX and conhecidos.tem(pl, 'tempo', 'muda sozinha'): av_t.append('%s: %sa tela muda sozinha sem parar (%d/s)' % (pl['tela'], conhecidos.CONHECIDO, soz)); continue
                if soz > tempo.SOZINHA_MAX: it.append('%s: a tela muda sozinha sem parar (%d mudanças em 1 s, parada) — laço; tempos de toque não conferidos' % (pl['tela'], soz)); continue
                for i, nome in T['toques']:
                    ms = _r(r2, ['toque', pl['id'], i], None)
                    if isinstance(ms, str) or ms is None: it.append('%s: toque em "%s": %s' % (pl['tela'], nome[:30], ms or 'não conferido')); continue
                    if ms >= 15000: it.append('%s: toque em "%s": a tela não parou de mudar em 15 s (limite %d ms)' % (pl['tela'], nome[:30], tempo.TOQUE_MS))
                    elif ms > tempo.TOQUE_MS: it.append('%s: toque em "%s" levou %d ms (limite %d)' % (pl['tela'], nome[:30], ms, tempo.TOQUE_MS))
            RD.etapa('tempo com a loja cheia', 'FALHA' if it else 'ok', it + av_t)
            escolha.anota('app', com, apr, difs)   # o que quebrou nesta rodada vai na frente da próxima
            # 7 mapa e código morto (completa de verdade: o passeio é do app inteiro)
            if completa and not inteligente:
                X = _passeio_fim(*FUNDO['passeio'])   # B: o passeio correu em paralelo desde o começo
                try: explorador.grava_mapa(X, json.load(open(os.path.join(R, 'www', 'version.json'))).get('version'))   # o MAPA VIVO (13/12) sai do mesmo passeio
                except Exception as e: RD.etapa('mapa vivo', 'aviso', ['não gravou: %s' % e])
                M = explorador.mapa(X['lugares'], retrato.P_APP); sem = [n for n, v in M.items() if v[1] != 'aprovada']
                # os lugares que já existiam em 28/11 (passeio da FASE 1) e ficaram fora do mapa aprovado são aviso; lugar NOVO sem retrato é falha
                hoje = set(json.load(open(os.path.join(A, 'retratos', 'lotes', 'lote2_lugares.json'))))
                novos = [n for n in sem if n not in hoje]
                RD.etapa('mapa: lugar sem retrato aprovado', 'FALHA' if novos else 'ok', novos + ['lugar de 28/11 fora do mapa aprovado (sem retrato, aviso): ' + n for n in sem if n in hoje])
                RD.etapa('erros do app durante o passeio', 'FALHA' if X['erros'] else 'ok', ['%s: %s' % e for e in X['erros']])
                mor = explorador.morto(X['cobertura'])
                import limpeza; limpeza.guarda_cobertura({k[0] for k, v in X['cobertura'].items() if v > 0 and k[0] != '(anônima)'}, selo.commit('app'))   # o que RODOU neste commit (relógio de verdade): a FASE 2 da limpeza usa a do publicado
                RD.etapa('código morto (para o dono ver; não trava)', 'aviso' if mor else 'ok', ['%d de %d funções nunca rodaram no passeio' % (len(mor), len(X['cobertura']))] + mor[:50])
            else: RD.etapa('mapa, erros do passeio e código morto', 'não rodou', ['só na rodada completa' + (' (a inteligente confere as telas do pedido)' if inteligente else '')])
            if completa:
                # onde cada diferença com o retrato NASCEU (a primeira versão que já tinha a diferença)
                it = []
                for pl in apr:
                    if (pl['id'], 'escuro') in iguais: continue
                    v, ant = origem.nasceu(pw, pl)
                    it.append('%s: %s' % (pl['tela'], ('nasceu em %s (antes: %s)' % (v, ant)) if v else ant))
                RD.etapa('onde a diferença nasceu', 'aviso' if it else 'ok', it)
                # os dados guardados pela versão publicada abrem iguais na versão nova
                D, velha = migracao.confere(pw)
                RD.etapa('dados de hoje abrem na versão nova (desde %s)' % velha[:9], 'FALHA' if D else 'ok', ['%s: %s na publicada → %s na nova' % x for x in D])
            # 1 lógica (B: começou junto da autoprova; aqui só se espera o fim)
            r = None; TESTES = None
            if completa:   # B: começou junto com a porta (FUNDO['logica']); aqui só se espera o fim dela
                p, out = FUNDO['logica']
                try: p.wait(timeout=3600)
                except subprocess.TimeoutExpired: p.kill(); p.wait()
                r = subprocess.CompletedProcess(p.args, p.returncode, open(out).read(), '')
            if r is None: RD.etapa('lógica do app (tests/run.py)', 'não rodou', ['só na rodada completa'])
            else:
                fim = (r.stdout.strip().splitlines() or ['?'])[-1]
                import re as _re; _m = _re.search(r'/(\d+) testes', fim); TESTES = int(_m.group(1)) if _m else None   # o total, para a catraca dos testes (limpeza FASE 2)
                RD.etapa('lógica do app (tests/run.py)', 'ok' if r.returncode == 0 else 'FALHA', [fim])
            nav.close()
    # 7b limpeza (FASE 1, 28/11): função/ação 2×, "!important", arquivo fora de família, cor/px soltos, UMA REGRA SÓ POR ASSUNTO — nada pode piorar
    import limpeza
    try:
        P, rl, mel = limpeza.confere()
        try: _v = int(re.search(r"lafouch-v(\d+)", open(os.path.join(R, 'www', 'sw.js'), encoding='utf-8').read()).group(1))
        except Exception: _v = 0
        exc = limpeza.excecao_do_dono(_v) if P else None   # a exceção do dono vale para ESTA versão só (a próxima volta a travar)
        RD.etapa('limpeza: nada pode piorar', ('aviso' if exc else 'FALHA') if P else 'ok', (['EXCEÇÃO DO DONO (v%d): %s' % (_v, exc)] if exc else []) + P +
                 ['hoje: ' + ', '.join('%s %d' % kv for kv in rl.items()) + (' (melhorou: a foto desceu)' if mel and not P else '')])
    except Exception as e: RD.etapa('limpeza: nada pode piorar', 'FALHA', ['não rodou: %s' % e])
    # 7c limpeza FASE 2 (dono 30/11 09:32, Parte 11a): o que este commit APAGA × o que roda, a lista de cortes do dono, o backup, os Retratos e os testes
    try:
        F2, C2 = limpeza.confere_fase2('app', testes=TESTES)
        RD.etapa('limpeza FASE 2: o que o commit apaga', 'FALHA' if F2 else 'ok', F2 + ['apagado desde o publicado: %d funções, %d seletores, %d arquivos, %d linhas' % (len(C2['funcoes']), len(C2['seletores']), len(C2['arquivos']), C2['linhas'])])
    except Exception as e: RD.etapa('limpeza FASE 2: o que o commit apaga', 'FALHA', ['não rodou: %s' % e])
    # 8 segurança: o setor NUVEM (na completa também o emulador do Firebase no GitHub) — o mesmo da porta do site
    try:
        aqui = seguranca.funcoes_aqui(); gh = seguranca.no_github() if completa else None; F, AV = seguranca.resumo(aqui, gh)
        RD.etapa('segurança (setor NUVEM%s)' % (': emulador do Firebase + funções' if completa else ': funções, aqui'), 'FALHA' if F else 'ok', F + AV)
    except SystemExit as e: RD.etapa('segurança (setor NUVEM)', 'FALHA', ['não rodou: %s' % e])
    if completa and apr and not pasta: RD.etapa('Android emulado', 'FALHA', ['não conferido: os retratos não estão no repositório'])
    elif inteligente: RD.etapa('Android emulado', 'não rodou', ['só na completa de verdade (o Android confere o app inteiro)'])
    elif completa and apr:   # 9 o Android emulado (GitHub): a MESMA versão, no tamanho do celular do dono, letras de verdade, claro e escuro
        try:
            if 'android_erro' in FUNDO: raise SystemExit(FUNDO['android_erro'])
            rid = FUNDO['android']; fim = emulador.espera(rid)   # A: ligado no começo da porta; aqui só se espera e junta
            r = emulador.compara_tudo(emulador.busca(), retrato.P_APP)
            from playwright.sync_api import sync_playwright
            with sync_playwright() as pw: let = emulador.letra_igual(pw, emulador.busca(), retrato.P_APP)   # a letra grande do simulador = a do Android
            ruim = r['comparador'] + r['medidor'] + r['tempo'] + ['letra (Android × simulador): ' + x for x in let] + ['não conferido: ' + x for x in r['faltou']]
            RD.etapa('Android emulado (%s)' % fim, 'FALHA' if ruim or fim != 'success' else 'ok', ruim + r['barras'][:1] + r.get('conhecidos', []))
            if r['tempo_aviso']: RD.etapa('Android: tempo com a loja cheia (só aviso — o emulador não é o celular do dono)', 'aviso', r['tempo_aviso'])
        except SystemExit as e: RD.etapa('Android emulado', 'FALHA', ['não rodou: %s' % e])
    RD.fecha_enfeites(); falhas = RD.falhas(); E = RD.E
    res = {'setor': 'app', 'modo': modo, 'completa': completa, 'inteligente': inteligente, 'sobre': sobre, 'telas': so_telas if inteligente else None,
           'commit': selo.commit(), 'falhas': len(falhas), 'autoprova_ok': ok,
           'etapas': E, 'minutos': round((time.time() - t0) / 60, 1), 'resumo': '%d etapas, %d com falha' % (len(E), len(falhas))}
    s = selo.grava('app', res)
    res['selo'] = bool(s); res['data'] = time.strftime('%Y-%m-%d %H:%M')
    aovivo.selo('app', com, res)   # a Sala do Teste vê o fim da rodada (selo dado ou não)
    RD.grava(res)   # o resultado final no lugar do parcial
    print('\n' + (('SELO INTELIGENTE DADO: %s (sobre %s)' % (s['commit'][:9], s['sobre'][:9]) if s.get('tipo') == 'inteligente' else 'SELO DADO: ' + s['commit'][:9]) if s else 'SEM SELO: %s' % ('rodada rápida não dá selo' if not completa else '%d etapa(s) com falha' % len(falhas))))
    return res
if __name__ == '__main__':
    _ped = sys.argv[sys.argv.index('--pedido') + 1] if '--pedido' in sys.argv else None   # o item da Fila (a linha "Telas: …")
    if '--telas' in sys.argv: _ped = [x.strip() for x in sys.argv[sys.argv.index('--telas') + 1].split(',') if x.strip()]
    res = roda(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'rapida', pedido=_ped)
    print('STATUS:', *anota.anota(res))   # o resultado entra sozinho na Fila do docs/STATUS.md (motor/anota.py)
