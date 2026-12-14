# O ENTENDER ANTIGO DO LEITOR (os Perfis, matéria 1 da escola, 12/12) — saiu em 14/12 (a parte C2, aprovada pelo dono 04:11): o leitor
# TREINADO (cerebro/leitor/entende.py: gaveta) ficou no lugar; os Perfis nunca rodaram na conversa, só na medida da escola (medir.py).
# A última medida deles (a prova justa): perfil ~30% certo; com a régua da dúvida, certo 8,7% · errado 3,9%.
# 1) a classe, de cerebro/leitor/entende.py:

class Perfis:
    """O PERFIL DE CADA SITUAÇÃO, aprendido dos jeitos dela (o BM25: o que é típico dela e raro nas outras pesa mais).
    situacoes = {nome: [jeitos]}; lingua = {nome: 'pt'|'es'} (a língua de cada situação, para ler os jeitos dela)."""
    K1, B = 1.2, 0.75
    COMUM = 1500   # situações
    EXPR_VEZES, EXPR_FORCA = 5, 2.0   # a expressão: as duas formas juntas em 5 jeitos ou mais, e juntas e^2 ≈ 7 vezes mais que o acaso (o PMI)

    def __init__(s, situacoes, linguas=None):
        s.tf, s.tam, df = {}, {}, collections.Counter()
        s.expressoes = s.aprende_expressoes(situacoes, linguas)
        for n, J in situacoes.items():
            c = collections.Counter(u for j in J for u in set(unidades(j, (linguas or {}).get(n), s.expressoes)))
            s.tf[n], s.tam[n] = c, sum(c.values()); df.update(c.keys())
        N = len(situacoes) or 1; s.media = sum(s.tam.values()) / N or 1
        s.idf = {u: math.log(1 + (N - d + .5) / (d + .5)) for u, d in df.items()}
        s.por = collections.defaultdict(list)
        for n, c in s.tf.items():
            for u in c: s.por[u].append(n)

    def aprende_expressoes(s, situacoes, linguas=None):
        """a matéria 2: os pares de formas vizinhas que andam juntos nos jeitos mais do que o acaso explica"""
        um, dois = collections.Counter(), collections.Counter()
        for n, J in situacoes.items():
            for j in J:
                F = [u[2:] for u in unidades(j, (linguas or {}).get(n)) if u.startswith('f:')]
                um.update(F); dois.update(set(zip(F, F[1:])))
        t = sum(um.values()) or 1
        return {p for p, c in dois.items() if c >= s.EXPR_VEZES and math.log(c * t / (um[p[0]] * um[p[1]])) >= s.EXPR_FORCA}

    def notas(s, frase, lg=None, entre=None):
        """[(nota, situação)] da melhor para a pior; entre = só estas situações (o filtro do robô, da língua, de para quem)"""
        Q = collections.Counter(unidades(frase, lg, s.expressoes)); N = collections.Counter()
        for u, q in Q.items():
            idf = s.idf.get(u)
            if not idf or len(s.por[u]) > s.COMUM: continue   # a unidade que está em quase toda situação não separa nada (e pesa na conta)
            for n in s.por[u]:
                if entre is not None and n not in entre: continue
                tf = s.tf[n][u]; N[n] += idf * tf * (s.K1 + 1) / (tf + s.K1 * (1 - s.B + s.B * s.tam[n] / s.media))
        return sorted(((v, n) for n, v in N.items()), reverse=True)

    def le(s, frase, lg=None, entre=None, margem=1.25, minimo=0.0):
        """→ (a situação, a nota) ou (None, o porquê da DÚVIDA): a melhor precisa ganhar da segunda por `margem` e passar de `minimo`"""
        R = s.notas(frase, lg, entre)
        if not R: return None, 'nada'
        if R[0][0] < minimo: return None, 'nota baixa'
        if len(R) > 1 and R[0][0] < margem * R[1][0]: return None, 'empate'
        return R[0][1], R[0][0]


# 2) o bloco da medida, de escola/medir.py (dentro de mede):

    # A MATÉRIA 1 (as formas e os sentidos): o PERFIL de cada situação aprendido dos 80%; a régua da DÚVIDA (a margem sobre a segunda e a
    # nota mínima) escolhida numa parte dos 80% (a validação: 1 jeito em 8), nunca nos 20% guardados — o alvo: errar no máximo 5%
    import leitor
    treino, valida = {}, []
    for x, J, _ in S:
        nome = aprende._nome_colhido({'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao')})
        tr = [j for j in J if zlib.crc32(('v' + j).encode()) % 8]; treino[nome] = (x, tr or J)
        valida += [(x, nome, j) for j in J if j not in tr]
    P = leitor.Perfis({n: J for n, (x, J) in treino.items()}, {n: x.get('lingua') for n, (x, J) in treino.items()})
    vis = {}
    def entre(x, j):
        robo = 'argus' if x['oficio'] == casa.TODOS else x['oficio']; lg = leitor.lingua(j.replace('{robo}', '')) or 'pt'
        k = (robo, lg)
        if k not in vis: vis[k] = {n for n, (y, _) in treino.items() if y['oficio'] in (robo, casa.TODOS) and y.get('lingua') == lg}
        return vis[k], lg
    def julga(lote, margem, minimo, notas):
        c = collections.Counter()
        for (x, nome, j), R in zip(lote, notas):
            if not R or R[0][0] < minimo or (len(R) > 1 and R[0][0] < margem * R[1][0]): c['nao_respondeu'] += 1
            else: c['certo' if R[0][1] == nome else 'errado'] += 1
        return c
    NV = [P.notas(j.replace('{robo}', ''), *reversed(entre(x, j)))[:2] for x, nome, j in valida]
    melhor = None
    for mg in (1.0, 1.1, 1.25, 1.5, 2.0, 3.0):
        for mn in (0, 2, 4, 6, 8, 10):
            c = julga(valida, mg, mn, NV); t = sum(c.values()) or 1
            if c['errado'] / t <= 0.05 and (not melhor or c['certo'] > melhor[0]['certo']): melhor = (c, mg, mn)
    mg, mn = (melhor[1], melhor[2]) if melhor else (3.0, 10)
    log('a régua da dúvida (escolhida na validação, %d jeitos): margem %.2f · nota mínima %d' % (len(valida), mg, mn))
    lote = [(x, aprende._nome_colhido({'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para'), 'situacao': x.get('situacao')}), j) for x, _, fora in S for j in fora]
    NT = [P.notas(j.replace('{robo}', ''), *reversed(entre(x, j)))[:2] for x, nome, j in lote]
    cp = julga(lote, mg, mn, NT); tp = sum(cp.values()) or 1
    log('MATÉRIA 1 (formas e sentidos, o perfil): CERTO %.1f%% · ERRADO %.1f%% · DÚVIDA %.1f%%' % (100 * cp['certo'] / tp, 100 * cp['errado'] / tp, 100 * cp['nao_respondeu'] / tp))
    cpc = julga(lote, 1.0, 0, NT); log('  sem a régua da dúvida (sempre responde a melhor): CERTO %.1f%% · ERRADO %.1f%%' % (100 * cpc['certo'] / tp, 100 * cpc['errado'] / tp))
