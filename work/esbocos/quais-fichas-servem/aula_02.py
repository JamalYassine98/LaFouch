import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A AULA 02 DA SITUAÇÃO, EM RASCUNHO (dono 18/12: "o que resolveria é justamente quais fichas funcionam e usar elas" · "Concordo" a começar pela
# aula nova e medir na escola). Parte da aula 01 (escola/intelecto/base/situacao/01-qual-e-a-situacao.json) e troca SÓ o que obrigava a escolher
# UMA: o começo, as regras 3, 6 e 16, o pedido e o formulário. O formulário de antes (a mais próxima + o teste do assunto em comum + bate) vira
# uma LISTA de até 3 conferências iguais àquela — uma por assunto da fala. O RASCUNHO FICA AQUI (aula-02-rascunho.json): na pasta da escola
# ele passaria a valer na conversa na hora (maior.aula lê a aula mais nova), e isso só depois da medida e do sim do dono.
#   python3 aula_02.py          escreve o rascunho
#   python3 aula_02.py mede [N] mede no Intelecto que ESTÁ de pé (o da conversa; só lê, não liga nem desliga) as N primeiras das 300 da prova
#                               guardada (todas, sem N) com a aula 02 e compara, pergunta a pergunta, com a resposta dela pura com a aula 01
#                               (escola/intelecto/juiz/juiz-notas.json). Pedido "estuda" (matéria intelecto). ~2 s por pergunta.
#   python3 aula_02.py duplas [N]   mede N (100) falas com DOIS assuntos, certas por construção: ela marca as duas?
#   python3 aula_02.py le           lê o que ela pensa em CADA conferência (as lições, as duplas delas, as 300 guardadas e as duplas delas): ~2 h
#   python3 aula_02.py juiz         ensina o juiz com UMA NOTA POR FICHA marcada e mede: ele barra só a ficha que não confirma?
import os, json, glob, time
AQUI = os.path.dirname(os.path.abspath(__file__)); RASCUNHO = os.path.join(AQUI, 'aula-02-rascunho.json'); TETO = 3
TROCAS = [
 ('QUAL É A SITUAÇÃO? (o ENTENDER nomeia o assunto do pedido)', 'QUAIS SITUAÇÕES SERVEM? (o ENTENDER nomeia os assuntos do pedido)'),
 ('Seu trabalho: dizer QUAL situação é a do que o cliente disse, ou "0" (nenhuma).',
  'Seu trabalho: dizer QUAIS situações são as do que o cliente disse — uma, mais de uma (quando a fala traz mais de um assunto e há uma candidata para cada), ou nenhuma.'),
 ('3. Se duas parecem servir, fica a que descreve o que o cliente disse mais de perto; a mais genérica só serve se nenhuma específica serve.',
  '3. Para CADA assunto da fala vale UMA candidata: se duas parecem servir ao MESMO assunto, fica a que o descreve mais de perto; a mais genérica só serve se nenhuma específica serve. Se a fala traz DOIS assuntos e há uma candidata para cada um, as DUAS valem — não escolha entre elas.'),
 ('4. Se NENHUMA situação da lista tem o assunto do cliente, a resposta é 0.', '4. Se NENHUMA situação da lista tem um assunto do cliente, a resposta é nenhuma (nenhum "sim").'),
 ('6. Primeiro ache a candidata mais próxima; depois confira se ela realmente trata do assunto. A resposta final (o programa calcula) é o número dela se bate, ou 0 se não bate.',
  '6. Para cada assunto da fala, primeiro ache a candidata mais próxima dele; depois confira se ela realmente trata desse assunto. A resposta final (o programa calcula) são os números das que batem; nenhuma bate = nenhuma.'),
 ('16. Cliente fala de dois assuntos ("oi, queria trocar e também saber o prazo"): escolha o que ele pede PRIMEIRO ou o principal; os outros ficam para a próxima fala.',
  '16. Cliente fala de dois assuntos ("oi, queria trocar e também saber o prazo"; "tá ficando esperto, que orgulho de você"): confira a candidata de CADA um (a de trocar e a do prazo; a de brincar que é esperto e a do orgulho). As que batem valem juntas; a que não bate fica de fora sem derrubar a outra.'),
]
PEDIDO = '''Preencha NESTA ordem:
1. "interpretacao": o que o cliente quer dizer (ou sente, ou comenta). Se a fala traz mais de um assunto, diga todos.
2. "assuntos_do_pedido": cada assunto em poucas palavras (quase sempre é um só).
3. "confere": uma conferência para CADA assunto, na ordem em que o cliente os disse (no máximo %d, sem repetir candidata; sempre pelo menos uma — a do assunto principal). Em cada conferência:
   a. "mais_proxima": o número da candidata MAIS PRÓXIMA desse assunto.
   b. "assunto_da_candidata": o assunto dessa candidata, com as suas palavras.
   c. "mesmo_assunto": complete em poucas palavras "os dois tratam de ___" — se não conseguir completar sem forçar (são assuntos diferentes), escreva "nada em comum".
   d. "bate": "sim" só se em (c) você achou um assunto em comum REAL (a mesma situação da vida do cliente, regra 7); "não" se escreveu "nada em comum" ou se o ponto em comum é só uma palavra solta (óculos, pedido, dúvida, modelo).
Não crie uma conferência para uma candidata só porque ela existe: cada conferência é de um assunto que o cliente DISSE.''' % TETO


def rascunho():
    a = json.load(open(sorted(glob.glob(casa.escola('intelecto', 'base', 'situacao', '*.json')))[-1], encoding='utf-8')); livro = a['livro']
    for de, para in TROCAS:
        assert livro.count(de) == 1, de[:60]; livro = livro.replace(de, para)
    P = a['formulario']['properties']; um = {k: P[k] for k in ('mais_proxima', 'assunto_da_candidata', 'mesmo_assunto', 'bate')}
    forma = {'type': 'object', 'required': ['interpretacao', 'assuntos_do_pedido', 'confere'], 'additionalProperties': False,
             'properties': {'interpretacao': {'type': 'string', 'maxLength': 160}, 'assuntos_do_pedido': {'type': 'string', 'maxLength': 90},
                            'confere': {'type': 'array', 'minItems': 1, 'maxItems': TETO, 'items': {'type': 'object', 'required': list(um), 'additionalProperties': False, 'properties': um}}}}
    r = {'_sobre': 'RASCUNHO da aula 02 (18/12): QUAIS situações servem — a fala pode tocar mais de uma ficha. Feito por work/esbocos/quais-fichas-servem/aula_02.py a partir da aula 01; ainda não vale.',
         'livro': livro, 'pedido': PEDIDO, 'formulario': forma}
    json.dump(r, open(RASCUNHO, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return r


def servem(f):
    """os números das candidatas que batem, na ordem, sem repetir"""
    return list(dict.fromkeys(str(c.get('mais_proxima')) for c in f.get('confere') or [] if c.get('bate') == 'sim'))


def mede(n=None):
    sys.path[:0] = [casa.cerebro(), casa.escola()]; from intelecto import maior; import juiz
    r = rascunho(); diz = juiz.diz
    if not maior.vivo(): sys.exit('o maior não está ligado: esta medida não o liga (só lê o que está de pé)')
    Q, g, nl = juiz.perguntas(); Q, g = Q[nl:], g[nl:]; N = json.load(open(os.path.join(casa.pc_escola('juiz', materia='intelecto'), 'juiz-notas.json'), encoding='utf-8'))
    assert N['gabarito'] == g, 'as notas guardadas não são destas perguntas'; ela = N['ela']
    if n: Q, g, ela = Q[:int(n)], g[:int(n)], ela[:int(n)]
    forma = json.loads(json.dumps(r['formulario'])); forma['properties']['confere']['items']['properties']['mais_proxima'] = {'type': 'string', 'enum': [str(i + 1) for i in range(maior.CANDIDATAS)]}
    anota = maior.usa(prazo=180); S, T, R = [], [], []; t0 = time.time()
    for i, q in enumerate(Q):
        try: f, seg, _n, _t = anota(r['livro'] + '\n\n' + r['pedido'], q['frase'], forma, 600)
        except Exception as e: diz('   pergunta %d: %s: %s' % (i + 1, type(e).__name__, str(e)[:160])); f, seg = {}, 0
        S.append(servem(f)); T.append(seg); R.append(f)
        if (i + 1) % 25 == 0: diz('   %d de %d · %.1f s cada' % (i + 1, len(Q), (time.time() - t0) / (i + 1)))
    I = range(len(Q)); tem = [i for i in I if g[i] != '0']; sem = [i for i in I if g[i] == '0']
    diz('==== %d perguntas da prova guardada (%d com uma ficha certa, %d sem nenhuma) · %.1f s cada (a do meio %.1f s)' % (len(Q), len(tem), len(sem), sum(T) / len(T), sorted(T)[len(T) // 2]))
    diz('AULA 01 (uma ficha; a resposta dela pura): acertou %d · das com ficha %d de %d · das sem nenhuma %d de %d' % (sum(ela[i] == g[i] for i in I), sum(ela[i] == g[i] for i in tem), len(tem), sum(ela[i] == '0' for i in sem), len(sem)))
    so = [i for i in tem if S[i] == [g[i]]]; com = [i for i in tem if g[i] in S[i] and len(S[i]) > 1]; nada = [i for i in tem if not S[i]]; outra = [i for i in tem if S[i] and g[i] not in S[i]]
    diz('AULA 02 (quais servem) · das %d COM ficha certa: só a certa %d · a certa e mais outra(s) %d · nenhuma %d · só outra(s) %d' % (len(tem), len(so), len(com), len(nada), len(outra)))
    diz('AULA 02 · das %d SEM nenhuma: disse nenhuma %d · marcou alguma (forçou) %d' % (len(sem), sum(not S[i] for i in sem), sum(bool(S[i]) for i in sem)))
    diz('   pela conta da aula 01 (a resposta tem de ser SÓ a certa, ou nenhuma): %d · contando "a certa e mais outra" como certa: %d' % (len(so) + sum(not S[i] for i in sem), len(so) + len(com) + sum(not S[i] for i in sem)))
    diz('   quantas marcou por pergunta: %s' % {k: sum(len(s) == k for s in S) for k in range(TETO + 1)})
    diz('   o que a 02 consertou (a 01 errou, a 02 tem a certa ou diz nenhuma certo): %d · o que estragou (a 01 acertou, a 02 não tem a certa ou forçou): %d'
        % (sum(ela[i] != g[i] and ((g[i] != '0' and g[i] in S[i]) or (g[i] == '0' and not S[i])) for i in I), sum(ela[i] == g[i] and not ((g[i] != '0' and g[i] in S[i]) or (g[i] == '0' and not S[i])) for i in I)))
    for i in com[:12]:   # as que marcou a mais: para os olhos (a outra serve mesmo? o gabarito só tem uma)
        diz('   A MAIS · %s → certa [%s] · marcou %s · %s' % (q_fala(Q[i]), g[i], S[i], ' | '.join('%s: %s' % (c.get('mais_proxima'), c.get('mesmo_assunto')) for c in R[i].get('confere') or [])[:260]))
    json.dump({'gabarito': g, 'aula01': ela, 'aula02': S, 'segundos': T, 'respostas': R}, open(os.path.join(casa.pc_escola('juiz', materia='intelecto'), 'aula02-rascunho-notas%s.json' % ('-ensaio' if n else '')), 'w', encoding='utf-8'), ensure_ascii=False)


def duplas_de(T, n):
    """FALAS COM DOIS ASSUNTOS, certas por construção, de T = [(a pergunta, o número da ficha certa)]: junta a fala de A com a da seguinte, B, e
    põe a ficha certa de B no lugar de uma errada da lista de A → as DUAS são as certas. → [{'frase', 'certas'}] (até n)"""
    import re
    D = []; cands = lambda q: re.findall(r'\[(\d)\] (\S+) — ([^\n]+)', q['frase'])
    for k in range(len(T)):
        (qa, ga), (qb, gb) = T[k], T[(k + 1) % len(T)]; Ca = cands(qa); Cb = dict((c[0], c) for c in cands(qb))
        if len(Ca) != 6 or gb not in Cb or Cb[gb][1] in [c[1] for c in Ca]: continue
        sai = max(c[0] for c in Ca if c[0] != ga); fa, fb = (re.search(r'cliente: (.*)', q['frase']).group(1).strip() for q in (qa, qb))
        lista = '\n'.join('[%s] %s — %s' % ((c[0],) + (Cb[gb][1:] if c[0] == sai else c[1:])) for c in Ca)
        D.append({'frase': 'CONVERSA:\ncliente: %s. E outra coisa: %s\n\nSITUAÇÕES CANDIDATAS:\n%s' % (fa.rstrip('.!'), fb, lista), 'certas': [ga, sai]})
        if len(D) >= int(n): break
    return D


def duplas(n=100):
    """mede se, com a aula 02, ela marca as DUAS fichas de uma fala com dois assuntos (as da prova guardada)"""
    sys.path[:0] = [casa.cerebro(), casa.escola()]; from intelecto import maior; import juiz
    r = rascunho(); diz = juiz.diz
    if not maior.vivo(): sys.exit('o maior não está ligado: esta medida não o liga (só lê o que está de pé)')
    Q, g, nl = juiz.perguntas(); D = duplas_de([(q, x) for q, x in zip(Q[nl:], g[nl:]) if x != '0'], n)
    forma = json.loads(json.dumps(r['formulario'])); forma['properties']['confere']['items']['properties']['mais_proxima'] = {'type': 'string', 'enum': [str(i + 1) for i in range(maior.CANDIDATAS)]}
    anota = maior.usa(prazo=180); S, T2, R = [], [], []
    for i, q in enumerate(D):
        try: f, seg, _n, _t = anota(r['livro'] + '\n\n' + r['pedido'], q['frase'], forma, 600)
        except Exception as e: diz('   dupla %d: %s: %s' % (i + 1, type(e).__name__, str(e)[:160])); f, seg = {}, 0
        S.append(servem(f)); T2.append(seg); R.append(f)
        if (i + 1) % 25 == 0: diz('   %d de %d' % (i + 1, len(D)))
    I = range(len(D)); as2 = [i for i in I if set(D[i]['certas']) <= set(S[i])]; mais = [i for i in I if set(S[i]) - set(D[i]['certas'])]
    diz('==== %d falas com DOIS assuntos (certas por construção) · %.1f s cada' % (len(D), sum(T2) / max(len(T2), 1)))
    diz('   marcou as DUAS certas: %d · só a 1ª: %d · só a 2ª: %d · nenhuma das duas: %d · marcou alguma que não era: %d'
        % (len(as2), sum(D[i]['certas'][0] in S[i] and D[i]['certas'][1] not in S[i] for i in I), sum(D[i]['certas'][1] in S[i] and D[i]['certas'][0] not in S[i] for i in I), sum(not set(D[i]['certas']) & set(S[i]) for i in I), len(mais)))
    for i in [i for i in I if i not in as2][:10]: diz('   NÃO AS DUAS · %s → certas %s · marcou %s · %s' % (q_fala(D[i])[:150], D[i]['certas'], S[i], ' | '.join('%s: %s (%s)' % (c.get('mais_proxima'), c.get('mesmo_assunto'), c.get('bate')) for c in R[i].get('confere') or [])[:240]))
    json.dump({'duplas': D, 'aula02': S, 'segundos': T2, 'respostas': R}, open(os.path.join(casa.pc_escola('juiz', materia='intelecto'), 'aula02-rascunho-duplas.json'), 'w', encoding='utf-8'), ensure_ascii=False)


PONTO = r'"bate"\s*:\s*"[^"]*"\s*\}'   # o fim de cada conferência do formulário: onde se lê o estado de dentro dela (maior.usa, estado=)
DUPLAS_LICOES, DUPLAS_PROVA = 400, 100


def conjuntos():
    """as perguntas do juiz da aula 02 → (Q = [{'frase', 'certas'}], nl = quantas são de ensinar): as 2.000 lições + DUPLAS_LICOES falas com dois
    assuntos feitas delas · depois, só para medir: as 300 da prova guardada + DUPLAS_PROVA feitas delas (as mesmas da medida de 17:24)."""
    sys.path[:0] = [casa.cerebro(), casa.escola()]; import juiz
    Q, g, nl = juiz.perguntas(); um = lambda a, b: [{'frase': q['frase'], 'certas': [x] if x != '0' else []} for q, x in zip(Q[a:b], g[a:b])]
    com = lambda a, b: [(q, x) for q, x in zip(Q[a:b], g[a:b]) if x != '0']
    L = um(0, nl) + duplas_de(com(0, nl), DUPLAS_LICOES); return L + um(nl, len(Q)) + duplas_de(com(nl, len(Q)), DUPLAS_PROVA), len(L)


def _arq():
    return os.path.join(casa.pc_escola('juiz', materia='intelecto'), 'aula02-estados.pt')


def le():
    """LÊ o que ela pensa em cada conferência de cada pergunta, com a aula 02 (pela leitura da escola do juiz: juiz.leitura)"""
    import torch, re
    Q, nl = conjuntos(); from intelecto import maior; import juiz; r = rascunho(); livro = r['livro'] + '\n\n' + r['pedido']
    forma = json.loads(json.dumps(r['formulario'])); forma['properties']['confere']['items']['properties']['mais_proxima'] = {'type': 'string', 'enum': [str(i + 1) for i in range(maior.CANDIDATAS)]}
    nomes = lambda q, N: ' + '.join(dict(re.findall(r'\[(\d)\] \S+ — ([^\n]+)', q['frase'])).get(n, n) for n in N) or 'nenhum livro serve'
    def uma(anota, q):
        f = anota(livro, q['frase'], forma, 600, forcas={'mais_proxima': r'\d'}, estado=PONTO)[0]; C = f.get('confere') or []
        E, F = f.get('_estado') or [], (f.get('_forca') or {}).get('mais_proxima') or []
        if len(E) != len(C) or len(F) != len(C): raise RuntimeError('vieram %d conferências, %d estados e %d certezas (%s)' % (len(C), len(E), len(F), f.get('sem_estado') or f.get('pelo_chat') or f.get('ilegivel')))
        itens = [(str(c.get('mais_proxima')), c.get('bate') == 'sim', F[k][0]) for k, c in enumerate(C)]
        return ({'itens': itens, 'X': [torch.tensor(e, dtype=torch.float32) for e in E]},
                (dict(q, gabarito={'livro': nomes(q, q['certas'])}), {'livro': nomes(q, [n for n, b, _c in itens if b])}))
    marcou = lambda I: list(dict.fromkeys(n for n, b, _c in I if b))
    juiz.leitura(Q, _arq(), ('itens', 'X'), uma, lambda G, k: set(marcou(G['itens'][k])) == set(Q[k]['certas']), 'O juiz das várias fichas: o que ela pensa em cada uma')


def juiz_das_varias():
    """ENSINA o juiz com UMA NOTA POR FICHA marcada (as lições e as duplas delas) e MEDE nas 300 guardadas e nas duplas delas: ela com a aula 02
    pura × com o juiz barrando SÓ a ficha que ele não confirma. Usa o ensino da escola do juiz (juiz.ensina) e a entrada do Intelecto (juiz.entrada)."""
    import torch
    Q, nl = conjuntos(); from intelecto import juiz as do_intelecto; import juiz; diz = juiz.diz; G = juiz._lido(Q, _arq(), ('itens', 'X'))
    if len(G['itens']) < len(Q): sys.exit('só %d de %d perguntas lidas: antes, python3 aula_02.py le' % (len(G['itens']), len(Q)))
    # os exemplos: cada ficha que ela MARCOU (bate sim) — a 1ª vez de cada número; certo = está entre as certas da pergunta
    EX = []   # (a pergunta, o número, a entrada, certo?)
    for k, q in enumerate(Q):
        visto = set()
        for (n, b, c), x in zip(G['itens'][k], G['X'][k]):
            if b and n not in visto: visto.add(n); EX.append((k, n, do_intelecto.entrada(x.tolist(), c), int(n in q['certas'])))
    tr = [e for e in EX if e[0] < nl and e[2]]; te = [e for e in EX if e[0] >= nl and e[2]]
    diz('==== %d perguntas (%d de ensinar) · fichas marcadas: %d de ensinar (%d certas) · %d de medir (%d certas)' % (len(Q), nl, len(tr), sum(e[3] for e in tr), len(te), sum(e[3] for e in te)))
    forca, Nc, f, P = juiz.ensina(torch.tensor([e[2] for e in tr]), torch.tensor([e[3] for e in tr]))
    def fica(E, N, regua):   # {a pergunta: as fichas que valem} — a marcada que o juiz não confirma sai, SÓ ela
        S = {}
        for e, v in zip(E, N):
            S.setdefault(e[0], [])
            if v is None or v >= regua: S[e[0]].append(e[1])
        return S
    certo = lambda k, S: set(S.get(k, [])) == set(Q[k]['certas'])
    regua = max((r / 100 for r in range(100)), key=lambda r: (lambda S: sum(certo(k, S) for k in range(nl)))(fica(tr, Nc, r)))   # escolhida nas perguntas de ensinar, com a nota de quem não as estudou
    pura_tr = fica(tr, [None] * len(tr), 0); diz('   vale: a força %g · a régua %.2f (nas de ensinar: ela pura %d · com o juiz %d de %d)' % (forca, regua, sum(certo(k, pura_tr) for k in range(nl)), sum(certo(k, fica(tr, Nc, regua)) for k in range(nl)), nl))
    N = f(torch.tensor([e[2] for e in te])); pura, com = fica(te, [None] * len(te), 0), fica(te, N, regua)
    for nome, K in (('AS 300 DA PROVA GUARDADA (uma ficha certa ou nenhuma)', [k for k in range(nl, len(Q)) if len(Q[k]['certas']) < 2]), ('AS FALAS COM DOIS ASSUNTOS da prova guardada', [k for k in range(nl, len(Q)) if len(Q[k]['certas']) == 2])):
        diz('==== %s: %d' % (nome, len(K)))
        diz('   ela pura (a aula 02) %d · com o juiz %d · o juiz estragou %d e consertou %d' % (sum(certo(k, pura) for k in K), sum(certo(k, com) for k in K), sum(certo(k, pura) and not certo(k, com) for k in K), sum(certo(k, com) and not certo(k, pura) for k in K)))
    barrou = [(e, v) for e, v in zip(te, N) if v < regua]
    diz('==== ficha a ficha (as %d marcadas de medir): o juiz barrou %d — %d erradas (de %d) e %d certas (de %d)' % (len(te), len(barrou), sum(not e[3] for e, _v in barrou), sum(not e[3] for e in te), sum(e[3] for e, _v in barrou), sum(e[3] for e in te)))
    D2 = [k for k in range(nl, len(Q)) if len(Q[k]['certas']) == 2]
    diz('   nas falas com dois assuntos: ficou com as duas %d · barrou só uma e a outra valeu %d · barrou as duas %d'
        % (sum(certo(k, com) for k in D2), sum(len(com.get(k, [])) == 1 and len(pura.get(k, [])) == 2 for k in D2), sum(len(com.get(k, [])) == 0 and len(pura.get(k, [])) == 2 for k in D2)))
    json.dump({'regua': regua, 'forca': forca, 'medir': [(e[0] - nl, e[1], e[3], v) for e, v in zip(te, N)]}, open(os.path.join(os.path.dirname(_arq()), 'aula02-juiz-notas.json'), 'w', encoding='utf-8'))
    diz('medido; nada entregue ao cérebro (é rascunho).')


def q_fala(q):
    import re; m = re.search(r'cliente: (.*)', q['frase']); return '"%s"' % (m.group(1)[:150] if m else q['frase'][:70])


if __name__ == '__main__':
    if sys.argv[1:2] == ['mede']: mede(*sys.argv[2:3])
    elif sys.argv[1:2] == ['duplas']: duplas(*sys.argv[2:3])
    elif sys.argv[1:2] == ['le']: le()
    elif sys.argv[1:2] == ['juiz']: juiz_das_varias()
    else: rascunho(); print('escrito: %s' % RASCUNHO)
