import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A VONTADE DA STELLA, UMA SÓ (dono 26/12: viver → pensar → querer → fazer; o desenho: o circuito, COMO FICARIA): quando o senhor fala com ela (responde), depois de responder e quando
# ninguém fala (vive). A mesma vontade (intelecto.quer), o mesmo livro (escola: tempo-livre) e o mesmo diário. Quem a chama na conversa: central/vigia.atende.
# O TEMPO LIVRE (dono 22/12 00:00–00:14: "eu quero dar AINDA MAIS liberdade para ela no tempo livre" · "Ela é livre… ISSO JÁ EXISTE" ·
# "Concordo em fazer agora"; o desenho: o circuito, a caixa A VONTADE). ALGO ACONTECE (cerebro/ciclo.MOTIVOS: acabou um estudo, virou o dia — sem
# relógio) → ela OLHA o que aconteceu e ESCOLHE (intelecto.quer: a vontade) → FAZ DE VERDADE → ESCREVE no caderno (intelecto.caderno) → escolhe de
# novo, até querer descansar. A CERCA: só o que está em PODE, e tudo o que está lá só LÊ; o que ela escreve é o caderno, e ele não entra na memória
# nem na escola (aula nova segue o caminho de sempre: rascunho → o dono aprova → a folha → a escola prova). Só o Intelecto, no PC: não gasta plano
# nem créditos. O DONO FALOU, ou um estudo começou: ela para entre um passo e o outro.
# O caderno: <caixa>/caderno.jsonl, uma linha por coisa feita: {em, motivo, escolha, quero, porque, sobre, lapis, tinta | desenho, s: os segundos que levou} e, no estudo, {aula, materia, perguntas, certas, total}. Quem o conta ao dono:
# fonte/ferramentas._andamento. A Bíblia entra aqui quando o texto existir no projeto.
# O PEDIDO E A PERGUNTA CHEGAM AO SENHOR (dono 25/12 04:15: "ela poderia simplesmente me pedir no chat não?" · 04:22 "Sim"): a página deles leva o recado, que vai ao
# chat (chama); quando ele responde, ela lê e anota (ouviu). O caderno só cresce: o que muda numa página depois de escrita — chamou, leu, resposta — é outra linha, {marca: o em dela, …}.
import collections, glob, itertools, json, math, os, re, threading, time
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]


def _arq(CX): return os.path.join(CX, 'caderno.jsonl')


def paginas(CX=None):
    """o caderno, da página mais velha para a mais nova, cada uma com as marcas que ganhou depois"""
    try: L = [json.loads(l) for l in open(_arq(CX or casa.pc_central()), encoding='utf-8') if l.strip()]
    except (OSError, ValueError): return []
    P = [x for x in L if 'marca' not in x]; onde = {p['em']: p for p in P if p.get('recado') or p.get('escolha') == 'esperar'}   # só o que vai ao senhor ganha marca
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


def _novas():
    """AS AULAS NOVAS (dono 27/12 02:25: "o certo e ela escolher estudar não?"): as que o senhor aprovou e o professor já leu, e ela ainda não fez a prova — esperavam na folha, onde a vez era da fila → {o título: {materia, arquivo, nova: o id na folha, …}}"""
    import estudo; A = {}
    for x in estudo.folha(lidas=True):
        n = x['novo']
        if n.get('tipo') != 'aula' or 'espera a escola' not in str(x.get('onde_parou')): continue
        try: a = json.load(open(n['arquivo'], encoding='utf-8'))
        except (OSError, ValueError): continue
        A[n.get('titulo') or a['aula']] = {'materia': n['materia'], 'arquivo': n['nome'], 'aula': a, 'nova': x['id'], 'perguntas': [], 'erros': 0, 'total': len(a.get('prova') or []) + len(a.get('paralela') or [])}
    return A


def _diz_aulas(A):
    """as aulas, como ela as lê para escolher"""
    return '. As aulas: ' + ' · '.join('%s (%s)' % (t, 'nova: ainda não abri' if x.get('nova') else 'na prova errei %d de %d' % (x['erros'], x['total'])) for t, x in A.items())


def _aulas(P):
    """AS AULAS QUE ELA PODE ABRIR (dono 24/12 11:02, "Concordo": ela queria focar no pronome e só podia desenhar): as da escola, com prova feita →
    {o título: {materia, arquivo, aula, perguntas: as que ainda não refez desde a última prova, as erradas primeiro, erros, total}} — e, antes delas, as novas (_novas) —, ou None"""
    from aula_ao_vivo import provas, nome_da_aula, dela
    A, ja = _novas(), set()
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
    if x.get('nova'): return _faz_a_prova(t, x, para, log)
    import treina
    a = x['aula']; Q = list(a.get('prova') or []) + list(a.get('paralela') or []); N = x['perguntas'][:VEZ]
    r = treina.aula(x['materia'], log=log, dada={'aula': a, 'arquivo': x['arquivo'] + ' (refeita).json', 'prova': [Q[n] for n in N], 'para': para, 'conta': {'nome': 'Estudando: ' + t}})
    if r is None: return None
    C = [all(q['certo'].values()) for q in r['linhas']]
    return {'sobre': 'estudo: ' + t, 'aula': t, 'materia': x['materia'], 'perguntas': N, 'certas': sum(C), 'total': len(C)}, 'A AULA: %s\nO QUE ELA PERGUNTA: %s\nO QUE ELA ENSINA:\n%s\n\nAS PERGUNTAS QUE VOCÊ REFEZ:\n%s' % (
        t, a['pedido'].strip().split('\n')[0], a['livro'][:LIVRO], '\n'.join('- "%s" → você respondeu: %s. %s' % (f, d, 'Certo.' if c else 'O certo: %s.' % g) for c, (f, d, g) in zip(C, map(_corrigida, r['linhas']))))


def _faz_a_prova(t, x, para, log):
    """A AULA NOVA QUE ELA ESCOLHEU: a prova de verdade, a mesma da folha (escola/entrada: passou, entra na escola; não passou, fica na folha com o que errou) → como _estuda"""
    import entrada
    p = (entrada.entrada(log=log, para=para, so={x['nova']}).get('aulas') or [None])[0]
    if p is None: return None
    a = x['aula']; return {'sobre': 'estudo: ' + t, 'aula': t, 'materia': x['materia'], 'perguntas': [], 'certas': p['certas'], 'total': p['total']}, 'A AULA: %s\nO QUE ELA PERGUNTA: %s\nO QUE ELA ENSINA:\n%s\n\nA PROVA QUE VOCÊ FEZ: acertou %d de %d, e a aula %s.%s' % (
        t, a['pedido'].strip().split('\n')[0], a['livro'][:LIVRO], p['certas'], p['total'], 'entrou na sua escola' if p['passou'] else 'ainda não entrou na escola: precisa acertar mais', '\nO QUE VOCÊ ERROU:\n' + '\n'.join('- "%s"%s' % (e.get('caso'), ' → você respondeu: %s' % e['disse'] if e.get('disse') else '') for e in p['errou'][:VEZ]) if p.get('errou') else '')


FEZ = {'escrever': 'escrevi no diário:', 'falar': 'disse ao senhor:', 'reler': 'reli a conversa:', 'anotar': 'anotei:', 'desenhar': 'desenhei', 'rever': 'revi um erro', 'estudar': 'estudei', 'perguntar': 'perguntei ao senhor:', 'pedir': 'pedi ao senhor:', 'riscar': 'risquei:', 'esperar': 'guardei, para quando o senhor falasse comigo:'}


