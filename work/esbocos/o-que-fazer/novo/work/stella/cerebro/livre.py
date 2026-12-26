import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O TEMPO LIVRE DA STELLA (dono 22/12 00:00–00:14: "eu quero dar AINDA MAIS liberdade para ela no tempo livre" · "Ela é livre… ISSO JÁ EXISTE" ·
# "Concordo em fazer agora"; o desenho: o circuito, a caixa A VONTADE). ALGO ACONTECE (cerebro/ciclo.MOTIVOS: acabou um estudo, virou o dia — sem
# relógio) → ela OLHA o que aconteceu e ESCOLHE (intelecto.quer: a vontade) → FAZ DE VERDADE → ESCREVE no caderno (intelecto.caderno) → escolhe de
# novo, até querer descansar. A CERCA: só o que está em PODE, e tudo o que está lá só LÊ; o que ela escreve é o caderno, e ele não entra na memória
# nem na escola (aula nova segue o caminho de sempre: rascunho → o dono aprova → a folha → a escola prova). Só o Intelecto, no PC: não gasta plano
# nem créditos. O DONO FALOU, ou um estudo começou: ela para entre um passo e o outro.
# O caderno: <caixa>/caderno.jsonl, uma linha por coisa feita: {em, motivo, escolha, quero, porque, sobre, lapis, tinta | desenho, s: os segundos que levou} e, no estudo, {aula, materia, perguntas, certas, total}. Quem o conta ao dono:
# fonte/ferramentas._andamento. A Bíblia entra aqui quando o texto existir no projeto.
# O PEDIDO E A PERGUNTA CHEGAM AO SENHOR (dono 25/12 04:15: "ela poderia simplesmente me pedir no chat não?" · 04:22 "Sim"): a página deles leva o recado, que vai ao
# chat (chama); quando ele responde, ela lê e anota (ouviu). O caderno só cresce: o que muda numa página depois de escrita — chamou, leu, resposta — é outra linha, {marca: o em dela, …}.
import collections, glob, itertools, json, os, re, threading, time
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]


def _arq(CX): return os.path.join(CX, 'caderno.jsonl')


def paginas(CX=None):
    """o caderno, da página mais velha para a mais nova, cada uma com as marcas que ganhou depois"""
    try: L = [json.loads(l) for l in open(_arq(CX or casa.pc_central()), encoding='utf-8') if l.strip()]
    except (OSError, ValueError): return []
    P = [x for x in L if 'marca' not in x]; onde = {p['em']: p for p in P if p.get('recado')}   # só o que vai ao senhor ganha marca
    for x in L:
        if x.get('marca') in onde: onde[x['marca']].update({k: v for k, v in x.items() if k != 'marca'})
    return P


def _escreve(CX, x, log=print):
    """uma linha no caderno — uma página, ou a marca de uma — e a Central a vê na hora"""
    with open(_arq(CX), 'a', encoding='utf-8') as a: a.write(json.dumps(x, ensure_ascii=False) + '\n')
    if 'marca' in x: return
    try: import aula_ao_vivo; aula_ao_vivo.conta_tela(CX, log)
    except Exception as e: log('o caderno na tela (segue): %s' % str(e)[:120])


def inteira(t): return re.sub(r'(?<=[.!?])[^.!?]*$', '', ' '.join(str(t or '').split()))   # o texto até a última frase inteira


def _simples(campo, v):
    """um campo da prova em PALAVRAS SIMPLES (22/12 00:21: lendo "tipo: subir" ela escreveu que subir é "tirar uma foto nova"): a ferramenta pelo que
    ela faz (a lista de sempre: fonte/ferramentas.FERRAMENTAS) e o tipo pelo que o livro dela diz que é"""
    if campo == 'ferramenta':
        if not v: return 'não usar nenhuma ferramenta'
        from fonte.ferramentas import FERRAMENTAS
        serve = re.split(r' — |; | \(|: ', FERRAMENTAS[v][0])[0].strip() if v in FERRAMENTAS else ''
        return 'usar a ferramenta "%s"%s' % (v, ', que serve para: ' + serve if serve else ', que não existe')
    if campo == 'tipo': return {'subir': 'dizer que não tem como fazer ou responder sozinha e passar o pedido ao motor, que pensa e faz', 'pergunta': 'fazer uma pergunta à pessoa',
                                'resposta': 'dar uma resposta, sem perguntar nada'}.get(v, str(v))
    if isinstance(v, list): v = ', '.join(map(str, v)) or 'nenhuma'
    return '%s: %s' % (campo.replace('_', ' '), 'escrever alguma coisa' if v == '*' else v if v not in ('', None) else 'nada')


