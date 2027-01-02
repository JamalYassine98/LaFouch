import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
"""A ARRUMAÇÃO: depois da conversa, a segunda cadeira (o mesmo Intelecto, fora da placa) cuida das fichas do que foi contado, uma por vez.
    espera (quem ouviu avisa: há uma conversa que passou), e fica ESCRITO na caixa do PC: se ele religa, nada se perde → mexidas → o_que_vale:
        a conversa que passou é lida inteira, e a pasta da coisa se abre: a informação nova entra, a errada sai, e a que ele mandou esquecer também (cuida: um processo, e quatro finais) · a pasta de antes tem cada ficha posta no lugar dela (separa) · e a que mudou é posta ao lado das
        vizinhas: a mesma coisa vira uma pasta só, com o nome da coisa, e o que é igual fica uma vez; a que fala da outra aponta para ela, e duas fichas que brigam esperam que ele diga qual vale (as_vizinhas)
PASTA = uma coisa (no código, a ficha de assunto) · FICHA = uma informação inteira dela, sem limite (cada uma das que estão em 'contou'). Como guardar, e como juntar, quem ensina é o livro 5
Nada do que ele disse se apaga: a linha que sai fica na ficha, ligada ao que a tirou; volta se isso cai, ou se ele a diz de novo (informacao.tira · poe). Cada leitura fica inteira no registro (VALE).
    python3 arrumacao.py   o que saiu de cada ficha, e por quê          python3 arrumacao.py devolve "<a ficha>" "<a linha>"   a leitura errou: ela volta"""
import json, os, threading, time
import guarda_copia

LISTA, VALE = 'a-arrumar.jsonl', 'o-que-vale.jsonl'      # o que espera pela segunda cadeira · o que ela já leu, e no que deu
VIZINHAS, LINHAS = 3, 20                                 # ao lado de quantas a ficha é posta · quantas linhas de cada uma se leem
TENTA = 3                                                # quantas conversas uma leitura que falha espera, antes de ser deixada
A_CONVERSA, PASTAS = 'a conversa que passou', 6          # o que espera para ser guardado · quantas pastas parecidas ele lê ao guardar
_NA_LISTA, _UMA_POR_VEZ = threading.Lock(), threading.Lock()


# ---------- o que espera por ela
def espera(ficha, **x):
    """mais uma fala para a segunda cadeira (A_CONVERSA): disse, ouviu = a fala a que ele respondia · traz = pode trazer informação · mexe = corrigiu, negou, ou mandou esquecer · pastas = as que a leitura da hora apontou · entrou = o que já foi à ficha de uma pessoa"""
    _muda(lambda L: L + [dict(x, ficha=ficha, em=_agora())])


def lista(): return guarda_copia.le(casa.pc_central(LISTA)) or []


def _muda(mudanca):
    """a lista, trocada de uma vez; outro programa a mudou no meio? refaz em cima"""
    arq = casa.pc_central(LISTA)
    with _NA_LISTA:
        while True:
            leu = guarda_copia.marca(arq)
            if guarda_copia.grava(arq, mudanca(lista()), False, leu): return


def _troca(x, y=None):
    """esta já foi lida: sai da lista · y = não deu agora: fica, e conta mais uma vez"""
    _muda(lambda L: [z for z in (y if z == x else z for z in L) if z])


def mexidas():
    """→ as pastas em que há o que arrumar, uma vez cada, a mais urgente na frente: a conversa que espera; uma das de antes, que ainda não passou pela porta de hoje; e a que mudou, ou que a lição de hoje ainda não viu, a mais nova"""
    import informacao; T = informacao.todas(); mudou = max((a for a in T if a.get('contou') and not _comparada(a)), key=lambda a: str(a.get('em')), default=None)
    return list(dict.fromkeys([x['ficha'] for x in lista()] + [a['assunto'] for a in T if not a.get('separada')][:1] + ([mudou['assunto']] if mudou else [])))


def _vista(n):
    """com quantas fichas a pasta foi posta ao lado das vizinhas, e por qual lição: a lição mudou, e a biblioteca inteira é vista outra vez"""
    import glob; return '%d por %s' % (n, os.path.basename(max(glob.glob(casa.escola('intelecto', 'base', 'duas-fichas', '*.json'))))[:2])


