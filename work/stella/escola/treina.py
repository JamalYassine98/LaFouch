"""O TREINO: o que a conversa ensinou fica gravado dentro do leitor, sem apagar o que ele já sabia.

    juntou aulas da conversa (o ciclo pede: treina.py aprende) → as aulas, metade novas, metade revisão (as_aulas) → mede antes → ele cresce por dentro (o_aluno) → ESTUDA até o tempo acabar
    → guarda na escola do PC → ◇ caiu a prova de sempre (caiu)? · sim: fica o de antes · não: ENTRA no cérebro (treino_leitor.entrega), com a régua da dúvida (treino_exame.regua)

É a página "treino" do circuito, e a porta de tudo o que se treina e se mede aqui. Uso: python3 treina.py …
    aprende [minutos]                        o estudo por motivo (acima)
    teste [minutos] [cresce] [claude]        o mesmo estudo, sem entregar · cresce = com as camadas novas · claude = só as aulas do Claude
    aula <matéria> [NN] [paralela…] [super [N]] [sem-conferente]      a prova de uma aula (treino_aula)
    tudo · destila · piloto · completo [lingua=pt]                     os treinos de encomenda (treino_outros)
    ensaio · professor · gerador · duvida · gavetas                     só medem, ou refazem o índice das fichas"""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, random
import treino_fichas, treino_materiais, leitor, indice_do_sentido

MINUTOS = 5           # o tempo de placa do estudo por motivo (as camadas novas estudam umas 20 mil aulas em pouco mais de 1 min)
DO_TESTE = 3          # e o do teste
AULAS = 20000         # quantas aulas ele leva à placa; o tempo acaba antes
REVISAO = 6000        # quantas de cada língua servem de revisão


def estuda(minutos, cresce=False, so_claude=False, entrega=False):
    """O ESTUDO INTEIRO, na placa do PC. entrega = é o estudo por motivo: leva as aulas da conversa, e entra no cérebro se a prova de sempre não cair em nenhuma língua"""
    import treino_exame, treino_leitor
    A, P = as_aulas(so_claude, da_conversa=entrega)
    mede = lambda m: {lg: tuple(round(x, 1) for x in (treino_exame.de_sempre(m, *p[:3]), *(treino_exame.do_material(m, a) for a in p[3:]))) for lg, p in P.items()}
    antes = mede(treino_leitor.aluno()); print('ANTES (a prova de sempre · a prova do material · a prova das aulas do Claude): %s' % antes)
    aluno, (lote, placa) = o_aluno(cresce), quantas_de_cada_vez(); pasta = treino_leitor.na_escola('teste-' + treino_leitor.agora())
    levou, passos = treino_leitor.estuda(aluno, A, pasta, lote, 5e-4 if cresce else 2e-5, conta=10, minutos=minutos, meia=placa)      # as camadas novas nascem caladas: aprendem com passo maior
    print('treino: %.1f min, %d passos de %d aulas (%d aulas estudadas; o lote %d)' % (levou, passos, lote, passos * lote, lote))
    leitor.grava(aluno, pasta); print('guardado na escola antes da medição (parar a medição não perde o treino; o cérebro não muda): %s' % pasta)
    depois = mede(aluno); print('DEPOIS (a prova de sempre · a prova do material · a prova das aulas do Claude): %s' % depois)
    if not entrega: return
    em = caiu(antes, depois)
    if em: print('a prova de sempre caiu em %s: o cérebro fica com o de hoje (a trava)' % ', '.join(em))
    else: treino_leitor.entrega(aluno); treino_exame.regua()
    import fichas; fichas.aulas_estudadas()      # entrou ou não: estas aulas já foram estudadas