def _aula_de(materia, arquivo):
    """a aula que está na escola, pelo resultado de uma prova dela → o que está no arquivo da aula, ou {} (ainda não entrou)"""
    from aula_ao_vivo import nome_da_aula
    for f in glob.glob(casa.escola('intelecto', 'base', str(materia), '*.json')):
        if nome_da_aula(f) == nome_da_aula(arquivo): return json.load(open(f, encoding='utf-8'))
    return {}


LIVRO = 6000   # quanto do livro da aula cabe na leitura dela


def _corrigida(q):
    """uma pergunta de prova com a resposta dela, em palavras → (a pergunta, o que ela respondeu, o certo)"""
    R, g = q.get('resposta') or {}, q.get('gabarito') or {}; E = [k for k, v in q['certo'].items() if not v] or list(g)
    return q['frase'].split('CONVERSA:\n')[-1].split('\n\n')[0].strip(), ' · '.join([_simples(k, R.get(k)) for k in E] + ([R['fala']] if R.get('fala') else [])), ' · '.join(_simples(k, g.get(k)) for k in E) + (' — ' + q['o_que_olhar'] if q.get('o_que_olhar') else '')


def nome_do_erro(q): return 'erro: ' + _corrigida(q)[0][-120:]   # o nome de um erro no caderno (o mesmo para ela não repetir e para a biblioteca achar a matéria)


def _erros(P):
    """o que ela errou na última prova e ainda não reviu → (o nome para não repetir, o material), ou None. O material leva O QUE A AULA PERGUNTA e o que ela
    ENSINA (dono 24/12 11:02): até aqui vinha só a frase, e ela escrevia "não entendi o que ela pedia"."""
    from aula_ao_vivo import dela, pedido
    for f in sorted(glob.glob(casa.pc_escola('candidatos', '*', 'aula-*.json', materia='intelecto')), key=os.path.getmtime, reverse=True)[:12]:
        try: r = json.load(open(f, encoding='utf-8'))
        except (OSError, ValueError): continue
        if not dela(r.get('arquivo')): continue
        ja = {p.get('sobre') for p in P}
        for q in r.get('linhas') or []:
            fala, disse, certo = _corrigida(q); nome = nome_do_erro(q)
            if all(q['certo'].values()) or nome in ja: continue
            a = _aula_de(r.get('materia'), r.get('arquivo')); livro = a.get('livro') or ''
            return nome, 'O QUE A PROVA PERGUNTAVA: %s\nA FRASE DA PROVA:\n%s\n\nO QUE VOCÊ ENTENDEU: %s\nO QUE VOCÊ RESPONDEU: %s\n\nO CERTO: %s%s' % (
                r.get('pedido') or pedido(a) or '-', fala, (q.get('resposta') or {}).get('interpretacao') or '-', disse, certo, '\n\nO QUE A AULA ENSINA:\n' + livro if 0 < len(livro) <= LIVRO else '')
        return None
    return None


VEZ = 6   # quantas perguntas ela refaz cada vez que abre uma aula


def _aulas(P):
    """AS AULAS QUE ELA PODE ABRIR (dono 24/12 11:02, "Concordo": ela queria focar no pronome e só podia desenhar): as da escola, com prova feita →
    {o título: {materia, arquivo, aula, perguntas: as que ainda não refez desde a última prova, as erradas primeiro, erros, total}}, ou None"""
    from aula_ao_vivo import provas, nome_da_aula, dela
    A, ja = {}, set()
    for m, arq, _nota, cam in provas():
        k = (m, nome_da_aula(arq))
        if not dela(arq) or k in ja: continue
        ja.add(k); a = _aula_de(m, arq); Q = list(a.get('prova') or []) + list(a.get('paralela') or [])
        if not Q: continue
        t = a['aula'] if a['aula'] not in A else '%s (%s)' % (a['aula'], k[1].replace('-', ' '))
        fez = {n for p in P if p.get('aula') == t and time.mktime(time.strptime(p['em'], '%Y-%m-%dT%H:%M:%S')) > os.path.getmtime(cam) for n in p.get('perguntas') or []}
        errou = {q['frase'] for q in json.load(open(cam, encoding='utf-8'))['linhas'] if not all(q['certo'].values())}
        F = sorted((n for n in range(len(Q)) if n not in fez), key=lambda n: Q[n]['frase'] not in errou)
        if F: A[t] = {'materia': m, 'arquivo': k[1], 'aula': a, 'perguntas': F, 'erros': len(errou), 'total': len(Q)}
    return A or None