def _comparada(a): return a.get('comparada') == _vista(len(a.get('contou') or ()))      # a pasta, como está, já foi posta ao lado das vizinhas


def arruma(log=print):
    """A BIBLIOTECA INTEIRA, uma pasta por vez, até não haver o que arrumar. Em paralelo com a conversa: a fala que chega no meio passa na frente. O que não deu agora não se tenta outra vez nesta volta"""
    vi = set()
    while True:
        como = {n: json.dumps([x for x in lista() if x['ficha'] == n] or (_a_ficha(n) or {}).get('comparada')) for n in mexidas()}; n = next((n for n, c in como.items() if (n, c) not in vi), None)
        if n is None or _UMA_POR_VEZ.locked(): return
        vi.add((n, como[n])); o_que_vale(n, log)


def _agora(): return time.strftime('%Y-%m-%dT%H:%M:%S')


# ---------- a segunda cadeira
def o_que_vale(nome, log=print):
    """O QUE AINDA VALE NESTA FICHA: o mesmo Intelecto, na segunda cadeira (modelo.a_segunda). Há outra ficha na mesa dele, ou ele não ligou: fica para a próxima conversa. Nunca derruba nada"""
    from intelecto import modelo
    if not _UMA_POR_VEZ.acquire(blocking=False): return
    try:
        porta = modelo.a_segunda()
        X = [x for x in lista() if x['ficha'] == nome]
        if X:                                               # a conversa se lê de uma vez: é vendo tudo junto que se sabe o que ficou
            try: _cuida(X, porta, log); [_troca(x) for x in X]
            except Exception as e:
                log('a segunda cadeira não leu isto da ficha "%s" (segue): %s' % (nome[:60], str(e)[:160]))
                for x in X: n = x.get('tentou', 0) + 1; _troca(x, dict(x, tentou=n) if n < TENTA else None)
        if not (_a_ficha(nome) or {'separada': True}).get('separada'): _separa(nome, porta, log)
        if (_a_ficha(nome) or {}).get('contou') and not _comparada(_a_ficha(nome)): _as_vizinhas(nome, porta, log)
    except Exception as e: log('a segunda cadeira não leu a ficha "%s" (segue): %s' % (nome[:60], str(e)[:160]))
    finally: _UMA_POR_VEZ.release()


def _a_ficha(nome): import informacao; return next((a for a in informacao.todas() if a['assunto'] == nome), None)


def _no_registro(ficha, t, **x):
    with open(casa.pc_central(VALE), 'a', encoding='utf-8') as a: a.write(json.dumps(dict({'em': _agora(), 'ficha': ficha}, **x, s=round(time.time() - t, 1)), ensure_ascii=False) + '\n')


