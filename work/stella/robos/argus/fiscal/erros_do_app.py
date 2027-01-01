# ARGUS · A LEITURA DOS ERROS (o gravador de bordo, parte 3 — aprovado pelo dono 06/12 00:32; work/esbocos/gravador/ESBOCO.md).
# O REGISTRO chega cru (relatorios/ da nuvem de teste: canal, v, tela, acao, erro, pilha, aparelho, ts — do Teste e, agora, do oficial);
# o Argus LÊ: junta os repetidos num CASO (a mesma mensagem no mesmo ponto do código = um caso, com a contagem), decide se é urgente,
# pede à Stella a causa provável (só os degraus grátis; pago só com o sim do dono) e entrega o caso como Pendência na Central
# (stellaPendencias, o lugar único dos avisos dos robôs). As regras fixas acham e agrupam; a IA só explica — e nunca dá nota a nada.
# Prova: work/stella/provas/prova_casos.py
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import re, hashlib, time
import valores

URGENTE_VEZES = 3   # repetiu 3 vezes = urgente (um erro que volta não é acaso); no app OFICIAL, urgente desde a 1ª (é a loja de verdade)
NOMES = {'inicio': 'Início', 'vendas': 'Vendas', 'estoque': 'Peças', 'caixa': 'Caixa', 'clientes': 'Clientes', 'ajustes': 'Ajustes',
         'mesa': 'Stella', 'central': 'Central Stella', 'reuniao': 'Reunião', 'notif': 'Notificações'}
CAMPOS = ('canal', 'v', 'tela', 'acao', 'erro', 'pilha', 'aparelho', 'ts', 'vezes')   # do relatório, só o que um caso usa: o registro inteiro (até 30 mil letras) fica na nuvem
SEM_CAUSA = 'sem causa provável ainda'
_LIDOS, _LEITURAS = {}, {}   # o que este programa já leu: os relatórios, pelo nome · o que se disse de cada caso


def _ponto(pilha):
    """o primeiro ponto do NOSSO código na pilha (arquivo:linha), sem o endereço do servidor — o mesmo erro no Teste e no oficial."""
    for l in (pilha or '').splitlines():
        m = re.search(r'([\w.-]+\.js):(\d+)', l)
        if m: return '%s:%s' % m.groups()
    return ''


def assinatura(r):
    msg = re.sub(r'\d+', '#', (r.get('erro') or '').strip())[:200]   # números mudam (ids, horas): o erro é o mesmo
    return hashlib.sha1(('%s|%s' % (msg, _ponto(r.get('pilha')))).encode()).hexdigest()[:12]


def _hora(ts):
    """a hora do registro (gravado em UTC) na HORA DO DONO — o fuso do celular dele (casa.fuso, 12/12), como tudo o que o Argus mostra."""
    try: return time.strftime('%H:%M', time.localtime(valores.segundos(ts or '')))
    except ValueError: return (ts or '')[11:16]


def agrupa(relatorios):
    """os relatórios crus → os casos (ordem: urgentes primeiro, depois os que mais repetem)."""
    C = {}
    for r in sorted(relatorios, key=lambda r: r.get('ts') or ''):
        a = assinatura(r); c = C.get(a)
        if not c:
            c = C[a] = {'id': 'caso-' + a, 'vezes': 0, 'primeiro': r.get('ts'), 'ultimo': r.get('ts'), 'canais': set(), 'versoes': set(),
                        'telas': {}, 'acoes': {}, 'erro': r.get('erro'), 'ponto': _ponto(r.get('pilha')), 'pilha': r.get('pilha'), 'aparelho': r.get('aparelho')}
        c['vezes'] += 1; c['ultimo'] = r.get('ts')
        c['canais'].add(r.get('canal') or 'teste'); c['versoes'].add(r.get('v') or '?')
        for k, campo in (('telas', 'tela'), ('acoes', 'acao')):
            v = (r.get(campo) or '').strip()
            if v: c[k][v] = c[k].get(v, 0) + 1
    out = []
    for c in C.values():
        c['grave'] = 'oficial' in c['canais'] or c['vezes'] >= URGENTE_VEZES
        c['tela'] = max(c['telas'], key=c['telas'].get) if c['telas'] else ''
        c['acao'] = max(c['acoes'], key=c['acoes'].get) if c['acoes'] else ''
        out.append(c)
    return sorted(out, key=lambda c: (not c['grave'], -c['vezes']))


def _nome_tela(t):
    v = (t or '').split(' · ')[0].strip()
    return NOMES.get(v, v.capitalize() if v else 'o app')


PERGUNTA = ('Você é a Stella, lendo um erro do app LaFouch (loja de óculos) para o dono, no jeito do Argus: frases curtas, sem exagero. '
            'Responda SÓ em JSON {"titulo": "até 28 letras, o que o dono viu (ex.: Venda não salvou)", "causa": "até 40 letras, a causa '
            'provável", "porque": "1 a 2 frases: o que no registro mostra isso", "certeza": 0 a 1}. Se não der para saber, certeza baixa. '
            'Nunca invente o que o registro não mostra.\nO REGISTRO: %s')