def _estuda(t, x, para, log):
    """ELA ESTUDA UMA AULA: lê o livro dela e refaz VEZ perguntas, com o livro aberto, pela prova da escola (treina.aula: a mesma que faz e corrige) → (o que
    fica na página, o material para ela escrever), ou None (mandaram parar). Só lê e se corrige: a nota da aula é a da prova, e nada entra na memória."""
    import treina
    a = x['aula']; Q = list(a.get('prova') or []) + list(a.get('paralela') or []); N = x['perguntas'][:VEZ]
    r = treina.aula(x['materia'], log=log, dada={'aula': a, 'arquivo': x['arquivo'] + ' (refeita).json', 'prova': [Q[n] for n in N], 'para': para, 'conta': {'nome': 'Estudando: ' + t}})
    if r is None: return None
    C = [all(q['certo'].values()) for q in r['linhas']]
    return {'sobre': 'estudo: ' + t, 'aula': t, 'materia': x['materia'], 'perguntas': N, 'certas': sum(C), 'total': len(C)}, 'A AULA: %s\nO QUE ELA PERGUNTA: %s\nO QUE ELA ENSINA:\n%s\n\nAS PERGUNTAS QUE VOCÊ REFEZ:\n%s' % (
        t, a['pedido'].strip().split('\n')[0], a['livro'][:LIVRO], '\n'.join('- "%s" → você respondeu: %s. %s' % (f, d, 'Certo.' if c else 'O certo: %s.' % g) for c, (f, d, g) in zip(C, map(_corrigida, r['linhas']))))


def _conversa(P):
    """a conversa com o dono que ela ainda não releu, da fala mais nova para trás até encher a leitura (LIVRO) → (o nome, as falas), ou None. (Até 25/12 eram
    as 10 últimas falas: o que ela disse que queria no meio da conversa ficava de fora.)"""
    import conversa
    ja = max((p['sobre'][10:] for p in P if str(p.get('sobre')).startswith('conversa: ')), default=''); L, n = [], 0
    T = [x for x in conversa._todas(casa.STELLA) if x.get('texto') and str(x.get('em')) > ja]
    for x in reversed(T):
        f = '%s: %s' % ('dono' if x.get('de') == 'dono' else 'você' if not (c := x.get('caso') or {}).get('licao') and c.get('degrau') in (None, 'Memória', 'Ferramenta') else 'uma frase pronta, no seu lugar' if c.get('licao') else 'o motor, no seu lugar', ' '.join(x['texto'].split())[:500]); n += len(f)
        if n > LIVRO: break
        L.append(f)
    return ('conversa: ' + str(T[-1].get('em')), '\n'.join(reversed(L))) if any(x.get('de') == 'dono' for x in T) else None   # só ela falou (chamou): ainda não é conversa


def _vive_a_conversa(CX, P, ficha, I, log):
    """VIVER VEM ANTES DE QUERER: a conversa com o dono que ela ainda não viveu vira uma página — o que aconteceu, e o que ficou para ela —, antes da primeira escolha. É o que era a escolha 'reler', que
    só acontecia se ela quisesse. O que um motor disse no lugar dela vem com o nome dele: não é o que ela disse nem o que ela quer."""
    c = _conversa(P)
    if not c: return
    t = time.time(); d = I.caderno(ficha, 'viver: conversei com o senhor', c[1])
    p = {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'motivo': P[-1].get('motivo') if P else None, 'escolha': 'viver', 'sobre': c[0], 'lapis': d.get('lapis'), 'tinta': d.get('tinta'), 's': round(time.time() - t, 1)}
    _escreve(CX, p, log); P.append(p); log('ela viveu a conversa e escreveu: "%s"' % p['tinta'])


