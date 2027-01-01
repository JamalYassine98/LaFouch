"""A PROVA DE UMA AULA, de livro aberto: ela lê o livro da matéria, responde a cada pergunta no formulário da aula, e a resposta certa a corrige.

    abre a aula (abre) → as perguntas (as_perguntas: as escritas, ou novas) → o livro (o_livro), e como se corrige (como_corrige) → ◇ é a vez desta prova? (aula_ao_vivo.a_vez)
    → a cada pergunta: ela responde (ela_responde) → o programa tira a consequência (conclui) → corrige (corrige), e o app vê na hora → o boletim (boletim), na escola do PC (guarda)

Cada matéria é uma pasta de escola/intelecto/base, com as aulas NN-<nome>.json (RECEITA-DE-AULA.md): o livro · o pedido · o formulário · a prova, e outras folhas de perguntas · as respostas do
professor às dúvidas. É a página "treino_aula" do circuito. Uso: treina.py aula <matéria> [NN] [paralela…] [super [N]]"""
import json, os, re, time
import casa, aula_ao_vivo, ela_responde, materias, pagina, supergerar
from fonte import calculadora
from intelecto.modelo import GERADOR, ligado

CABE = 60000                                                                    # letras: os livros de uma matéria que passam disto não cabem na leitura, e vai só o desta aula


def prova(materia, nome='', log=print, folha='', novas=0, dada=None):
    """A PROVA INTEIRA → o boletim dela, ou None: mandaram parar. nome = o número da aula, ou parte do nome (sem ele, a mais nova) · folha = outra folha de perguntas dela (paralela, paralela2…) ·
    novas = quantas perguntas feitas na hora · dada = a aula que ainda não está na pasta: {aula · arquivo: o nome dela · prova: as perguntas · para: mandaram parar? · conta: o que a tela diz dela}.
    O resultado de uma aula da escola fica guardado; o de uma dada, só quem a deu sabe se é nota, ou comparação: é ele que guarda"""
    L, arquivo = abre(materia, nome, dada); a, livro = L[-1], o_livro(L); para, conta = (dada or {}).get('para'), (dada or {}).get('conta'); R = []
    Q = as_perguntas(materia, a, arquivo, livro, folha, novas, dada, log)
    forma, igual, contas = como_corrige(materia, a['formulario'], Q)
    vivo = aula_ao_vivo.Aula(materia, a.get('aula'), len(Q), log, mais=dict(conta or {}, aula=a), **({'faz': 'prova'} if conta else {}))      # contar ao app nunca muda a nota, nem para a prova
    with aula_ao_vivo.a_vez(para, log) as minha, ligado(log) as anota:
        if not minha: vivo.solta(); return None
        for q in Q:
            if para and para(): vivo.fim(); return None
            vivo.pergunta(q); lida = dict(q, frase=supergerar.com_a_ficha(q['frase']))      # ela a lê com a ficha de agora de quem responde; no resultado fica a pergunta como foi escrita, para se fazer de novo
            f, seg, n, tm = ela_responde.responde(anota, materia, a, livro_da_lingua(livro, q['frase']), forma, lida, na_conversa=bool(dada)); f = ela_responde.conclui(materia, contas, lida, f)
            certo = corrige(igual, q, f); tudo = all(certo.values()); R.append(dict(q, resposta=f, certo=certo, s=seg, pedacos_escritos=n, ms_ler=tm.get('prompt_ms'), ms_escrever=tm.get('predicted_ms')))
            vivo.resposta(q, f, tudo, seg)
            log('%s %.2f s · %s → %s%s' % ('CERTO ' if tudo else 'ERRADO', seg, q['frase'], json.dumps(f, ensure_ascii=False)[:700], '' if tudo else '  (esperado: %s)' % json.dumps(q['gabarito'], ensure_ascii=False)))
    vivo.fim(); r = boletim(materia, a, arquivo, R, novas, conta); log('A PROVA DA AULA (%s) "%s": ' % (materia, a.get('aula')) + json.dumps({k: v for k, v in r.items() if k != 'linhas'}, ensure_ascii=False))
    if not dada: guarda(r, qual='-super%d' % novas if novas else '-' + folha if folha else '')
    return r