def le(caso, pensa=None):
    """a leitura do caso pela Stella (trabalho de dentro: a escada diz o motor). Sem certeza = fica o que as regras fixas sabem, dito "sem causa ainda"."""
    base = {'titulo': ('Erro em %s' % _nome_tela(caso['tela']))[:28], 'causa': SEM_CAUSA,
            'porque': 'O registro completo está com a sessão que for chamada.'}
    reg = {'erro': caso['erro'], 'ponto': caso['ponto'], 'tela': caso['tela'], 'ultimo_toque': caso['acao'], 'vezes': caso['vezes'],
           'canais': sorted(caso['canais']), 'versoes': sorted(caso['versoes']), 'pilha': (caso['pilha'] or '')[:1200]}
    try:
        if pensa is None:
            import escada
            pensa = lambda t: escada.pensa(t, aceita=lambda r: float(r.get('certeza', 0)) >= 0.7, prazo=60, uso='dentro')
        r = (pensa(PERGUNTA % reg) or {}).get('resposta')
    except Exception: r = None
    if not r: return base
    return {'titulo': str(r.get('titulo') or base['titulo'])[:28], 'causa': str(r.get('causa') or base['causa'])[:40],
            'porque': str(r.get('porque') or '')[:240] + ' O registro completo está com a sessão que for chamada.'}


QUEM_CONSERTA = 'ARGUS'   # quem conserta um caso do app: o Argus, com um olho dele (28/12: os olhos sem nome) (o botão "Quem conserta" da tela do caso chama este nome à mesa)


def pendencia(caso, leitura):
    """o caso como Pendência da Central (o que o app desenha na linha e na tela do caso)."""
    canal = 'LaFouch oficial' if 'oficial' in caso['canais'] else 'LaFouch Teste'
    return {'robo': 'argus', 'titulo': leitura['titulo'], 'sub': '%d %s desde %s' % (caso['vezes'], 'vez' if caso['vezes'] == 1 else 'vezes', _hora(caso['primeiro'])),
            'grave': caso['grave'], 'vezes': str(caso['vezes']), 'desde': _hora(caso['primeiro']), 'ultimo': _hora(caso['ultimo']),
            'aparelhos': '%s %s.' % (canal, ', '.join(sorted(caso['versoes']))), 'onde': _nome_tela(caso['tela']) + (', ' + caso['acao'] if caso['acao'] else ''),
            'caminho': 'Último toque antes do erro: %s.' % (caso['acao'] or 'nenhum registrado'), 'causa': leitura['causa'], 'porque': leitura['porque'],
            'quem': QUEM_CONSERTA}


def cuida(relatorios, caderno, pensa=None, ja=None):
    """o trabalho todo: agrupa, lê, e entrega o caso novo ou que mudou de contagem. ja = {id: vezes} já entregues. O caso só repetiu: vale a causa que ele já tem, e a
    Stella não é perguntada de novo; mudou de figura (ficou urgente, foi noutra tela, noutra versão), ou ainda não tem causa: ela lê outra vez"""
    ja = ja if ja is not None else {}; feitos = []
    for c in agrupa(relatorios):
        if ja.get(c['id']) == c['vezes']: continue
        figura = (c['id'], c['grave'], c['tela'], c['acao'], *sorted(c['canais']), *sorted(c['versoes']))
        leitura = _LEITURAS.get(figura) or le(c, pensa)
        if leitura['causa'] != SEM_CAUSA: _LEITURAS[figura] = leitura
        caderno.poe_pendencia(c['id'], pendencia(c, leitura)); ja[c['id']] = c['vezes']; feitos.append(c['id'])
    return feitos


def _busca(cad, colecao, **como):
    """uma busca na nuvem do escritório, com o crachá do Argus, pelo livro das cotas (base/livro_das_cotas.py) → [(o nome do documento, o que ele diz)]"""
    r = cad.chama('POST', cad.CENTRAL + ':runQuery', {'structuredQuery': {'from': [{'collectionId': colecao}], **como}})
    return [(x['document']['name'].split('/')[-1], valores.do_documento(x['document'], hora=str)) for x in r or [] if x.get('document')]


def _so(campo, op, valor): return {'where': {'fieldFilter': {'field': {'fieldPath': campo}, 'op': op, 'value': valor}}}


def traz(cad):
    """os relatórios que o app mandou (relatorios/). Este programa já leu antes: só a última hora é lida de novo, porque é nela que chega um novo, ou que a conta de um
    já lido sobe (o app só soma dentro da hora). Cada um conta 'vezes'"""
    ultimo = max((r.get('ts') or '' for r in _LIDOS.values()), default='')
    desde = _so('ts', 'GREATER_THAN_OR_EQUAL', {'timestampValue': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(valores.segundos(ultimo) - 3600))}) if ultimo else {}
    _LIDOS.update(_busca(cad, 'relatorios', select={'fields': [{'fieldPath': c} for c in CAMPOS]}, **desde))
    return [r for r in _LIDOS.values() for _ in range(max(1, int(r.get('vezes') or 1)))]


def ja(cad):
    """{id do caso: vezes} das pendências que o Argus já entregou (a regra deixa o robô ler só as SUAS: a busca pede robo == argus). O caso guardado com OUTRO "quem
    conserta" não conta como entregue: é entregue de novo com o nome de hoje (senão o botão da tela do caso chamaria quem não existe mais)"""
    return {n: int(p['vezes']) for n, p in _busca(cad, 'stellaPendencias', **_so('robo', 'EQUAL', {'stringValue': 'argus'}))
            if n.startswith('caso-') and p.get('quem') == QUEM_CONSERTA and str(p.get('vezes')).isdigit()}


def ronda(cad, pensa=None, log=print):
    """O ARGUS ACORDA E LÊ: traz os relatórios, junta em casos, e entrega só o que é novo ou mudou de contagem. Quem chama: o PC, ao ligar e quando a escuta ao vivo diz
    que chegou um erro (ciclo); com ele desligado, a máquina da nuvem, ao acordar e antes de dormir (functions: stellaRelatorio)"""
    feitos = cuida(traz(cad), cad, pensa=pensa, ja=ja(cad))
    if feitos: log('o Argus entregou %d caso(s) do gravador: %s' % (len(feitos), ', '.join(feitos)))
    return feitos
