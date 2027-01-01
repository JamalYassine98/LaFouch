import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
"""A ARRUMAÇÃO: depois da conversa, a segunda cadeira (o mesmo Intelecto, fora da placa) cuida das fichas do que foi contado, uma por vez.
    espera (quem guarda avisa: ele corrigiu, ou mandou esquecer · ela respondeu ao que ele queria saber), e fica ESCRITO na caixa do PC: se ele religa, nada se perde → mexidas → o_que_vale:
        o que ela ensinou entra, com a fonte · o que ele corrigiu sai · a ficha de antes tem cada linha posta no lugar dela (separa) · e a que mudou é posta ao lado das vizinhas: a mesma coisa se junta, as partes
        de uma coisa maior viram capítulos dela, a que fala da outra aponta para ela, e duas linhas que brigam esperam que ele diga qual vale (as_vizinhas)
Nada do que ele disse se apaga: a linha que sai fica na ficha, ligada ao que a tirou; volta se isso cai, ou se ele a diz de novo (informacao.tira · poe). Cada leitura fica inteira no registro (VALE).
    python3 arrumacao.py   o que saiu de cada ficha, e por quê          python3 arrumacao.py devolve "<a ficha>" "<a linha>"   a leitura errou: ela volta"""
import json, threading, time
import guarda_copia

LISTA, VALE = 'a-arrumar.jsonl', 'o-que-vale.jsonl'      # o que espera pela segunda cadeira · o que ela já leu, e no que deu
VIZINHAS, LINHAS = 3, 20                                 # ao lado de quantas a ficha é posta · quantas linhas de cada uma se leem
TENTA = 3                                                # quantas conversas uma leitura que falha espera, antes de ser deixada
_NA_LISTA, _UMA_POR_VEZ = threading.Lock(), threading.Lock()


# ---------- o que espera por ela
def espera(ficha, **x):
    """mais uma coisa para a segunda cadeira, nesta ficha: linhas, disse, ouviu, por = ele corrigiu, ou mandou esquecer · perguntou, estante = ela respondeu ao que ele queria saber"""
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
    """→ as fichas em que há o que arrumar, uma vez cada: as da lista; UMA das de antes, que ainda não passou pela porta de hoje; e UMA que mudou, a mais nova, e ainda não foi posta ao lado das vizinhas. Vão aos
    poucos: a conversa não espera por elas"""
    import informacao; T = informacao.todas(); mudou = max((a for a in T if a.get('contou') and not _comparada(a)), key=lambda a: str(a.get('em')), default=None)
    return list(dict.fromkeys([x['ficha'] for x in lista()] + [a['assunto'] for a in T if not a.get('separada')][:1] + ([mudou['assunto']] if mudou else [])))


def _comparada(a): return a.get('comparada') == len(a.get('contou') or ())      # a ficha, como está, já foi posta ao lado das vizinhas


def _agora(): return time.strftime('%Y-%m-%dT%H:%M:%S')


# ---------- a segunda cadeira
def o_que_vale(nome, log=print):
    """O QUE AINDA VALE NESTA FICHA: o mesmo Intelecto, noutra porta e fora da placa (modelo.FORA). Há outra ficha na mesa dele, ou ele não ligou: fica para a próxima conversa. Nunca derruba nada"""
    from intelecto import modelo
    if not _UMA_POR_VEZ.acquire(blocking=False): return
    try:
        porta = modelo.PORTA + 2
        with modelo.ligado(log=lambda *_: None, porta=porta, camadas=modelo.FORA):
            for x in [x for x in lista() if x['ficha'] == nome]:
                try: (_ela_ensinou if x.get('perguntou') else _ele_corrigiu)(x, porta, log); _troca(x)
                except Exception as e: n = x.get('tentou', 0) + 1; _troca(x, dict(x, tentou=n) if n < TENTA else None); log('a segunda cadeira não leu isto da ficha "%s" (%s): %s' % (nome[:60], 'fica para a próxima conversa' if n < TENTA else 'deixou: tentou %d vezes' % n, str(e)[:160]))
            if not (_a_ficha(nome) or {'separada': True}).get('separada'): _separa(nome, porta, log)
            if (_a_ficha(nome) or {}).get('contou') and not _comparada(_a_ficha(nome)): _as_vizinhas(nome, porta, log)
    except Exception as e: log('a segunda cadeira não leu a ficha "%s" (segue): %s' % (nome[:60], str(e)[:160]))
    finally: _UMA_POR_VEZ.release()


