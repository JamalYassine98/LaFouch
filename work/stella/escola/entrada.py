import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A ENTRADA DA ESCOLA — o que espera na FOLHA passa por aqui ANTES de entrar na memória (dono 19/12: "ONDE TEM ENTRADA: em vez de ele pôr
# diretamente na memória → ele passa pela escola → ela pega aulas e estuda; se ela passar entra na memória e esvazia a folha… A ESCOLA É
# UMA SÓ" · "se a memória dela ficar gigantesca, ela demoraria uma eternidade… mais eficiência"). Desenho: work/esbocos/colheita-fila-de-entrada.
#   1 · O ENSAIO: uma CÓPIA da memória (só nesta máquina, nunca a nuvem) com as linhas da folha entradas — a de verdade não é tocada.
#   2 · A PROVA DO NOVO = SÓ O QUE O NOVO TOCA: uma REGRA só muda a resposta de um caso se ela passa a ir no que o motor lê para aquele
#       caso (aprende._escolhe: as lições escolhidas para a pergunta). Compara-se, caso a caso do banco da área, as escolhidas ANTES × no
#       ENSAIO — conta de graça, sem motor. Só o caso em que mudaram é perguntado.
#   3 · O "ANTES" NÃO SE PAGA DUAS VEZES: a resposta de cada caso fica guardada (o placar da escola, as linhas de 'entrada') com a MARCA
#       das lições escolhidas; a mesma marca de novo = já se sabe.
#   4 · CONTRA A SORTE DO MOTOR: o caso que mudou de certo para errado é perguntado mais 2 vezes (2 de 3 decide). Confirmado, a regra que
#       passou a ir naquele caso VOLTA AO PROFESSOR com o que ela errou; as outras entram.
# (Até 19/12: cada lição rodava a prova inteira da área antes e depois — 2 × 21 conversas pelo plano — e a nota somada balançava sozinha
# de 16 a 19 em 21.) Passam por aqui a REGRA, desde 21/12 a AULA (o material escolar: prova_aula) e, desde 24/12, a FRASE (a situação de
# conversa: prova_frases — a caixa "para frase" do desenho, que faltava).
# Roda no PC (precisa do cérebro de verdade):  python3 entrada.py [--so-ver]      Prova: work/stella/provas/prova_entrada.py
import os, json, time, zlib, shutil, tempfile, contextlib
sys.path[:0] = [casa.memoria(), casa.escola(), casa.provas(), casa.base()]
import aprende, estudo, placar

DOMINA = 0.9   # a aula de um conceito novo entra com esta parte das perguntas certas
REPETE = 2   # o caso que mudou de certo para errado: mais estas perguntas (com a 1ª, 2 de 3 decide)


@contextlib.contextmanager
def na(pasta):
    """a memória que VALE enquanto dura: a de ensaio (pasta) — e, ao sair, a de antes. Os casos vividos (conversa) moram ao lado dela."""
    antes = aprende.PASTA, estudo.PASTA; aprende.PASTA = estudo.PASTA = pasta   # a fila do estudo mora na mesma pasta (a dúvida que nasce no ensaio fica nele)
    try: yield
    finally:
        aprende.PASTA, estudo.PASTA = antes; antes = antes[0]
        aprende._conversa().PASTA = os.path.join(os.path.dirname(antes), 'memoria') if antes else None


def ensaio(linhas):
    """1 · uma cópia da memória (as lições, as fichas e os casos vividos) + as linhas da folha ENTRADAS nela (estudo.entra, o mesmo caminho
    de entrar de verdade). → (a pasta da cópia, {id do item: o que o entra devolveu})"""
    raiz = tempfile.mkdtemp(prefix='escola_ensaio_'); p = os.path.join(raiz, 'aprendizado'); os.makedirs(p)
    copia = lambda arq, L: open(arq, 'w', encoding='utf-8').writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in L)
    for nome in ('licoes.jsonl', 'assuntos.jsonl'): copia(os.path.join(p, nome), aprende._le(nome))
    copia(os.path.join(p, 'estudo.jsonl'), estudo.le())
    C = aprende._conversa(); os.makedirs(os.path.join(raiz, 'memoria'))
    for robo in casa.ensinam(): copia(os.path.join(raiz, 'memoria', robo + '.jsonl'), C._todas(robo))   # os casos vividos (os exemplos que o motor lê)
    with na(p): R = {it['id']: estudo.entra(it, estado=estado_de(it)) for it in linhas}
    return p, R