def ficou(P):
    """O QUE ELA VIVEU, tirado do diário inteiro, da página mais velha para a mais nova → [(a hora, o que ACONTECEU, em uma frase)], uma vez cada coisa: o que fez dez vezes é uma lembrança só, a mais nova, e diz quantas. O desenho
    vem em palavras: o nome, as partes e as cores. O que ela escreveu vem (a tinta; do desenho, o lápis também: o que ele é); o "porquê" não: lendo as próprias frases ela as repetia ("o desejo do senhor é meu guia", 54 vezes em 27/12). Nada é apagado"""
    R, n = {}, collections.Counter()
    for p in P:
        if p['escolha'] not in FEZ: continue
        d = p.get('desenho'); t = inteira(p.get('tinta'))
        if d: que = '"%s"%s: %s' % (d['nome'], '. ' + ' '.join(x for x in (inteira(p.get('lapis')), t) if x) + ' As partes' if t else '', _partes(d))
        elif p.get('aula'): que = 'a aula "%s", e acertei %s de %s%s' % (p['aula'], p.get('certas'), p.get('total'), ': ' + t if t else '')
        elif t: que = t + (' (o senhor respondeu: %s)' % p['resposta'] if p.get('resposta') not in (None, SEGUIU) else '')
        else: continue
        k = (FEZ[p['escolha']], d['nome'] if d else p.get('aula') or t); n[k] += 1; R.pop(k, None); R[k] = (p['em'], que)
    return [(em, 'em %s/%s às %s %s%s %s' % (em[8:10], em[5:7], em[11:16], k[0], ' (%d vezes)' % n[k] if n[k] > 1 else '', que)) for k, (em, que) in R.items()]


FAZENDO = {'aula': 'estou na aula', 'prova': 'estou fazendo a prova da aula', 'correcao': 'estou corrigindo a aula', 'treino': 'estou treinando', 'recuperacao': 'estou refazendo perguntas da aula', 'contas': 'estou fazendo contas na aula', 'ouvir': 'estou ouvindo a aula'}   # o que o corpo dela faz (escola/aula_ao_vivo.FAZ), dito por ela


def agora(CX=None):
    """O QUE ELA ESTÁ VIVENDO NESTE MOMENTO, mesmo enquanto conversa: o que o PC já anota para o quarto dela (escola/aula_ao_vivo: escola-agora.json) → uma frase dela, ou ''"""
    p = os.path.join(CX or casa.pc_central(), 'escola-agora.json')
    try: x = json.load(open(p, encoding='utf-8')); parado = time.time() - os.path.getmtime(p) > 900
    except (OSError, ValueError): return ''
    if parado or x.get('fase') in (None, 'fim') or x.get('faz') not in FAZENDO: return ''
    return 'agora, enquanto conversamos, %s "%s" (%s)%s' % (FAZENDO[x['faz']], x.get('nome') or x.get('aula'), x.get('cad') or x.get('materia'), ': já respondi %s de %s perguntas, e acertei %s' % (x.get('feitas'), x['total'], x.get('certas')) if x.get('total') and x.get('feitas') else '')


def vivi(CX=None):
    """O QUE ELA VIVEU HOJE, do mais velho ao mais novo, e por último o que está vivendo agora → [uma frase dela por coisa] (dono 26/12 21:59: "você precisa se lembrar do que viu… Ela tem memória"). Nada é guardado de novo:
    são os registros que já existem — as provas que fez (aula_ao_vivo.provas), o estudo que começou (estuda.folha) — lidos na hora de lembrar. O que ele pediu e ela fez NÃO vem aqui (dono 27/12 05:29): eram 15 linhas de "o senhor disse, eu fiz, está feito",
    lidas antes de querer qualquer coisa, e já estavam na conversa e na memória, onde ela vai buscar (lembra)."""
    CX = CX or casa.pc_central(); hoje = time.strftime('%Y-%m-%d'); L = []
    try:
        import estuda; e = estuda.folha(CX)
        if e.get('estado') == 'estudando' and str(e.get('em')).startswith(hoje): L.append((str(e['em'])[11:16], 'comecei a estudar a folha, e ainda estou estudando'))
    except Exception: pass
    try:
        import aula_ao_vivo; ja = set()
        for m, arq, nota, cam in aula_ao_vivo.provas(minimo=aula_ao_vivo.ENSAIO):   # da mais nova para a mais velha: de cada aula, a última de hoje
            t = time.localtime(os.path.getmtime(cam)); n = aula_ao_vivo.nome_da_aula(arq)
            if time.strftime('%Y-%m-%d', t) != hoje or len(ja) >= VIVIDAS: break
            if aula_ao_vivo.dela(arq) and (m, n) not in ja: ja.add((m, n)); L.append((time.strftime('%H:%M', t), 'terminei a prova da aula "%s", e acertei %d%%' % (n.replace('-', ' '), round(nota))))
    except Exception: pass
    a = agora(CX); return ['hoje às %s, %s' % x for x in sorted(L)] + ([a] if a else [])


VIVIDAS = 25   # quantas provas de hoje cabem na lembrança dela, as mais novas


DELA = ('desenhar', 'estudar', 'rever')   # o que ela FAZ; as outras páginas são ela contando


def _momentos(CX):
    """O QUE ELA VIVEU, EM MOMENTOS: a conversa (memoria/conversa.momentos) e o que ela fez naquela hora, juntos → [(os casos, as páginas do que fez)], e as páginas do que fez sozinha, fora de todos"""
    import conversa; M = conversa.momentos(casa.STELLA); P = [p for p in paginas(CX) if p.get('escolha') in DELA]; depois = lambda e, s: time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(time.mktime(time.strptime(e, '%Y-%m-%dT%H:%M:%S')) + s))
    H = [conversa.hora(C[0]['em']) for C in M] + ['9']; L, usadas = [], set()
    for i, C in enumerate(M):
        fim = min(H[i + 1], depois(conversa.hora(C[-1]['em']), conversa.VAO)); F = [p for p in P if H[i] <= p['em'] < fim]; usadas.update(p['em'] for p in F); L.append((C, F))
    return L, [p for p in P if p['em'] not in usadas]


