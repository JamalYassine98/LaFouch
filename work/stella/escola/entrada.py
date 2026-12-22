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
# de 16 a 19 em 21.) Passam por aqui a REGRA e, desde 21/12, a AULA (o material escolar: prova_aula); a FRASE entra na parte seguinte.
# Roda no PC (precisa do cérebro de verdade):  python3 entrada.py [--so-ver]      Prova: work/stella/provas/prova_entrada.py
import os, json, time, zlib, shutil, tempfile, contextlib
sys.path[:0] = [casa.memoria(), casa.escola(), casa.provas(), casa.base()]
import aprende, estudo, placar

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
    for robo in casa.CORPOS: copia(os.path.join(raiz, 'memoria', robo + '.jsonl'), C._todas(robo))   # os casos vividos (os exemplos que o motor lê)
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


def _fala(q): return q['frase'].split('CONVERSA:\n')[-1].split('\n\n')[0].split('\n')[-1][:160]   # a última fala da pergunta: o que se conta a quem lê


def prova_aula(novo, faz=None, para=None, log=print):
    """4 · A PROVA DA AULA (o passo 4 do desenho do dono, para o material escolar): a escola já sabe dar e corrigir uma aula (treina.aula) — aqui ela
    responde as MESMAS perguntas (as duas provas que vêm na aula) com o livro de HOJE e com o NOVO. A prova do novo = as perguntas que o de hoje não
    tem: tem de acertar mais do que antes (ou todas). A prova de tudo = as que o de hoje já tinha: nenhuma pode piorar.
    → {'passou', 'certas', 'antes', 'total', 'errou': [{'caso', 'disse'}], 'piorou': n}, ou None se mandaram parar. faz = a prova troca."""
    if faz is None: import treina; faz = lambda **k: treina.aula(novo['materia'], log=log, **k)
    nova = json.load(open(novo['arquivo'], encoding='utf-8')); arq = _aulas(novo['materia'])[-1]; velha = json.load(open(arq, encoding='utf-8'))
    Q = list(nova['prova']) + list(nova.get('paralela') or []); ja = {q['frase'] for k in ('prova', 'paralela') for q in velha.get(k) or []}
    R = {}
    for quem, a, nome in (('antes', velha, os.path.basename(arq)[:-5] + ' (antes).json'), ('nova', nova, novo['nome'] + '.json')):
        r = faz(dada={'aula': a, 'arquivo': nome, 'prova': Q, 'para': para, 'conta': {'nome': novo.get('titulo') or nome[:-5].replace('-', ' '), 'rodada': 1 if quem == 'antes' else 2, 'antes': R.get('antes')}})
        if r is None: return None
        R[quem] = [all(l['certo'].values()) for l in r['linhas']]; linhas = r['linhas']
    novas = [i for i, q in enumerate(Q) if q['frase'] not in ja]; n0, n1 = (sum(R[k][i] for i in novas) for k in ('antes', 'nova'))
    piorou = [i for i, q in enumerate(Q) if q['frase'] in ja and R['antes'][i] and not R['nova'][i]]
    disse = lambda l: ' · '.join('%s: %s' % (k, (l.get('resposta') or {}).get(k) or 'nenhuma') for k in l['gabarito'])
    return {'passou': not piorou and (n1 > n0 or n1 == len(novas)), 'certas': sum(R['nova']), 'antes': sum(R['antes']), 'total': len(Q), 'piorou': len(piorou),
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
        pasta = os.path.join(d, *rel.split('/')); tem = sorted(x for x in os.listdir(pasta) if x.endswith('.json'))
        igual = next((x for x in tem if x[3:-5] == novo['nome']), None)
        nome = igual or '%02d-%s.json' % (int(tem[-1][:2]) + 1, novo['nome'])
        if igual and open(os.path.join(pasta, nome), encoding='utf-8').read() == nova: return nome[:-5]
        open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='\n').write(nova)
        r = subprocess.run([sys.executable, 'tools/envia.py', 'A ESCOLA: a aula "%s" passou na prova e entrou em %s (material da Stella, aprovado pelo dono)' % (novo['titulo'], novo['materia']), rel + '/' + nome], cwd=d, capture_output=True, text=True)
        if r.returncode: raise RuntimeError((r.stderr or r.stdout).strip()[:300])
        return nome[:-5]
    finally: shutil.rmtree(d, ignore_errors=True)


def entrada(responde=responde, log=print, so_ver=False, faz=None, para=None):
    """A FOLHA LIDA PELO PROFESSOR → a prova → A MEMÓRIA. Passou: entra (pelo mesmo estudo.entra do ensaio) e sai da folha. Não passou:
    fica na folha, com o que ela errou, esperando o professor de novo. so_ver = só conta, não grava nada."""
    linhas = [x for x in estudo.folha(lidas=True) if x['novo'].get('tipo') == 'regra']
    aulas = [x for x in estudo.folha(lidas=True) if x['novo'].get('tipo') == 'aula']
    if not linhas and not aulas: return {'linhas': 0}
    if aulas and not so_ver:
        r = {'aulas': [_entra_aula(it, faz, para, log) for it in aulas]}
        return dict(entrada(responde, log), **r) if linhas and None not in r['aulas'] else r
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
    return resumo


if __name__ == '__main__':
    print(json.dumps(entrada(so_ver='--so-ver' in sys.argv), ensure_ascii=False))
