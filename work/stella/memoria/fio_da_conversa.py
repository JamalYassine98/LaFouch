"""O FIO DA CONVERSA: as últimas falas da mesa inteira, na ordem em que foram ditas, cada uma com QUEM disse. Ele só traz; quem lê é o Intelecto.
    o que vai na frente (o plano aberto do assunto, ou a aula aberta da Elia) + as falas (com o que cada uma fez e pensou, e a que o dono marcou) + a pergunta que a aula fez na página
As falas moram nos cadernos de cada robô (conversa): são lidos juntos, pela hora, e nada é copiado."""
import math, os, re
import casa, conversa

FIO, VAIVEM = 8, 2   # quantas falas vão · para a STELLA, só o último vaivém: o resto vem pela ficha do assunto (informacao.apontada) e pelo histórico (o_que_foi_dito)
FIO_LETRAS = 5000    # quanto elas somam: da mais nova para trás, cada uma inteira enquanto couber; a que não cabe vai pelo começo
_CITOU = {}          # {a fala do dono: a hora da fala que ele arrastou para responder}, as 12 últimas


def arrastou(frase, hora):
    _CITOU[frase] = hora
    while len(_CITOU) > 12: _CITOU.pop(next(iter(_CITOU)))


def cadernos(robo):
    """de quem são as conversas que quem responde (um nome, ou a mesa inteira) pode abrir: quem já conversou, menos quem é só do dono (a Elia), que só ela mesma abre"""
    return [r for r in casa.oficios() if r != casa.TODOS and (r not in casa.SO_DO_DONO or r in casa.donos(robo)) and os.path.exists(conversa.arquivo(r))]


def fio(robo, frase=None, aula=None, citou=None):
    """→ (('o plano' | 'a aula de hoje', …)?, (quem, o texto), …), ou (). quem = 'dono' | 'cliente' (o que a porta disse daquela fala; sem carimbo, cliente) · 'robô' (quem vai responder) · o NOME de outro da mesa.
    frase = a fala de agora, já lida (para o plano do assunto dela) · aula = a da Elia, aberta na tela dele · citou = a fala com que ele marcou outra"""
    try:
        frente, na_pagina = _na_frente(robo, frase, aula); falas, FEZ, PENSOU, marcada = _as_falas(robo, _CITOU.get(citou or frase)); T, soma = [], 0
        for em, _, q, tx in reversed(sorted(set(falas))[-(VAIVEM if robo == casa.STELLA else FIO):]):   # de trás para a frente: o feito e o pensado ficam antes da fala que os conta
            junto = [x for x in (() if q in ('dono', 'cliente') else (FEZ.get((em, tx)), PENSOU.get((em, tx)))) if x]
            tx = tx if soma + len(tx) <= FIO_LETRAS else tx[:200]; soma += len(tx); T += [(q, tx)] + junto
        if marcada:      # já está entre as últimas? volta só o começo dela, para quem responde saber QUAL ele apontou; a Elia, que só lê as próprias falas, não precisa
            q, tx = _a_marcada(robo, *marcada); na_mesa = any(x not in ('dono', 'cliente') and y[:200] == _liso(marcada[1]['texto'])[:200] for x, y in T)
            if not na_mesa or q != 'robô': T.insert(0, (q, tx[:200] if na_mesa else tx))
        return frente + tuple(reversed(T)) + na_pagina
    except Exception: return ()


_liso = lambda t: ' '.join(t.split())


def _na_frente(robo, frase, aula):
    """→ (o que vai antes das falas, a pergunta que a aula só fez na página: essa é a última fala dela)"""
    if aula and aula.get('pergunta'):
        na_pagina = (('robô', aula['pergunta']),) if aula.get('na_pagina') else ()
        return (('a aula de hoje', '%s, "%s"' % (aula['trecho'], aula['titulo']) + ('' if na_pagina else '. A pergunta que a %s faz a ele: "%s"%s' % (robo.capitalize(), aula['pergunta'], ' (ele já respondeu)' if aula.get('respondida') else ''))),), na_pagina
    if frase is None or robo in casa.SO_DO_DONO: return (), ()
    import intelecto
    a = intelecto.assunto(frase); return plano_do_assunto(a[0]) if a else (), ()


def _as_falas(robo, hora_marcada):
    """→ ([(a hora, 0 dono ou 1 robô, quem, o texto)], {a fala: o que o robô fez}, {a fala: o que ele pensou, só as dele}, a fala que o dono marcou: (o robô, ela) ou None)"""
    L, FEZ, PENSOU, marcada = [], {}, {}, None
    for r in cadernos(robo):
        C = conversa.todas(r)[-4 * FIO:]; eu = r == robo
        quem = {(x.get('em'), x.get('lugar')): (x.get('caso') or {}).get('quem') for x in C if x.get('de') == r}   # quem a pessoa era: a linha dela o diz (conversa.lembra); a de antes de 01/01, o caso da resposta, do mesmo momento
        if hora_marcada:
            m = conversa.dita(r, hora_marcada, r)
            if m and (not marcada or str(m['em']) > str(marcada[1]['em'])): marcada = (r, m)
        for x in C:
            do_dono, k = x.get('de') == 'dono', x.get('caso') or {}; tx = _liso(x.get('texto') or '')[:casa.BALAO]; fala = str(x.get('em')), tx
            if tx: L.append((fala[0], 0 if do_dono else 1, ('dono' if (x.get('quem') or quem.get((x.get('em'), x.get('lugar')))) == 'dono' else 'cliente') if do_dono else 'robô' if eu else r.capitalize(), tx))
            if x.get('de') == r and k.get('degrau') == 'Vontade' and k.get('resultado'): FEZ[fala] = ('o que o robô fez' if eu else 'o que %s fez' % r.capitalize(), k['resultado'])
            if x.get('de') == r == robo and k.get('pensou'): PENSOU[fala] = ('o que o robô pensou, e só ele sabe', k['pensou'])
    return L, FEZ, PENSOU, marcada


def _a_marcada(robo, r, x):
    """a fala que o dono marcou, por mais antiga que seja, com o que ela fez"""
    t = _liso(re.sub(r'ARQUIVO\{[^}]*\}', '(uma foto)', x['texto']))[:600]; k = (x.get('caso') or {}).get('resultado')
    return 'robô' if r == robo and r in casa.SO_DO_DONO else '%s, na fala que o dono apontou agora: é a ela que ele responde' % ('robô' if r == robo else r.capitalize()), t + (' [%s]' % k if k else '')


def plano_do_assunto(assunto):
    """o cartão do plano ABERTO que fala disto → (('o plano', o cartão),) ou (). O plano é o que leva as palavras que PESAM (as raras entre os títulos), pelo menos metade do peso do assunto lido"""
    try:
        import indice, planos
        w = set(indice.palavras(assunto)); A = [(m, set(indice.palavras(m['assunto']))) for m in planos.mapa() if m['aberto']]
        if not w or not A: return ()
        peso = {x: math.log(1 + len(A) / (1 + sum(x in t for _, t in A))) for x in w}; tudo = sum(peso.values())
        nota, _, m = max(((sum(peso[x] for x in w & t) / tudo, m['ate'], m) for m, t in A), key=lambda x: (x[0], x[1]))
        c = _liso(planos.cartao(m['oficio'], m['assunto'])) if nota >= 0.5 else ''
        return (('o plano', c[:700]),) if c else ()
    except Exception: return ()
