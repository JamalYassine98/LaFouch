"""OS TREINOS DE ENCOMENDA: só rodam quando alguém pede, um por um (treina.py piloto · completo · tudo · ensaio · professor · destila).

    do_zero        o modelo aberto, ainda cru, aprende numa língua: melhorou, fica guardado; senão, nada
    inteiro        o português, e o espanhol continuando dele; entra no cérebro se não ficar pior do que o de hoje em nenhuma das duas
    ensaio         dois treinos curtos, só o novo × o novo com revisão: qual esquece menos? Só mede
    escolhe_professor · absorve      um modelo maior lê a mesma prova, e o leitor aprende com ele sem esquecer o que sabia

O estudo que roda sozinho, com as aulas da conversa, é o de treina. É a página "treino_outros" do circuito."""
import json, os, random
import numpy as np
import treino_fichas, treino_exame, treino_leitor, treino_materiais, leitor

BASE = os.environ.get('STELLA_BASE') or 'intfloat/multilingual-e5-base'      # o modelo aberto de onde tudo começou (ou um treino anterior: STELLA_BASE)
PROFESSORES = ('BAAI/bge-m3', 'intfloat/multilingual-e5-large')               # os maiores, abertos, que já estão no PC
LINGUAS = {'pt': .62, 'es': .38}                                              # quanto de cada uma, num treino das duas: o português tem mais fichas
PASSOS, LOTE = 50, 64                                                         # o tamanho de cada treino do ensaio
MAXIMO = 40000                                                                # quantas aulas ele absorve do professor


def _lote(de_sempre): return int(os.environ.get('STELLA_LOTE') or de_sempre)      # uma máquina de pouca memória diz o dela


def do_zero(piloto=True, lingua='pt', base=None, entrega=True):
    """O TREINO DO ZERO. piloto = poucas aulas, para provar o caminho · base = o modelo de onde ele continua → o modelo, se melhorou"""
    tr, G, prova = treino_fichas.le(lingua); m = treino_leitor.abre(BASE) if base is None else base; m.max_seq_length = treino_leitor.PEDACOS; treino_leitor.para_o_dicionario(m)
    exame = lambda quando: treino_exame.de_sempre(m, tr, G, prova, n=1500 if piloto else 4000, diz=quando); antes = exame('ANTES')
    M = treino_materiais.todos(tr, lingua)[:300 if piloto else None]; A = treino_fichas.monta(tr, G, n=3000 if piloto else None) + M; random.Random(11).shuffle(A)
    print('%d aulas (frase · o que quer dizer · o que parece mas não é), %d delas do material do Intelecto' % (len(A), len(M)))
    pasta = treino_leitor.na_escola('treino-%s-%s' % (lingua, treino_leitor.agora())); treino_leitor.estuda(m, A, pasta, _lote(16 if piloto else 64), 2e-5)
    if exame('DEPOIS') <= antes: print('não melhorou: nada guardado (a trava do ouvido)'); return None
    m.save(pasta); print('melhorou: a completa guardada na escola, em %s (a base fica como estava)' % pasta)
    if entrega: treino_leitor.entrega(m)
    return m


def inteiro():
    """O TREINO INTEIRO: as duas línguas, um leitor só, e a prova contra o de hoje"""
    pt = do_zero(piloto=False, lingua='pt', entrega=False)
    if pt is None: print('o português não melhorou sobre a base: nada muda no cérebro'); return
    novo = do_zero(piloto=False, lingua='es', base=pt, entrega=False) or pt; hoje = leitor.carrega()[1]
    for lg in LINGUAS:
        a, b = _lado_a_lado(hoje, novo, lg)
        if b < a: print('o novo piorou em %s (%.1f < %.1f): o cérebro fica com o de hoje' % (lg, b, a)); return
    treino_leitor.entrega(novo); treino_exame.regua()


def _lado_a_lado(hoje, novo, lg):
    """a prova de sempre, nos dois → (a nota do de hoje, a do novo)"""
    tr, G, prova = treino_fichas.le(lg); return [treino_exame.de_sempre(m, tr, G, prova, diz='%s (%s)' % (quem, lg)) for quem, m in (('HOJE', hoje), ('NOVO', novo))]