def _cuida(X, porta, log):
    """CUIDAR DA PASTA (o livro 5): a conversa que passou, lida de uma vez, com as pastas parecidas ao lado. De que coisa se fala → a pasta dela → as fichas → o que fazer: guardar, corrigir, esquecer, ou nada, que é o mais comum.
    Quem acha a pasta é esta leitura, e não a da hora da conversa: "esse aqui pode esquecer" só se entende com o que ela tinha dito.
    O que ela foi buscar numa ferramenta vai com as linhas numeradas, e entra como foi dito, inteiro; o que disse de cabeça vai sem número: não há como guardá-lo, e a receita inventada não vira verdade"""
    import bibliotecaria, casos_da_conversa, informacao, intelecto; from intelecto import curtos
    t = time.time(); C = casos_da_conversa.todos(casa.STELLA); N, D = [], []      # as linhas com número: (o texto, a ferramenta) · o que se disse
    for x in X:
        c = next((c for c in reversed(C) if c.get('pedido') == x['disse']), {}); resposta = c.get('resposta') or ''; usou = ', '.join(n.replace('_', ' ') for n in c.get('consultas') or []) if c.get('degrau') == 'Vontade' else ''
        if x.get('ouviu') and (not D or x.get('mexe')): D.append('ANTES, A STELLA TINHA DITO: "%s"' % x['ouviu'][:3000])
        D.append('O SENHOR: "%s"' % x['disse'])
        if usou and resposta: L = resposta.strip().split('\n'); D.append('A STELLA (usou: %s):\n%s' % (usou, '\n'.join('%d| %s' % y for y in enumerate(L, len(N) + 1)))); N += [(l, usou) for l in L]
        elif resposta: D.append('A STELLA (de cabeça): "%s"' % ' '.join(resposta.split())[:300])
    traz, mexe = (any(x.get(k) for x in X) for k in ('traz', 'mexe'))
    if not (N or traz or mexe): return
    T = [a for a in informacao.todas() if a.get('contou') and (mexe or not informacao.e_pessoa(a))]; texto = ['%s. %s' % (a['assunto'], ' '.join(a['contou'][-8:])) for a in T]

    def perto(q, n):
        """as n mais perto e, outra vez, as que ficaram de fora: a bibliotecária não traz duas quase iguais, e duas pastas da mesma coisa são justamente as que é preciso ver lado a lado"""
        E = bibliotecaria.perto(texto, q, n) if q.strip() else []; R = [i for i in range(len(T)) if i not in E]; return E + ([R[j] for j in bibliotecaria.perto([texto[i] for i in R], q, 2)] if E else [])
    I = list(dict.fromkeys(perto(' '.join([x['disse'] for x in X] + [l for l, _ in N]), PASTAS) + [i for x in X if x.get('mexe') for i in perto(x.get('ouviu') or '', 3)] + [i for i, a in enumerate(T) if any(a['assunto'] in (x.get('pastas') or ()) for x in X)]))      # as que a hora da conversa já apontou ajudam, e nada depende delas
    V = [T[i] for i in I]; nomes = [a['assunto'] for a in V]; F = []                # F: as fichas, com um número só para todas → (a pasta, a ficha)
    mostra = '\n'.join('"%s" (%s › %s)\n%s' % (a['assunto'], a.get('categoria'), a.get('grupo'), informacao.numeradas(a['contou'][-LINHAS:], '   ', len(F) - len(a['contou'][-LINHAS:]) + 1)) for a in V if F.extend((a, l) for l in a['contou'][-LINHAS:]) is None)
    leu = curtos.cuida('\n'.join(D), mostra, '\n'.join('%s › %s' % (e, ' · '.join(g)) for e, g in informacao.grupos().items()), nomes, len(N), len(F), porta); fez = []
    ja = [x['entrou'] for x in X if x.get('entrou')]; ele = 'ele disse: "%s"' % next((x['disse'] for x in reversed(X) if x.get('mexe')), X[-1]['disse'])
    for f in leu:
        i, k = (int(f.get(c) or 0) for c in ('da_linha', 'ate_linha')); nome = f['pasta'] if f.get('pasta') in nomes else informacao._nome(f.get('coisa'), 60); entra = ''
        if intelecto.chave(nome) in ('', 'nada'): continue
        pessoa = next((informacao.e_pessoa(a) for a in V if a['assunto'] == nome), False)
        if f.get('faz') == curtos.ESQUECER or pessoa: pass                                                                      # nada entra; e o que é de uma pessoa já foi à ficha dela, na hora
        elif f.get('de_onde') == curtos.ELA and 1 <= i <= k <= len(N): entra = '\n'.join(l for l, _ in N[i - 1:k]).strip() + informacao.A_STELLA % ('; veio de: %s, em %s' % (N[i - 1][1], time.strftime('%d/%m/%Y')))
        elif f.get('de_onde') == curtos.ELE and (traz or mexe) and not informacao._nada(f.get('frase')): entra = f['frase'].strip()
        if entra and not (nome in nomes and f.get('ja_diz') == 'sim' and f.get('faz') != curtos.CORRIGIR): informacao.poe(nome, entra, estante=(f['estante'], informacao._nome(f.get('prateleira'), 40)) if f.get('estante') in informacao.CATEGORIAS else None); fez.append('entrou em "%s": "%s"' % (nome, ' '.join(entra.split())[:140]))
        if mexe and f.get('faz') in (curtos.CORRIGIR, curtos.ESQUECER): fez += [d for a in V for d in _sai(a['assunto'], [F[n - 1][1] for n in f.get('saem') or [] if isinstance(n, int) and 1 <= n <= len(F) and F[n - 1][0] is a and F[n - 1][1] not in (entra, *ja)], f.get('coisa'), entra or next(iter(ja), ele), informacao.e_pessoa(a))]      # a ficha diz em que pasta está
    _no_registro(A_CONVERSA, t, disse=[x['disse'] for x in X], ouviu=[x.get('ouviu') for x in X], pastas=nomes, leu=leu, fez=fez)
    log('a segunda cadeira leu a conversa que passou (%d falas): %s' % (len(X), ' · '.join(fez) or 'nada muda na memória'))