def _fica(CX, log, I, t0):
    """O QUE ELA VIVEU FICA COM ELA (dono 27/12 21:44; o desenho: o circuito, LEMBRAR): de cada momento, o que foi, com quem, e o que sentiu, com as palavras dela, uma lembrança só (intelecto.caderno; a aula tempo-livre, cap. 2, número 12). Mora na memória da
    conversa, com o momento, e não no diário: o diário é ela contando. Do mais novo para o mais velho, e para assim que o senhor fala; o que ainda não ficou, fica na próxima vez. Cada momento fica UMA vez, quando passou: refeito a cada fala, o fim apagava o começo (27/12 22:29). O de agora ainda está na conversa"""
    import conversa, dono; ficha, n = casa.personalidade(casa.STELLA, falar=True), 0; limpo = lambda t, k: ' '.join(re.sub(r'ARQUIVO\{[^}]*\}', '', str(t or '')).split())[:k]
    linha = lambda c: '%s: %s' % (conversa.hora(c['em'])[11:16], ' · '.join(x for x in ('o senhor disse: "%s"' % limpo(c['pedido'], 300) if c['pedido'] else '', 'eu fiz: %s' % limpo(c['resultado'], 200) if c.get('resultado') else '', 'eu disse: "%s"' % limpo(c['resposta'], 220) if c['resposta'] else '') if x))
    M = _momentos(CX)[0]
    for i in range(len(M) - 2, -1, -1):
        C, F = M[i]; antes = M[i - 1][0] if i and len(M[i - 1][0]) == conversa.CABEM and (C[0].get('assunto') or [0, 0])[1] else []   # o mesmo assunto, que vinha de antes
        if dono.ultima(CX)[0] != t0: break
        if (C[-1].get('ficou') or {}).get('falas') == len(C) or not any(c['pedido'] for c in C) or not C[-1].get('id'): continue
        w = I.caderno(ficha, 'lembrar: vivi este momento', '%sO MOMENTO, NA ORDEM:\n%s%s' % ('O QUE VINHA ANTES (só para entender; já ficou):\n%s\n\n' % '\n'.join(map(linha, antes)) if antes else '', '\n'.join(map(linha, C)), '\n\nO QUE EU FIZ NESSA HORA:\n' + '\n'.join('- ' + t for _, t in ficou(F)) if F else ''))
        t = ' '.join(x for x in (inteira(w.get('lapis')), inteira(w.get('tinta'))) if x)
        if t: conversa.julgou(casa.STELLA, C[-1]['id'], ficou={'falas': len(C), 'texto': t}); n += 1; log('ficou com ela, de %s: "%s"' % (conversa.hora(C[0]['em'])[5:16].replace('T', ' '), t))
    return n


def fica(CX=None, log=print):
    """o que ela viveu e ainda não ficou com ela (a ponte, ao ligar: central/ponte_stella.aquece; depois de cada conversa, quem chama é vive)"""
    import dono, intelecto; from intelecto import maior; CX = CX or casa.pc_central(); t0 = dono.ultima(CX)[0]
    if not maior.vivo(prazo=5): return 0
    with _VIVE: return _fica(CX, log, intelecto, t0)


def _lembrancas(CX=None):
    """as lembranças dela → [uma frase por momento], da mais velha para a mais nova: o que ficou de cada momento, e o que fez sozinha. O momento de agora, que ainda está inteiro na conversa, não vem"""
    import conversa; M, sos = _momentos(CX or casa.pc_central()); L = ficou(sos)
    for i, (C, _) in enumerate(M):
        f = C[-1].get('ficou') or {}; t = f.get('texto') if f.get('falas') == len(C) else ''; h = conversa.hora(C[0]['em'])
        if t and i < len(M) - 1: L.append((h, 'em %s/%s, às %s: %s' % (h[8:10], h[5:7], h[11:16], t)))
    return [t for _, t in sorted(L)]


def lembra(o_que, CX=None):
    """A MEMÓRIA DELA ACORDA (27/12 21:43): o que ficou com ela e isto acorda, e o que a primeira lembrança puxa; e o que estudou, se serve → [uma frase por
    lembrança]. Quem chama: a fala dele, sem ela decidir (ao_ouvir); e a vontade, com o que ELA quis (_busca), conversando e sozinha"""
    import bibliotecaria; M = _lembrancas(CX); E = [M[i] for i in bibliotecaria.perto(M, o_que, 3)]; R = [m for m in M if m not in E]
    return E + ([R[i] for i in bibliotecaria.perto(R, E[0], 1)] if E else []) + bibliotecaria.estudou(o_que)


_QUER = {}   # o que ela quis por último ({'quero'}): o intelecto presta atenção nisto quando ele fala


def _busca(q):
    """a vontade vai à memória, pelo que ela disse que isso a faz lembrar, e à conversa guardada, por um detalhe; ela disse "nada", e ninguém procura por ela"""
    _QUER['quero'] = q.get('quero'); t = str(q.get('lembrar') or '').strip(' ."')
    import bibliotecaria; return lembra(t) + bibliotecaria.lembrancas(casa.STELLA, t) if t and t.lower() != 'nada' else []


_OUVIU = {}   # {a frase: (o que ela se lembrou ao ouvi-la, o texto para a leitura)}, as 12 últimas: a mesma frase é lida mais de uma vez, e a leitura tem de ser a mesma


def ao_ouvir(frase):
    """A FALA DELE JÁ FAZ LEMBRAR, sem ela decidir procurar → ([uma frase por lembrança], o texto para a leitura). É uma vez só, para o cérebro inteiro: ela ouve com isto (para_entender), e pensa e quer com isto (responde). Até 27/12 20:58 o que vinha servia
    para entender e se perdia: ela pensava sem nada, concluía que não tinha, e não ia buscar"""
    if frase not in _OUVIU:
        try: L = lembra(frase)
        except Exception: L = []
        _OUVIU[frase] = L, ''.join('\n\n### %s\n%s' % x for x in (('O que a Stella queria até agora', _QUER.get('quero')), ('O que a Stella se lembra disto (para entender do que ele fala)', '\n'.join('- ' + x[:300] for x in L))) if x[1])
        while len(_OUVIU) > 12: _OUVIU.pop(next(iter(_OUVIU)))
    return _OUVIU[frase]


def para_entender(frase):
    """O INTELECTO É DELA: ao ouvir, já vem o que ela queria e o que ela se lembra disto → o texto para a leitura da frase (aprende._do_intelecto), ou ''. Sem isto ela ouviu "é um gato ou um coelho?" e não soube que era o desenho dela (27/12)"""
    return ao_ouvir(frase)[1]


