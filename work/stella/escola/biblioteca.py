"""A BIBLIOTECA DELA: o que ela lê e o que ela escreve, em cadernos, nas estantes. Nada aqui é cópia: é a leitura do que já está guardado.

    os livros: de cada matéria, o que ela lê hoje, inteiro · os cadernos dela: o Diário (o tempo livre: vontade.paginas), os Estudos, e o de voz e ouvido (as
    provas do que ela escutou) → conta: as páginas que mudaram, e depois o índice, vão à Central

Um caderno por matéria (o cartão dela diz qual: materias). A matéria nova ganha o dela sozinha."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re, time, zlib
import boletim, materias, pagina, provas_feitas, vontade

DIARIO, ESTUDOS, CONVERSA = 'Diário', 'Estudos', 'Conversa'      # os dela: o que fez sem aula · o que anotou ao estudar e ao rever · onde moram as conversas da folha
FOLHA = 800                      # letras por página de livro: impressa, cabe mais do que a escrita à mão (pagina.TETO)
CABEM = 1000                     # partes no índice (a nuvem recusa mais)
DESDE = time.mktime((2026, 12, 21, 23, 30, 0, 0, 0, -1))         # as provas entram a partir da primeira aula que ela preparou (dono 22/12)
FEZ = {'rever': ('Reviu um erro', 'Reviu %d erros'), **{k: (v, v) for k, v in {'estudar': 'Estudou uma aula', 'reler': 'Releu a conversa', 'perguntar': 'Deixou uma pergunta', 'pedir': 'Fez um pedido ao senhor', 'riscar': 'Riscou um pedido',
       'anotar': 'Anotou a resposta do senhor', 'descansar': 'Descansou', 'escrever': 'Escreveu no diário', 'falar': 'Falou com o senhor', 'esperar': 'Guardou para o senhor'}.items()}}   # o que ela escolheu → como a parte se chama: uma vez · seguidas


def estantes(esperam=()):
    """AS ESTANTES → [{e: o nome, c: [os cadernos]}], na ordem de escola/ESTANTES.txt. Só os cadernos que ela tem: os das matérias, os das provas que fez, os das
    aulas que `esperam` por ela, e os que não são de matéria. O que o arquivo não diz entra na última"""
    tem = {materias.cartao(os.path.basename(d))['caderno'] for d in materias.todas()} | {materias.cartao(m)['caderno'] for m, aula, *_ in provas_feitas.da_mais_nova(provas_feitas.ENSAIO) if provas_feitas.vale(aula)} | {x['c'] for x in esperam} | {DIARIO, ESTUDOS}
    E = [(l.split(':', 1)[0].strip(), [c.strip() for c in l.split(':', 1)[1].split('·')]) for l in open(casa.escola('ESTANTES.txt'), encoding='utf-8').read().split('\n') if ':' in l and not l.startswith('#')]
    E[-1][1].extend(sorted(tem - {c for _, C in E for c in C}))
    return [{'e': e, 'c': C} for e, C in ((e, [c for c in C if c in tem]) for e, C in E) if C]


# ── OS LIVROS QUE ELA LÊ ─────────────────────────────────────────────────────────────────────

def _livros():
    """→ [(o id, o título, a matéria, o arquivo)]: de cada matéria, o que ela lê hoje, que é a aula mais nova; das da Bíblia, todas"""
    L = []
    for d in sorted(glob.glob(casa.escola('intelecto', 'base', '*'))):
        m = os.path.basename(d); A = sorted(glob.glob(os.path.join(d, '*.json')))
        for f in A if m.endswith('biblia') else A[-1:]:
            try: t = str(boletim.da_aula(f).get('aula') or '')
            except (OSError, ValueError): continue
            L.append(('b-%04d%010d' % (len(L), zlib.crc32(('%s/%s' % (m, os.path.basename(f))).encode()) % 10 ** 10), t or materias.nome_da_aula(f).replace('-', ' '), m, f))
    return L


def _livro(arquivo):
    """UM LIVRO, INTEIRO, em páginas: a página enche (FOLHA), e o texto segue na outra, partindo no fim de uma linha ou de uma frase"""
    P = ['']
    for l in filter(None, (x.strip() for x in json.load(open(arquivo, encoding='utf-8'))['livro'].split('\n'))):
        l = re.sub(r'^[#=]+\s*|\s*=+$', '', l)                         # (o título de uma parte fica como linha do texto)
        while l:
            cabe = FOLHA - len(P[-1]) - bool(P[-1])
            if cabe < 120: P.append(''); continue                        # sobrou pouco: o parágrafo começa na outra
            k = len(l) if len(l) <= cabe else next((x for x in (l.rfind('. ', cabe // 2, cabe) + 1, l.rfind(' ', 0, cabe)) if x > 0), cabe)
            P[-1] = (P[-1] + '\n' + l[:k]).strip(); l = l[k:].strip()
            if l: P.append('')
    return [{'faz': 'livro', 'h': '-', 'livro': x} for x in P if x]


# ── OS CADERNOS QUE ELA ESCREVE ──────────────────────────────────────────────────────────────────

def _quando(e): return time.strftime('%d/%m, %H:%M', time.localtime(e))


def _do_tempo_livre(CX):
    """O DIÁRIO E OS ESTUDOS: o que ela fez quando o tempo era dela. Coisas iguais seguidas são uma parte só. A aula de uma matéria que saiu da escola não fica"""
    C = []
    for p in vontade.paginas(CX):
        fez = p['escolha']
        if fez == 'desenhar': continue                                     # (os desenhos saíram da biblioteca: dono 30/12)
        e = time.mktime(time.strptime(p['em'], '%Y-%m-%dT%H:%M:%S')); pg = {'faz': fez, 'h': p['em'][11:16], **{k: pagina.texto(p[k]) for k in ('quero', 'porque', 'lapis', 'tinta') if p.get(k)}, **({'s': p['s']} if p.get('s') else {})}
        if C and C[-1]['chave'] == (p.get('motivo'), fez) and not p.get('aula'): C[-1]['paginas'].append(pg); C[-1]['em'] = e; continue
        if p.get('aula') and not os.path.isdir(materias.pasta(_materia_de(p) or '-')): titulo = None
        else: titulo = 'Estudou: %s · %d de %d' % (pagina.texto(p['aula'])[:48], p['certas'], p['total']) if p.get('aula') else ''
        C.append({'chave': (p.get('motivo'), fez), 'id': 'l-' + re.sub(r'\D', '', p['em']), 'c': ESTUDOS if p.get('aula') or fez == 'rever' else DIARIO, 't': titulo, 'd': _quando(e), 'em': e, 'paginas': [pg]})
    for x in C:
        uma, seguidas = FEZ.get(x['chave'][1], (x['chave'][1],) * 2); n = len(x['paginas'])
        if x['t'] == '': x['t'] = uma if n == 1 else seguidas % n if '%d' in seguidas else seguidas
    return [x for x in C if x['t'] is not None]


def _materia_de(p, T={}):
    """a matéria de uma página de estudo: a que ela guarda; nas de antes de 24/12, a da aula com esse título (o mesmo título nas duas línguas: o português)"""
    if p.get('materia'): return p['materia']
    if not T:
        for f in sorted(glob.glob(casa.escola('intelecto', 'base', '*', '*.json')), key=lambda f: 'espanhol' in f):
            try: t = boletim.da_aula(f).get('aula')
            except (OSError, ValueError): continue
            m = os.path.basename(os.path.dirname(f)); T.setdefault(t, m); T['%s (%s)' % (t, materias.nome_da_aula(f).replace('-', ' '))] = m
    return T.get(p.get('aula'))


def _da_prova(f):
    """UMA PROVA DO OUVIDO, que é o que ela escutou e escreveu → a parte do caderno; None = a de um livro, a que só mede e o ensaio não ficam (dono 30/12)"""
    r = json.load(open(f, encoding='utf-8')); m, L, e = str(r.get('materia')), r.get('linhas') or [], provas_feitas.hora(f)
    if not provas_feitas.vale(r.get('arquivo')) or len(L) < provas_feitas.ENSAIO or not os.path.isdir(casa.escola('voz', 'base', m)): return None
    certo = lambda q: all(q['certo'].values()); nome = str(r.get('nome') or materias.nome_da_aula(r.get('arquivo')).replace('-', ' ')); aula = {'pedido': r['pedido']} if r.get('pedido') else {}
    return {'id': 'p-' + time.strftime('%Y%m%d%H%M%S', time.localtime(e)), 'c': materias.cartao(m)['caderno'], 't': 'Prova: ' + nome[:1].upper() + nome[1:60], 'd': '%s · %d de %d' % (_quando(e), sum(map(certo, L)), len(L)), 'em': e,
            'paginas': [dict({'faz': 'prova', 'h': _quando(e)[-5:]}, **pagina.da_resposta(q, q.get('resposta'), certo(q), aula)) for q in L]}


def partes(CX):
    """TUDO O QUE ESTÁ NA BIBLIOTECA, da parte mais velha para a mais nova, com os livros antes → [{id, c: o caderno, t: o título, d: quando, n: quantas páginas, em, paginas}]"""
    C = _do_tempo_livre(CX)
    for f in provas_feitas.todas():
        try: x = provas_feitas.hora(f) >= DESDE and provas_feitas.uma_vez('prova', f, _da_prova)
        except (OSError, ValueError): continue
        if x: C.append(x)
    for k, (id_, t, m, f) in enumerate(_livros()):
        try: P = provas_feitas.uma_vez('livro', f, _livro, os.path.getmtime)
        except (OSError, ValueError, KeyError): continue
        if P: C.append({'id': id_, 'c': materias.cartao(m)['caderno'], 't': t[:1].upper() + t[1:], 'd': 'para ler', 'em': k, 'paginas': P})
    return [dict({k: x[k] for k in ('id', 'c', 'd', 'em', 'paginas')}, t=x['t'][:80], n=len(x['paginas'])) for x in sorted(C, key=lambda x: x['em'])]


def o_ultimo_tempo_livre(CX):
    """o que ela fez no último, numa linha"""
    P = vontade.paginas(CX); U = [p for p in P if p.get('motivo') == P[-1].get('motivo')] if P else []; fez = [p['escolha'] for p in U]; n = fez.count('rever'); A = list(dict.fromkeys(p['aula'] for p in U if p.get('aula')))
    L = ['estudou ' + ', '.join(A[:2])] * bool(A) + ['reviu %d erro%s' % (n, 's' if n > 1 else '')] * bool(n) + [diz for o_que, diz in (('reler', 'releu a conversa'), ('perguntar', 'deixou uma pergunta'), ('pedir', 'deixou um pedido para o senhor'),
        ('riscar', 'riscou um pedido'), ('anotar', 'anotou o que o senhor respondeu')) if o_que in fez]
    linha = lambda: ' e '.join([', '.join(L[:-1]), L[-1]] if len(L) > 1 else L)
    if len(linha()) > 120 and A: L[0] = 'estudou %d aula%s' % (len(A), 's' if len(A) > 1 else '')      # (a nuvem recusa a linha maior, e com ela o índice inteiro)
    while len(linha()) > 120: L.pop()
    return linha()


# ── VAI À CENTRAL ───────────────────────────────────────────────────────────────────────�

def manda_as_paginas(CX, canal, P):
    """{id: [as páginas]} → só as que mudaram. O que já foi fica anotado na caixa: religar não reenvia tudo"""
    arq = os.path.join(CX, 'caderno-na-tela.json')
    try: ja = json.load(open(arq, encoding='utf-8'))
    except (OSError, ValueError): ja = {}
    for id_, p in P.items():
        m = '%08x' % zlib.crc32(json.dumps(p, ensure_ascii=False, sort_keys=True).encode())
        if ja.get(id_) != m: canal('escola/paginas/' + id_, p); ja[id_] = m; json.dump(ja, open(arq, 'w', encoding='utf-8'))


def conta(CX, canal):
    """as páginas que mudaram, e depois o índice: o app nunca pede uma que ainda não chegou. Não cabe tudo? Os livros ficam sempre, e quem dá o lugar são as provas mais velhas"""
    C = partes(CX); manda_as_paginas(CX, canal, {x['id']: x['paginas'] for x in C}); de = lambda letra: [x['id'] for x in C if x['id'][0] == letra]
    ficam = de('b'); ficam += de('l')[-(CABEM - len(ficam)):]; ficam = set(ficam + de('p')[::-1][:CABEM - len(ficam)])
    canal('escola/caderno', {'fora': o_ultimo_tempo_livre(CX), 'indice': [{k: x[k] for k in ('id', 'c', 't', 'd', 'n')} for x in C if x['id'] in ficam]})
