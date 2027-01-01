"""A PROVA DA REGRA: a regra que espera na folha só entra na memória se nada que o motor já acertava piorar.

    monta o ensaio (uma cópia da memória, com as regras dentro) → acha o que elas tocam: só as perguntas em que o motor passaria a ler outras lições
    → de cada pergunta: como era (a resposta guardada, ou se pergunta) e como fica (no ensaio; errou o que acertava: mais REPETE vezes, e 2 de 3 decide)
    → ◇ piorou? a regra que passou a ir naquela pergunta volta ao professor, com o que ele errou · as outras entram

A memória de verdade não é tocada. A resposta de cada pergunta fica no placar da escola ('entrada'), com a marca das lições que o motor leu: a mesma marca de
novo, já se sabe. É a página "PROVA UMA REGRA NOVA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import contextlib, json, os, shutil, tempfile, time, zlib
sys.path[:0] = [casa.provas()]
import placar, cadernos, licoes as as_licoes, folha, entra_na_memoria

REPETE = 2                      # a pergunta que ele acertava, e errou: mais estas vezes (com a primeira, 2 de 3 decide)


# ── AS PERGUNTAS DE CADA ÁREA ───────────────────────────────────────────────────────────────────

def banco(area):
    """as perguntas guardadas de uma área → [{id, msg, erro: a habilidade}]; a área sem prova não tem nenhuma"""
    import prova_raciocinio; return prova_raciocinio.casos(area)


def areas(regra): return [regra['area']] + list(regra['novo'].get('toca') or [])


def estado(regra):
    """com que estado ela entra: a da área sem nenhuma pergunta espera o senhor olhar"""
    return 'provada' if any(banco(a) for a in areas(regra)) else 'pendente'


# ── O ENSAIO ────────────────────────────────────────────────────────────────────────────────

@contextlib.contextmanager
def com_a_memoria(pasta):
    """enquanto dura, a memória que VALE é a desta pasta (a fila do estudo também, e as conversas, que moram ao lado dela); ao sair, a de antes"""
    antes = cadernos.PASTA, folha.PASTA; cadernos.PASTA = folha.PASTA = pasta
    try: yield
    finally:
        cadernos.PASTA, folha.PASTA = antes
        cadernos.a_conversa().PASTA = os.path.join(os.path.dirname(antes[0]), 'memoria') if antes[0] else None


def monta_o_ensaio(regras):
    """uma cópia da memória, com as regras postas pelo mesmo caminho de verdade (entra_na_memoria.da_folha) → (a pasta dela, {o id da regra: o que foi feito dela})"""
    raiz = tempfile.mkdtemp(prefix='escola_ensaio_'); pasta = os.path.join(raiz, 'aprendizado'); conversas = os.path.join(raiz, 'memoria'); os.makedirs(pasta); os.makedirs(conversas)
    def copia(arq, linhas):
        with open(arq, 'w', encoding='utf-8') as f: f.writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in linhas)
    for nome in ('licoes.jsonl', 'assuntos.jsonl'): copia(os.path.join(pasta, nome), cadernos.le(nome))
    copia(os.path.join(pasta, 'estudo.jsonl'), folha.le())
    for robo in casa.ensinam(): copia(os.path.join(conversas, robo + '.jsonl'), cadernos.a_conversa().todas(robo))      # os casos vividos: os exemplos que o motor lê
    with com_a_memoria(pasta): return pasta, {r['id']: entra_na_memoria.da_folha(r, estado=estado(r)) for r in regras}


def o_que_tocam(regras, pasta):
    """SÓ O QUE O NOVO TOCA: as perguntas em que o motor leria outras lições com elas → {(a área, o id): (a pergunta, as lições sem elas, as lições com elas)}"""
    P = {(a, p['id']): p for a in sorted({a for r in regras for a in areas(r)}) for p in banco(a)}
    leria = lambda: {(a, i): tuple(l['texto'] for l in as_licoes.escolhe(a, p['msg'], quem='dono')[0]) for (a, i), p in P.items()}
    sem = leria()
    with com_a_memoria(pasta): com = leria()
    return {k: (p, sem[k], com[k]) for k, p in P.items() if sem[k] != com[k]}


# ── AS RESPOSTAS ────────────────────────────────────────────────────────────────────────────

def responde(area, pergunta):
    """a pergunta, respondida pelo cérebro de verdade com a memória que estiver valendo → (acertou?, o que ele disse)"""
    import prova_raciocinio as P; disse, _ = P.responde(pergunta); return not P.julga(pergunta, disse), disse or ''


def marca(licoes): return '%08x' % zlib.crc32('\n'.join(licoes).encode('utf-8'))
def guardadas(): return {(x.get('robo'), x.get('caso')): x for x in placar.linhas('entrada')}      # {(a área, o id da pergunta): a última resposta dela}


def como_era(area, pergunta, lia, G):
    """◇ JÁ SABE? a resposta guardada vale enquanto ele leria as mesmas lições → (acertava?, None) · senão pergunta-se → (acertava?, o que ele disse)"""
    g = G.get((area, pergunta['id']))
    return (bool(g.get('ok')), None) if g and g.get('com') == marca(lia) else responde(area, pergunta)


def como_fica(area, pergunta, acertava, pasta):
    """a pergunta no ensaio → (acerta?, o que ele disse, quantas vezes se perguntou)"""
    with com_a_memoria(pasta):
        acerta, disse = responde(area, pergunta)
        if acerta or not acertava: return acerta, disse, 1
        return sum(responde(area, pergunta)[0] for _ in range(REPETE)) > REPETE / 2, disse, 1 + REPETE


def as_culpadas(regras, entrou, area, sem, com):
    """as que passaram a ir naquela pergunta; não dá para saber qual: todas as da área"""
    novas = set(com) - set(sem); return [r for r in regras if entrou[r['id']].get('licao') in novas] or [r for r in regras if area in areas(r)]


def prova(regras, log=print):
    """→ {'entram': [as regras], 'voltam': {id: [{'caso', 'disse'}]}, 'ficam': {id: (o estado, o porquê)}, 'tocados': quantas perguntas mudaram, 'perguntas': quantas se fizeram}"""
    pasta, entrou = monta_o_ensaio(regras)
    try:
        toca, G = o_que_tocam(regras, pasta), guardadas(); voltam, notas, n = {}, {}, 0; em = time.strftime('%Y-%m-%dT%H:%M:%S')
        anota = lambda area, p, licoes, ok, disse: notas.setdefault(area, []).append({'em': em, 'caso': p['id'], 'habilidade': p.get('erro', '?'), 'ok': bool(ok), 'com': marca(licoes), 'disse': disse[:200]})
        for (area, id_), (p, sem, com) in toca.items():
            acertava, disse = como_era(area, p, sem, G)
            if disse is not None: n += 1; anota(area, p, sem, acertava, disse)
            acerta, disse, vezes = como_fica(area, p, acertava, pasta); n += vezes
            if acertava and not acerta:                                   # ◇ PIOROU?
                culpadas = as_culpadas(regras, entrou, area, sem, com); log('PIOROU %s/%s (2 de 3): %s — disse: "%s"' % (area, id_, ', '.join(r['id'] for r in culpadas), disse[:120]))
                for r in culpadas: voltam.setdefault(r['id'], []).append({'caso': id_, 'disse': disse[:200]})
            else: anota(area, p, com, acerta, disse); log('%s %s/%s' % ('ok    ' if acerta else 'errado (já errava)', area, id_))
        for area, N in notas.items(): placar.anota('entrada', area, *N)
        ficam = {i: (e['estado'], e.get('onde_parou')) for i, e in entrou.items() if e['estado'] != 'feito'}      # a memória já diz isso ('recusada') · bate com uma do senhor ('dono') · falta a leitura do professor ('pulou')
        return {'entram': [r for r in regras if r['id'] not in voltam and r['id'] not in ficam], 'voltam': voltam, 'ficam': ficam, 'tocados': len(toca), 'perguntas': n}
    finally: shutil.rmtree(os.path.dirname(pasta), ignore_errors=True)
