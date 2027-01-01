import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · setor App · a PORTA do app. Roda tudo o que o app precisa passar antes de publicar e decide: selo ou trava.
# SÓ AS TELAS QUE MUDARAM (dono 06/12 20:22 e 01/01 07:52): o mapa do app (mapa_do_app.py) diz que telas o código de agora alcança; a que já
# bateu com o aprovado, e cujo código continua o mesmo, não se abre de novo.
#   python3 work/stella/robos/argus/setor_app/porta.py rapida       (a cada passo do trabalho: só o que mudou, na hora; não dá selo)
#   python3 work/stella/robos/argus/setor_app/porta.py inteligente  (antes de publicar: o que mudou e o que ainda não tinha batido, com toda a força; dá o selo)
#   python3 work/stella/robos/argus/setor_app/porta.py completa     (o app inteiro, e o Android; dá o selo)
#   … --pedido <item da Fila> | --telas "Início, Peças"             (estas telas vão sempre, e ele diz o que mudou além delas)
# Etapas: autoprova · lógica (tests/run.py) · retratos válidos · o mapa · comparador · toques · medidor nos modos do app · tempo com a loja
# cheia · lugar sem retrato e código morto · segurança (provas da NUVEM) · selo.
import os, re, sys, json, subprocess, time
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz()
sys.path.insert(0, os.path.join(A, 'motor')); sys.path.insert(0, os.path.join(A, 'setor_app')); sys.path.insert(0, os.path.join(A, 'setor_nuvem'))
import rodada, explica, fila, escolha, pausa, anota, versao, conhecidos, relatorio, retrato, esboco, toques, familia, autoprova, compara, tempo, selo, abrir, aparelhos, modos, sim, migracao, origem, emulador, seguranca, aovivo
import mapa_do_app as mapa
APARELHOS = [aparelhos.DONO, 'celular 320', 'celular 430', 'tablet 768', 'PC 1440']
# A e B (dono 02/12 15:56–16:02): o que não precisa dos olhos daqui começa NO COMEÇO, em paralelo, e é juntado na sua etapa —
# a lógica (tests/run.py) em processo próprio; o Android no GitHub ("a máquina de lavar").
# Conferem exatamente o mesmo de antes; só deixam de esperar a vez. Processo próprio = nada de navegador dividido entre linhas.
def _fundo(nome, cmd):
    os.makedirs('/tmp/argus', exist_ok=True); out = '/tmp/argus/fundo_app_%s.txt' % nome
    return subprocess.Popen(cmd, cwd=R, stdout=open(out, 'w'), stderr=subprocess.STDOUT, text=True), out
def modos_quer(completa):
    """Os modos do app que a rodada TEM de passar (o que não rodou vira "não conferido")."""
    return {(a, t, f) for a in (APARELHOS if completa else [aparelhos.DONO]) for t in modos.TEMAS for f in (modos.LETRAS if completa else [1.0])} | {'reduzir movimento', 'sem internet', 'bloqueio', 'biometria', 'erro ao salvar'}
def modos_faltando(quer, rodou): return sorted(str(m) for m in quer - rodou)
def _r(res, chave, vazio=None):
    """O resultado de um item da fila: o que ele viu, ou a frase 'não conferido: …' (o item quebrou — vira FALHA de quem usa)."""
    x = res.get(json.dumps(chave, ensure_ascii=False))
    if x is None: return 'não conferido: o item não rodou (rodada pausada ou caiu — rode de novo, ela continua daqui)'
    return x['resultado'] if x.get('ok') else x.get('erro', 'não conferido')