def areas_de(item): return [item['area']] + list(item['novo'].get('toca') or [])
def banco(area):
    import prova_raciocinio; return prova_raciocinio.casos(area)
def _entra_aula(it, faz, para, log):
    """a aula da folha: a prova → passou: entra (estudo.entra) e sai da folha · não passou: fica na folha com o que errou, para quem a escreveu corrigir"""
    p = prova_aula(it['novo'], faz, para, log)
    if p is None: return None
    if p['passou']:
        try: p['onde'] = estudo.entra(it)['onde_parou']
        except Exception as e: p['onde'] = 'passou na prova, mas não consegui pôr na escola (%s): tento de novo no próximo estudo' % str(e)[:160]; p['preso'] = True
    def muda(F):
        for x in F:
            if x.get('id') != it['id'] or x.get('estado') != 'folha': continue
            x['quando'] = time.time()
            if p.get('preso'): x['onde_parou'] = p['onde']
            elif p['passou']: x['estado'], x['onde_parou'] = 'feito', p['onde']; x.pop('novo', None)
            else: x['onde_parou'] = 'a escola: %d de %d (antes %d)' % (p['certas'], p['total'], p['antes']); x['novo'] = dict({k: v for k, v in x['novo'].items() if k != 'lido'}, errou=p['errou'])
        return F
    estudo.muda(muda); log('a aula "%s": %s' % (it['pergunta'], json.dumps(p, ensure_ascii=False))); return dict(p, titulo=it['pergunta'])


def estado_de(item): return 'provada' if any(banco(a) for a in areas_de(item)) else 'pendente'   # a área sem prova: o dono olha (como sempre)
def escolhidas(area, caso): return tuple(l['texto'] for l in aprende._escolhe(area, caso['msg'], quem='dono')[0])
def marca(textos): return '%08x' % zlib.crc32('\n'.join(textos).encode('utf-8'))


def responde(area, caso):
    """o caso respondido pelo cérebro DE VERDADE, com a memória que estiver valendo → (acertou?, o que disse)"""
    import prova_raciocinio as P
    texto, acao, _ = P.responde(caso)
    return not P.julga(caso, texto, acao), texto or ''


def guardado():
    """{(área, caso): a última resposta guardada {ok, com (a marca das escolhidas), disse}}"""
    return {(x.get('robo'), x.get('caso')): x for x in placar.linhas('entrada')}


def prova(linhas, responde=responde, log=print):
    """2–4 · → {'entram': [itens], 'voltam': {id: [o que ela errou]}, 'ficam': {id: por quê}, 'ensaio': {id: o entra}, 'tocados', 'perguntas'}"""
    B = {a: banco(a) for a in sorted({a for it in linhas for a in areas_de(it)})}
    antes = {(a, c['id']): escolhidas(a, c) for a in B for c in B[a]}
    pasta, R = ensaio(linhas)
    try:
        with na(pasta): depois = {(a, c['id']): escolhidas(a, c) for a in B for c in B[a]}
        tocados = [k for k in antes if antes[k] != depois[k]]
        G = guardado(); n = 0; voltam = {}; novas = {}
        em = time.strftime('%Y-%m-%dT%H:%M:%S')
        linha = lambda c, T, ok, disse: {'em': em, 'caso': c['id'], 'habilidade': c.get('erro', '?'), 'ok': bool(ok), 'com': marca(T), 'disse': (disse or '')[:200]}
        for a, cid in tocados:
            c = next(x for x in B[a] if x['id'] == cid); g = G.get((a, cid))
            if g and g.get('com') == marca(antes[a, cid]): era = bool(g.get('ok'))            # 3 · o "antes" já pago
            else: era, d0 = responde(a, c); n += 1; novas.setdefault(a, []).append(linha(c, antes[a, cid], era, d0))
            with na(pasta):
                ok, disse = responde(a, c); n += 1
                if era and not ok:                                                             # 4 · contra a sorte: 2 de 3
                    mais = [responde(a, c)[0] for _ in range(REPETE)]; n += REPETE; ok = sum(mais) > REPETE / 2
            if era and not ok:
                novos = set(depois[a, cid]) - set(antes[a, cid])
                culpados = [it for it in linhas if R[it['id']].get('licao') in novos] or [it for it in linhas if a in areas_de(it)]
                for it in culpados: voltam.setdefault(it['id'], []).append({'caso': cid, 'disse': disse[:200]})
                log('PIOROU %s/%s (2 de 3): %s — disse: "%s"' % (a, cid, ', '.join(it['id'] for it in culpados), disse[:120]))
            else:
                novas.setdefault(a, []).append(linha(c, depois[a, cid], ok, disse))
                log('%s %s/%s' % ('ok    ' if ok else 'errado (já errava)', a, cid))
        for a, N in novas.items(): placar.anota('entrada', a, *N)
        ficam = {i: r.get('onde_parou') for i, r in R.items() if r['estado'] != 'feito'}        # bate com a do dono · não juntou: não entra agora
        entram = [it for it in linhas if it['id'] not in voltam and it['id'] not in ficam]
        return {'entram': entram, 'voltam': voltam, 'ficam': ficam, 'ensaio': R, 'tocados': len(tocados), 'perguntas': n}
    finally: shutil.rmtree(os.path.dirname(pasta), ignore_errors=True)