def guarda(r, so_para='', qual='-dada'):
    """O RESULTADO FICA na escola do PC, e vira a nota da aula (provas_feitas). so_para = por que ele não é nota: 'antes' (o livro de hoje, para comparar) · 'sem o livro' · 'não passou'"""
    nome = re.sub(r'\.json$', '', r['arquivo']); r = dict(r, arquivo='%s%s.json' % (nome, ' (%s)' % so_para if so_para else '')); pasta = casa.pc_escola('candidatos', GERADOR[0], materia='intelecto'); os.makedirs(pasta, exist_ok=True)
    with open(os.path.join(pasta, 'aula-%s-%s%s-%s.json' % (r['materia'], nome[:2], qual, time.strftime('%Y%m%d-%H%M%S'))), 'w', encoding='utf-8') as f: json.dump(r, f, ensure_ascii=False, indent=1)


# ── A AULA E O LIVRO ────────────────────────────────────────────────────────────────────────────

def abre(materia, nome='', dada=None):
    """as aulas da matéria até esta, na ordem → (elas, o arquivo desta). Num livro de pensar, só esta: é assim que a conversa o abre, e o de antes dela diz outra coisa"""
    if dada: return [dada['aula']], os.path.basename(dada['arquivo'])
    F = materias.aulas(materia); ate = next((i for i, p in enumerate(F) if nome and nome in os.path.basename(p)), len(F) - 1)
    L = [json.load(open(p, encoding='utf-8')) for p in F[:ate + 1]]; so_esta = materias.cartao(materia)['de_pensar'] or sum(len(x['livro']) for x in L) > CABE; return L[-1:] if so_esta else L, os.path.basename(F[ate])


def o_livro(L):
    """o livro aberto: cada aula lida, com as respostas do professor às dúvidas (à parte: a definição não é reescrita), e no fim o que esta aula pede"""
    return '\n\n'.join(x['livro'] + ''.join('\n- CASO RESPONDIDO PELO PROFESSOR: %s' % r['resposta_do_professor'] for r in x.get('respondido') or []) for x in L) + '\n\n' + L[-1]['pedido']


def livro_da_lingua(livro, frase):
    """o livro por capítulos: a linha marcada [pt] ou [es] só entra quando a pergunta é daquela língua (a linha "Língua:" dela); sem marca, vale para as duas"""
    m = re.search(r'^Língua: (\w+)', frase, flags=re.M); lg = {'português': 'pt', 'espanhol': 'es'}.get(m.group(1)) if m else None
    if not lg: return re.sub(r'^\[(pt|es)\] ', '', livro, flags=re.M)
    return '\n'.join(l[5:] if l.startswith('[%s] ' % lg) else l for l in livro.split('\n') if not l.startswith('[%s] ' % ('es' if lg == 'pt' else 'pt')))


# ── AS PERGUNTAS ───────────────────────────────────────────────────────────────────────────────

def as_perguntas(materia, aula, arquivo, livro, folha='', novas=0, dada=None, log=print):
    """as que vieram com a aula que espera na folha · novas, se alguém sabe perguntar desta matéria (supergerar) · ou as escritas: as da folha pedida; no lugar das novas, as das duas. Não há
    nenhuma: diz isso, em vez de cair"""
    lg = 'es' if materia == 'espanhol' else 'pt'
    if dada: Q = dada['prova']
    elif novas:
        E = escritas(materia, arquivo); Q = supergerar.novas(materia, aula, novas, [q['frase'] for q in E], livro)
        log('a prova grande (%s): %s' % (materia, '%d perguntas novas' % len(Q) if Q else 'ninguém sabe fazer perguntas novas desta matéria: vão as %d escritas' % len(E))); Q = Q or E
    else: Q = escritas(materia, arquivo, (folha or 'prova',))
    if not Q: raise ValueError('a aula "%s" de "%s" não tem nenhuma pergunta: não há o que medir' % (materias.nome_da_aula(arquivo), materia))
    return [dict(q, lingua=q.get('lingua') or lg) for q in Q]


def escritas(materia, arquivo, folhas=materias.FOLHAS):
    """as desta aula; num livro de pensar, as da mais nova até ela que as tem (um teste grande mora numa aula só, e vale para as de depois); sem elas, as do banco da matéria"""
    F = [f for f in materias.aulas(materia) if os.path.basename(f) <= arquivo]; F = F if materias.cartao(materia)['de_pensar'] else F[-1:]
    for f in reversed(F):
        a = json.load(open(f, encoding='utf-8')); Q = [q for k in folhas for q in a.get(k) or []]
        if Q: return Q
    return [q for q in materias.do_banco(materia) if q.get('folha', 'prova') in folhas]


# ── COMO SE CORRIGE ────────────────────────────────────────────────────────────────────────────

