"""A PROVA DA AULA: ela responde às mesmas perguntas com o livro de hoje e com o novo, e o novo só entra se ela acertar mais.

    abre (a aula que chega, a de hoje, e as perguntas) → ◇ há alguma pergunta? sem nenhuma não há o que medir, e não passa
    → 1ª rodada, o que ela sabe hoje: com o livro de hoje; numa coisa nova, sem livro nenhum → 2ª: com o livro novo → ◇ passou?
        coisa nova: DOMINA das perguntas certas, e não menos do que sem o livro · mais do mesmo: nada do que ela já acertava piora, e ela acerta mais
    → ◇ não passou, e o professor está na sala (ajusta)? ele pega uma CÓPIA do livro e ajusta onde ela errou, e a cópia faz a mesma prova; até COPIAS vezes
        passou: é a cópia que entra · melhorou sem perder nada, e ainda falta: a seguinte parte dela · perdeu o que acertava: a seguinte parte da de antes
    → a nota, ao lado da de antes, e o que ela errou

O livro de uma aula que já está na escola chega aqui do mesmo jeito, quando o boletim veio ruim (novo['ajusta']): a 1ª rodada é a dele, e só uma cópia melhor o troca.

Quem dá e corrige cada rodada é treino_aula.prova; quem ajusta é ajusta_o_livro. É a página "PROVA UMA AULA" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import glob, json, os, re
import materias, provas_feitas

DOMINA = 0.9                    # a aula que ensina coisa nova: esta parte das perguntas certas
COPIAS = 3                      # quantas cópias o professor ajusta, por prova; nenhuma passou: quem decide é o senhor


# ── UMA PERGUNTA ────────────────────────────────────────────────────────────────────────────

def a_conversa(q): return q['frase'].split('CONVERSA:\n')[-1].split('\n\n')[0]        # a conversa que a pergunta traz
def a_fala(q): return a_conversa(q).split('\n')[-1][:160]                             # a última fala dela: o que se conta a quem lê
def acertou(linha): return all(linha['certo'].values())


# ── OS DOIS LIVROS ──────────────────────────────────────────────────────────────────────────

def abre(novo):
    """o que espera na folha → (a aula que chega, a que ela tem hoje no lugar dela, o nome da de hoje, as perguntas). As perguntas, cada uma uma vez: as dela · as do banco da matéria · as da
    de hoje, se as duas pedem a mesma coisa (uma aula nova não deixa de ser medida no que a de antes já ensinava) · as da prova que o boletim mandou refazer"""
    nome, hoje = materias.a_de_agora(novo['materia'], novo['nome']); nova = hoje if novo.get('ajusta') else json.load(open(novo['arquivo'], encoding='utf-8')); Q = {}
    for q in materias.perguntas(nova, novo['materia']) + ([] if ensina_coisa_nova(nova, hoje) else materias.perguntas(hoje)) + provas_feitas.as_perguntas(novo.get('prova')): Q.setdefault(_sem_a_ficha(q['frase']), q)
    return nova, hoje, nome, list(Q.values())


def _sem_a_ficha(frase): return re.sub(r'QUEM RESPONDE:\n.*?\n\n(?=CONVERSA:)', '', frase, flags=re.S)      # a pergunta guardada traz a ficha de quem responde; a escrita, só o nome dele


def ensina_coisa_nova(nova, hoje):
    """◇ o formulário dela pede o que o de hoje não pede, ou ainda não há aula no lugar dela?"""
    pede = lambda a: set((a.get('formulario') or {}).get('properties') or {}); return pede(nova) != pede(hoje)


def sem_o_livro(aula): return dict(aula, livro='', respondido=[])


# ── ◇ PASSOU? ───────────────────────────────────────────────────────────────────────────────

def certas(r): return list(map(acertou, r['linhas']))      # [acertou?] de cada pergunta
def piorou(Q, antes, agora, ja): return [i for i, q in enumerate(Q) if q['frase'] in ja and antes[i] and not agora[i]]       # as que a aula de hoje já pergunta, e ela acertava


def passou(Q, antes, agora, ja, coisa_nova):
    """◇ PASSOU? antes e agora = [acertou?] de cada pergunta · ja = as frases que a aula de hoje já pergunta. Sem nenhuma pergunta não há o que medir: não passa"""
    if not Q: return False
    if coisa_nova: return sum(agora) >= max(DOMINA * len(Q), sum(antes))
    novas = [i for i, q in enumerate(Q) if q['frase'] not in ja]; conta = lambda R: sum(R[i] for i in novas or range(len(Q)))      # sem pergunta nova, o que se conta é a prova inteira
    return not piorou(Q, antes, agora, ja) and (conta(agora) > conta(antes) or bool(novas) and conta(agora) == len(novas))


def o_que_errou(Q, linhas):
    """→ [{'caso': a última fala da pergunta, 'disse': o que ela respondeu, campo por campo}]"""
    disse = lambda l: ' · '.join('%s: %s' % (k, (l.get('resposta') or {}).get(k) or 'nenhuma') for k in l['gabarito'])
    return [{'caso': a_fala(q), 'disse': disse(l)} for q, l in zip(Q, linhas) if not acertou(l)]


# ── A PROVA ────────────────────────────────────────────────────────────────────────────────

def prova(novo, para=None, log=print, ajusta=None):
    """ajusta = o professor (ajusta_o_livro.faz); sem ele, só as duas rodadas
    → {'passou', 'certas', 'antes', 'total', 'piorou': quantas, 'errou': [{'caso', 'disse'}], 'copias': [o que cada uma deu], 'copia': a aula ajustada, se é ela que vale, 'sem_professor': ele não
    respondeu}, ou None: mandaram parar"""
    p = _Prova(novo, para, log)
    if p.Q and not (p.o_que_ela_sabe() and p.com_o_livro_novo() and (not ajusta or p.com_as_copias(ajusta))): return None
    return p.acaba()


class _Prova:
    """uma prova em andamento: o que ela sabia, e o livro que mais acertou até aqui (vale), com a rodada dele (r)"""

    def __init__(p, novo, para, log):
        p.novo, p.para, p.log = novo, para, log; p.nova, p.hoje, p.nome, p.Q = abre(novo)
        p.so_ajuste = bool(novo.get('ajusta')); p.coisa_nova = not p.so_ajuste and ensina_coisa_nova(p.nova, p.hoje)
        p.ja = {q['frase'] for q in (p.Q if p.so_ajuste else materias.perguntas(p.hoje, novo['materia']))}      # ajustar um livro: nada do que ela já acertava se perde
        p.vale, p.r, p.copias, p.sabia, p.sem_professor = p.nova, None, [], [], False

    def roda(p, aula, nome, rodada):
        """ela responde a todas com o livro desta aula → o resultado, ou None: mandaram parar. rodada: 1 = o que ela sabe hoje · 2 = com o livro novo"""
        import treino_aula
        return treino_aula.prova(p.novo['materia'], log=p.log, dada={'aula': aula, 'arquivo': nome + '.json', 'prova': p.Q, 'para': p.para, 'conta': {'nome': p.novo.get('titulo') or nome.replace('-', ' '), 'rodada': rodada, 'antes': p.sabia}})

    def passa(p, r): return passou(p.Q, p.sabia, certas(r), p.ja, p.coisa_nova)

    def o_que_ela_sabe(p):
        """a 1ª rodada. Num livro que só se vai ajustar ela já é a prova dele: é a nota que vale"""
        import treino_aula; r = p.roda(sem_o_livro(p.nova) if p.coisa_nova else p.hoje, p.novo['nome'] if p.coisa_nova else p.nome, 1)
        if r: p.sabia = certas(r); treino_aula.guarda(r, '' if p.so_ajuste else 'sem o livro' if p.coisa_nova else 'antes'); p.r = r
        return r

    def com_o_livro_novo(p):
        if p.so_ajuste: return True
        p.r = p.roda(p.nova, p.novo['nome'], 2); return p.r

    def com_as_copias(p, ajusta):
        """O PROFESSOR AJUSTA UMA CÓPIA, e ela faz a mesma prova → False: mandaram parar"""
        import treino_aula; falta = lambda: not p.passa(p.r) or p.so_ajuste and sum(certas(p.r)) < DOMINA * len(p.Q)
        while falta() and len(p.copias) < COPIAS and not all(certas(p.r)):
            if p.para and p.para(): return False
            c = ajusta(p.novo['materia'], p.vale, p.Q, p.r['linhas'], p.copias)
            if c is None: p.sem_professor = True; break
            if not c['aula']: p.copias.append(dict(c, nada=True)); break      # ele leu, e não há o que trocar
            r = p.roda(c['aula'], p.novo['nome'], 2)
            if r is None: return False
            perdeu = piorou(p.Q, certas(p.r), certas(r), {q['frase'] for q in p.Q}); c.update(certas=sum(certas(r)), antes=sum(certas(p.r)), perdeu=[a_fala(p.Q[i]) for i in perdeu]); c['ficou'] = p.passa(r) or c['certas'] > c['antes'] and not perdeu
            p.copias.append(c); p.log('a cópia %d do livro: %s' % (len(p.copias), json.dumps({k: v for k, v in c.items() if k not in ('aula', 'trocas')}, ensure_ascii=False)))
            if c['ficou']: p.vale, p.r = c['aula'], r
            else: treino_aula.guarda(r, 'não passou')
        return True

    def acaba(p):
        import treino_aula; R = {'passou': False, 'certas': 0, 'antes': 0, 'total': len(p.Q), 'piorou': 0, 'copias': [{k: v for k, v in c.items() if k not in ('aula', 'trocas')} for c in p.copias]}
        if not p.Q: return dict(R, errou=[{'caso': 'a prova', 'disse': 'a aula não traz nenhuma pergunta, e a matéria também não tem: não há como saber se ela ensina'}])
        copia = {'copia': p.vale} if p.vale is not p.nova else {}; R['passou'] = p.passa(p.r)
        if copia or not p.so_ajuste: treino_aula.guarda(p.r, '' if R['passou'] else 'não passou')
        return dict(R, **copia, **({'sem_professor': True} if p.sem_professor else {}), certas=sum(certas(p.r)), antes=sum(p.sabia), piorou=0 if p.coisa_nova else len(piorou(p.Q, p.sabia, certas(p.r), p.ja)), errou=o_que_errou(p.Q, p.r['linhas']))


# ── SÓ MEDIR ────────────────────────────────────────────────────────────────────────────────

def mede(pasta, com_o_livro=False, log=print):
    """as aulas de <pasta>/<matéria>/<nome>.json, respondidas SEM o livro (o que ela já sabia), ou com o de cada uma (comparar duas versões da mesma aula). Nada entra na
    memória nem na escola, e nada disto é nota → {matéria/aula: 'certas/total'}"""
    import treino_aula; R = {}
    for p in sorted(glob.glob(os.path.join(pasta, '*', '*.json'))):
        m, nome = os.path.basename(os.path.dirname(p)), os.path.basename(p)[:-5]; a = json.load(open(p, encoding='utf-8')); Q = materias.perguntas(a, m); so_para = 'antes' if com_o_livro else 'sem o livro'
        if not Q: R[m + '/' + nome] = 'nenhuma pergunta: não há o que medir'; log('%s/%s: %s' % (m, nome, R[m + '/' + nome])); continue
        r = treino_aula.prova(m, log=lambda t: None, dada={'aula': a if com_o_livro else sem_o_livro(a), 'arquivo': nome + '.json', 'prova': Q, 'para': None, 'conta': {'nome': '%s (%s)' % (a['aula'], so_para), 'rodada': 1}}); treino_aula.guarda(r, so_para)
        R[m + '/' + nome] = '%d/%d em %.2f s cada' % (sum(certas(r)), len(Q), (r.get('segundos_por_frase') or {}).get('mediana') or 0); log('%s/%s: %s' % (m, nome, R[m + '/' + nome]))
    return R
