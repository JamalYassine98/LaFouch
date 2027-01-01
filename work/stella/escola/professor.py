"""O PROFESSOR: o Claude do plano da semana lê a folha, uma folha cheia de cada vez, e ela faz as provas do que ele aceitou.

    ◇ o plano da semana está livre? → uma folha das dúvidas da colheita (separa_as_duvidas: a frase serve a várias situações; qual é a certa?)
    → em voltas, até não sobrar linha sem leitura nem prova:
        tira o repetido (folha.limpa) → lê (le): de cada linha, ◇ serve? e onde ela se penduraria na memória (folha.leu)
        → a leva da vez vai às provas (provas_da_folha): as aulas, depois as conversas, por fim as dúvidas respondidas e as regras. Ela errou a prova de uma aula: ele ajusta uma cópia do livro
          (ajusta_o_livro), e ela faz de novo
    → conta como foi

AS ORIENTAÇÕES DO SENHOR valem acima de tudo (orientacoes). O que já foi lido fica marcado na própria folha: parar no meio e continuar segue dali. Roda como programa ao lado do plantão
(central/estudo_da_folha o liga), porque a prova da regra troca a memória pela de ensaio enquanto dura. É a página "O CAMINHO DE UMA AULA" do circuito.

    python3 professor.py                              o estudo (só o plantão o liga, quando o senhor manda ou a folha enche)
    python3 professor.py orienta "aprende: <o que>"   uma orientação do senhor à escola · "esquece: <o que>" a tira · sem nada, mostra as de agora"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json
import ajusta_o_livro, cadernos, estudo, materias, prova_da_aula, provas_da_folha, saber_novo, folha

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
SEPARA = ('Você é o PROFESSOR da Stella, o cérebro de seis robôs de uma loja. Cada FRASE abaixo foi colhida em mais de uma situação, e por isso não ensina nenhuma. Diga de qual delas a frase É, lida sozinha, '
          'sem nada antes.\n\n%sCOMO JULGAR:\n· leia o sentido da frase inteira, e do que cada situação trata. Palavra parecida não basta.\n'
          '· uma das situações é exatamente o que a frase diz, e as outras pedem mais do que ela diz? É essa.\n'
          '· sozinha, a frase serve igual a duas ou mais? Responda 0: ela não ensina a separá-las.\n\n'
          'AS FRASES:\n%s\n\nResponda SÓ com JSON: {"linhas": [{"id": "<o id>", "certa": <o número da situação, ou 0>}]} — uma entrada por frase, com o id igual.')
ESCOLA = 'escola'                # de quem são as orientações do senhor, no caderno das lições
NOMES = {'regra': 'REGRA', 'frase': 'FRASE', 'gaveta': 'DÚVIDA RESPONDIDA', 'aula': 'MATERIAL ESCOLAR'}      # o tipo da linha, como ele o lê


# ── A FOLHA, COMO ELE A LÊ ──────────────────────────────────────────────────────────────────────

def orientacoes():
    """AS ORIENTAÇÕES DO SENHOR À ESCOLA (o material, a lógica, a pedagogia), que valem acima de tudo: são lições dele, no mesmo caderno das outras, com o nome da escola no lugar do de um robô. Ele as dá e as
    tira como as outras: "aprende: …", "esquece: …" (ordens_do_dono)"""
    return [l['texto'] for l in cadernos.le('licoes.jsonl') if l.get('robo') == ESCOLA and l.get('de') == 'dono' and l.get('estado') == 'aprovada']


def as_orientacoes():
    """como ele as lê, na frente de tudo"""
    O = orientacoes(); return 'AS ORIENTAÇÕES DO DONO (valem acima de tudo):\n%s\n\n' % '\n'.join('· ' + o for o in O) if O else ''


def _a_aula(v):
    """o material escolar: as linhas do livro que a aula de agora não tem, e as perguntas novas com a resposta certa"""
    a, agora = json.load(open(v['arquivo'], encoding='utf-8')), materias.a_de_agora(v['materia'], v['nome'])[1]
    tinha, ja = set(agora.get('livro', '').split('\n')), {q['frase'] for q in materias.perguntas(agora)}
    return '"%s", para a matéria %s. O QUE ENSINA DE NOVO:\n%s\nAS PERGUNTAS NOVAS:\n%s' % (v.get('titulo'), v['materia'], '\n'.join(l for l in a['livro'].split('\n') if l not in tinha),
        '\n'.join('- %s → certo: %s (%s)' % (' / '.join(prova_da_aula.a_conversa(q).split('\n')), json.dumps(q['gabarito'], ensure_ascii=False), q.get('o_que_olhar') or '') for q in materias.perguntas(a) if q['frase'] not in ja))


def _o_novo(v):
    """o que a linha traz"""
    t, C = v.get('tipo'), v.get('colhido') or {}
    if t == 'regra': return v.get('texto')
    if t == 'aula': return _a_aula(v)
    if t == 'frase': return 'a pessoa diz: %s → o robô responde: %s' % (' | '.join(C.get('jeitos') or [])[:300], ' | '.join(C.get('respostas') or [])[:400])
    return 'a frase "%s" %s' % (v.get('jeito'), 'é da situação "%s"' % v['certa'] if v.get('certa') else 'não é de nenhuma destas: %s' % ', '.join(v.get('nao') or []))


def mostra(linha):
    """uma linha da folha: o novo, de quem veio, a parecida que a memória já tem (saber_novo.lugar) e o que errou na última prova"""
    v = linha['novo']; t = v.get('tipo'); parecida = saber_novo.lugar(linha).get('vizinha') or {}
    s = '[%s] %s · área %s · veio de %s\n  o novo: %s' % (linha['id'], NOMES.get(t, t), linha.get('area'), v.get('de') or '?', _o_novo(v))
    if parecida.get('texto'): s += '\n  na memória, parecida: "%s" (de %s)' % (parecida['texto'], parecida.get('de') or '?')
    if v.get('errou'): s += '\n  errou na última prova: %s' % '; '.join('%s — disse "%s"' % (e.get('caso'), (e.get('disse') or '')[:100]) for e in v['errou'])
    return s


# ── A LEITURA ───────────────────────────────────────────────────────────────────────────────

def le(linhas, para=lambda: False):
    """ele lê estas linhas de uma vez, e cada uma fica marcada na folha → (quantas servem, quantas não), ou None: não respondeu, ou mandaram parar enquanto lia (nada é marcado)"""
    resposta = _pergunta(LE % (as_orientacoes(), '\n'.join(mostra(x) for x in linhas)), 'estudo difícil')
    if not resposta or para(): return None
    serve, lugar, porque = o_que_ele_disse(linhas, resposta)
    return (folha.leu(serve, True, lugar) if serve else 0), (folha.leu(list(porque), False, porque) if porque else 0)


def _pergunta(texto, uso):
    """sem prazo: demorou, a Central mostra, e o senhor pausa ou cancela"""
    import escada; return escada.pensa(texto, (), uso=uso, aceita=lambda j: isinstance(j.get('linhas'), list), prazo=escada.SEM_PRAZO)['resposta']


def separa_as_duvidas(para=lambda: False):
    """AS FRASES QUE SERVEM A VÁRIAS SITUAÇÕES: uma folha por estudo, que são muitas; ele diz de qual é cada uma, e ela vai à prova da escolha → quantas ele separou, ou None: não respondeu, ou mandaram
    parar (nada é marcado)"""
    import fichas; D = {}
    for x in folha.duvidas():
        opcoes, F = fichas.escolhas(x['fichas'])
        if opcoes: D[str(x['id'])] = (x, opcoes, F)
    if not D: return 0
    r = _pergunta(SEPARA % (as_orientacoes(), '\n'.join('[%s] a frase: "%s"\n%s' % (i, x['jeito'], opcoes) for i, (x, opcoes, _) in D.items())), 'estudo')
    if not r or para(): return None
    certas = {}
    for d in r['linhas']:
        x, _, F = D.get(str((d or {}).get('id'))) or (None, None, []); k = str((d or {}).get('certa', ''))
        if x and k.isdigit() and int(k) <= len(F): certas[x['id']] = F[int(k) - 1]['assunto'] if int(k) else None
    return folha.separou(certas, casa.STELLA)


def o_que_ele_disse(linhas, resposta):
    """◇ SERVE? linha por linha → ([as que servem], {a regra: o lugar dela na memória}, {a que não serve: o porquê}). A que ele esqueceu fica sem marca"""
    de = {str(x['id']): x for x in linhas}; serve, lugar, porque = [], {}, {}
    for d in resposta.get('linhas') or []:
        x = de.get(str((d or {}).get('id')))
        if not x: continue
        if not d.get('serve'): porque[x['id']] = ' '.join(str(d.get('porque') or 'não disse por quê').split()); continue
        serve.append(x['id'])
        if _tipo(x) == 'regra' and d.get('regra') in (1, 2, 3, 4): lugar[x['id']] = {'regra': d['regra'], 'texto': str(d.get('texto') or '').strip()[:300], 'vale': d.get('vale')}
    return serve, lugar, porque


# ── A VEZ DE CADA UMA ───────────────────────────────────────────────────────────────────────

def _tipo(x): return x['novo'].get('tipo')


def _vez(x):
    """a aula e a conversa que veio numa aula na frente (a prioridade da linha), a conversa antes da aula seguinte; as regras e as dúvidas, no fim: a prova delas é comprida"""
    return _tipo(x) not in ('aula', 'frase'), x.get('prioridade') or 3, _tipo(x) == 'aula'


def por_ler(fora): return sorted((x for x in folha.esperam(lidas=False) if x['id'] not in fora), key=_vez)


def a_leva(fora, falta_ler):
    """as que vão às provas agora: uma leva de aulas, ou de conversas. As regras e as dúvidas, só depois de lida a folha toda"""
    L = sorted((x for x in folha.esperam(lidas=True) if x['id'] not in fora), key=_vez)
    if L and _tipo(L[0]) in ('aula', 'frase'): return [x for x in L if _vez(x) == _vez(L[0])][:folha.CHEIA]
    return [] if falta_ler else L


# ── O ESTUDO ────────────────────────────────────────────────────────────────────────────────

def estuda(para=lambda: False, log=print):
    """O ESTUDO DA FOLHA, do começo ao fim → {'fim': como acabou, 'repetidas', 'servem', 'nao_servem', 'recusou': [ids], 'separadas': as dúvidas que ele respondeu, 'escola': a conta das provas,
    'conta': em palavras}. para() = o senhor pausou ou cancelou: para entre um passo e o outro. Cada linha, uma leitura e uma prova por estudo; a que chega no meio entra na volta seguinte"""
    pode, motivo = estudo.aberto()
    if not pode: return {'fim': 'a folha espera: ' + motivo}
    r = {'repetidas': 0, 'servem': 0, 'nao_servem': 0}; leu, provou = set(), set(); folha.sem_categoria()
    while True:
        F = por_ler(leu | provou)
        if F: r['repetidas'] += folha.limpa(); F = por_ler(leu | provou); log('a folha: %d linhas esperam a leitura do professor' % len(F))
        if para(): return dict(r, fim='parou antes de ler tudo')
        if F:
            F = F[:folha.CHEIA]; n = le(F, para)
            if n is None: return dict(r, fim='parou enquanto o professor lia' if para() else 'o professor não respondeu: a folha espera')
            leu |= {x['id'] for x in F}; aceitas = {x['id'] for x in folha.esperam(lidas=True)}
            r['servem'] += n[0]; r['nao_servem'] += n[1]; r.setdefault('recusou', []).extend(x['id'] for x in F if x['id'] not in aceitas); log('o professor leu: %d servem, %d não servem' % n)
        L = a_leva(provou, falta_ler=bool(F))
        if not L and not F:
            if 'separadas' in r: return dict(r, fim='pronto', conta=conta(r))
            r['separadas'] = separa_as_duvidas(para) or 0; log('o professor respondeu a %d dúvidas da colheita' % r['separadas']); continue
        if not L: continue
        if para(): return dict(r, fim='parou antes da prova')
        ids = {x['id'] for x in L}; provou |= ids
        try: e = provas_da_folha.faz_as_provas(log=log, para=para, so=ids, ajusta=ajusta_o_livro.faz)
        except Exception as x: r['caiu'] = '%s: %s' % (type(x).__name__, str(x)[:200]); log('uma leva de provas não rodou, e espera o próximo estudo: ' + r['caiu']); continue
        r['escola'] = _soma(r.get('escola') or {}, e)
        if None in (e.get('aulas') or []) or None in (e.get('frases', 0), e.get('duvidas', 0)): return dict(r, fim='parou no meio da prova')


def _soma(T, r):
    """a conta de uma volta somada à das outras: as aulas em fila, os números somados"""
    for k, v in (r or {}).items():
        if k == 'aulas': T.setdefault(k, []).extend(v)
        elif isinstance(v, dict): _soma(T.setdefault(k, {}), v)
        elif isinstance(v, (int, float)) and not isinstance(v, bool): T[k] = T.get(k, 0) + v
        else: T[k] = v
    return T


def conta(r):
    """o estudo em palavras: o que ela responde quando o senhor pergunta como foi (fonte/agora.andamento)"""
    E = r.get('escola') or {}; T = [_conta_da_aula(a) for a in E.get('aulas') or [] if a]
    if E.get('frases'): T.append('%d situações novas de conversa: %d passaram na prova e entraram na memória, %d não passaram (acertou %d de %d frases que nunca tinha visto)' % tuple(E['frases'][k] for k in ('linhas', 'entram', 'voltam', 'certas', 'de')))
    if E.get('duvidas'): T.append('%d dúvidas respondidas: %d ensinaram, %d não' % tuple(E['duvidas'][k] for k in ('linhas', 'entram', 'voltam')))
    if E.get('linhas'): T.append('%d regras provadas, %d entraram' % (E['linhas'], E.get('entram', 0)))
    if r.get('nao_servem'): T.append('o professor leu e não aceitou: ' + '; '.join('"%s" (%s)' % (x.get('pergunta'), x.get('onde_parou')) for x in folha.le() if x.get('id') in r.get('recusou', ())))
    if r.get('caiu'): T.append('uma parte das provas não rodou, e espera o próximo estudo (%s)' % r['caiu'])
    return '; '.join(T) or ('nada para estudar' if r.get('fim') is None else r['fim'])


def _conta_da_aula(a):
    """no que deu, quantas ela acertou, e o que errou"""
    if a.get('caiu'): return 'a aula "%s": %s' % (a['titulo'], a['caiu'])
    ajustou = any(c.get('ficou') for c in a['copias']); como = a['onde'] if a.get('preso') or not a['passou'] else 'passou na prova e entrou na escola' + (', com a cópia que o professor ajustou' if ajustou else '')
    return 'a aula "%s": %s, com %d de %d certas (com o livro de antes eram %d)%s%s' % (a['titulo'], como, a['certas'], a['total'], a['antes'], '; %d que ela acertava pioraram' % a['piorou'] if a['piorou'] else '',
        '; errou: ' + ' · '.join('"%s" (disse %s)' % (x['caso'], x['disse']) for x in a['errou'][:8]) if a['errou'] else '')


# ── A LINHA DE COMANDO ──────────────────────────────────────────────────────────────────────────

def _liga():
    """o estudo, ligado pelo plantão: para quando o estado deixa de ser 'estudando'. A última linha é o resultado, que a conversa lê: também quando ele cai"""
    import estudo_da_folha
    import aula_ao_vivo, prova_da_conversa, prova_da_escolha, supergerar, treino_aula; from fonte import ferramentas      # tudo é carregado já: o estudo dura horas, e a pasta do projeto se atualiza embaixo dele (o novo e o velho não se encontram)
    try: r = estuda(para=lambda: estudo_da_folha.estado(casa.pc_central()).get('estado') != 'estudando', log=lambda t: print(t, flush=True))
    except Exception as e: import traceback; traceback.print_exc(); r = {'fim': 'o estudo caiu, e a folha espera: %s: %s' % (type(e).__name__, str(e)[:300])}
    print(json.dumps(r, ensure_ascii=False, default=str), flush=True)


if __name__ == '__main__':
    if sys.argv[1:2] == ['orienta']: import ordens_do_dono; print(ordens_do_dono.cumpre(ESCOLA, ' '.join(sys.argv[2:])) or '\n'.join('· ' + o for o in orientacoes()) or 'Nenhuma orientação ainda.')
    elif not sys.argv[1:]: _liga()
    else: sys.exit('uso: professor.py | professor.py orienta ["aprende: …" · "esquece: …"]')