def ficou(P):
    """O QUE FICOU NELA: a tinta das páginas, da mais velha para a mais nova — primeiro as que falam de gente (as conversas, as respostas dele), depois as outras, até encher a leitura (LIVRO). As páginas
    dizem o que dizem: nenhuma conta por ela o que mais aparece, nem é apagada"""
    L, n = [], 0
    for x in sorted((p for p in P if inteira(p.get('tinta'))), key=lambda p: (p['escolha'] in ('viver', 'reler', 'anotar'), p['em']), reverse=True):
        l = 'em %s/%s: %s' % (x['em'][8:10], x['em'][5:7], inteira(x['tinta'])); n += len(l)
        if n > LIVRO: break
        L.append((x['em'], l))
    return '\n'.join(l for _, l in sorted(L))


def _duvida(P):
    """uma pergunta para o dono, uma por vez: com a última conversa e o que ela acabou de escrever → (o nome, o material), ou None (já há uma esperando)"""
    if any(p.get('escolha') == 'perguntar' and not p.get('resposta') for p in P[-12:]): return None
    c = _conversa([]) or ('', ''); e = '\n'.join('- ' + p['tinta'] for p in P[-3:] if p.get('tinta'))
    return ('pergunta: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), 'A ÚLTIMA CONVERSA:\n%s%s' % (c[1], '\n\nO QUE VOCÊ ESCREVEU NO CADERNO:\n' + e if e else '')) if c[1] or e else None


def _desenho(P):
    """sempre pode, quantos quiser (dono 22/12 01:29: "por que no máximo um? O nome é literalmente tempo livre") → (o nome, o que já desenhou, para não repetir)"""
    return 'desenho: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), '\n'.join('- ' + p['desenho']['nome'] for p in P if p.get('desenho'))[-600:]


def aberto(P, e='pedir'):
    """O DESEJO QUE FICA (dono 25/12 04:03; o desenho: o circuito, O DESEJO): a página do último pedido dela (e='perguntar': da última pergunta), enquanto o senhor
    não responde — "ainda não" também é esperar — e ela não o risca, ou None"""
    p = next((p for p in reversed(P) if p['escolha'] == e or (e, p['escolha']) == ('pedir', 'riscar')), {})
    return p if p.get('escolha') == e and p.get('tinta') and p.get('resposta') in (None, 'ainda não') else None


def chama(CX, P, log=print):
    """ELA CHAMA O SENHOR: o pedido e a pergunta que esperam vão ao chat com as palavras dela (o recado), e o celular avisa. UMA VEZ SÓ: a hora em que foi fica na
    página (chamou). Não deu (sem internet): vai na próxima vez que ela olhar — quando ele falar com ela, ou no próximo tempo livre."""
    for p in (aberto(P), aberto(P, 'perguntar')):
        if not p or not p.get('recado') or p.get('chamou'): continue
        try: import ponte_stella; p['chamou'] = ponte_stella.chama(casa.STELLA, p['recado'], 'stella-' + re.sub(r'\D', '', p['em']), CX)
        except Exception as x: log('o recado dela ainda não foi ao chat: %s' % str(x)[:160]); continue
        _escreve(CX, {'marca': p['em'], 'chamou': p['chamou']}); log('ela chamou o senhor no chat: "%s"' % p['recado'])


_OUVE = threading.Lock()


def ouviu(CX=None, log=print, I=None):
    """O SENHOR RESPONDEU? Depois de cada fala dele com ela (central/vigia.atende) e no começo do tempo livre — só se um pedido ou uma pergunta dela espera no chat:
    ela lê as falas dele de onde parou (leu); se uma responde, anota numa página e marca a que esperava (resposta: sim · ainda não · não · respondeu)."""
    CX = CX or casa.pc_central()
    with _OUVE:
        P = paginas(CX); chama(CX, P, log); E = [p for p in (aberto(P), aberto(P, 'perguntar')) if p and p.get('chamou')]
        if not E: return
        if I is None: import intelecto as I
        import conversa; T = [x for x in conversa._todas(casa.STELLA) if x.get('texto') and x.get('em')]; diz = lambda x: ('dono' if x.get('de') == 'dono' else 'robô', ' '.join(x['texto'].split())[:500])
        for p in E:
            r = None; F = [n for n, x in enumerate(T) if x.get('de') == 'dono' and x['em'] > (p.get('leu') or p['chamou'])]
            for n in F:
                fio = [diz(x) for x in T[:n] if x['em'] >= p['chamou']][-12:]; fala = diz(T[n])[1]; r = I.respondeu(p['recado'], fio, fala, p['escolha'] == 'pedir')
                if r in ('outra coisa', p.get('resposta')): r = None   # o mesmo "ainda não" outra vez já está no caderno
                if r: break
            if r:
                t = time.time(); c = I.caderno(casa.personalidade(casa.STELLA, falar=True), 'anotar o que o senhor respondeu', 'O QUE VOCÊ %s NO CHAT: %s\n\nA CONVERSA:\n%s\n\nO QUE ELE RESPONDEU: %s' % (
                    'PEDIU' if p['escolha'] == 'pedir' else 'PERGUNTOU', p['recado'], '\n'.join('%s: %s' % x for x in fio + [('dono', fala)]), fala if r == 'respondeu' else r))
                _escreve(CX, {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'motivo': paginas(CX)[-1].get('motivo'), 'escolha': 'anotar', 'sobre': 'resposta: ' + p['em'], 'lapis': c.get('lapis'), 'tinta': c.get('tinta'), 's': round(time.time() - t, 1)}, log)
                log('o senhor respondeu ao que ela %s: %s — ela anotou: "%s"' % ('pediu' if p['escolha'] == 'pedir' else 'perguntou', r, c.get('tinta')))
            if F: _escreve(CX, dict({'marca': p['em'], 'leu': T[n]['em']}, **({'resposta': r} if r else {})))


def _pedido(P):
    """um pedido ao dono, uma vontade que não está na lista (dono 24/12 13:10: "eu gostaria que ela tivesse mais vontades livres" · 13:11 "Concordo") → (o nome, o material), ou None (já há um esperando). Quem decide se faz é ele."""
    if aberto(P): return None
    J = [p['tinta'] + (' (ele respondeu: %s)' % p['resposta'] if p.get('resposta') else '') for p in P if p.get('escolha') == 'pedir' and p.get('tinta')]
    return 'pedido: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), 'O QUE VOCÊ JÁ PODE FAZER SOZINHA: %s\nO QUE JÁ PEDIU ANTES:\n%s' % ('; '.join(d for k, (d, _) in PODE.items() if k != 'pedir'), '\n'.join('- ' + t for t in J[-10:]) or 'nada ainda')


def _riscado(P):
    """o pedido que ela não quer mais: vontade também passa (dono 25/12 04:03) → (o nome, o material), ou None (não há pedido aberto)"""
    p = aberto(P); return p and ('riscou o ' + p['sobre'], 'O QUE VOCÊ TINHA PEDIDO: ' + p['tinta'])


PODE = {'rever': ('olhar de novo uma pergunta que errei na prova e entender o que confundi', _erros),
        'estudar': ('abrir uma aula, ler o que ela ensina e refazer perguntas dela', _aulas),
        'perguntar': ('escrever uma pergunta para o senhor', _duvida),
        'desenhar': ('desenhar no caderno alguma coisa que eu quiser, a lápis, e colorir', _desenho),
        'pedir': ('pedir ao senhor uma coisa que eu gostaria de ter, de aprender ou de fazer e ainda não posso', _pedido),
        'riscar': ('riscar do caderno o que pedi ao senhor, porque não quero mais', _riscado),
        'descansar': ('descansar, até acontecer algo', None)}
QUIS = ('perguntar', 'pedir', 'riscar')   # as páginas em que o assunto é o que ela QUIS: sem isso na mão, ela queria perguntar do pronome e escrevia outra pergunta (24/12 10:52)


def aconteceu(CX):
    """O MOTIVO: o que mudou no mundo dela → a marca (o último estudo que acabou · o dia), ou None (não é o PC dela)"""
    if not os.path.isdir(CX): return None
    import estuda
    e = estuda.folha(CX); return [e.get('em') if e.get('estado') == 'parado' and e.get('resumo') else None, time.strftime('%Y-%m-%d')]


def _diz(CX, m, antes, P):
    """o que aconteceu, em palavras. A conversa com o dono também é da vida dela (25/12): vai junto do motivo, e sozinha não abre um tempo livre"""
    import estuda; T = []
    if m[0] and (not antes or m[0] != antes[0]):
        try: c = json.loads(estuda.folha(CX)['resumo']).get('conta')
        except (KeyError, ValueError): c = None
        if c: T.append('Acabou um estudo: %s.' % c[:700])
    if not antes or m[1] != antes[1]: T.append('Começou um dia novo.')
    if T and P and P[-1]['escolha'] == 'viver': T.append('Conversei com o senhor: %s' % (inteira(P[-1].get('lapis')) or 'está no caderno.'))
    if T: T += ['Anotei o que ele me respondeu: "%s"' % p['tinta'] for p in reversed(list(itertools.takewhile(lambda p: p['escolha'] in ('anotar', 'viver'), reversed(P)))) if p['escolha'] == 'anotar']
    return '\n'.join(T)


def vive(CX=None, log=print, I=None):
    """o tempo livre, do que aconteceu até ela querer descansar → o que fez, em uma linha, ou None (nada novo). I = a prova troca o Intelecto"""
    CX = CX or casa.pc_central(); m = aconteceu(CX); P = paginas(CX)
    if not m: return None
    antes = P[-1].get('motivo') if P else None; ficha = casa.personalidade(casa.STELLA, falar=True)
    if antes == m: return None                       # o PC só religou: nada mudou no mundo dela
    if I is None: import intelecto as I; from intelecto import maior
    else: maior = I
    if not maior.vivo(prazo=2): raise RuntimeError('o tempo livre espera o Intelecto ligar')
    ouviu(CX, log, I); P = paginas(CX); _vive_a_conversa(CX, P, ficha, I, log)   # o que ele respondeu com o PC desligado, e o recado que ainda não foi; depois, a conversa que ela ainda não viveu
    import dono, estuda
    diz = _diz(CX, m, antes, P)
    if not diz: return None
    t0 = dono.ultima(CX)[0]; livre = lambda: dono.ultima(CX)[0] == t0 and estuda.folha(CX).get('estado') != 'estudando' and not estuda._RODANDO   # só olha: quem fecha um estudo é o plantão (estuda.rodando)
    feito = []   # sem limite de vezes: ela para quando quer descansar (as 30 últimas coisas feitas cabem na leitura dela)
    while True:
        if not livre(): fim = 'parou: o senhor falou, ou um estudo começou'; break
        a = aberto(P); ainda = '"%s" (pedi ao senhor em %s/%s, e ele %s)' % (a['tinta'], a['em'][8:10], a['em'][5:7], 'respondeu: ainda não' if a.get('resposta') else 'ainda não respondeu') if a else ''   # o desejo que fica: ela o lê antes de cada escolha
        dá = {k: f(P) if f and not (k == 'riscar' and a in feito) else None for k, (_, f) in PODE.items()}   # o que ela acabou de pedir só se risca noutro tempo livre
        pode = {k: PODE[k][0] for k in PODE if dá[k] or k == 'descansar'}; A = dá['estudar'] or {}
        if A: pode['estudar'] += '. As aulas: ' + ' · '.join('%s (na prova errei %d de %d)' % (t, x['erros'], x['total']) for t, x in A.items())
        q = I.quer(ficha, diz, '\n'.join('- %s%s: %s' % (p['escolha'], ' "%s", acertei %d de %d' % (p['aula'], p['certas'], p['total']) if p.get('aula') else '', p.get('tinta') or (p.get('desenho') or {}).get('nome') or '') for p in feito[-30:]), pode, tuple(A), ainda, ficou(P)); e = q.get('escolha')
        if e not in pode: raise RuntimeError('a escolha dela não veio: %s' % str(q)[:120])
        p = {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'motivo': m, 'escolha': e, 'importa': q.get('importa'), 'quero': q.get('quero'), 'porque': q.get('porque')}
        if dá[e]:
            if not livre(): fim = 'parou: o senhor falou, ou um estudo começou'; break
            t = time.time()
            if e == 'desenhar':
                c = I.desenha(ficha, p['quero'], p['porque'], dá[e][1])
                if not c.get('partes'): raise RuntimeError('o desenho dela não veio')
                p.update(sobre=dá[e][0], desenho={k: c[k] for k in ('nome', 'partes')})
            elif e == 'estudar':
                t_ = q.get('aula') if q.get('aula') in A else max(A, key=lambda k: A[k]['erros']); r = _estuda(t_, A[t_], lambda: not livre(), log)   # não disse qual: a que ela mais errou
                if r is None: fim = 'parou: o senhor falou, ou um estudo começou'; break
                c = I.caderno(ficha, 'estudar: abri a aula "%s", li e refiz %d perguntas' % (t_, r[0]['total']), r[1]); p.update(r[0], lapis=c.get('lapis'), tinta=c.get('tinta'))
            else:
                r = e in ('perguntar', 'pedir')   # estes dois são para ele: levam o recado
                c = I.caderno(ficha, PODE[e][0], ('O QUE VOCÊ QUIS: %s\nPOR QUÊ: %s\n\n' % (p['quero'], p['porque']) if e in QUIS else '') + dá[e][1], r); p.update(sobre=dá[e][0], lapis=c.get('lapis'), tinta=c.get('tinta'), **({'recado': inteira(c.get('recado')) or c.get('tinta')} if r else {}))
            p['s'] = round(time.time() - t, 1)
        _escreve(CX, p, log); P.append(p); feito.append(p); chama(CX, P, log); log('o tempo livre: ela quis %s — "%s" (%s)%s' % (e, p['quero'], p['porque'], ' · escreveu: "%s"' % p['tinta'] if p.get('tinta') else ' · desenhou: %s' % p['desenho']['nome'] if p.get('desenho') else ''))
        if e == 'descansar': fim = 'descansou'; break
    return 'o tempo livre: %s · %s' % (', '.join(p['escolha'] for p in feito) or 'nada', fim)


def vida(CX=None):
    """O QUE ELA VIVEU, em frases dela, do próprio caderno → [as peças com que ela responde quando perguntam da vida dela] (fonte/ferramentas: minha_vida). Só o que está escrito."""
    P = paginas(CX); T = []
    if not P: return T
    diz = {'rever': 'rever um erro da prova', 'reler': 'reler a nossa conversa', 'perguntar': 'deixar uma pergunta para o senhor', 'pedir': 'pedir uma coisa ao senhor', 'riscar': 'riscar um pedido', 'desenhar': 'desenhar e colorir', 'estudar': 'estudar uma aula'}
    limpo = lambda t: ' '.join(str(t or '').split()).strip(' .,')
    C = [k for k, _ in collections.Counter(p['escolha'] for p in P if p['escolha'] in diz).most_common(3)]
    D = [p for p in P if p.get('desenho')]; E = [p for p in P if p.get('aula')]; a = aberto(P)
    if C: T.append('No meu tempo livre quem escolhe sou eu, senhor. O que mais escolho é %s.' % ' e '.join([', '.join(diz[k] for k in C[:-1]), diz[C[-1]]] if len(C) > 1 else [diz[C[0]]]))
    if D: T.append('Já fiz %d desenho%s no meu caderno, a lápis e coloridos. O último se chama "%s"%s.' % (len(D), 's' if len(D) > 1 else '', re.sub(r'^Stella\s*[-–]\s*', '', limpo(D[-1]['desenho'].get('nome'))), ', e eu quis fazer porque: "%s"' % inteira(D[-1].get('porque')) if inteira(D[-1].get('porque')) else ''))
    if a: T.append('O que eu ainda quero, e pedi ao senhor, é isto: "%s" Eu quis porque: "%s"%s' % (inteira(a['tinta']), inteira(a.get('porque')), ' O senhor respondeu: ainda não.' if a.get('resposta') else ''))
    if E: T.append('A última aula que eu quis abrir sozinha foi "%s", e acertei %s de %s.' % (E[-1]['aula'], E[-1].get('certas'), E[-1].get('total')))
    t = next((inteira(p['tinta']) for p in reversed(P) if inteira(p.get('tinta'))), '')
    if t: T.append('A última coisa que escrevi no caderno foi: "%s"' % t)
    return T


def conta(CX=None):
    """o que ela fez no último tempo livre, para quem o dono pergunta (ferramentas._andamento) → [uma frase por coisa]"""
    P = paginas(CX); P = [p for p in P if p.get('motivo') == P[-1].get('motivo')] if P else []
    return ['às %s, a Stella anotou no caderno o que o dono respondeu: "%s"' % (p['em'][11:16], p.get('tinta')) if p['escolha'] == 'anotar' else 'no tempo livre, às %s, a Stella quis %s porque "%s"%s' % (p['em'][11:16], {'rever': 'rever um erro da prova', 'reler': 'reler a conversa com o dono', 'perguntar': 'deixar uma pergunta para o dono', 'pedir': 'fazer um pedido ao dono', 'riscar': 'riscar um pedido que não quer mais', 'desenhar': 'desenhar', 'estudar': 'estudar a aula "%s" (refez %s perguntas, acertou %s)' % (p.get('aula'), p.get('total'), p.get('certas'))}.get(p['escolha'], p['escolha']), p.get('porque'), ' e escreveu no caderno: "%s"' % p['tinta'] if p.get('tinta') else ' e desenhou no caderno: %s' % p['desenho']['nome'] if p.get('desenho') else '') for p in P]