GUARDADOS = 3    # de cada situação nova, estes jeitos ficam FORA do ensaio: são as perguntas da prova dela (frases que ela não viu)
VIZINHAS = 2     # de cada situação nova, as fichas de hoje mais perto dela: uma pergunta de cada uma, para ver se a nova não rouba a frase da velha


def _le_a_mesa(frase, fichas, robo, quem):
    """o Intelecto lê a frase com estas fichas na mesa, como na conversa (aprende._do_intelecto) → a ficha que ele escolheu, ou None (nenhuma, ou dúvida)"""
    import bibliotecaria; from intelecto import maior
    from fonte import ferramentas; i = maior.gaveta(frase, [aprende.candidata(f) for f in fichas], quem_responde=bibliotecaria.quem_responde(robo), teto=maior.DO_CATALOGO, faz=ferramentas.saidas(robo) if quem == 'dono' else (), quem=quem)   # (cliente não tem ferramentas: só a situação dele)
    if i is None: raise RuntimeError('o Intelecto não leu (%s)' % maior.ultima())
    return None if i is False else fichas[i]


def prova_frases(linhas, le=_le_a_mesa, para=None, log=print):
    """A PROVA DA FRASE (o desenho do dono, 19/12; feita 24/12): uma situação de conversa só entra se ela a RECONHECE. O ensaio aqui é o ÍNDICE da
    bibliotecária com as situações novas dentro (só nesta conta: nem a memória nem o índice de verdade são tocados).
      · A PROVA DO NOVO: GUARDADOS jeitos de cada uma ficam fora do ensaio; cada um é lido com a mesa que a conversa montaria, em ordem
        sorteada — ela tem de escolher a situação nova na maioria. Quem lê é o dono da situação: a da própria Stella, ela (até 26/12 era o Argus, que não a vê: nenhuma das 112 passou).
      · A PROVA DE TUDO = só o que o novo toca: as VIZINHAS fichas de hoje mais perto de cada nova. Se a nova foi à mesa de uma frase da velha
        que ela acertava, e agora ela escolhe a nova, a nova VOLTA à folha com a frase que roubou.
    → {'entram': [os itens no lugar deles], 'voltam': {id: [{'caso', 'disse'}]}, 'perguntas': n}, ou None se mandaram parar. le = a prova troca."""
    import random, numpy as np, bibliotecaria as B
    L = B.ligado()
    if not L: raise RuntimeError('sem a bibliotecária nesta máquina: a frase espera')
    M = aprende._mapa_fichas(); chave = aprende._chave; novas = {}; n = 0
    for it in linhas:
        x = B.guarda_frase(dict({k: v for k, v in it.items() if k != 'novo'}, colhido=it['novo']['colhido']), it['novo'].get('guarda'))
        J = [j for j in map(aprende._jeito, x['colhido'].get('jeitos') or []) if j]; bons = [j for j in J if len(j.split()) >= 3]
        prova_ = bons[::max(1, len(bons) // GUARDADOS)][:GUARDADOS]; nome = aprende._nome_colhido(x); velha = M['chave'].get(chave(nome))
        f = {'assunto': nome, 'oficio': x['area'], 'nomes': sorted({*(velha or {}).get('nomes', ()), *(j for j in J if j not in prova_)}), **{c: x[c] for c in aprende.DA_COLHEITA if x.get(c)}}
        novas[it['id']] = {'item': it, 'ficha': f, 'prova': prova_, 'robo': casa.quem_le(x['area']), 'quem': 'cliente' if x.get('para') == 'cliente' else 'dono', 'errou': [], 'certas': 0}
    lidas = {}   # língua → (o índice de hoje, o do ensaio, as novas nele)
    for lg in {v['ficha'].get('lingua') or 'pt' for v in novas.values()}:
        do_lg = [v for v in novas.values() if (v['ficha'].get('lingua') or 'pt') == lg]; H = L['gavetas'][lg]
        N = B.gavetas(L['m'], {v['ficha']['assunto']: ({'oficio': v['ficha']['oficio'], 'para': v['ficha'].get('para') or '', 'situacao': str(v['ficha'].get('situacao') or '').replace('-', ' '), 'assunto': v['ficha'].get('em_palavras'),
                                                        'respostas': (v['item']['novo']['colhido'].get('respostas') or [])[:2]}, v['ficha']['nomes']) for v in do_lg})
        fica = ~np.isin(H['nomes'], N['nomes'])
        lidas[lg] = H, {k: np.concatenate([H[k][fica], np.asarray(N[k], dtype=H[k].dtype if H[k].dtype.kind == 'f' else None)]) for k in ('nomes', 'oficio', 'para', 'centro', 'contexto')}, N
    ensaio_ = dict(M['chave'], **{chave(v['ficha']['assunto']): v['ficha'] for v in novas.values()}); sorteia = random.Random(24)
    def de_todos(f, C): return aprende._gemea(f, casa.TODOS, {'chave': C}) or f   # a situação que ele diz do jeito dele (aprende.a_dele): na mesa vai a de todos, e reconhecê-la é acertar
    def mesa(frase, V, C, robo, quem, trabalho):
        from intelecto import maior
        s = B.notas(V, L['m'].encode([B.cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0], robo, quem)
        F = [C.get(chave(str(V['nomes'][i]))) for i in np.argsort(-s)[:2 * maior.DO_CATALOGO] if s[i] > -9]
        F = [f for f in F if f and (trabalho or aprende._le_o_maior(f)) and aprende._de_quem(f, robo) and aprende._para(f, quem) and (f['oficio'] == casa.TODOS or de_todos(f, C) is f)][:maior.DO_CATALOGO]
        sorteia.shuffle(F); return F
    vistas = {}
    for v in novas.values():
        f = v['ficha']; lg = f.get('lingua') or 'pt'; H, V, N = lidas[lg]; trab = not aprende._le_o_maior(f)
        for j in v['prova']:
            if para and para(): return None
            g = le(j, mesa(j, V, ensaio_, v['robo'], v['quem'], trab), v['robo'], v['quem']); n += 1
            if g is de_todos(f, ensaio_): v['certas'] += 1
            else: v['errou'].append({'caso': j, 'disse': g['assunto'] if g else 'nenhuma'})
        c = N['centro'][list(N['nomes']).index(f['assunto'])]; k = 0
        for i in np.argsort(-(H['centro'] @ c)):
            if k >= VIZINHAS: break
            w = M['chave'].get(chave(str(H['nomes'][i])))
            if not w or w['assunto'] == f['assunto'] or w['assunto'] in vistas or not (aprende._de_quem(w, v['robo']) and aprende._para(w, v['quem'])) or (not trab and not aprende._le_o_maior(w)): continue
            k += 1; vistas[w['assunto']] = 1; j = next((a for a in sorted(w.get('nomes') or [], key=len, reverse=True) if len(a.split()) >= 3), None)
            if not j: continue
            D = mesa(j, V, ensaio_, v['robo'], v['quem'], trab)
            if not any(d is y['ficha'] for d in D for y in novas.values()): continue   # nenhuma nova foi à mesa desta frase: nada mudou para ela
            if para and para(): return None
            g = le(j, D, v['robo'], v['quem']); n += 1
            ladra = next((y for y in novas.values() if g is y['ficha']), None)
            if ladra is None: continue
            antes = le(j, mesa(j, H, M['chave'], v['robo'], v['quem'], trab), v['robo'], v['quem']); n += 1
            if antes and antes['assunto'] == w['assunto']: ladra['roubou'] = True; ladra['errou'].append({'caso': j, 'disse': 'era de "%s" e ela escolheu a nova' % w['assunto']})
    R = {'entram': [], 'voltam': {}, 'perguntas': n, 'certas': sum(v['certas'] for v in novas.values()), 'de': sum(len(v['prova']) for v in novas.values())}
    for i, v in novas.items():
        if v['prova'] and 2 * v['certas'] > len(v['prova']) and not v.get('roubou'): R['entram'].append(v['item'])
        else: R['voltam'][i] = v['errou'] or [{'caso': 'a prova', 'disse': 'nenhum jeito de 3 palavras para perguntar'}]
    log('a prova das frases: %d de %d perguntas certas · %d situações passaram · %d voltam · %d leituras' % (R['certas'], R['de'], len(R['entram']), len(R['voltam']), n)); return R


LEVA = 40   # as situações são provadas e entram de tantas em tantas: parar no meio (ou o PC cair) não perde o que já passou


def _entram_frases(linhas, le, para, log):
    """as situações da folha, de LEVA em LEVA: a prova → as que passaram entram JUNTAS na memória (estudo.entra_frases: uma gravação só) e saem da
    folha; as outras ficam com o que ela errou → a conta de todas, ou None se mandaram parar no meio (o que já entrou fica)"""
    from intelecto import maior
    T = {'linhas': len(linhas), 'entram': 0, 'voltam': 0, 'certas': 0, 'de': 0, 'perguntas': 0, 'fichas': 0, 'licoes': 0}
    with maior.ligado(log) if le is _le_a_mesa else contextlib.nullcontext():
        for a in range(0, len(linhas), LEVA):
            with __import__('aula_ao_vivo').a_vez(para, log) if le is _le_a_mesa else contextlib.nullcontext(True) as minha: p = prova_frases(linhas[a:a + LEVA], le, para, log) if minha else None
            if p is None: return None
            r = estudo.entra_frases(p['entram']) if p['entram'] else {}
            passou = {x['id'] for x in p['entram']}
            def muda(F):
                for x in F:
                    if x.get('estado') != 'folha': continue
                    if x.get('id') in passou: x['estado'], x['onde_parou'], x['quando'] = 'feito', 'na memória: passou na prova da frase', time.time(); x.pop('novo', None)
                    elif x.get('id') in p['voltam']: E = p['voltam'][x['id']]; x['onde_parou'] = 'a escola: não reconheceu — %s' % E[0]['disse'][:120]; x['quando'] = time.time(); x['novo'] = dict({k: v for k, v in x['novo'].items() if k != 'lido'}, errou=E)
                return F
            estudo.muda(muda)
            for k, v in (('entram', len(passou)), ('voltam', len(p['voltam'])), ('certas', p['certas']), ('de', p['de']), ('perguntas', p['perguntas']), ('fichas', r.get('fichas') or 0), ('licoes', r.get('licoes') or 0)): T[k] += v
            log('até aqui: %d de %d provadas · %d na memória' % (min(a + LEVA, len(linhas)), len(linhas), T['entram']))
    return T


def _fala(q): return q['frase'].split('CONVERSA:\n')[-1].split('\n\n')[0].split('\n')[-1][:160]   # a última fala da pergunta: o que se conta a quem lê


def prova_aula(novo, faz=None, para=None, log=print):
    """4 · A PROVA DA AULA (o passo 4 do desenho do dono, para o material escolar): a escola já sabe dar e corrigir uma aula (treina.aula) — aqui ela
    responde as MESMAS perguntas (as duas provas que vêm na aula) com o livro de HOJE e com o NOVO. A prova do novo = as perguntas que o de hoje não
    tem: tem de acertar mais do que antes (ou todas). A prova de tudo = as que o de hoje já tinha: nenhuma pode piorar.
    CONCEITO NOVO (24/12: o formulário pede o que a aula de hoje não pede, ou a matéria ainda não tem aula): o "antes" é ela respondendo às mesmas
    perguntas SEM O LIVRO — o que já sabia. A nota tem de ser DOMINA (90%) nas perguntas todas, e o livro não pode piorar o que ela já sabia.
    → {'passou', 'certas', 'antes', 'total', 'errou': [{'caso', 'disse'}], 'piorou': n}, ou None se mandaram parar. faz = a prova troca."""
    if faz is None: import treina; faz = lambda **k: treina.aula(novo['materia'], log=log, **k)
    nova = json.load(open(novo['arquivo'], encoding='utf-8')); A = _aulas(novo['materia']); arq = A[-1] if A else ''; velha = json.load(open(arq, encoding='utf-8')) if A else {'formulario': {}}
    conceito = set(nova['formulario'].get('properties') or {}) != set(velha['formulario'].get('properties') or {})
    Q = list(nova['prova']) + list(nova.get('paralela') or []); ja = {q['frase'] for k in ('prova', 'paralela') for q in velha.get(k) or []}
    R = {}
    for quem, a, nome in (('antes', velha, os.path.basename(arq)[:-5] + ' (antes).json'), ('nova', nova, novo['nome'] + '.json')):
        if quem == 'antes' and conceito: a, nome = dict(nova, livro='', respondido=[]), novo['nome'] + ' (sem o livro).json'
        r = faz(dada={'aula': a, 'arquivo': nome, 'prova': Q, 'para': para, 'conta': {'nome': novo.get('titulo') or nome[:-5].replace('-', ' '), 'rodada': 1 if quem == 'antes' else 2, 'antes': R.get('antes')}})
        if r is None: return None
        R[quem] = [all(l['certo'].values()) for l in r['linhas']]; linhas = r['linhas']
    novas = [i for i, q in enumerate(Q) if q['frase'] not in ja]; n0, n1 = (sum(R[k][i] for i in novas) for k in ('antes', 'nova'))
    piorou = [i for i, q in enumerate(Q) if q['frase'] in ja and R['antes'][i] and not R['nova'][i]]
    if conceito: piorou = []
    disse = lambda l: ' · '.join('%s: %s' % (k, (l.get('resposta') or {}).get(k) or 'nenhuma') for k in l['gabarito'])
    return {'passou': sum(R['nova']) >= max(DOMINA * len(Q), sum(R['antes'])) if conceito else not piorou and (n1 > n0 or n1 == len(novas)), 'certas': sum(R['nova']), 'antes': sum(R['antes']), 'total': len(Q), 'piorou': len(piorou),
            'errou': [{'caso': _fala(q), 'disse': disse(linhas[i])} for i, q in enumerate(Q) if not R['nova'][i]]}


def _aulas(materia):
    import glob
    return sorted(glob.glob(casa.escola('intelecto', 'base', materia, '*.json')))


def guarda_aula(novo):
    """5 · PASSOU: a aula entra na pasta da matéria, no projeto — pelo único jeito de enviar (tools/envia.py), numa cópia à parte só com o que ele
    precisa: a pasta do PC não é tocada (ela se atualiza sozinha pelo GitHub). O número é o seguinte da matéria. Já está lá = nada a enviar."""
    import subprocess
    nova = open(novo['arquivo'], encoding='utf-8').read(); d = tempfile.mkdtemp(prefix='escola_aula_')
    def g(*a, onde=d):
        r = subprocess.run(['git', '-C', onde] + list(a), capture_output=True, text=True)
        if r.returncode: raise RuntimeError('git %s: %s' % (a[0], (r.stderr or r.stdout).strip()[:200]))
        return r.stdout.strip()
    try:
        g('clone', '-q', '--depth', '20', '--branch', 'main', '--filter=blob:none', '--sparse', g('remote', 'get-url', 'origin', onde=casa.raiz()), d)
        rel = os.path.relpath(casa.escola('intelecto', 'base', novo['materia']), casa.raiz()).replace(os.sep, '/')
        g('sparse-checkout', 'set', 'tools', rel); g('config', 'user.name', 'Argus PC'); g('config', 'user.email', 'argus-pc@lafouch')
        pasta = os.path.join(d, *rel.split('/')); nasce = not os.path.isdir(pasta); os.makedirs(pasta, exist_ok=True)   # a matéria nova nasce com a primeira aula (e o MATERIA.txt que veio com ela)
        if nasce: open(os.path.join(pasta, 'MATERIA.txt'), 'w', encoding='utf-8', newline='\n').write(__import__('aula_ao_vivo').diz_a_materia(novo['materia'], novo['arquivo']))
        tem = sorted(x for x in os.listdir(pasta) if x.endswith('.json'))
        igual = next((x for x in tem if x[3:-5] == novo['nome']), None)
        nome = igual or '%02d-%s.json' % (int(tem[-1][:2]) + 1 if tem else 1, novo['nome'])
        if igual and open(os.path.join(pasta, nome), encoding='utf-8').read() == nova: return nome[:-5]
        open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='\n').write(nova)
        r = subprocess.run([sys.executable, 'tools/envia.py', 'A ESCOLA: a aula "%s" passou na prova e entrou em %s (material da Stella, aprovado pelo dono)' % (novo['titulo'], novo['materia']), rel + '/' + nome] + ([rel + '/MATERIA.txt'] if nasce else []), cwd=d, capture_output=True, text=True)
        if r.returncode: raise RuntimeError((r.stderr or r.stdout).strip()[:300])
        return nome[:-5]
    finally: shutil.rmtree(d, ignore_errors=True)


def entrada(responde=responde, log=print, so_ver=False, faz=None, para=None, le=_le_a_mesa, so=None):
    """A FOLHA LIDA PELO PROFESSOR → a prova → A MEMÓRIA. Passou: entra (pelo mesmo estudo.entra do ensaio) e sai da folha. Não passou:
    fica na folha, com o que ela errou, esperando o professor de novo. so_ver = só conta, não grava nada.
    so = só as linhas com estes ids (a volta de agora do professor)."""
    linhas, aulas, frases = ([x for x in estudo.folha(lidas=True) if x['novo'].get('tipo') == t and (so is None or x['id'] in so)] for t in ('regra', 'aula', 'frase'))
    F = {}   # as AULAS primeiro (24/12): são poucas, e as conversas levam horas; depois as frases e, por fim, as regras. None em alguma = mandaram parar ali
    if aulas and not so_ver:
        F['aulas'] = [_entra_aula(it, faz, para, log) for it in aulas]
        if None in F['aulas']: return F
    if frases and not so_ver:
        F['frases'] = _entram_frases(frases, le, para, log)
        if F['frases'] is None: return F
    if not linhas: return dict({'linhas': 0}, **F)
    r = prova(linhas, responde, log)   # (até 19/12 passava por aqui o motor que juntava a regra nova com a parecida: quem guarda agora é a bibliotecária, sem motor)
    resumo = {'linhas': len(linhas), 'entram': len(r['entram']), 'voltam': len(r['voltam']), 'ficam': len(r['ficam']), 'tocados': r['tocados'], 'perguntas': r['perguntas']}
    if so_ver: return resumo
    fim = {}
    for it in r['entram']:
        e = estudo.entra(it, estado=estado_de(it)); fim[it['id']] = ({'pulou': 'folha'}.get(e['estado'], e['estado']), e.get('onde_parou'), None)   # feito · recusada (a memória já diz isso) · dono — ou volta ao professor (a bibliotecária precisa da leitura dele)
    for i, errou in r['voltam'].items(): fim[i] = ('folha', 'a escola: piorou em %s' % ', '.join(x['caso'] for x in errou), errou)
    for i, porque in r['ficam'].items(): fim[i] = ('dono' if 'dono' in (porque or '') else 'folha', porque, None)
    def muda(F):
        for x in F:
            if x.get('id') not in fim or x.get('estado') != 'folha': continue
            estado, onde, errou = fim[x['id']]; x['estado'], x['onde_parou'], x['quando'] = estado, onde, time.time()
            if estado == 'folha': x['novo'] = dict({k: v for k, v in x['novo'].items() if k != 'lido'}, **({'errou': errou} if errou else {}))   # volta ao professor
            else: x.pop('novo', None)                                                           # entrou (ou é do dono): a linha sai da folha
        return F
    estudo.muda(muda)
    return dict(resumo, **F)


def sem_o_livro(pasta, faz=None, log=print, livro=False):
    """O QUE ELA JÁ SABIA (24/12): as perguntas de cada aula de <pasta>/<matéria>/<nome>.json respondidas SEM o livro — para comparar com a nota da
    aula. livro=True: com o livro de cada uma (comparar duas versões da mesma aula). Só mede: não grava nada na memória nem na escola. → {matéria/aula: 'certas/total'}"""
    import glob
    if faz is None: import treina; faz = lambda m, **k: treina.aula(m, log=lambda t: None, **k)
    R = {}
    for p in sorted(glob.glob(os.path.join(pasta, '*', '*.json'))):
        m, nome = os.path.basename(os.path.dirname(p)), os.path.basename(p)[:-5]; a = json.load(open(p, encoding='utf-8')); Q = list(a['prova']) + list(a.get('paralela') or [])
        r = faz(m, dada={'aula': a if livro else dict(a, livro='', respondido=[]), 'arquivo': nome + (' (antes)' if livro else ' (sem o livro)') + '.json', 'prova': Q, 'para': None, 'conta': {'nome': a['aula'] + ('' if livro else ' (sem o livro)'), 'rodada': 1}})
        R[m + '/' + nome] = '%d/%d em %.2f s cada' % (sum(all(l['certo'].values()) for l in r['linhas']), len(Q), (r.get('segundos_por_frase') or {}).get('mediana') or 0); log('%s/%s: %s' % (m, nome, R[m + '/' + nome]))
    return R


def prova_ferramentas(faz=None, log=print):
    """ELA SE ADAPTA ÀS FERRAMENTAS NOVAS (dono 24/12 16:40): com a aula de hoje da leitura (a que diz o que fazer), ela responde às falas do registro de cada ferramenta da lista de hoje, às da
    Elia (supergerar.gerar_ferramentas) e às de ferramentas que ainda não existem. Quem pede é o ciclo, quando a lista muda. Fica guardado
    (ferramentas.PROVADAS) quanto ela acertou de cada uma e o que errou: ferramenta fraca = a linha dela não está clara, e é a linha que se conserta."""
    sys.path.insert(0, casa.cerebro()); import supergerar; from fonte import ferramentas
    if faz is None: import treina; faz = lambda **k: treina.aula('situacao', log=log, **k)
    m = ferramentas.marca(); arq = _aulas('situacao')[-1]; Q = supergerar.gerar_ferramentas(); N = {}; errou = []
    r = faz(dada={'aula': json.load(open(arq, encoding='utf-8')), 'arquivo': 'as-ferramentas.json', 'prova': Q, 'para': None, 'conta': {'nome': 'as ferramentas que ela tem', 'rodada': 1}})
    for l in r['linhas']:
        ok = all(l['certo'].values()); n = N.setdefault(l['de'], [0, 0]); n[0] += ok; n[1] += 1
        if not ok: errou.append({'de': l['de'], 'caso': _fala(l), 'certo': l['o_que_olhar'], 'disse': (l.get('resposta') or {}).get('o_que_fazer')})
    R = {'marca': m, 'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'certas': len(Q) - len(errou), 'de': len(Q), 'notas': N, 'errou': errou}
    json.dump(R, open(os.path.join(casa.pc_central(), ferramentas.PROVADAS), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return R


if __name__ == '__main__':
    if sys.argv[1:] == ['ferramentas']: print(json.dumps(prova_ferramentas(), ensure_ascii=False)); sys.exit()
    if sys.argv[1:2] in (['sem-o-livro'], ['compara']): print(json.dumps(sem_o_livro(os.path.join(casa.raiz(), sys.argv[2]), livro=sys.argv[1] == 'compara'), ensure_ascii=False)); sys.exit()   # compara = as versões de uma aula, cada uma com o seu livro
    print(json.dumps(entrada(so_ver='--so-ver' in sys.argv), ensure_ascii=False))