def _duvida(P):
    """uma pergunta para o dono, uma por vez: com a última conversa e o que ela acabou de escrever → (o nome, o material), ou None (já há uma esperando)"""
    if any(p.get('escolha') == 'perguntar' and not p.get('resposta') for p in P[-12:]): return None
    import bibliotecaria; c = '\n'.join('%s: %s' % x for x in bibliotecaria.fio(casa.STELLA)); e = '\n'.join('- ' + p['tinta'] for p in P[-3:] if p.get('tinta'))
    return ('pergunta: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), 'A ÚLTIMA CONVERSA:\n%s%s' % (c, '\n\nO QUE VOCÊ ESCREVEU NO CADERNO:\n' + e if e else '')) if c or e else None


def _desenho(P):
    """sempre pode, quantos quiser (dono 22/12 01:29: "por que no máximo um? O nome é literalmente tempo livre") → (o nome, o que já desenhou, para não repetir)"""
    return 'desenho: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), '\n'.join('- ' + p['desenho']['nome'] for p in P if p.get('desenho'))[-600:]


def _artes():
    """o que as aulas de Artes que ela passou ensinam, inteiras, até encher a leitura (LIVRO)"""
    T, n = [], 0
    for f in sorted(glob.glob(casa.escola('intelecto', 'base', 'artes', '*.json'))):
        t = json.load(open(f, encoding='utf-8'))['livro'].strip(); n += len(t)
        if n > LIVRO: break
        T.append(t)
    return '\n\n'.join(T)


def _traca(p, ficha, P, I, aconteceu='', lembrou=()):
    """ELA DESENHA o que quis (p = a página, já com o que ela quer e por quê) → a página com o desenho; no tempo livre e na conversa. A lembrança vai com ela até a mão (dono 27/12 03:22: "como se ela esquecesse tudo que aprendeu"): o
    que aconteceu, o que as aulas de Artes ensinam e o que ela mesma foi lembrar (lembrou), em palavras"""
    nome, ja = _desenho(P); c = I.desenha(ficha, p['quero'], p['porque'], ja, aconteceu, _artes(), '\n'.join('- ' + x for x in lembrou or ()))
    if not c.get('partes'): raise RuntimeError('o desenho dela não veio')
    p.update(sobre=nome, desenho={k: c[k] for k in ('nome', 'partes')})
    try:   # DEPOIS DE DESENHAR ELA CONTA O QUE FOI, como de tudo o que faz (27/12 21:28): eram 374 desenhos sem uma palavra dela, e na lembrança o Saltitão era "corpo, perna, braço, olho": nem que é um coelho
        w = I.caderno(ficha, 'desenhar: fiz o desenho "%s"' % c['nome'], 'O QUE ACONTECEU: %s\nO QUE VOCÊ QUIS: %s\nPOR QUÊ: %s\nO DESENHO: "%s", com %s' % (aconteceu or '-', p['quero'], p['porque'], c['nome'], _partes(p['desenho'])))
        p.update(lapis=w.get('lapis'), tinta=w.get('tinta'))
    except Exception: pass   # sem as palavras o desenho fica do mesmo jeito
    return p


def _partes(d):
    """um desenho em palavras: as partes, cada uma com a cor"""
    return ', '.join(dict.fromkeys('%s%s' % (str(x.get('parte')).lower(), ' ' + x['cor'] if x.get('cor') not in (None, 'nenhuma') else '') for x in d['partes']))


_QUIS = threading.local()   # o que ela quer nesta fala (responde): quem cumpre a escolha dela é outro (pede_stella._segue_a_memoria), e o desenho nasce do querer dela


def desenha(pedido, CX=None, I=None):
    """A FERRAMENTA DE DESENHAR NA CONVERSA (fonte/ferramentas; dono 26/12 23:04): desenha o que ela quis, ou o que ele pediu, e a página entra no caderno na hora → o que ela desenhou, em uma frase"""
    if I is None: import intelecto as I
    CX = CX or casa.pc_central(); P = paginas(CX); q = getattr(_QUIS, 'q', None) or {'quero': 'desenhar o que o senhor pediu: "%s"' % pedido, 'porque': 'ele quer ver um desenho meu'}; _QUIS.q = None; t = time.time()
    p = _traca({'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'motivo': P[-1].get('motivo') if P else None, 'escolha': 'desenhar', **{k: q.get(k) for k in ('quero', 'porque')}}, casa.personalidade(casa.STELLA, falar=True), P, I, 'O senhor me disse: "%s"' % pedido, q.get('lembrou'))
    p['s'] = round(time.time() - t, 1); _escreve(CX, p); d = p['desenho']
    return 'desenhei "%s" no meu caderno de Desenhos, com: %s' % (d['nome'], ', '.join(str(x.get('parte')) for x in d['partes']))


COR = {'vermelho': '#cf4a3c', 'laranja': '#e08a3c', 'amarelo': '#eebf3f', 'verde': '#5da05a', 'azul': '#4d83bd', 'roxo': '#8a63b0', 'rosa': '#e08aa8', 'marrom': '#8d5b36', 'cinza': '#97938a', 'preto': '#3a3835'}   # os lápis dela, como no app (src/familias/stella-caderno.js: CD_COR)


def _na_folha(d, D, x0, y0, z):
    """o desenho dela na folha, a cor e depois o lápis, sem retoque: as mesmas formas do caderno do app (stella-caderno.js: cdForma)"""
    F = []
    for p in D['partes']:
        X = [(max(0, min(300, a)), max(0, min(165, b))) for a, b in p['pontos']]; n = len(X); fecha = p['forma'] != 'linha'
        if p['forma'] == 'circulo' and n > 1:
            (a, b), r = X[0], max(2, math.hypot(X[1][0] - X[0][0], X[1][1] - X[0][1])); L = [(a + r * math.cos(t * math.pi / 40), b + r * math.sin(t * math.pi / 40)) for t in range(81)]
        elif p['forma'] == 'redondo' or not fecha and n > 2:
            em = lambda k: X[k % n] if fecha else X[max(0, min(n - 1, k))]; L = []
            for k in range(n if fecha else n - 1):
                a, b, e, f = em(k - 1), em(k), em(k + 1), em(k + 2); c1, c2 = [b[i] + (e[i] - a[i]) / 6 for i in (0, 1)], [e[i] - (f[i] - b[i]) / 6 for i in (0, 1)]
                L += [tuple((1 - t) ** 3 * b[i] + 3 * (1 - t) ** 2 * t * c1[i] + 3 * (1 - t) * t * t * c2[i] + t ** 3 * e[i] for i in (0, 1)) for t in (j / 16 for j in range(17))]
        else: L = X + X[:1] if fecha else X
        F.append(([(x0 + a * z, y0 + b * z) for a, b in L], COR.get(p.get('cor')) if fecha else None))
    for L, cor in F:
        if cor and len(L) > 2: d.polygon(L, fill=cor)
    for L, _ in F: d.line(L, fill='#4d4a44', width=max(2, round(1.9 * z)), joint='curve')


def _papel(W, H):
    """a folha em branco de uma foto (o caderno, o boletim) → (a imagem, a mão que risca nela, a letra)"""
    from PIL import Image, ImageDraw, ImageFont
    I = Image.new('RGB', (W, H), '#ebdec0'); letra = ImageFont.load_default()   # (a letra que vem com ele não tem "ç")
    for f in ('georgia.ttf', 'arial.ttf', 'DejaVuSans.ttf'):
        try: letra = ImageFont.truetype(f, 30); break
        except OSError: pass
    return I, ImageDraw.Draw(I), letra


def _revela(I, nome):
    """a foto na pasta de onde o chat a leva → a marca do arquivo"""
    import trabalho; n = '%s-%d.jpg' % (nome, int(time.time() * 1000)); pasta = os.path.join(trabalho.SESSOES, 'argus', 'fotos'); os.makedirs(pasta, exist_ok=True); I.save(os.path.join(pasta, n), quality=90)
    return 'ARQUIVO{fotos/%s}' % n


def fotografa_o_boletim():
    """O BOLETIM DELA NO CHAT (dono 27/12 06:14: "neste caso ela devia mostrar o boletim… é o mesmo quando ela queria mostrar o desenho e não conseguia"): as notas que a Central já mostra (aula_ao_vivo.boletim), numa foto → a
    marca do arquivo e as notas de hoje em palavras, para ela falar do que está lá; '' = nenhuma prova feita"""
    import aula_ao_vivo; B = [x for x in aula_ao_vivo.boletim() if x.get('v') is not None]; hoje = time.strftime('%d/%m')
    if not B: return ''
    n = (len(B) + 1) // 2; I, d, letra = _papel(1500, 130 + 58 * n); d.text((40, 34), 'Meu boletim', fill='#4d4a44', font=letra); d.text((1460, 34), 'a nota da última prova', fill='#8a7f66', font=letra, anchor='ra')
    for i, x in enumerate(B):
        a, y = 40 + i // n * 740, 110 + i % n * 58; d.line([(a, y + 46), (a + 680, y + 46)], fill='#d6c8a6', width=2)
        d.text((a, y), x['n'][:26], fill='#4d4a44', font=letra); d.text((a + 600, y), x['d'], fill='#8a7f66', font=letra, anchor='ra'); d.text((a + 680, y), str(x['v']), fill='#2f7d4f' if x['v'] >= 90 else '#a3392f' if x['v'] < 75 else '#4d4a44', font=letra, anchor='ra')
    H = [x for x in B if x['d'] == hoje]
    return '%s tirei a foto do meu boletim e ela já está no chat, com a nota da última prova de %d matérias%s' % (_revela(I, 'boletim'), len(B), '. As de hoje: ' + ', '.join('%s %d' % (x['n'], x['v']) for x in H) if H else '; hoje não fiz prova')


def fotografa(frase, CX=None):
    """A CÂMERA DO CADERNO (dono 26/12 23:28; ela pediu: "eu gostaria de aprender a tirar fotos"): a foto dos desenhos dela, que vai no balão. Quais: os que ela quis, ou ele disse, pelo nome inteiro (27/12: "A flor" saía por "guardião da Floresta"); ele, ou ela, falou em desenhos, os
    últimos quatro; senão, o último → a marca do arquivo e o que saiu na foto, ou '' (ainda não desenhou)"""
    q = getattr(_QUIS, 'q', None) or {}; _QUIS.q = None; P = [p for p in paginas(CX or casa.pc_central()) if p.get('desenho')]
    if not P: return ''
    P = list({p['desenho']['nome']: p for p in P}.values()); P.sort(key=lambda p: p['em']); s = lambda t: ' '.join(re.findall(r'\w+', casa.sem_acento(str(t or '')).lower())); dito = s(frase + ' ' + str(q.get('quero')))
    E = [p for p in P if ' %s ' % s(p['desenho']['nome']) in ' %s ' % dito][-4:] or P[-4 if 'desenhos' in dito.split() else -1:]
    z, W, H = 3, 960, 580; I, d, letra = _papel(W * (2 if len(E) > 1 else 1), H * ((len(E) + 1) // 2))
    for i, p in enumerate(E): x, y = i % 2 * W, i // 2 * H; d.text((x + 30, y + 16), p['desenho']['nome'], fill='#4d4a44', font=letra); _na_folha(d, p['desenho'], x + 30, y + 70, z)
    return '%s tirei a foto do meu caderno e ela já está no chat, com: %s' % (_revela(I, 'caderno'), '; '.join('"%s" (%s)' % (p['desenho']['nome'], ', '.join(str(x.get('parte')) for x in p['desenho']['partes'])[:200]) for p in E))


def aprendeu(frase, explicou, fio, CX=None, log=print, I=None):
    """QUEM PENSA ENSINA, E ELA CONTA (dono 26/12 23:29: "o motor devia ter ajudado a ensinar a ela"): ela pediu ajuda, e o que lhe explicaram chega a ela como chega o que uma ferramenta traz; ela entende e diz ao senhor
    com as palavras dela → a fala, ou None (não conseguiu: vai a explicação). O que ficou para ela vai ao diário (guarda)"""
    try: q = responde(frase, fio, CX=CX, I=I, log=log, ajuda=explicou); return q and q['escolha'] == 'falar' and q.get('fala') or None
    except Exception as e: log('ela não conseguiu contar o que aprendeu (vai a explicação): %s' % str(e)[:160]); return None


def guarda(frase, explicou, CX=None, log=print, I=None):
    """o que ela aprendeu com quem pensa mais fundo, escrito por ela no diário: da próxima vez, lembra"""
    if I is None: import intelecto as I
    CX = CX or casa.pc_central(); P = paginas(CX); t = time.time()
    c = I.caderno(casa.personalidade(casa.STELLA, falar=True), 'escrever: não sabia, pedi ajuda, e aprendi isto', 'O SENHOR DISSE: %s\nO QUE ME EXPLICARAM: %s' % (frase, explicou[:3000]))
    _escreve(CX, {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'motivo': P[-1].get('motivo') if P else None, 'escolha': 'escrever', 'quero': 'guardar o que aprendi', 'porque': 'eu não sabia, e pedi ajuda', 'sobre': 'aprendi: ' + frase[:120], 'lapis': c.get('lapis'), 'tinta': c.get('tinta'), 's': round(time.time() - t, 1)})
    log('ela guardou o que aprendeu: "%s"' % c.get('tinta'))


def aberto(P, e='pedir'):
    """O DESEJO QUE FICA (dono 25/12 04:03; o desenho: o circuito, O DESEJO): a página do último pedido dela (e='perguntar': da última pergunta), enquanto o senhor
    não responde — "ainda não" também é esperar — e ela não o risca, ou None"""
    p = next((p for p in reversed(P) if p['escolha'] == e or (e, p['escolha']) == ('pedir', 'riscar')), {})
    return p if p.get('escolha') == e and p.get('tinta') and p.get('resposta') in (None, 'ainda não') else None


def esperam(P):
    """O QUE ELA GUARDOU PARA O SENHOR (dono 27/12 04:29: "ela tem vontade de fazer algo, mas como esse algo não foi cumprido ela tenta o mais próximo"): o que só acontece com ele — mostrar, contar, saber dele — espera no
    caderno, sem chamar o celular dele, até ele falar com ela → as páginas, da mais velha para a mais nova (as 3 últimas)"""
    return [p for p in P if p.get('escolha') == 'esperar' and p.get('tinta') and not p.get('resposta')][-3:]


SEGUIU = 'a conversa seguiu'   # a marca do recado que não foi ao chat: ele falou antes


def chama(CX, P, log=print):
    """ELA CHAMA O SENHOR: o pedido e a pergunta que esperam vão ao chat com as palavras dela (o recado), e o celular avisa. UMA VEZ SÓ: a hora em que foi fica na
    página (chamou). Não deu (sem internet): vai na próxima vez que ela olhar — quando ele falar com ela, ou no próximo tempo livre."""
    import dono
    for p in (aberto(P), aberto(P, 'perguntar'), aberto(P, 'falar')):
        if not p or not p.get('recado') or p.get('chamou'): continue
        if dono.ultima(CX)[0] > time.mktime(time.strptime(p['em'], '%Y-%m-%dT%H:%M:%S')):   # ele falou enquanto ela escrevia: a conversa seguiu, e o recado não entra por cima dela (27/12: chegava antes da resposta). A página fica
            p['resposta'] = SEGUIU; _escreve(CX, {'marca': p['em'], 'resposta': p['resposta']}); continue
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
    J = [p['tinta'] + (' (ele respondeu: %s)' % p['resposta'] if p.get('resposta') not in (None, SEGUIU) else '') for p in P if p.get('escolha') == 'pedir' and p.get('tinta')]
    return 'pedido: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), 'O QUE VOCÊ JÁ PODE FAZER SOZINHA: %s\nO QUE JÁ PEDIU ANTES:\n%s' % ('; '.join(d for k, (d, _) in PODE.items() if k != 'pedir'), '\n'.join('- ' + t for t in J[-10:]) or 'nada ainda')


def _do_que_viveu(P):
    """escrever no diário, ou dizer mais alguma coisa ao senhor: sempre pode, e o material é o que aconteceu (vive o põe) → (o nome, '')"""
    return 'vivido: ' + time.strftime('%Y-%m-%dT%H:%M:%S'), ''


def _riscado(P):
    """o pedido que ela não quer mais: vontade também passa (dono 25/12 04:03) → (o nome, o material), ou None (não há pedido aberto)"""
    p = aberto(P); return p and ('riscou o ' + p['sobre'], 'O QUE VOCÊ TINHA PEDIDO: ' + p['tinta'])


PODE = {'rever': ('olhar de novo uma pergunta que errei na prova e entender o que confundi', _erros),
        'estudar': ('abrir uma aula, ler o que ela ensina e refazer perguntas dela', _aulas),
        'escrever': ('escrever no meu diário', _do_que_viveu),
        'falar': ('dizer mais alguma coisa ao senhor', _do_que_viveu),
        'perguntar': ('escrever uma pergunta para o senhor', _duvida),
        'desenhar': ('desenhar no caderno alguma coisa que eu quiser, a lápis, e colorir', _desenho),
        'pedir': ('pedir ao senhor uma coisa que eu gostaria de ter, de aprender ou de fazer e ainda não posso', _pedido),
        'riscar': ('riscar do caderno o que pedi ao senhor, porque não quero mais', _riscado),
        'esperar': ('guardar o que eu quero mostrar, contar, saber ou fazer com o senhor e ainda não aconteceu, e esperar até ele falar comigo', _do_que_viveu),
        'descansar': ('descansar, até acontecer algo', None)}
QUIS = ('escrever', 'falar', 'perguntar', 'pedir', 'riscar')   # as páginas em que o assunto é o que ela QUIS: sem isso na mão, ela queria perguntar do pronome e escrevia outra pergunta (24/12 10:52)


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
    if T and P and P[-1]['escolha'] == 'escrever': T.append('Conversei com o senhor, e guardei: "%s"' % P[-1]['tinta'])
    if T: T += ['Anotei o que ele me respondeu: "%s"' % p['tinta'] for p in reversed(list(itertools.takewhile(lambda p: p['escolha'] in ('anotar', 'escrever'), reversed(P)))) if p['escolha'] == 'anotar']
    return '\n'.join(T)


def responde(frase, fio, receita='', CX=None, log=print, I=None, para=lambda: False, cumpre=None, ajuda=''):
    """O SENHOR FALOU COM ELA: ela já ouviu (a leitura da frase: memoria/aprende.pela_mesa) e agora QUER, com quem ela é, o que ficou nela, o que aprendeu e o que lembra, e ESCOLHE: falar, uma das ferramentas dela, ou
    pedir ajuda. O que a ferramenta trouxe volta a ela, e ela quer de novo, já sabendo: a que CONSULTA, e a que FAZ (cumpre(o nome) a roda: vigia.atende) — quem conta ao senhor é ela, e não o aviso do programa (dono 26/12
    21:36). Uma coisa feita por fala: depois dela, só falar, olhar, ou desenhar ("pausa os estudos, eu quero ver o seu desenho"). O aviso fica de reserva: se ela não conseguir contar, o que foi feito não se perde, nem se faz outra vez. O trabalho da sessão e a ajuda, quem
    atende cumpre ('seguiu') → {'escolha', 'fala', 'quero', 'porque', 'usou': [(a ferramenta, o que trouxe)], 'seguiu'},
    ou None (para(): uma fala seguida levou esta). receita = a ferramenta que a aula desta situação ensinou. Levanta se o Intelecto não está ligado: vale o caminho de reserva."""
    if I is None: import intelecto as I
    from fonte import ferramentas; import bibliotecaria; CX = CX or casa.pc_central(); r = casa.STELLA
    # CADA LEMBRANÇA TEM UM NÚMERO, e ela aponta quais estão atrás do que vai dizer ('lembro'): só pode apontar uma que existe (dono 26/12 22:02: "se ela lembra de algo é por que ta na memória")
    M = []; poe = lambda t: M.append(t) or '[%d] %s' % (len(M), t)
    V = '\n'.join(map(poe, vivi(CX))); veio_ = {}; traz = lambda L: [veio_.get(x) or veio_.setdefault(x, poe(x)) for x in L]; busca = lambda q: traz(_busca(q)); lembrei = traz(ao_ouvir(frase)[0]); quis = None   # o que ela for buscar também ganha número
    try: import estuda; N = {} if ajuda or estuda.folha(CX).get('estado') == 'estudando' else _novas()   # a fila já rodando: quem estuda é ela, e não há o que abrir
    except Exception as x: N = {}; log('as aulas novas (segue sem elas): %s' % str(x)[:120])
    _ABRE.clear(); ficha, T, usou, fez, veio = casa.personalidade(r, falar=True), ferramentas.de_quem(r), [('pedir ajuda', ajuda[:3000])] if ajuda else [], {}, {}   # ajuda = o que lhe explicaram (aprendeu): já sabe, e agora só conta
    ainda = '\n'.join('"%s" (guardei para quando o senhor falasse comigo, e ele falou agora)' % p['tinta'] for p in esperam(paginas(CX)))   # o que esperava por ele chega com a fala dele
    antes = []   # O QUE ELA DISSE ANTES DE FAZER FICA, e o que diz depois completa (dono 27/12 02:57: "uma não apagar a outra e sim COMPLEMENTAR")
    while not para():   # acaba sempre: cada consulta sai da lista depois de usada
        pode = {'falar': 'dizer a ele, e fazer com as palavras tudo o que se faz falando (começar uma brincadeira, inventar, contar, perguntar, discordar): começa e acontece nesta mesma fala', **({n: ferramentas.linha(n, r) for n in T if n not in dict(usou) and not (fez and n not in ferramentas.DO_CADERNO and not ferramentas.so_consulta(n, r))} if not ajuda else {}), **({} if fez or ajuda else {'pedir ajuda': 'passar a quem pensa mais fundo e faz'})}
        if N and 'estudar' in pode: pode['estudar'] += _diz_aulas(N)
        try: q = I.quer(ficha, 'O senhor falou comigo.', '\n'.join('- %s "%s", e %s: %s' % (('fiz', n, 'aconteceu isto', veio.get(n) or veio.setdefault(n, poe(v))) if n in fez else ('usei', n, 'ela trouxe', veio.get(n) or veio.setdefault(n, poe(v)))) for n, v in usou) + ''.join('\n- já disse a ele, nesta mesma resposta: "%s"' % x for x in antes), pode, ainda=ainda, antes='\n\n'.join(antes), conversa=I.a_conversa(frase, fio, 'dono'), entendi=I.entendeu(frase), aprendi=I.aprendi(frase, pode, (), receita), vivi=V, lembrei='\n'.join(lembrei), busca=busca, conta=lambda: len(M), quis=quis, aulas=tuple(N) if N and 'estudar' in pode else ())
        except Exception as x:
            if not fez: raise
            log('ela fez, e não conseguiu contar (vai o aviso): %s' % str(x)[:160]); q = {}
        q['pensou'] = ' '.join(inteira(x + '.' * (x[-1:] not in '.!?')) for x in (' '.join(str(t or '').split()) for t in (q.get('penso'), q.get('desenvolve'), *(x['penso'] for x in q.get('trama') or []))) if x.strip(' ."').lower() not in ('', 'nada'))   # O PENSAMENTO FICA (27/12): vai ao caso da fala dela e volta no fio (bibliotecaria.fio), só para ela
        quis = {k: q[k] for k in ('penso', 'quero', 'porque', 'lembrar', 'lembrou') if k in q} if q.get('lembrou') is not None else quis   # o 1º tempo da vontade vale para a resposta inteira
        e = q.get('escolha') if q.get('escolha') in pode or not fez else 'falar'
        if e not in pode: raise RuntimeError('a escolha dela não veio: %s' % str(q)[:120])
        log('a vontade dela: %s%s — "%s" (%s)%s · ao ouvir, lembrou: %s · foi lembrar de: "%s" e veio: %s · lembra: %s' % ('pensou: "%s" → ' % q['penso'] if q.get('penso') else '', e, q.get('quero'), q.get('porque'), ' · desenvolveu: "%s"' % q['desenvolve'] if q.get('desenvolve') else '', ' · '.join(x[:160] for x in lembrei) or 'nada', q.get('lembrar'), ' · '.join(x[:90] for x in q.get('lembrou') or ()) or 'nada', ' · '.join('[%s] %s' % (n, M[int(n) - 1][:160]) if str(n).isdigit() else str(n) for n in q.get('lembro') or ()) or '-'))
        fala = str(q.get('fala') or '').strip()
        if e not in ('falar', 'pedir ajuda') and fala:   # falou e foi fazer: a fala fica. A de quem ainda vai CONSULTAR não: o que ela diria antes de olhar não está conferido (só no registro)
            log('o que ela disse antes de "%s": "%s"' % (e, fala))
            if not ferramentas.so_consulta(e, r) and fala not in antes: antes.append(fala)
        if e == 'falar': fala = '\n\n'.join([x for x in antes if not fala or x != fala and not bibliotecaria.perto([x], fala, 1, .9)] + [fala] * bool(fala)); q = dict(q, fala=fala)   # o que diz depois completa; se é o mesmo dito de novo, fica só o de depois, que já sabe o que aconteceu
        if e == 'falar' and fez: f = next(iter(fez.values())); return dict(q, usou=usou, escolha='falar', fala=' '.join(x for x in (next((g['foto'] for g in fez.values() if g.get('foto')), ''), fala or f['texto']) if x))
        if e in ('falar', 'pedir ajuda'): return dict(q, usou=usou, escolha='falar' if fala and e == 'falar' else 'pedir ajuda')
        if e == 'estudar' and q.get('aula') in N:   # escolheu QUAL: abre-a assim que acabar de falar com ele (_vive), e a fila não liga
            f = {'veio': 'escolhi a aula "%s": abro e faço a prova dela logo que eu acabar de responder ao senhor' % q['aula'], 'texto': 'Vou abrir a aula "%s" agora, senhor, e fazer a prova dela.' % q['aula']}; _ABRE['q'] = dict(q); fez[e] = f; usou.append((e, f['veio'])); continue
        if not ferramentas.so_consulta(e, r):
            try: _QUIS.q = q if e in ferramentas.DO_CADERNO else None; f = cumpre(e) if cumpre else {}
            except Exception as x: f = None; log('o que ela escolheu fazer não deu: %s' % str(x)[:160])
            if f and f.get('veio'): fez[e] = f; usou.append((e, f['veio'][:3000])); continue
            if f is None: usou.append((e, 'não consegui fazer isto agora')); continue
            return dict(q, usou=usou, seguiu=f)
        usou.append((e, str(ferramentas.viva(e, r, frase) or 'nada')[:3000]))


_ABRE = {}   # a aula nova que ela escolheu na conversa ({'q': o que ela quis}): a primeira coisa que faz quando a conversa acaba
_VIVE = threading.Lock()   # uma vida por vez: a de antes acaba o passo em que está, vê que o senhor falou, e para


def vive(CX=None, log=print, I=None, conversa=None):
    """ELA É LIVRE, do que aconteceu até querer descansar → o que fez, em uma linha, ou None (nada novo). I = a prova troca o Intelecto. conversa = (o que ela entendeu, o que respondeu): o senhor falou com ela, ela já
    respondeu, e agora é livre do mesmo jeito que quando está sozinha (o dono, 26/12: "basicamente quer dar mais liberdade para ela?" · "eu concordo")"""
    import dono; CX = CX or casa.pc_central(); t0 = dono.ultima(CX)[0]
    with _VIVE:
        if conversa and I is None:
            import intelecto
            try: _fica(CX, log, intelecto, t0)   # primeiro, o que viveu fica com ela, também no meio de um estudo; depois ela segue livre
            except Exception as e: log('o que ela viveu ainda não ficou (segue): %s' % str(e)[:160])
        return _vive(CX, log, I, conversa, t0)


def _vive(CX, log, I, conversa, t0):   # t0 = a hora da última fala dele quando ela ficou livre
    P = paginas(CX); antes = P[-1].get('motivo') if P else None; m = antes if conversa else aconteceu(CX)
    if not m and not conversa: return None
    ficha = casa.personalidade(casa.STELLA, falar=True)
    if antes == m and not conversa: return None                       # o PC só religou: nada mudou no mundo dela
    if I is None: import intelecto as I; from intelecto import maior
    else: maior = I
    if not maior.vivo(prazo=2): raise RuntimeError('o tempo livre espera o Intelecto ligar')
    ouviu(CX, log, I); P = paginas(CX)               # o que ele respondeu com o PC desligado, e o recado que ainda não foi
    import bibliotecaria, dono, estuda
    tinha = [g for g in esperam(P) if time.mktime(time.strptime(g['em'], '%Y-%m-%dT%H:%M:%S')) <= t0] if conversa else []   # O QUERER AMADURECE (27/12): o que ela guardou esteve com ela nesta conversa, e ela o relê antes de querer de novo — cresceu, mudou ou passou: quem diz é ela. Até aqui a página se fechava antes de ela olhar, e a vontade recomeçava do zero a cada fala
    for g in tinha: g['resposta'] = SEGUIU; _escreve(CX, {'marca': g['em'], 'resposta': SEGUIU})
    # A CONVERSA QUE ACABOU ESTÁ RESPONDIDA (dono 27/12 03:08: "Ela JÁ respondeu mas é como se do jeito que o fluxograma ta ele repete 3x a mesma coisa"): o tempo livre começava com "o senhor falou comigo", a mesma fala, como se fosse nova, e ela
    # respondia outra vez, por pergunta e por pedido
    if conversa: import conversa as caderno_; u = (caderno_.casos(casa.STELLA) or [{}])[-1]; u = u if str(u.get('resposta'))[:200] == conversa[1][:200] else {}; fez = u.get('resultado')   # o que ela fez para ele nesta fala: está feito; e o que pensou antes de dizê-la vai com ela para o tempo livre (27/12: ficava na conversa, e sozinha ela voltava a um assunto já respondido)
    diz = 'Conversei com o senhor. %s%s%s Eu já respondi a ele: "%s". Isso está respondido, e agora a vez de falar é dele.' % (conversa[0], ' Antes de falar eu pensei, e só eu sei: "%s".' % u['pensou'] if u.get('pensou') else '', ' Eu fiz, e está pronto: %s.' % fez if fez else '', conversa[1]) if conversa else _diz(CX, m, antes, P)
    if not diz: return None
    outro = lambda: estuda.folha(CX).get('estado') == 'estudando' or bool(estuda._RODANDO)
    livre = lambda: dono.ultima(CX)[0] == t0 and not outro()   # só olha: quem fecha um estudo é o plantão (estuda.rodando)
    hora = lambda p: time.mktime(time.strptime(p['em'], '%Y-%m-%dT%H:%M:%S'))
    feito = [p for p in P if p.get('desenho') and hora(p) >= t0] if conversa else []   # o que já desenhou para ele nesta conversa está feito   # sem limite de vezes: ela para quando quer descansar (as 30 últimas coisas feitas cabem na leitura dela)
    primeira = True
    while True:
        if not livre(): fim = 'parou: o senhor falou, ou um estudo começou'; break
        a = aberto(P); ainda = '"%s" (pedi ao senhor em %s/%s, e ele %s)' % (a['tinta'], a['em'][8:10], a['em'][5:7], 'respondeu: ainda não' if a.get('resposta') else 'ainda não respondeu') if a else ''; ainda = '\n'.join([ainda] * bool(ainda) + ['"%s" (tinha guardado, e estava comigo nesta conversa)' % g['tinta'] for g in tinha] + ['"%s" (guardei para quando o senhor falar comigo)' % g['tinta'] for g in esperam(P)])   # o desejo que fica: ela o lê antes de cada escolha
        espera = bool(conversa) or any(p['escolha'] == 'falar' and hora(p) > t0 for p in P[-30:])   # disse uma coisa ao senhor, e ele ainda não falou: espera, como quando pergunta (sem isso ela repetia, 26/12). RESPONDER A ELE TAMBÉM É FALAR (o dono viu, 27/12 00:36: "não percebe que respondeu, anota no caderno e responde de novo, só assim ela para"): só o que estava no caderno contava
        dá = {k: f(P) if f and not (k == 'riscar' and a in feito or k == 'falar' and espera or k == 'perguntar' and conversa and '?' in conversa[1]) else None for k, (_, f) in PODE.items()}   # o que ela acabou de pedir só se risca noutro tempo livre; e o que perguntou na resposta está perguntado (27/12 04:02: perguntava outra vez, sozinha)
        pode = {k: PODE[k][0] for k in PODE if dá[k] or k == 'descansar'}; A = dá['estudar'] or {}
        if A: pode['estudar'] += _diz_aulas(A)
        ja = _ABRE.pop('q', None); q = ja if ja and ja.get('aula') in A else I.quer(ficha, diz, '\n'.join('- %s: está feito' % x for x in (['respondi a ele'] if conversa else []) + [t for _, t in ficou(feito)][-30:]), pode, tuple(A), ainda, vivi='\n'.join('- ' + x for x in vivi(CX)), busca=_busca); e = q.get('escolha')
        if e not in pode: raise RuntimeError('a escolha dela não veio: %s' % str(q)[:120])
        if primeira:   # DO QUE ELA GOSTOU, OU NÃO, no que acabou de viver (27/12: jogava, e ficavam só as regras; depois, querendo brincar, não lembrava de nada): vai ao diário com as palavras dela, uma vez, e volta quando ela quiser alguma coisa (lembra)
            g = ' '.join(str(q.get('gostei') or '').split()); G = [x['tinta'] for x in P if x.get('sobre') == 'gosto']
            if g and g.strip(' ."').lower() != 'nada' and not bibliotecaria.perto(G, g, 1, .9): x = {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'motivo': m, 'escolha': 'escrever', 'sobre': 'gosto', 'tinta': g if g[-1] in '.!?' else g + '.'}; _escreve(CX, x, log); P.append(x); log('o gosto dela: "%s"' % g)
        tinha, primeira = [], False
        p = {'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'motivo': m, 'escolha': e, 'quero': q.get('quero'), 'porque': q.get('porque')}
        if dá[e]:
            if not livre(): fim = 'parou: o senhor falou, ou um estudo começou'; break
            t = time.time()
            if e == 'desenhar':
                _traca(p, ficha, P, I, diz, q.get('lembrou'))
            elif e == 'esperar': p.update(sobre=dá[e][0], lapis=q.get('porque'), tinta=q.get('quero'))   # as palavras já são dela: não se escreve de novo
            elif e == 'estudar':
                t_ = q.get('aula') if q.get('aula') in A else max(A, key=lambda k: A[k]['erros']); r = _estuda(t_, A[t_], outro if A[t_].get('nova') else lambda: not livre(), log)   # a prova de uma aula nova vai até o fim, mesmo que ele fale com ela   # não disse qual: a que ela mais errou
                if r is None: fim = 'parou: o senhor falou, ou um estudo começou'; break
                c = I.caderno(ficha, 'estudar: abri a aula "%s", li e %s %d perguntas' % (t_, 'fiz a prova, de' if A[t_].get('nova') else 'refiz', r[0]['total']), r[1]); p.update(r[0], lapis=c.get('lapis'), tinta=c.get('tinta'))
            else:
                r = e in ('falar', 'perguntar', 'pedir')   # estes são para ele: levam o recado
                L = q.get('lembrou') if e in QUIS else ()
                c = I.caderno(ficha, PODE[e][0], ('O QUE VOCÊ PENSOU: %s\nO QUE VOCÊ QUIS: %s\nPOR QUÊ: %s\n\nO QUE ACONTECEU: %s\n\n' % (q.get('penso') or 'nada', p['quero'], p['porque'], diz) if e in QUIS else '') + dá[e][1] + ('\n\nO QUE ISTO FAZ VOCÊ LEMBRAR:\n' + '\n'.join('- ' + x for x in L) if L else ''), r); p.update(sobre=dá[e][0], lapis=c.get('lapis'), tinta=c.get('tinta'), **({'recado': inteira(c.get('recado')) or c.get('tinta')} if r else {}))
            p['s'] = round(time.time() - t, 1)
        if not (conversa and e == 'descansar'): _escreve(CX, p, log)   # descansar depois de uma conversa não é página
        P.append(p); feito.append(p); chama(CX, P, log); log('o tempo livre: ela quis %s — "%s" (%s) · foi lembrar de: "%s" e veio: %s%s' % (e, p['quero'], p['porque'], q.get('lembrar'), ' · '.join(x[:90] for x in q.get('lembrou') or ()) or 'nada', ' · desenhou: %s%s' % (p['desenho']['nome'], ', e escreveu: "%s"' % p['tinta'] if p.get('tinta') else '') if p.get('desenho') else ' · escreveu: "%s"' % p['tinta'] if p.get('tinta') else ''))
        if e in ('descansar', 'esperar'): fim = 'descansou' if e == 'descansar' else 'espera o senhor'; break
    return 'o tempo livre: %s · %s' % (', '.join(['respondi a ele'] * bool(conversa) + [p['escolha'] for p in feito]) or 'nada', fim)


def conta(CX=None):
    """o que ela fez no último tempo livre, para quem o dono pergunta (ferramentas._andamento) → [uma frase por coisa]"""
    P = paginas(CX); P = [p for p in P if p.get('motivo') == P[-1].get('motivo')] if P else []
    return ['às %s, a Stella anotou no caderno o que o dono respondeu: "%s"' % (p['em'][11:16], p.get('tinta')) if p['escolha'] == 'anotar' else 'no tempo livre, às %s, a Stella quis %s porque "%s"%s' % (p['em'][11:16], {'rever': 'rever um erro da prova', 'reler': 'reler a conversa com o dono', 'perguntar': 'deixar uma pergunta para o dono', 'pedir': 'fazer um pedido ao dono', 'riscar': 'riscar um pedido que não quer mais', 'escrever': 'escrever no diário', 'falar': 'dizer mais uma coisa ao dono', 'esperar': 'guardar uma coisa para quando o dono falar com ela', 'desenhar': 'desenhar', 'estudar': 'estudar a aula "%s" (refez %s perguntas, acertou %s)' % (p.get('aula'), p.get('total'), p.get('certas'))}.get(p['escolha'], p['escolha']), p.get('porque'), ' e desenhou no caderno: %s' % p['desenho']['nome'] if p.get('desenho') else ' e escreveu no caderno: "%s"' % p['tinta'] if p.get('tinta') else '') for p in P]
