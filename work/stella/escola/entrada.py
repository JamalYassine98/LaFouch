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
# de 16 a 19 em 21.) Hoje só a REGRA passa por aqui (é o que a folha tem); a FRASE entra na parte seguinte.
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


def ensaio(linhas, pensa=None):
    """1 · uma cópia da memória (as lições, as fichas e os casos vividos) + as linhas da folha ENTRADAS nela (estudo.entra, o mesmo caminho
    de entrar de verdade). → (a pasta da cópia, {id do item: o que o entra devolveu})"""
    raiz = tempfile.mkdtemp(prefix='escola_ensaio_'); p = os.path.join(raiz, 'aprendizado'); os.makedirs(p)
    copia = lambda arq, L: open(arq, 'w', encoding='utf-8').writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in L)
    for nome in ('licoes.jsonl', 'assuntos.jsonl'): copia(os.path.join(p, nome), aprende._le(nome))
    copia(os.path.join(p, 'estudo.jsonl'), estudo.le())
    C = aprende._conversa(); os.makedirs(os.path.join(raiz, 'memoria'))
    for robo in casa.CORPOS: copia(os.path.join(raiz, 'memoria', robo + '.jsonl'), C._todas(robo))   # os casos vividos (os exemplos que o motor lê)
    with na(p): R = {it['id']: estudo.entra(it, pensa, estado=estado_de(it)) for it in linhas}
    return p, R


def areas_de(item): return [item['area']] + list(item['novo'].get('toca') or [])
def banco(area):
    import prova_raciocinio; return prova_raciocinio.casos(area)
def estado_de(item): return 'provada' if any(banco(a) for a in areas_de(item)) else 'pendente'   # a área sem prova: o dono olha (como sempre)
def escolhidas(area, caso): return tuple(l['texto'] for l in aprende._escolhe(area, caso['msg'])[0])
def marca(textos): return '%08x' % zlib.crc32('\n'.join(textos).encode('utf-8'))


def responde(area, caso):
    """o caso respondido pelo cérebro DE VERDADE, com a memória que estiver valendo → (acertou?, o que disse)"""
    import prova_raciocinio as P
    texto, acao, _ = P.responde(caso)
    return not P.julga(caso, texto, acao), texto or ''


def guardado():
    """{(área, caso): a última resposta guardada {ok, com (a marca das escolhidas), disse}}"""
    return {(x.get('robo'), x.get('caso')): x for x in placar.linhas('entrada')}


def prova(linhas, pensa=None, responde=responde, log=print):
    """2–4 · → {'entram': [itens], 'voltam': {id: [o que ela errou]}, 'ficam': {id: por quê}, 'ensaio': {id: o entra}, 'tocados', 'perguntas'}"""
    B = {a: banco(a) for a in sorted({a for it in linhas for a in areas_de(it)})}
    antes = {(a, c['id']): escolhidas(a, c) for a in B for c in B[a]}
    pasta, R = ensaio(linhas, pensa)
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


def entrada(pensa=None, responde=responde, log=print, so_ver=False):
    """A FOLHA LIDA PELO PROFESSOR → a prova → A MEMÓRIA. Passou: entra (pelo mesmo estudo.entra do ensaio) e sai da folha. Não passou:
    fica na folha, com o que ela errou, esperando o professor de novo. so_ver = só conta, não grava nada."""
    linhas = [x for x in estudo.folha(lidas=True) if x['novo'].get('tipo') == 'regra']
    if not linhas: return {'linhas': 0}
    visto = {}
    def lembra(t):   # o que o motor disse no ensaio (juntar com a parecida) é o que entra de verdade: não se pergunta de novo
        if t not in visto: visto[t] = (pensa or _pensa_estudo)(t)
        return visto[t]
    r = prova(linhas, lembra, responde, log)
    resumo = {'linhas': len(linhas), 'entram': len(r['entram']), 'voltam': len(r['voltam']), 'ficam': len(r['ficam']), 'tocados': r['tocados'], 'perguntas': r['perguntas']}
    if so_ver: return resumo
    fim = {}
    for it in r['entram']:
        e = estudo.entra(it, lembra, estado=estado_de(it)); fim[it['id']] = ('feito' if e['estado'] == 'feito' else 'folha', e.get('onde_parou'), None)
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


def _pensa_estudo(t):
    import escada; return escada.pensa(t, (), uso='estudo', aceita=lambda j: bool((j.get('licao') or '').strip()), prazo=90)


if __name__ == '__main__':
    print(json.dumps(entrada(so_ver='--so-ver' in sys.argv), ensure_ascii=False))