def como_corrige(materia, formulario, Q):
    """pelo que as respostas certas desta prova são → o formulário como se pede · igual(o que ela escreveu, o certo) · os campos que são o resultado de uma conta
    · O NÚMERO se pede como número: num campo de texto, o formulário a obrigava a abrir aspas
    · O ACENTO só conta quando é ele que separa duas respostas ("por que" e "por quê"); nas outras, esquecê-lo é só um tropeço
    · A CONTA é da calculadora: ela diz qual é, e o programa a faz"""
    C = {}
    for q in Q:
        for k, v in q['gabarito'].items(): C.setdefault(k, []).append(v)
    P = {k: {'type': 'integer'} if v.get('type') == 'string' and not v.get('enum') and C.get(k) and all(re.fullmatch(r'\d+', str(x)) for x in C[k]) else v for k, v in (formulario.get('properties') or {}).items()}
    diz = {str(x).lower() for k, v in C.items() for y in v + list((P.get(k) or {}).get('enum') or []) for x in (y if isinstance(y, list) else [y])}; conta_acento = len({casa.sem_acento(x) for x in diz}) < len(diz)
    def limpa(x): x = (_sem_pontos if materia == 'lingua-real' else _sem_pontas)(x); return x if conta_acento else casa.sem_acento(x)
    def igual(x, y):
        if isinstance(y, list): return sorted(map(limpa, x if isinstance(x, list) else [])) == sorted(map(limpa, y))      # a lista: as mesmas palavras, em qualquer ordem
        return bool(limpa(x)) if y == '*' else limpa(x) == limpa(y)      # "*" = ela tem de dizer alguma coisa
    return dict(formulario, properties=P), igual, [k for k, v in P.items() if v.get('type') == 'integer' or v.get('enum') == list(calculadora.DIAS)] if 'conta' in P or 'contagem' in P else []


def _sem_pontas(x): return str('' if x is None else x).lower().strip(' .,!?¿¡"')
def _sem_pontos(x): return re.sub(r'\bobrigada\b', 'obrigado', ' '.join(re.sub(r'[.,;:!?¿¡"…]', ' ', str(x or '').lower()).split()))      # na língua real conta a palavra: o livro manda pontuar, e a frase certa não tem pontos ("obg": os dois servem)


def corrige(igual, q, f): return {k: igual(f.get(k), v) for k, v in q['gabarito'].items()}      # cada campo: certo?


# ── O BOLETIM ─────────────────────────────────────────────────────────────────────────────────

def boletim(materia, a, arquivo, R, novas=0, conta=None):
    """as linhas → a nota, por campo e (nas perguntas novas) por molde, por classe e por "o livro cita a palavra"; as dúvidas que ela declarou; e o tempo de cada frase"""
    n = len(R) or 1; T = sorted(r['s'] for r in R)[:-2] or [r['s'] for r in R]; certas = lambda L: sum(all(r['certo'].values()) for r in L); de = lambda vale: (lambda L: '%d/%d' % (certas(L), len(L)))([r for r in R if vale(r)])
    molde, classes = lambda r: r.get('molde', r.get('pedido', '-')), lambda r: r.get('classes', []); das_palavras = any('no_livro' in r for r in R)
    return {'materia': materia, 'aula': a.get('aula'), 'arquivo': arquivo, 'marca': materias.marca(a), **({'nome': conta['nome']} if conta else {}), 'pedido': pagina.pedido(a), 'perguntas': len(R), 'tudo_certo_%': round(100 * certas(R) / n, 1),
            'por_campo_%': {k: round(100 * sum(r['certo'].get(k, False) for r in R) / n, 1) for k in sorted({k for r in R for k in r['certo']})},
            'duvidas': [{'frase': r['frase'], 'duvida': r['resposta'].get('duvida')} for r in R if str(r['resposta'].get('duvida') or '').strip()],
            **({'por_molde_%': {m: de(lambda r: molde(r) == m) for m in sorted({molde(r) for r in R})}, 'por_classe_%': {c: de(lambda r: c in classes(r)) for c in sorted({c for r in R for c in classes(r)})},
                'palavra_no_livro': {str(v): de(lambda r: r['no_livro'] is v and r['classes'] != ['-']) for v in (True, False)} if das_palavras else {}} if novas else {}),
            'pensou_em': sum(bool(r['resposta'].get('pensou')) for r in R), 'pelo_chat': sum(bool(r['resposta'].get('pelo_chat')) for r in R),
            'segundos_por_frase': {'mediana': T[len(T) // 2] if T else None, 'pior': T[-1] if T else None}, 'linhas': R}
