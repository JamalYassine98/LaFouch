# ARGUS · A LEITURA DOS ERROS (o gravador de bordo, parte 3 — aprovado pelo dono 06/12 00:32; work/esbocos/gravador/ESBOCO.md).
# O REGISTRO chega cru (relatorios/ da nuvem de teste: canal, v, tela, acao, erro, pilha, aparelho, ts — do Teste e, agora, do oficial);
# o Argus LÊ: junta os repetidos num CASO (a mesma mensagem no mesmo ponto do código = um caso, com a contagem), decide se é urgente,
# pede à Stella a causa provável (só os degraus grátis; pago só com o sim do dono) e entrega o caso como Pendência na Central
# (stellaPendencias, o lugar único dos avisos dos robôs). As regras fixas acham e agrupam; a IA só explica — e nunca dá nota a nada.
# Prova: work/stella/provas/prova_casos.py
import re, hashlib

URGENTE_VEZES = 3   # repetiu 3 vezes = urgente (um erro que volta não é acaso); no app OFICIAL, urgente desde a 1ª (é a loja de verdade)
NOMES = {'inicio': 'Início', 'vendas': 'Vendas', 'estoque': 'Peças', 'caixa': 'Caixa', 'clientes': 'Clientes', 'ajustes': 'Ajustes',
         'mesa': 'Stella', 'central': 'Central Stella', 'reuniao': 'Reunião', 'notif': 'Notificações'}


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
    import time, calendar
    try: return time.strftime('%H:%M', time.localtime(calendar.timegm(time.strptime((ts or '')[:19], '%Y-%m-%dT%H:%M:%S'))))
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
    base = {'titulo': ('Erro em %s' % _nome_tela(caso['tela']))[:28], 'causa': 'sem causa provável ainda',
            'porque': 'O registro completo está com a sessão que for chamada.'}
    reg = {'erro': caso['erro'], 'ponto': caso['ponto'], 'tela': caso['tela'], 'ultimo_toque': caso['acao'], 'vezes': caso['vezes'],
           'canais': sorted(caso['canais']), 'versoes': sorted(caso['versoes']), 'pilha': (caso['pilha'] or '')[:1200]}
    try:
        if pensa is None:
            import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'cerebro')); import escada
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
    """o trabalho todo: agrupa, lê (só os casos novos ou que mudaram de contagem) e entrega. ja = {id: vezes} já entregues."""
    ja = ja if ja is not None else {}; feitos = []
    for c in agrupa(relatorios):
        if ja.get(c['id']) == c['vezes']: continue   # nada novo neste caso: nem pergunta à Stella de novo
        caderno.poe_pendencia(c['id'], pendencia(c, le(c, pensa)))
        ja[c['id']] = c['vezes']; feitos.append(c['id'])
    return feitos


def _valor(v):   # um campo do Firestore → o valor
    for k in ('stringValue', 'booleanValue'):
        if k in v: return v[k]
    if 'integerValue' in v: return int(v['integerValue'])
    if 'doubleValue' in v: return v['doubleValue']
    if 'timestampValue' in v: return v['timestampValue']
    return None


def traz(cad):
    """os relatórios crus que o app mandou (relatorios/ da nuvem do escritório), lidos com o crachá do Argus pelo caderno da nuvem
    (base/cotas.py CadernoNuvem — o mesmo que já entrega as pendências). Cada um conta 'vezes' (o mesmo caso na mesma hora só soma)."""
    out, tok = [], ''
    while True:
        j = cad._http('GET', cad.FS_PEND + '/relatorios?pageSize=300' + ('&pageToken=' + tok if tok else ''))
        for d in j.get('documents', []):
            r = {k: _valor(v) for k, v in d.get('fields', {}).items()}
            out += [r] * max(1, int(r.get('vezes') or 1))   # o caso repetido na hora: cada vez conta (agrupa soma as vezes)
        tok = j.get('nextPageToken')
        if not tok: return out


def ja(cad):
    """{id do caso: vezes} das pendências que o Argus já entregou (a regra deixa o robô ler só as SUAS: a consulta pede robo == argus).
    O caso guardado com OUTRO "quem conserta" não conta como entregue: é entregue de novo com o nome de hoje (o nome de um olho mudou →
    o botão da tela do caso chamaria quem não existe mais)."""
    base = cad.FS_PEND.rsplit('/documents', 1)[0] + '/documents:runQuery'
    q = {'structuredQuery': {'from': [{'collectionId': 'stellaPendencias'}], 'where': {'fieldFilter': {'field': {'fieldPath': 'robo'}, 'op': 'EQUAL', 'value': {'stringValue': 'argus'}}}}}
    out = {}
    for x in cad._http('POST', base, q) or []:
        d = x.get('document') if isinstance(x, dict) else None
        if d and d['name'].split('/')[-1].startswith('caso-') and _valor(d.get('fields', {}).get('quem', {})) == QUEM_CONSERTA:
            try: out[d['name'].split('/')[-1]] = int(_valor(d.get('fields', {}).get('vezes', {})) or 0)
            except (TypeError, ValueError): pass
    return out


def ronda(cad, pensa=None, log=print):
    """O ARGUS CUIDA DOS ERROS (o gravador, parte 3 — ligada 12/12): traz os relatórios, junta em casos e entrega só o que é novo ou mudou
    de contagem. Quem chama: o escritório da nuvem ao acordar e antes de dormir (um relatório novo o acorda: functions, stellaRelatorio)."""
    feitos = cuida(traz(cad), cad, pensa=pensa, ja=ja(cad))
    if feitos: log('o Argus entregou %d caso(s) do gravador: %s' % (len(feitos), ', '.join(feitos)))
    return feitos