def roda(modo='rapida', pedido=None):
    inteligente = modo == 'inteligente'; completa = modo in ('completa', 'inteligente')   # completa = com toda a força, e dá o selo
    RD = rodada.Rodada('app', modo); t0 = RD.t0   # a rodada: anota na hora, nunca cai no meio (motor/rodada.py)
    pedidas = pedido if isinstance(pedido, list) else escolha.telas_do_pedido(pedido) if pedido else []; M, mudou, P, erros_do_passeio, conferiu = None, None, [], [], False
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
            # 1 a lógica começa aqui, em paralelo (A·B); o Android também
            pasta = os.path.relpath(retrato.P_APP, R) if os.path.abspath(retrato.P_APP).startswith(R + os.sep) else None
            if completa:
                FUNDO['logica'] = _fundo('logica', ['python3', 'tests/run.py'])
            if completa and not inteligente:
                if pasta and any(v == 'aprovada' for _, v in retrato.validos(retrato.P_APP)):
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
            P = retrato.validos(retrato.P_APP); inval = [x['id'] for x, v in P if v.startswith('INVÁLIDA')]
            apr = [x for x, v in P if v == 'aprovada']
            RD.etapa('retratos válidos (aprovação na lista viva)', 'FALHA' if inval else 'ok', ['%s: %s' % (x['id'], v) for x, v in P])
            if not apr: RD.etapa('retratos aprovados para conferir', 'FALHA', ['nenhuma retrato aprovado ainda (Parte 6)'])
            iguais, difs = set(), set()
            # 2b O MAPA DO APP: só as telas que o código de agora alcança. Antes de publicar, os olhos primeiro completam o mapa com o que mudou
            with RD.bloco('o mapa: só as telas que mudaram'):
                www = esboco.hoje(); n = 0      # o mesmo app que os olhos abrem
                if completa: M, mudou, erros_do_passeio, n = mapa.anda(www, abrir.porta_hoje(), json.load(open(os.path.join(www, 'version.json')))['v'])
                else: M = mapa.le(); mudou = mapa.alcanca(M, www) if M.get('app') else None
                if not mudou: RD.etapa('o mapa: só as telas que mudaram', 'aviso', ['nenhum olho andou pelo app nesta máquina ainda: confiro todas'])
                else:
                    V = mapa.a_conferir(M, apr, mudou, pedidas, so_o_que_mudou=not completa); vai = {r['id'] for r, _ in V}; ficam = [r['tela'] for r in apr if r['id'] not in vai]; alem = [r['tela'] for r, x in V if pedidas and r['tela'] not in pedidas]
                    RD.etapa('o mapa: só as telas que mudaram', 'aviso' if alem or mudou['ninguem'] else 'ok', ['abre %s · %s' % (r['tela'], x) for r, x in V] + (['mexeu além do pedido: ' + ', '.join(alem)] if alem else []) +
                             (['%s, porque o código é o mesmo%s: %s' % ('abre também, por ser a completa' if modo == 'completa' else 'não abre', ', e já bateu com o aprovado' if completa else '', ', '.join(ficam))] if ficam else []) +
                             (['mudou, e nenhum olho viu isto rodar em tela nenhuma (só o senhor, no app, pode ver): ' + ', '.join(mudou['ninguem'][:12])] if mudou['ninguem'] else []) + (['o mapa: %d lugares; os olhos abriram o app %d vezes para completá-lo' % (len(M['lugares']), n)] if completa else []))
                    if modo != 'completa': apr = [r for r, _ in V]
            # 3–6 A FILA (Argus novo, Fase A2/A3): cada tela em cada modo é um ITEM; até 8 olhos trabalham ao mesmo tempo (motor/fila.py)
            #    e cada item pronto fica gravado com o commit — se a rodada cair, rodar de novo continua de onde parou. Os itens só
            #    VEEM; o que é falha, aviso ou "do aprovado" é decidido aqui embaixo, como sempre.
            env = {'ARGUS_PORTA': str(abrir.porta_hoje())}
            F = lambda itens: fila.roda('app', com, itens, env=env, pausa=pausa.pausado)
            r = F([(['abre', pl['id']], 'itens:abre_ok', [pl['id']]) for pl in apr])
            nao = [(pl, _r(r, ['abre', pl['id']])) for pl in apr]
            it = ['%s: %s' % (pl['tela'], m) for pl, m in nao if m]; apr = [pl for pl, m in nao if not m]
            por_tela = {}
            # o comparador primeiro (a rápida escolhe as telas dos toques e do medidor pelo que ele achar); o que mais quebrou antes vai na frente
            apr = escolha.ordena('app', apr)
            r = F([(['compara', pl['id'], tm], 'itens:comparador', [pl['id'], tm]) for pl in apr for tm in pl['temas'] if tm in modos.TEMAS])   # C: só os temas que o app tem
            for pl in apr:
                for tm in [t for t in pl['temas'] if t in modos.TEMAS]:
                    D = _r(r, ['compara', pl['id'], tm], [])
                    if isinstance(D, str): it.append('%s (%s): %s' % (pl['tela'], tm, D)); difs.add((pl['id'], tm)); continue
                    por_tela[pl['tela'] if len(modos.TEMAS) == 1 else '%s (%s)' % (pl['tela'], tm)] = D
                    (difs if D else iguais).add((pl['id'], tm))
            it += compara.diz(por_tela); RD.etapa('comparador (app × retrato)', 'FALHA' if it else 'ok', it)   # cada coisa uma vez, com a lista das telas
            if completa:   # o esboço aprovado e ainda não feito (o Projeto): só avisa
                com_projeto = [pl for pl in apr if retrato.projetos(pl)]; r = F([(['proposto', pl['id']], 'itens:proposto', [pl['id']]) for pl in com_projeto])
                RD.etapa('o esboço aprovado, falta fazer (não trava)', 'aviso' if com_projeto else 'ok', ['%s: %s' % (pl['tela'], x) for pl in com_projeto for L in [_r(r, ['proposto', pl['id']], [])] for x in ([L] if isinstance(L, str) else L)])
            # 3b o MAPA dos aprovados (docs/APP-MAPA.md §6): retrato com desvio D aberto guardou o erro de 26/11 — só AVISO aqui;
            #    a diferença dela continua FALHA acima até o Argus conferir com o esboço e regravar o retrato (dono 29/11 15:07)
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
                r = RD.enfeite('a Stella olhando %s' % os.path.basename(f), explica.olha_foto, f, Dm or [])
                if r: olhou += ['%s · %s' % (os.path.basename(f), explica.frase(x, r['degrau'])) for x in r['itens']] or ['%s · a Stella não respondeu (%s)' % (os.path.basename(f), ' | '.join(r['caminho']))]
            if olhou: RD.etapa('a Stella olhou as diferenças (explica; não decide)', 'aviso', olhou)
            # 4–6 as telas do passeio: as telas que o mapa disse. Na rápida, sem mapa ou com o app inteiro mexido: as que o comparador achou diferentes, as que mais quebraram, e 3 que giram por dia
            apr_t = apr if completa or mudou and not mudou['todas'] else escolha.rapida('app', apr, difs)
            # 4–6 O PASSEIO (porta.passeio, 01/01/2027): cada tela é UM item — o olho a abre, olha, toca em cada botão com a visão assistindo, a vê
            #   nos outros aparelhos e modos, e no fim com a loja cheia (setor_app/itens.py: passeio). O que é falha, aviso ou "do aprovado" é
            #   decidido aqui. A parte que quebrou (ou a tela inteira) chega como "não conferido: …" e é FALHA de quem a usa.
            onde = APARELHOS if completa else [aparelhos.DONO]
            r = F([(['passeio', pl['id']], 'itens:passeio', [pl['id'], onde, REL]) for pl in apr_t] + [(['trava', cen], 'itens:trava', [cen]) for cen in ('bloqueio', 'biometria')])
            V = {pl['id']: _r(r, ['passeio', pl['id']]) for pl in apr_t}; viu = lambda pl, parte: V[pl['id']] if isinstance(V[pl['id']], str) else V[pl['id']][parte]
            andou = [(pl, V[pl['id']]) for pl in apr_t if isinstance(V[pl['id']], dict)]
            RD.etapa('o passeio: cada tela de uma vez', 'ok', ['%d telas, o app aberto %d vezes' % (len(andou), sum(v['aberturas'] for _, v in andou))] + ['%s: abriu de novo depois de %s' % (pl['tela'], ', '.join('“%s”' % k[:40] for k in v['reabriu'])) for pl, v in andou if v['reabriu']])
            # 4 toques
            it = []
            for pl in apr_t:
                T = viu(pl, 'toques')
                if isinstance(T, str): it.append('%s: %s' % (pl['tela'], T)); continue
                it += ['%s: %s%s %s' % (pl['tela'], conhecidos.CONHECIDO if conhecidos.tem(pl, 'toques', a, b) else '', a, b) for a, b in T]
            av = [x for x in it if toques.APROVADO in x or conhecidos.CONHECIDO in x]; it = [x for x in it if toques.APROVADO not in x and conhecidos.CONHECIDO not in x]
            RD.etapa('toques (ligações e regras)', 'FALHA' if it else 'ok', it)
            fv = [f for pl, _ in andou for f in (viu(pl, 'fotos') if isinstance(viu(pl, 'fotos'), list) else [])]
            if fv: RD.etapa('relatório: o que a visão viu (antes · na hora · depois)', 'aviso', fv)
            vids = []   # relatório: vídeo (MP4) de cada botão que falhou, com o dedo de verdade
            for pl in apr:
                for x in it:
                    if not x.startswith(pl['tela'] + ': botão "'): continue
                    v = RD.enfeite('vídeo %s' % pl['tela'], relatorio.video, pw, pl, x.split('botão "', 1)[1].split('"', 1)[0], REL, navegador=nav)
                    if v and v not in vids: vids.append(v)
            if vids: RD.etapa('relatório: vídeos dos toques que falharam', 'aviso', vids)
            if av: RD.etapa('toques: regra × aprovado (o dono decide; não trava)', 'aviso', av)
            # 5 medidor nos modos do app (aparelhos × claro/escuro × letra 1×) e os outros modos (reduzir movimento, sem internet, erro ao
            #   salvar, PIN, biometria). Onde o app é igual ao retrato, o achado é do APROVADO (mesma regra, mesma peça)
            fal, conf = [], []; rodou = set(); base = set()
            M5 = {(pl['id'],) + tuple(x[:3]): x[3] for pl, v in andou for x in v['medidor']}
            MD = [(pl, apar, tema, f) for pl in apr_t for apar in onde for tema in modos.TEMAS for f in (modos.LETRAS if completa else [1.0])]
            # o modo do retrato (celular do dono, letra 1×) primeiro: o que ele acha numa tela igual ao retrato é a BASE do aprovado
            for pl, apar, tema, f in sorted(MD, key=lambda m: not (m[1] == aparelhos.DONO and m[3] == 1.0)):
                X = M5.get((pl['id'], apar, tema, f), V[pl['id']] if isinstance(V[pl['id']], str) else 'não conferido: este modo não rodou')
                if isinstance(X, str): fal.append('%s · %s · %s · letra %s: %s' % (pl['tela'], apar, tema, f, X)); continue
                rodou.add((apar, tema, f))
                for x in X:
                    txt = '%s · %s · %s %s' % (x[1], x[0], x[2], x[3] if len(x) > 3 else ''); k = (pl['id'], tema, x[0], x[2], x[3] if len(x) > 3 else '')
                    if (pl['id'], tema) in iguais and apar == aparelhos.DONO and f == 1.0: base.add(k); conf.append(txt)
                    elif k in base: conf.append(txt)
                    elif conhecidos.tem(pl, 'medidor', x[0], x[2], x[3] if len(x) > 3 else ''): conf.append(conhecidos.CONHECIDO + txt)
                    else: fal.append(txt)
            est = {}
            for pl, m in [(pl, m) for pl in apr_t for m in ('reduzir movimento', 'sem internet', 'erro ao salvar')]:
                X = viu(pl, 'modos'); X = X if isinstance(X, str) else X[m]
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
            igual_ao_certo = {pl['tela'] + ' (erro ao salvar)' for pl in apr if all((pl['id'], tm) in iguais for tm in modos.TEMAS if tm in pl['temas'])}   # aprovada assim: vira pergunta ao senhor
            for x in familia.familia_inteira(est): (conf if not x[0].startswith('família: estado') and set(x[4]) <= igual_ao_certo else fal).append(('%s · %s · %s %s' % (x[0], x[1], x[2], x[3])).replace(' (erro ao salvar)', ''))
            RD.etapa('medidor de família nos modos do app', 'FALHA' if fal else 'ok', fal)
            # modo da lista que não rodou = não conferido (trava)
            quer = modos_quer(completa)
            falta = modos_faltando(quer, rodou)
            RD.etapa('todos os modos da lista rodaram', 'FALHA' if (falta and apr) else 'ok', ['não conferido: ' + m for m in falta] if apr else ['sem retratos aprovados'])
            if conf: RD.etapa('regra × aprovado (o dono decide; não trava)', 'aviso', conf)
            # 6 tempo com a loja cheia
            it = []; av_t = []
            for pl in apr_t:
                T = viu(pl, 'cheia')
                if isinstance(T, str): it.append('%s: tempo %s' % (pl['tela'], T)); continue
                if T['abrir_ms'] > tempo.ABRIR_MS + 1000 * len(pl['passos']) + 2500: it.append('%s: abrir com a loja cheia levou %d ms' % (pl['tela'], T['abrir_ms']))
                soz = T['sozinha']
                if soz > tempo.SOZINHA_MAX and conhecidos.tem(pl, 'tempo', 'muda sozinha'): av_t.append('%s: %sa tela muda sozinha sem parar (%d/s)' % (pl['tela'], conhecidos.CONHECIDO, soz)); continue
                if soz > tempo.SOZINHA_MAX: it.append('%s: a tela muda sozinha sem parar (%d mudanças em 1 s, parada) — laço; tempos de toque não conferidos' % (pl['tela'], soz)); continue
                for nome, ms in T['toques']:
                    if ms is None: it.append('%s: toque em "%s": não conferido: o botão não estava mais na tela' % (pl['tela'], nome[:30]))
                    elif ms >= tempo.SEM_FIM_MS: it.append('%s: toque em "%s": a tela não parou de mudar em 15 s (limite %d ms)' % (pl['tela'], nome[:30], tempo.TOQUE_MS))
                    elif ms > tempo.TOQUE_MS: it.append('%s: toque em "%s" levou %d ms (limite %d)' % (pl['tela'], nome[:30], ms, tempo.TOQUE_MS))
            RD.etapa('tempo com a loja cheia', 'FALHA' if it else 'ok', it + av_t)
            escolha.anota('app', com, apr, difs); conferiu = True   # o que quebrou nesta rodada vai na frente da próxima
            # 7 o lugar novo sem retrato, os erros do passeio, e o código morto (do mapa, que já é deste código)
            if completa and M:
                sem = [n for n in M['lugares'] if not mapa.aprovado_de(n, [x for x, v in P if v == 'aprovada'])]; novos = [n for n in sem if M['lugares'][n].get('nasceu')]
                RD.etapa('mapa: lugar sem retrato aprovado', 'FALHA' if novos else 'ok', novos + ['o senhor ainda não aprovou um retrato desta (aviso): ' + n for n in sem if n not in novos])
                RD.etapa('erros do app durante o passeio', 'FALHA' if erros_do_passeio else 'ok', ['%s: %s' % e for e in erros_do_passeio])
                subprocess.run([sys.executable, casa.memoria('conhecimentos', 'gera.py')], capture_output=True, timeout=120)      # o que a memória sabe do app (os caminhos e os defeitos conhecidos) se refaz junto com o mapa (dono 08/12)
                vivas, mortas = mapa.funcoes(M)
                import limpeza; limpeza.guarda_cobertura(vivas, selo.commit('app'))   # o que RODOU neste commit (relógio de verdade): a FASE 2 da limpeza usa a do publicado
                RD.etapa('código morto (para o dono ver; não trava)', 'aviso' if mortas else 'ok', ['%d de %d funções com nome nunca rodaram no passeio' % (len(mortas), len(mortas) + len(vivas))] + mortas[:50])
            else: RD.etapa('lugar sem retrato, erros do passeio e código morto', 'não rodou', ['só antes de publicar'])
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
    # A TELA QUE BATEU com o aprovado fica sabida: até o código dela mudar, ninguém a abre de novo. O selo pede que todas as aprovadas tenham batido
    por_bater = None
    if completa and M and ok:
        ditas = [str(x) for e in falhas for x in e['itens']]; [mapa.bateu(M, pl) for pl in apr if conferiu and not any(pl['tela'] in x for x in ditas)]; mapa.sabe(M)
        por_bater = [r['tela'] for r, _ in mapa.a_conferir(M, [x for x, v in P if v == 'aprovada'])]
    res = {'setor': 'app', 'modo': modo, 'completa': completa, 'inteligente': inteligente, 'telas': [pl['tela'] for pl in apr], 'por_bater': por_bater,
           'commit': selo.commit(), 'falhas': len(falhas), 'autoprova_ok': ok,
           'etapas': E, 'minutos': round((time.time() - t0) / 60, 1), 'resumo': '%d etapas, %d com falha' % (len(E), len(falhas))}
    s = selo.grava('app', res)
    res['selo'] = bool(s); res['data'] = time.strftime('%Y-%m-%d %H:%M')
    aovivo.selo('app', com, res)   # a Sala do Teste vê o fim da rodada (selo dado ou não)
    RD.grava(res)   # o resultado final no lugar do parcial
    print('\n' + ('SELO DADO: %s · %d telas abertas agora, e as outras já tinham batido com este código' % (s['commit'][:9], len(apr)) if s else 'SEM SELO: %s' % ('a rápida não dá selo' if not completa else '%d etapa(s) com falha%s' % (len(falhas), '; por bater: ' + ', '.join(por_bater) if por_bater else ''))))
    return res
if __name__ == '__main__':
    _ped = sys.argv[sys.argv.index('--pedido') + 1] if '--pedido' in sys.argv else None   # o item da Fila (a linha "Telas: …")
    if '--telas' in sys.argv: _ped = [x.strip() for x in sys.argv[sys.argv.index('--telas') + 1].split(',') if x.strip()]
    res = roda(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'rapida', pedido=_ped)
    print('STATUS:', *anota.anota(res))   # o resultado entra sozinho na Fila do docs/STATUS.md (motor/anota.py)