def ensaio():
    """DOIS TREINOS CURTOS, do mesmo tamanho, a partir do leitor de hoje, com as fichas que continuam a conversa: só elas × elas e um décimo do que ele já sabe. Só mede"""
    tr, G, prova = treino_fichas.le('pt'); novo = {g for g, (x, _) in tr.items() if x.get('continua')}; da_conversa = [p for p in prova if p[0] in novo]
    print('as situações que continuam: %d · frases de continuação nunca vistas: %d' % (len(novo), len(da_conversa)))
    def mede(m, nome):
        a, b = treino_exame.de_sempre(m, tr, G, prova), treino_exame.de_sempre(m, tr, G, da_conversa, n=len(da_conversa)); print('%-22s prova antiga %.1f%% · continuação %.1f%%' % (nome, a, b)); return a, b
    R = {'hoje': mede(treino_leitor.de_hoje(), 'o intelecto de hoje')}
    N, V = treino_fichas.monta({g: tr[g] for g in novo}, G), treino_fichas.monta({g: v for g, v in tr.items() if g not in novo}, G, semente=11); total = PASSOS * LOTE; rnd = random.Random(5)
    V = V[:max(1, len(V) // 10)][:max(0, total - len(N))]; so_novo = _enche(N, total); com_revisao = N + V if len(N) + len(V) >= total else _enche(N, total - len(V)) + V
    rnd.shuffle(so_novo); rnd.shuffle(com_revisao); do_novo = set(N)
    for nome, A in (('1) só o novo', so_novo), ('2) novo + revisão', com_revisao)):
        m = treino_leitor.aluno(); treino_leitor.para_o_dicionario(m); levou, _ = treino_leitor.estuda(m, A, treino_leitor.na_escola('ensaio'), LOTE, 1e-5, conta=10)
        print('%s: %d aulas (%d do novo), %.1f min de treino' % (nome, len(A), sum(x in do_novo for x in A), levou)); R[nome] = mede(m, nome); del m
    print('RESUMO (prova antiga · continuação): ' + ' | '.join('%s %.1f · %.1f' % (k, a, b) for k, (a, b) in R.items()))


def _enche(A, n): return (A * (n // max(1, len(A)) + 1))[:n]      # repete as aulas até dar n


def escolhe_professor():
    """QUEM ENSINA: os modelos maiores, sem treino nenhum, e o leitor de hoje leem as mesmas frases nunca vistas. O melhor dos maiores fica anotado (professor.json)"""
    R = {}
    for nome in ('hoje',) + PROFESSORES:
        m = treino_leitor.aluno() if nome == 'hoje' else treino_leitor.professor(nome); R[nome] = {lg: round(treino_exame.de_sempre(m, *treino_fichas.le(lg), n=2000), 1) for lg in LINGUAS}
        del m; treino_leitor.solta_a_placa(); print('%-34s pt %.1f%% · es %.1f%%' % (nome, R[nome]['pt'], R[nome]['es']))
    melhor = max(PROFESSORES, key=lambda k: R[k]['pt'] + R[k]['es']); R['_escolhido'] = melhor; os.makedirs(treino_leitor.na_escola(), exist_ok=True)
    json.dump(R, open(treino_leitor.na_escola('professor.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('o professor: %s' % melhor)


def absorve():
    """O LEITOR APRENDE COM O PROFESSOR SEM ESQUECER. Em cada aula, o alvo é o quanto o certo ganha do que só parece: a conta do professor, quando ele acerta o lado; a do leitor de hoje, quando só ele
    acerta; quando nenhum acerta, um pouco a favor do certo. Entra no cérebro se não ficar pior em nenhuma língua"""
    f = treino_leitor.na_escola('professor.json'); nome = json.load(open(f, encoding='utf-8')).get('_escolhido') if os.path.exists(f) else PROFESSORES[0]; rnd = random.Random(3); A = []
    for lg, parte in LINGUAS.items():
        tr, G, _ = treino_fichas.le(lg); M, C = treino_materiais.todos(tr, lg), treino_fichas.monta(tr, G); rnd.shuffle(C); A += M + C[:max(0, int(MAXIMO * parte) - len(M))]
    rnd.shuffle(A); print('%d aulas, %d frases a ler; o professor: %s' % (len(A), len({t for x in A for t in x}), nome))
    ganha = lambda m: np.subtract(*treino_exame.perto(m, A)); m = treino_leitor.professor(nome); dele = ganha(m); del m; treino_leitor.solta_a_placa()
    aluno = treino_leitor.aluno(); de_hoje = ganha(aluno); escala = float(np.std(de_hoje) / (np.std(dele) + 1e-9))      # cada um espalha as notas do seu jeito: as duas na mesma medida
    alvo = np.where(dele > 0, dele * escala, np.where(de_hoje > 0, de_hoje, 0.2 * float(np.std(de_hoje) + 1e-3)))
    print('o professor acerta o lado em %.1f%% das aulas, o de hoje em %.1f%%; a escala %.2f' % (100 * (dele > 0).mean(), 100 * (de_hoje > 0).mean(), escala))
    treino_leitor.para_o_dicionario(aluno); pasta = treino_leitor.na_escola('destila-' + treino_leitor.agora())
    levou, _ = treino_leitor.estuda(aluno, A, pasta, _lote(32), 2e-5, alvo=alvo); print('treino: %.1f min' % levou)
    hoje = treino_leitor.de_hoje(); notas = {lg: _lado_a_lado(hoje, aluno, lg) for lg in LINGUAS}; aluno.save(pasta); print('a completa guardada na escola: %s' % pasta)
    if any(b < a for a, b in notas.values()): print('o novo piorou numa língua %s: o cérebro fica com o de hoje (a trava)' % {lg: (round(a, 1), round(b, 1)) for lg, (a, b) in notas.items()}); return
    treino_leitor.entrega(aluno); treino_exame.regua()