def _a_ficha(nome): import informacao; return next((a for a in informacao.todas() if a['assunto'] == nome), None)


def _no_registro(ficha, t, **x):
    with open(casa.pc_central(VALE), 'a', encoding='utf-8') as a: a.write(json.dumps(dict({'em': _agora(), 'ficha': ficha}, **x, s=round(time.time() - t, 1)), ensure_ascii=False) + '\n')


def _ele_corrigiu(x, porta, log):
    """ELE CORRIGIU, OU MANDOU ESQUECER: quais das linhas que já estavam na ficha dizem essa coisa? Elas saem, ligadas ao que ele disse. Uma bronca não é correção de nada, e uma correção é de UMA coisa: a linha que
    não fala dela fica, ainda que ele a aponte (31/12: numa bronca saíram 5 das 6 linhas da ficha dele, cada uma de um assunto)"""
    import informacao, intelecto; from intelecto import curtos
    t = time.time(); L = x['linhas']; r = curtos.vale(x['ficha'], L, x['disse'], x.get('ouviu'), porta); coisa = intelecto.palavras(r.get('a_coisa'))
    N = [L[i - 1] for i in sorted({int(i) for i in r.get('nao_valem') or []}) if 1 <= i <= len(L)] if r.get('o_que_ele_fez') != curtos.OUTRA_COISA else []
    saem = [l for l in N if coisa & (intelecto.palavras(l) | intelecto.palavras(x['ficha']))]; sairam = informacao.tira(x['ficha'], saem, x['por']) if saem else []
    _no_registro(x['ficha'], t, disse=x['disse'], ouviu=x.get('ouviu'), linhas=L, leu=r, sairam=sairam)
    log('a segunda cadeira leu a ficha "%s" (%d linhas): %s' % (x['ficha'][:60], len(L), 'saiu %s · vale: "%s"' % (' · '.join('"%s"' % l[:60] for l in sairam), str(r.get('o_que_vale'))[:120]) if sairam else 'nada deixou de valer'))