def _sai(nome, L, coisa, por, pessoa):
    """AS FICHAS QUE SAEM DE USO, ligadas ao que as tirou. Uma bronca não é correção de tudo: na ficha de uma pessoa, a linha que não fala da coisa fica, ainda que ele a aponte (31/12: numa bronca saíram 5 das 6)"""
    import informacao, intelecto
    if pessoa: L = [l for l in L if intelecto.palavras(coisa) & intelecto.palavras(l) - intelecto.palavras(nome)]
    return ['saiu de "%s": "%s"' % (nome, ' '.join(l.split())[:100]) for l in (informacao.tira(nome, L, por) if L else ())]


def _separa(nome, porta, log):
    """A FICHA DE ANTES: cada linha dela passa pela mesma pergunta que uma fala nova (intelecto.de_quem). Pedido, pergunta e queixa saem, com o motivo; o que é de uma pessoa, dura, e não fala do assunto desta ficha vai à
    dela; na dúvida, fica. Uma vez só: a ficha fica marcada"""
    import informacao, intelecto
    t = time.time(); L = [x['linha'] for x in informacao.inteira(_a_ficha(nome)) if not x.get('por')]; K = informacao.conhecidas(); palavras = intelecto.palavras; foi = []
    for l in L:
        contou = informacao.DE_QUEM_VEIO.sub('', l); P = intelecto.de_quem(contou, K, porta=porta); faz, de = P.get('a_fala'), P.get('de_quem')
        dela = informacao.a_ficha_de(P, K) if P.get('dura') == 'sim' and de != informacao.QUEM_OUVE and not palavras(contou) & palavras(nome) else ''
        if faz and faz not in informacao.TRAZ: por = 'não é informação: %s' % faz
        elif dela and intelecto.chave(dela) != intelecto.chave(nome): informacao.poe(dela, informacao.a_linha(contou, de, '', P), de, ('pessoas', de)); por = 'está na ficha "%s"' % dela
        else: continue
        informacao.tira(nome, [l], por); foi.append('"%s" (%s)' % (l[:60], por))
    informacao.marca(nome, separada=True); _no_registro(nome, t, separou=foi)
    log('a segunda cadeira separou a ficha "%s" (%d linhas): %s' % (nome[:60], len(L), ' · '.join(foi) or 'cada linha já estava no lugar dela'))



