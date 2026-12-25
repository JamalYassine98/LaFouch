import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O PROFESSOR LÊ A FOLHA (dono 18–19/12: "ele encher até certo ponto, e dali você faz" · "você prepara a escola, e espera a folha encher 100" ·
# o plano mestre: "quem atende é A MEMÓRIA… claude do plano da semana para ensinar a memória"). Desenho: work/esbocos/colheita-fila-de-entrada.
#   A FOLHA (memoria/estudo.folha) → A LIMPEZA (estudo.limpa) → O PROFESSOR (aqui: o Claude do plano da semana, pela escada — uso 'estudo
#   difícil' — lê uma folha cheia de cada vez, seguindo as orientações do dono, e diz de cada linha se SERVE e ONDE entra: o que a bibliotecária precisa
#   de quem lê, estudo.leu) → A ESCOLA (escola/entrada.entrada: o ensaio, a prova do novo, a prova de tudo) → A MEMÓRIA.
# Aqui não se guarda nem se prova nada: só a LEITURA. Cada passo fica marcado na própria folha — parar no meio e continuar segue dali.
# Roda como programa ao lado do plantão (a prova da escola troca a memória pela de ensaio enquanto dura: dentro do plantão a conversa leria o
# ensaio). Quem liga: o plantão (central/plantao.estudo_da_folha), quando o dono toca nos Controles da Stella ou a folha enche.
import os, json
sys.path[:0] = [casa.memoria(), casa.cerebro(), casa.escola(), casa.base()]
import estudo, bibliotecaria

LE = ('Você é o PROFESSOR da Stella, o cérebro de seis robôs de uma loja. Abaixo está A FOLHA: o que ela achou de novo e ainda NÃO entrou na '
      'memória. Leia TODAS as linhas e diga, de cada uma, se SERVE para entrar.\n\n%s'
      'COMO JULGAR:\n· não serve: o que é vago, errado, inventado, ou que não ensina nada a um robô que atende.\n'
      '· REGRA com "na memória, parecida": diga a relação com a parecida — "regra": 1 = diz o mesmo (não entra) · 2 = é outra ideia (entra '
      'separada) · 3 = a mesma ideia com um detalhe novo (escreva em "texto" UMA regra só, limpa, com as duas) · 4 = corrige ou contradiz '
      '(diga em "vale" qual fica: "nova" ou "velha"). REGRA sem parecida: 2.\n'
      '· FRASE e DÚVIDA RESPONDIDA: só "serve".\n· MATERIAL ESCOLAR (uma aula que ela escreveu e o dono aprovou): você vê só o que ela ACRESCENTA; o livro '
      'de antes continua inteiro ao lado, e a lista das ferramentas vai em cada pergunta. É aula de como ELA pensa e age com o dono, não de atender cliente. A nota '
      'quem dá é a prova, depois de você: serve, a menos que ensine algo ERRADO ou que se CONTRADIGA, ou que uma pergunta tenha a resposta certa errada — aí diga qual.\n· "errou na última prova": leve em conta — a linha já voltou da escola uma vez.\n\n'
      'A FOLHA:\n%s\n\nResponda SÓ com JSON: {"linhas": [{"id": "<o id da linha>", "serve": true ou false, "regra": 1 a 4, "texto": "", "vale": "", "porque": "<se não serve: o motivo, em uma frase>"}]} '
      '— uma entrada por linha da folha, com o id igual.')


def orientacoes():
    """AS ORIENTAÇÕES DO DONO À ESCOLA (o material, a lógica, a pedagogia, a didática — dono 19/12): o lugar onde o professor as lê, na
    memória (stellaAprendizado/orientacoes: linhas {'em', 'texto'}). Quem as escreve é a Stella na conversa com o dono (ainda por ligar):
    até lá, vazio."""
    try:
        import guarda
        return [x['texto'] for x in guarda.le('stellaAprendizado', 'orientacoes', os.path.join(os.path.dirname(estudo._arq()), 'orientacoes.jsonl')) if isinstance(x, dict) and x.get('texto')]
    except Exception: return []


def _material(v):
    """o material escolar como o professor o lê: o que o livro ganhou (as linhas que a aula de hoje não tem) e as perguntas novas com a resposta certa"""
    import entrada
    a = json.load(open(v['arquivo'], encoding='utf-8')); A = entrada._aulas(v['materia']); h = json.load(open(A[-1], encoding='utf-8')) if A else {'livro': ''}
    tinha = set(h['livro'].split('\n')); ja = {q['frase'] for k in ('prova', 'paralela') for q in h.get(k) or []}
    return '"%s", para a matéria %s. O QUE ENSINA DE NOVO:\n%s\nAS PERGUNTAS NOVAS:\n%s' % (v.get('titulo'), v['materia'], '\n'.join(l for l in a['livro'].split('\n') if l not in tinha),
        '\n'.join('- %s → certo: %s (%s)' % (' / '.join(q['frase'].split('CONVERSA:\n')[-1].split('\n\n')[0].split('\n')), json.dumps(q['gabarito'], ensure_ascii=False), q.get('o_que_olhar') or '') for k in ('prova', 'paralela') for q in a.get(k) or [] if q['frase'] not in ja))


def _conta(r):
    """o estudo contado em palavras: o que ela responde quando o dono pergunta como foi (ferramentas._andamento)"""
    E = r.get('escola') or {}; T = []
    for a in E.get('aulas') or []:
        if not a: continue
        T.append('a aula "%s": %s, com %d de %d certas (com o livro de antes eram %d)%s%s' % (a['titulo'], 'passou na prova e entrou na escola' if a['passou'] and not a.get('preso') else a['onde'] if a.get('preso') else 'não passou e voltou à folha',
                 a['certas'], a['total'], a['antes'], '; %d que ela acertava pioraram' % a['piorou'] if a['piorou'] else '', '; errou: ' + ' · '.join('"%s" (disse %s)' % (x['caso'], x['disse']) for x in a['errou'][:8]) if a['errou'] else ''))
    if E.get('frases'): T.append('%d situações novas de conversa: %d passaram na prova e entraram na memória, %d voltaram à folha (acertou %d de %d frases que nunca tinha visto)' % tuple(E['frases'][k] for k in ('linhas', 'entram', 'voltam', 'certas', 'de')))
    if E.get('linhas'): T.append('%d regras provadas, %d entraram' % (E['linhas'], E.get('entram', 0)))
    if r.get('nao_servem'): T.append('o professor leu e não aceitou: ' + '; '.join('"%s" (%s)' % (x.get('pergunta'), x.get('onde_parou')) for x in estudo.le() if x.get('id') in r.get('recusou', ())))
    return '; '.join(T) or r.get('fim') or 'nada para estudar'


def mostra(item):
    """uma linha da folha como o professor a vê: o novo, de quem veio, onde se penduraria (bibliotecaria.lugar) e o que errou na última prova"""
    v = item['novo']; t = v.get('tipo'); L = bibliotecaria.lugar(item)
    o_novo = (v.get('texto') if t == 'regra' else _material(v) if t == 'aula' else
              'a pessoa diz: %s → o robô responde: %s' % (' | '.join((v.get('colhido') or {}).get('jeitos') or [])[:300], ' | '.join((v.get('colhido') or {}).get('respostas') or [])[:400]) if t == 'frase' else
              'a frase "%s" %s' % (v.get('jeito'), 'é da situação "%s"' % v['certa'] if v.get('certa') else 'não é de nenhuma destas: %s' % ', '.join(v.get('nao') or [])))
    s = '[%s] %s · área %s · veio de %s\n  o novo: %s' % (item['id'], {'regra': 'REGRA', 'frase': 'FRASE', 'gaveta': 'DÚVIDA RESPONDIDA', 'aula': 'MATERIAL ESCOLAR'}.get(t, t), item.get('area'), v.get('de') or '?', o_novo)
    if (L.get('vizinha') or {}).get('texto'): s += '\n  na memória, parecida: "%s" (de %s)' % (L['vizinha']['texto'], L['vizinha'].get('de') or '?')
    if v.get('errou'): s += '\n  errou na última prova: %s' % '; '.join('%s — disse "%s"' % (e.get('caso'), (e.get('disse') or '')[:100]) for e in v['errou'])
    return s


def le(linhas, pensa=None, para=lambda: False):
    """o professor lê estas linhas da folha DE UMA VEZ e marca cada uma (estudo.leu) → (quantas servem, quantas não servem), ou None se ele
    não respondeu (o plano da semana cheio: a folha espera) ou se mandaram parar enquanto lia (nada é marcado). pensa = a prova troca."""
    import escada
    O = orientacoes()
    texto = LE % ('AS ORIENTAÇÕES DO DONO (valem acima de tudo):\n%s\n\n' % '\n'.join('· ' + o for o in O) if O else '', '\n'.join(mostra(x) for x in linhas))
    pen = pensa or (lambda t: escada.pensa(t, (), uso='estudo difícil', aceita=lambda j: isinstance(j.get('linhas'), list), prazo=escada.SEM_PRAZO))   # sem prazo (dono 21/12 20:14): demorou, a Central mostra e o dono pausa ou cancela
    r = pen(texto); j = r.get('resposta') if isinstance(r, dict) and 'resposta' in r else r
    if not j or para(): return None
    de = {str(x['id']): x for x in linhas}; serve, nao, guarda, porque = [], [], {}, {}
    for d in j.get('linhas') or []:
        x = de.get(str((d or {}).get('id')))
        if not x: continue
        if not d.get('serve'): nao.append(x['id']); porque[x['id']] = ' '.join(str(d.get('porque') or 'não disse por quê').split()); continue
        serve.append(x['id'])
        if x['novo'].get('tipo') == 'regra' and d.get('regra') in (1, 2, 3, 4):
            guarda[x['id']] = {'regra': d['regra'], 'texto': str(d.get('texto') or '').strip()[:300], 'vale': d.get('vale')}
    return (estudo.leu(serve, True, guarda) if serve else 0), (estudo.leu(nao, False, porque) if nao else 0)


def _tipo(x): return x['novo'].get('tipo')


def _vez(x):
    """A ORDEM DA FOLHA: a prioridade que a linha já traz (estudo: a aula e a conversa que veio de uma aula = 1 · a colheita = 3); no empate, a conversa antes da
    aula seguinte (24/12: o que a aula ensinou chega à conversa antes de abrir outra). As regras e as dúvidas, no fim: a prova de tudo delas é comprida."""
    return _tipo(x) not in ('aula', 'frase'), x.get('prioridade') or 3, _tipo(x) == 'aula'


def _junta(T, r):
    """a conta de uma volta somada à das outras: as aulas em fila, os números somados"""
    for k, v in (r or {}).items():
        if k == 'aulas': T.setdefault(k, []).extend(v)
        elif isinstance(v, dict): _junta(T.setdefault(k, {}), v)
        elif isinstance(v, (int, float)) and not isinstance(v, bool): T[k] = T.get(k, 0) + v
        else: T[k] = v
    return T


def estuda(para=lambda: False, log=print, pensa=None, prova=None):
    """O ESTUDO DA FOLHA, do começo ao fim → {'fim': como acabou, 'repetidas', 'servem', 'nao_servem', 'escola': o resumo da entrada}.
    para() = mandaram parar (o dono pausou ou cancelou): para entre um passo e o outro.
    EM VOLTAS (24/12, dono: "esta estudando mas estranhamente não ta fazendo nenhum exercicio" — o professor lia a folha inteira, 45 minutos, antes do
    1º): cada volta o professor lê UMA folha cheia (as aulas primeiro) e ela faz os exercícios do que já foi lido — as aulas, depois uma leva das
    conversas, por fim as regras. O que chega à folha no meio entra na volta seguinte. Cada linha, uma leitura e uma prova por estudo."""
    pode, motivo = estudo.aberto()
    if not pode: return {'fim': 'a folha espera: ' + motivo}
    if prova is None: import entrada; prova = lambda so: entrada.entrada(log=log, para=para, so=so)
    r = {'repetidas': 0, 'servem': 0, 'nao_servem': 0}; viu, fez = set(), set()
    while True:
        F = [x for x in estudo.folha(lidas=False) if x['id'] not in viu | fez]
        if F:
            r['repetidas'] += estudo.limpa(); F = sorted((x for x in estudo.folha(lidas=False) if x['id'] not in viu | fez), key=_vez)
            log('a folha: %d linhas esperam a leitura do professor' % len(F))
        if para(): return dict(r, fim='parou antes de ler tudo')
        if F:
            F = F[:estudo.CHEIA]; n = le(F, pensa, para)
            if n is None: return dict(r, fim='parou enquanto o professor lia' if para() else 'o professor não respondeu: a folha espera')
            viu |= {x['id'] for x in F}; lidas = {x['id'] for x in estudo.folha(lidas=True)}
            r['servem'] += n[0]; r['nao_servem'] += n[1]; r.setdefault('recusou', []).extend(x['id'] for x in F if x['id'] not in lidas); log('o professor leu: %d servem, %d não servem' % n)
        L = sorted((x for x in estudo.folha(lidas=True) if x['id'] not in fez), key=_vez)
        L = [x for x in L if _vez(x) == _vez(L[0])][:estudo.CHEIA] if L and not _vez(L[0])[0] else [] if F else L   # uma leva da vez de agora; só regras e dúvidas: depois de lida a folha toda
        if not L:
            if F: continue
            break
        if para(): return dict(r, fim='parou antes da prova')
        so = {x['id'] for x in L}; fez |= so; e = prova(so); parou = None in (e.get('aulas') or []) or e.get('frases', 0) is None
        r['escola'] = _junta(r.get('escola') or {}, e)
        if parou: return dict(r, fim='parou no meio da prova')
    return dict(r, fim='pronto', conta=_conta(r))


if __name__ == '__main__':   # quem roda é o plantão do PC (central/plantao.estudo_da_folha); para quando o estado deixa de ser 'estudando'
    sys.path.insert(0, casa.central()); import estuda as central
    import entrada, treina, supergerar, aula_ao_vivo; from fonte import ferramentas   # O PROGRAMA DO ESTUDO É O DO COMEÇO: ele dura horas e a pasta do projeto se atualiza embaixo dele; carregado pela metade, o novo e o velho se desencontravam (24/12 16:46: parou no meio)
    print(json.dumps(estuda(para=lambda: central.folha(casa.pc_central()).get('estado') != 'estudando', log=lambda t: print(t, flush=True)), ensure_ascii=False, default=str), flush=True)