def as_aulas(so_claude=False, da_conversa=False):
    """→ as aulas, uma nova e uma de revisão por vez (o material se repete até encher) · {língua: (as fichas, o gabarito, a prova de sempre, a prova do material, a das aulas do Claude)}"""
    rnd = random.Random(5); novas, revisao, P = [], [], {}
    for lg in ('pt', 'es'):
        tr, G, prova = treino_fichas.le(lg); C = treino_materiais.do_claude(tr, lg, random.Random(7)); M = C if so_claude else treino_materiais.todos(tr, lg)
        novas += treino_materiais.do_estudo(M); P[lg] = (tr, G, prova, treino_materiais.da_prova(M), treino_materiais.da_prova(C))
        if da_conversa: novas += treino_fichas.monta(tr, G, so=treino_fichas.tocadas(lg))
        R = treino_fichas.monta(tr, G); rnd.shuffle(R); revisao += R[:REVISAO]
    rnd.shuffle(novas); rnd.shuffle(revisao)
    A = [a for k in range(max(len(novas), AULAS // 2)) for a in (novas[k % len(novas)], revisao[k % len(revisao)])][:AULAS]
    print('%d aulas do material + revisão (%d do material); a prova do material: %s' % (len(A), len(novas), {lg: len(p[3]) for lg, p in P.items()}))
    return A, P


def o_aluno(cresce):
    """uma cópia do leitor de hoje. cresce = com uma camada nova ao lado de cada uma: o que ele já sabia fica parado, e só elas aprendem; sem crescer, só o dicionário fica parado"""
    import treino_leitor; m = treino_leitor.aluno()
    if not cresce: treino_leitor.para_o_dicionario(m); return m
    print('cresceu por dentro: %d números novos (o que ele já sabia fica parado)' % sum(p.numel() for p in leitor.cresce(m).parameters() if p.requires_grad)); return m


def quantas_de_cada_vez():
    """as aulas de um lote: tantas quantas a placa aguenta (mais frases juntas = mais "parece, mas não é" em cada aula) → (quantas, há placa?)"""
    import torch; placa = torch.cuda.is_available(); livre = torch.cuda.mem_get_info()[0] / 2 ** 30 if placa else 0      # GB
    return int(os.environ.get('STELLA_LOTE') or 0) or (128 if livre > 6 else 96 if livre > 4 else 64 if livre > 2.5 else 32), placa


def caiu(antes, depois): return [lg for lg in antes if depois[lg][0] < antes[lg][0]]      # as línguas em que a prova de sempre caiu


# ── A PORTA ─────────────────────────────────────────────────────────────────────────────────

def _prova_de_aula(a):
    import treino_aula
    M = sorted(os.path.basename(d) for d in glob.glob(casa.escola('intelecto', 'base', '*')) if os.path.isdir(d)); materia = next((x for x in a if x in M), None)      # cada pasta de base/ é uma matéria
    if not materia: sys.exit('uso: treina.py aula <%s> [NN] [paralela|paralela2…] [super [N]]' % '|'.join(M))
    novas = next((int(n) for s, n in zip(a, a[1:]) if s == 'super' and n.isdigit()), 5000) if 'super' in a else 0
    nome = next((x for antes, x in zip([''] + a, a) if x not in M and x not in ('super', 'sem-conferente') and not x.startswith('paralela') and antes != 'super'), '')
    if 'sem-conferente' in a: os.environ['STELLA_SEM_CONFERENTE'] = '1'
    treino_aula.prova(materia, nome, folha=next((x for x in a if x.startswith('paralela')), ''), novas=novas)


if __name__ == '__main__':
    o_que, a = (sys.argv[1:] or ['piloto'])[0], sys.argv[2:]; minutos = next((float(x) for x in a if x.replace('.', '').isdigit()), None)
    if o_que == 'aprende': estuda(minutos or MINUTOS, cresce=True, entrega=True)
    elif o_que == 'teste': estuda(minutos or DO_TESTE, cresce='cresce' in a, so_claude='claude' in a)
    elif o_que == 'aula': _prova_de_aula(a)
    else:
        import treino_exame, treino_gerador, treino_outros as O
        do_zero = lambda: O.do_zero(piloto=o_que == 'piloto', lingua=next((x.split('=')[1] for x in sys.argv[1:] if x.startswith('lingua=')), 'pt'))
        {'tudo': O.inteiro, 'ensaio': O.ensaio, 'professor': O.escolhe_professor, 'destila': O.absorve, 'gerador': treino_gerador.mede, 'gavetas': indice_do_sentido.refaz,
         'duvida': lambda: print(json.dumps(treino_exame.regua(), ensure_ascii=False))}.get(o_que, do_zero)()