def _as_vizinhas(nome, porta, log):
    """COMO JUNTAR (o livro 5), LADO A LADO: a pasta que mudou, por dentro (a ficha mais nova, e as outras dela), e depois, uma por vez, as pastas mais parecidas. O Intelecto diz se são da mesma coisa, que nome fica, o que é igual,
    o que não é informação, e o que briga. Parecida não é igual: na dúvida, ficam as duas. A de uma pessoa não se junta a outra, e nada sai dela por aqui"""
    import bibliotecaria, informacao, intelecto; from intelecto import curtos
    t = time.time(); f = _a_ficha(nome); texto = lambda a: '%s. %s' % (a['assunto'], ' '.join(a['contou'][-8:])); fez = []
    V = [a for a in informacao.todas() if a.get('contou') and a['assunto'] != nome]; V = [V[i] for i in bibliotecaria.perto([texto(a) for a in V], texto(f), VIZINHAS)]
    if len(f['contou']) > 1 or not (V or informacao.e_pessoa(f)):      # por dentro; e a que está sozinha também se lê: pode ser só um pedido
        a, b = (nome, f['contou'][-1:]), (nome, f['contou'][-LINHAS - 1:-1]) if f['contou'][1:] else ('(nenhuma)', []); r = curtos.duas(a, b, porta); fez += _brigam(a, b, r)
        if not informacao.e_pessoa(f): fez += _o_que_sobra(nome, a[1] + b[1], r)
    for v in V:
        f = _a_ficha(nome)
        if not f.get('contou'): break
        a, b = (nome, f['contou'][-LINHAS:]), (v['assunto'], v['contou'][-LINHAS:]); r = curtos.duas(a, b, porta); pessoa = informacao.e_pessoa(f) or informacao.e_pessoa(v); fez += _brigam(a, b, r)
        if r.get('sao') == curtos.MESMA and not pessoa:
            fica = informacao._nome(r.get('nome'), 60); fica = next((n for n in (nome, v['assunto']) if intelecto.chave(n) == intelecto.chave(fica)), fica) if intelecto.chave(fica) not in ('', 'nada') else v['assunto']
            for n in (nome, v['assunto']):
                if n != fica: informacao.junta_em(fica, n)
            fez.append('"%s" e "%s" são a mesma coisa: ficou a pasta "%s"' % (nome, v['assunto'], fica)); nome = fica; fez += _o_que_sobra(nome, a[1] + b[1], r)
        elif r.get('sao') == curtos.FALA_DELA: informacao.aponta(nome, v['assunto']); fez.append('aponta "%s"' % v['assunto'])
    informacao.marca(nome, comparada=_vista(len(_a_ficha(nome).get('contou') or ()))); _no_registro(nome, t, ao_lado_de=[v['assunto'] for v in V], fez=fez)
    log('a segunda cadeira pôs a pasta "%s" ao lado de %d: %s' % (nome[:60], len(V), ' · '.join(fez) or 'cada uma é uma coisa'))


def _o_que_sobra(nome, L, r):
    """A IGUAL, E A QUE NÃO É INFORMAÇÃO, saem de uso, e ficam guardadas. De duas iguais sempre sobra uma; o que ela pesquisou nunca é "só um pedido" """
    import informacao; cabe = lambda i: isinstance(i, int) and 1 <= i <= len(L); S = {}
    for x in r.get('iguais') or []:
        i, k = (x.get('sai'), x.get('fica')) if isinstance(x, dict) else (0, 0)
        if cabe(i) and cabe(k) and L[i - 1] != L[k - 1] and L[k - 1] not in S: S[L[i - 1]] = 'já está escrito assim: "%s"' % ' '.join(L[k - 1].split())[:120]
    for i in r.get('nao_sao_informacao') or []:
        if cabe(i) and L[i - 1] not in S and not informacao.DE_QUEM_VEIO.search(L[i - 1]): S[L[i - 1]] = 'não é informação'
    for l, por in S.items(): informacao.tira(nome, [l], por)
    return ['saiu "%s" (%s)' % (' '.join(l.split())[:60], por[:60]) for l, por in S.items()]


def _brigam(a, b, r):
    """DUAS FICHAS QUE NÃO PODEM SER VERDADE JUNTAS: nenhuma sai. Ficam ditas nas duas pastas, e quem pensa pergunta a ele qual vale; a resposta dele corrige, como qualquer correção"""
    import informacao
    L = a[1] + b[1]; i, k = (int(r.get(c) or 0) for c in ('linha_da_1', 'linha_da_2'))
    if r.get('brigam') != 'sim' or not (1 <= i <= len(L) and 1 <= k <= len(L)) or L[i - 1] == L[k - 1]: return []
    par = [L[i - 1], L[k - 1]]; [informacao.briga(n, par) for n in {a[0], b[0]}]; return ['brigam: "%s" × "%s"' % tuple(x[:60] for x in par)]


if __name__ == '__main__':
    import informacao
    if sys.argv[1:2] == ['devolve'] and len(sys.argv) == 4: print('voltou' if informacao.devolve(*sys.argv[2:]) else 'não achei essa linha entre as que saíram da ficha "%s"' % sys.argv[2])
    else:
        for a in informacao.todas():
            for x in a.get('sairam') or []: print('%s · "%s" saiu em %s, porque %s' % (a['assunto'], x['linha'], x['em'][:16].replace('T', ' às '), x['por']))