def _ela_ensinou(x, porta, log):
    """O QUE ELA ENSINOU: a resposta dela ao que ele queria saber vira uma linha da ficha, com a fonte. O que é só de hoje, o que é só dela e o que foi ele quem contou ficam no histórico. Quando quem explicou foi a cabeça, já está
    no diário dela (diario.guarda)"""
    import casos_da_conversa, informacao; from intelecto import curtos
    t = time.time(); c = next((c for c in reversed(casos_da_conversa.todos(casa.STELLA)) if c.get('pedido') == x['perguntou']), {})
    if c.get('degrau') != 'Vontade' or not c.get('resposta'): return
    usou = [n.replace('_', ' ') for n in c.get('consultas') or []]; r = curtos.ensinou(x['perguntou'], c['resposta'], usou, porta); linha = ' '.join(str(r.get('informacao') or '').split())
    if r.get('ensina') != 'sim' or r.get('dura') != 'sim' or linha.strip(' ."').lower() in ('', 'nada'): linha = ''
    if linha: linha += informacao.A_STELLA % ('; veio de: ' + ', '.join(usou) if usou else ', de cabeça'); informacao.poe(x['ficha'], linha, estante=tuple(x['estante']) if x.get('estante') else None)
    _no_registro(x['ficha'], t, perguntou=x['perguntou'], respondeu=c['resposta'], leu=r, entrou=linha)
    log('a segunda cadeira leu o que ela respondeu: %s' % ('na ficha "%s": "%s"' % (x['ficha'][:60], linha[:140]) if linha else 'não ensinou nada que se guarde'))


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
    """LADO A LADO: a ficha que mudou e, uma por vez, as mais parecidas com ela; a linha mais nova, e as outras da mesma ficha. O Intelecto diz o que são uma da outra, e se brigam; aqui só se escreve onde cada coisa leva.
    A de uma pessoa não se junta a outra nem vira capítulo: só aponta"""
    import bibliotecaria, informacao, intelecto; from intelecto import curtos
    t = time.time(); f = _a_ficha(nome); de = lambda a: (a['assunto'], a['contou'][-LINHAS:]); texto = lambda a: '%s. %s' % (a['assunto'], ' '.join(a['contou'][-8:]))
    V = [a for a in informacao.todas() if a.get('contou') and a['assunto'] != nome]; V = [V[i] for i in bibliotecaria.perto([texto(a) for a in V], texto(f), VIZINHAS)]; fez = []
    if len(f['contou']) > 1:
        a, b = (nome, f['contou'][-1:]), (nome, f['contou'][-LINHAS - 1:-1]); r = curtos.duas(a, b, porta); fez += _brigam(a, b, r)
    for v in V:
        a, b = de(_a_ficha(nome)), de(v); r = curtos.duas(a, b, porta); pessoa = informacao.e_pessoa(f) or informacao.e_pessoa(v); maior = ' '.join(str(r.get('a_coisa_maior') or '').split()).strip(' ."')
        fez += _brigam(a, b, r)
        if r.get('sao') == curtos.MESMA and not pessoa: informacao.junta_em(v['assunto'], nome); fez.append('é a mesma coisa que "%s": ficou uma só' % v['assunto']); nome = v['assunto']
        elif r.get('sao') == curtos.PARTES and not pessoa and intelecto.chave(maior) not in ('', 'nada'): informacao.capitulos(maior, (nome, v['assunto'])); fez.append('com "%s", é capítulo de "%s"' % (v['assunto'], maior))
        elif r.get('sao') in (curtos.FALA_DELA, curtos.PARTES): informacao.aponta(nome, v['assunto']); fez.append('aponta "%s"' % v['assunto'])
    informacao.marca(nome, comparada=len(_a_ficha(nome)['contou'])); _no_registro(nome, t, ao_lado_de=[v['assunto'] for v in V], fez=fez)
    log('a segunda cadeira pôs a ficha "%s" ao lado de %d: %s' % (f['assunto'][:60], len(V), ' · '.join(fez) or 'cada uma é uma coisa'))


def _brigam(a, b, r):
    """DUAS LINHAS QUE NÃO PODEM SER VERDADE JUNTAS: nenhuma sai. Ficam ditas nas duas fichas, e quem pensa pergunta a ele qual vale; a resposta dele corrige, como qualquer correção"""
    import informacao
    i, k = (int(r.get(c) or 0) for c in ('linha_da_1', 'linha_da_2'))
    if r.get('brigam') != 'sim' or not (1 <= i <= len(a[1]) and 1 <= k <= len(b[1])) or a[1][i - 1] == b[1][k - 1]: return []
    par = [a[1][i - 1], b[1][k - 1]]; [informacao.briga(n, par) for n in {a[0], b[0]}]; return ['brigam: "%s" × "%s"' % tuple(x[:60] for x in par)]


if __name__ == '__main__':
    import informacao
    if sys.argv[1:2] == ['devolve'] and len(sys.argv) == 4: print('voltou' if informacao.devolve(*sys.argv[2:]) else 'não achei essa linha entre as que saíram da ficha "%s"' % sys.argv[2])
    else:
        for a in informacao.todas():
            for x in a.get('sairam') or []: print('%s · "%s" saiu em %s, porque %s' % (a['assunto'], x['linha'], x['em'][:16].replace('T', ' às '), x['por']))
