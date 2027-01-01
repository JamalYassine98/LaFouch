"""O ESTUDA: a memória vai atrás do que ela não soube. O que acha espera na folha até a escola provar: daqui, nada entra na memória.

    lista: a conversa mostrou que ela não soube → uma linha na folha (os SINAIS)
    estuda: ◇ pode agora? (aberto: só com o plano da semana) → escolhe uma linha → faz → devolve só essa linha
    faz: ◇ que dúvida é? uma pergunta → procura em casa (fontes) → pergunta três vezes (tres_vezes) → ◇ dizem o mesmo? (dizem_o_mesmo)
                         uma conversa → escreve os jeitos e as respostas (faz_frase) · duas fichas → "é esta ou aquela?", três vezes (faz_escolha)
    → deu: o que achou fica na folha · não deu: volta mais difícil, e à terceira vez espera o dono · o motor não respondeu: volta como estava

Quem o chama, quando dá, é cerebro/ciclo.a_lista: o dono o deixou parado (central/pausa-estuda.json). Qual motor responde, quem diz é a escada: aqui só se diz que é estudo.
É a página "estuda" do circuito. No fim, a linha de comando da folha, que roda no PC."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, re, time, zlib
import folha
from intelecto import mesma_coisa

SOBE = dict(zip(folha.DIFICULDADES, folha.DIFICULDADES[1:] + folha.DIFICULDADES[-1:]))      # não deu: na próxima vez, mais cabeça
TENTATIVAS = 3
VEZES = 3                        # a mesma pergunta, estas vezes
SABER_N = 3                      # dos trechos, até estes vêm do que se sabe (os livros, as lições): a regra tem lugar garantido
FRASE_N = 10                     # quantas respostas se pedem para uma conversa
NAO_SEI = ('não sei', 'nao sei', 'não possuo', 'nao possuo', 'não tenho dados', 'não consigo', 'não encontrei', 'não tenho certeza',
           'nao tenho certeza', 'no estoy seguro', 'no sé')

PERGUNTA_ESTUDO = ('Você é a Stella, o cérebro de seis robôs, estudando a área "%s". A pergunta do estudo: %s\n\nAS FONTES (só vale o que está '
                   'nelas; copie o TRECHO que prova, palavra por palavra):\n%s\n\nResponda SÓ com JSON: {"licao": "uma regra curta (no máximo 30 '
                   'palavras), concreta: o que fazer da próxima vez", "trecho": "o trecho das fontes que prova", "toca": [as OUTRAS áreas que '
                   'esta lição também muda, se mudar — senão vazio], "certeza": 0 a 1} — sem fonte que '
                   'prove, {"licao": "", "trecho": "", "certeza": 0}.')
PERGUNTA_FRASE = ('Você é a Stella, o cérebro de seis robôs, estudando uma situação de CONVERSA do ofício "%s", em %s: %s\n\nResponda SÓ com '
                  'JSON: {"jeitos": [até 15 jeitos DIFERENTES de a pessoa dizer isso, como gente fala e escreve], "respostas": [%d respostas '
                  'DIFERENTES do robô, curtas, naturais, sem número, sem afirmar nenhum fato da loja nem do sistema]}.')
ESCOLHA = ('Você é a Stella, o cérebro de seis robôs. Na conversa (ofício "%s") a pessoa disse: "%s"\nO seu entendedor ficou em dúvida entre estas '
           'situações:\n%s\nQual delas é o que a frase quer dizer? Leia a frase inteira, o sentido e não palavras soltas. Se nenhuma for, responda 0.\n'
           'Responda SÓ com JSON: {"certa": <o número>, "porque": "a diferença entre elas, em até 20 palavras"}')


# ── O QUE ELA NÃO SOUBE VAI À FOLHA ────────────────────────────────────────────────────────────────

def lista(fila):
    """põe na folha o que os casos mostram que ela não sabe, cada sinal de cada caso uma vez só → quantas linhas novas"""
    import casos_da_conversa
    ja = {x.get('de') for x in fila}; novos = 0; antes = {}
    for c in casos_da_conversa.todos():
        for sinal, pergunta, dificuldade, prioridade, busca, mais in _sinais(c, antes.get(c.get('robo'))):
            de = 'caso:%s:%s' % (c.get('id'), sinal)
            if de not in ja:
                it = folha.poe(fila, c.get('robo') or 'argus', pergunta, dificuldade, prioridade, de)
                if it: it['busca'] = (busca or c.get('pedido') or '')[:300]; novos += 1; ja.add(de)
            it = next((x for x in reversed(fila) if x.get('de') == de), None) if mais else None
            if it: it.update(mais)
        antes[c.get('robo')] = c
    return novos


def _sinais(c, antes):
    """OS SINAIS de que ela não soube, neste caso (antes = o caso anterior do mesmo robô) → (o sinal, a pergunta do estudo, a dificuldade, a prioridade, o que procurar, o que a linha
    leva a mais)"""
    import casos_da_conversa, fichas as as_fichas
    pedido, v = c.get('pedido', ''), c.get('veredito')
    resp = '' if c.get('degrau') == casos_da_conversa.NINGUEM else c.get('resposta', '')      # ninguém respondeu: o aviso da queda não é o que ela não sabe
    if v in ('ruim', 'misto'):
        ruim = v == 'ruim'
        yield (v, 'O dono pediu "%s" e eu respondi "%s"; ele disse: "%s". %s' % (pedido[:160], resp[:160], c.get('porque', '')[:120],
               'O que ele queria e como eu devia ter respondido?' if ruim else 'Ajudou, mas não resolveu tudo: o que faltou?'), 'dificil' if ruim else 'medio', 1 if ruim else 2, '', None)
    if antes and resp and folha.so_palavras(antes.get('resposta')) == folha.so_palavras(resp):
        yield ('repetiu', 'Respondi a mesma coisa duas vezes ("%s") — primeiro a "%s", depois a "%s". Por que o dono repetiu e o que eu não entendi?'
               % (resp[:140], antes.get('pedido', '')[:120], pedido[:120]), 'dificil', 1, '', None)
    for f in (c.get('estudar') or [])[:3]:      # o fato que a conferência estranhou
        yield ('estranho-%d' % (zlib.crc32(str(f.get('diz')).encode()) % 997), 'Eu disse "%s" (fonte: %s) ao responder "%s". De onde veio isso de verdade? '
               'Se não tem fonte, era invenção: qual a regra para não repetir?' % (str(f.get('diz'))[:160], f.get('fonte'), pedido[:120]), 'medio', 2, '%s %s' % (pedido, f.get('diz')), None)
    fichas, frase = c.get('hesitou') or [], as_fichas.sem_nome(c.get('robo'), pedido)
    if fichas and frase:                        # o Intelecto ficou entre duas fichas, ou entre uma e nenhuma
        yield ('hesitou', ('O dono disse "%s" e eu fiquei em dúvida entre "%s" e "%s". Qual das duas é?' % (frase[:160], fichas[0], fichas[1])) if len(fichas) > 1
               else 'O dono disse "%s" e eu pensei em "%s", sem certeza. É ela ou nenhuma?' % (frase[:160], fichas[0]), 'medio', 2, frase, {'tipo': 'frase', 'jeito': frase[:120], 'fichas': list(fichas)})
    if any(n in resp.lower() for n in NAO_SEI):
        yield ('nao_sei', 'Não soube responder "%s". Onde está a resposta (a casa, o cérebro, os dados da área) — ou era uma conversa e não uma pergunta de dados?' % pedido[:200], 'medio', 2, '', None)


# ── ESTUDA, UMA LINHA DE CADA VEZ ─────────────────────────────────────────────────────────────────

def aberto():
    """◇ PODE ESTUDAR AGORA? → (True, por onde) | (False, por que não): só com o plano da semana livre, nunca com os créditos nem a reserva"""
    import escada
    return (True, 'pelo plano da semana') if escada.plano_livre() else (False, 'o plano da semana não está livre')


def escolhe(fila):
    """ESCOLHE UMA LINHA: a mais importante; no empate, a da área que estudou há mais tempo"""
    estudou = {}
    for x in fila:
        if x.get('quando'): estudou[x['area']] = max(estudou.get(x['area'], 0), x['quando'])
    return min((x for x in fila if x['estado'] == 'fila'), key=lambda x: (x['prioridade'], estudou.get(x['area'], 0), x['id']), default=None)


def estuda(fazer, agora=None, dono_chamou=lambda: False, rodadas=1000):
    """estuda até acabar a folha, até não poder ou até estas rodadas; o dono chamou: para entre uma linha e outra → {'fim': por que parou, 'fila': a folha}"""
    fila = folha.le()
    for _ in range(rodadas):
        if not any(x['estado'] == 'fila' for x in fila): return {'fim': 'a fila acabou', 'fila': fila}
        r = rodada(fila, fazer, agora, dono_chamou)
        if r['rodou']: fila = devolve(next(x for x in fila if x['id'] == r['rodou']))
        if r['fechado']: return {'fim': r['fechado'] if dono_chamou() else 'o estudo não pode agora: ' + r['fechado'], 'fila': fila}
        if not r['rodou']: fila = folha.le()
    return {'fim': 'o teto de rodadas', 'fila': fila}


def devolve(it):
    """DEIXA NA FOLHA só a linha estudada, pela vez: o que outro mexeu no meio fica, e a linha que saiu não volta → a folha de agora"""
    return folha.muda(lambda F: [it if x.get('id') == it['id'] else x for x in F] if any(x.get('id') == it['id'] for x in F) else None)


def rodada(fila, fazer, agora=None, dono_chamou=lambda: False):
    """UMA LINHA: fazer(linha) → {'estado': 'feito' | 'folha' (com o 'novo') | 'caiu' | 'pulou' | 'dono', 'onde_parou'} → {'rodou': o id dela, ou None, 'fechado': por que não deu, ou None}"""
    if dono_chamou(): return {'rodou': None, 'fechado': 'o dono chamou — o estudo para na hora'}
    pode, motivo = aberto()
    if not pode: return {'rodou': None, 'fechado': motivo}
    it = escolhe(fila)
    if not it: return {'rodou': None, 'fechado': None}
    it['estado'] = 'estudando'
    try: r = fazer(it) or {'estado': 'pulou'}
    except Exception as e: r = {'estado': 'pulou', 'onde_parou': 'erro: %s' % str(e)[:120]}
    it['onde_parou'] = r.get('onde_parou', it.get('onde_parou'))
    if r['estado'] in ('feito', 'dono', 'folha'):
        it['estado'] = r['estado']; it['quando'] = agora or time.time()
        if r['estado'] == 'folha': it['novo'] = r['novo']
    elif r['estado'] == 'caiu':                 # SOBE UM DEGRAU
        it['tentativas'] += 1; it['dificuldade'] = SOBE[it['dificuldade']]; it['quando'] = agora or time.time()
        it['estado'] = 'dono' if it['tentativas'] >= TENTATIVAS else 'fila'
    else: it['estado'] = 'fila'                 # o motor não respondeu: não conta como tentativa
    return {'rodou': it['id'], 'fechado': None}


# ── O QUE SE FAZ COM UMA LINHA ────────────────────────────────────────────────────────────────────

def faz(item):
    """◇ QUE DÚVIDA É? → {'estado': 'folha' (o que achou, no 'novo') | 'caiu' | 'pulou' | 'dono', 'onde_parou'}"""
    if item.get('tipo') == 'frase': return faz_escolha(item) if item.get('jeito') and item.get('fichas') else faz_frase(item)
    return faz_pergunta(item)


def faz_pergunta(item):
    """UMA PERGUNTA: procura em casa, pergunta três vezes, e só vale o que as três dizem e a casa prova"""
    F = fontes(item)
    if not F: return {'estado': 'caiu', 'onde_parou': 'nenhuma fonte de dentro responde'}
    pergunta = item['pergunta'] + (' (ATENÇÃO — isto MUDOU, o que valia antes não vale mais: %s)' % item['mudou'] if item.get('mudou') else '')
    R, caminho = tres_vezes(item, PERGUNTA_ESTUDO % (item['area'], pergunta, '\n---\n'.join(F)), lambda j: bool((j.get('licao') or '').strip()))
    if not R: return {'estado': 'pulou', 'onde_parou': 'o motor não respondeu (%s)' % ' | '.join(caminho[-2:])}
    nao = dizem_o_mesmo(R, F)
    if nao: return {'estado': 'caiu', 'onde_parou': nao}
    toca = [a for a in (R[0].get('toca') or []) if isinstance(a, str) and a in folha.AREAS and a != item['area']][:3]
    return {'estado': 'folha', 'onde_parou': 'na folha: espera a escola',
            'novo': {'tipo': 'regra', 'de': 'stella', 'texto': R[0]['licao'].strip()[:300], 'fonte': R[0]['trecho'][:300], 'toca': toca}}


def fontes(item, n=6):
    """PROCURA DENTRO DE CASA → os trechos, inteiros: o que se sabe (os livros, as lições), a história do projeto, e o que ela já sabe da área"""
    out = []
    try:
        import indice
        q = do_que_fala(item)
        S = indice.busca(q, SABER_N, onde='saber') or []
        for r in S + (indice.busca(q, n - len(S), onde='historia') or []): out.append('[%s:%s] %s' % (r['arq'], r['linha'], r['texto'][:indice.TAM]))
    except Exception: pass
    try:
        import licoes; t = licoes.para_o_motor(item['area'], item['pergunta'], conta=False, quem='dono')      # (ler para estudar não é uso)
        if t: out.append(t[:1200])
    except Exception: pass
    return out


def do_que_fala(item):
    """o que procurar: a frase do caso, e não as palavras da pergunta do estudo ("a casa, o cérebro…" acharia o próprio estudo)"""
    if item.get('busca'): return item['busca']
    ditos = re.findall(r'"([^"]{3,})"', item.get('pergunta') or '')
    return ' '.join(ditos) if ditos else (item.get('pergunta') or '')


def uso(item):
    """o que se diz à escada: é estudo; o difícil começa um degrau acima"""
    return 'estudo difícil' if item['dificuldade'] == 'dificil' else 'estudo'


def _pergunta(item, texto, serve):
    import escada
    r = escada.pensa(texto, (), uso=uso(item), aceita=serve, prazo=90); return r['resposta'], r.get('caminho') or []


def tres_vezes(item, texto, serve):
    """PERGUNTA TRÊS VEZES: uma resposta só pode ser palpite. serve(resposta) = dá para usar? → (as três, []) ou, uma não veio, (None, por onde a escada passou)"""
    R = []
    for _ in range(VEZES):
        j, caminho = _pergunta(item, texto, serve)
        if not j: return None, caminho
        R.append(j)
    return R, []


def dizem_o_mesmo(R, F):
    """◇ AS TRÊS DIZEM O MESMO, com outras palavras que seja, e o trecho citado está nas fontes? → '' = sim; ou por que não"""
    if not all(mesma_coisa(R[0]['licao'], x['licao']) for x in R[1:]): return 'as 3 respostas não disseram a mesma coisa'
    trecho = folha.so_palavras(R[0].get('trecho'))
    return '' if trecho and trecho in ' '.join(folha.so_palavras(f) for f in F) else 'o trecho citado não está nas fontes'


def faz_frase(item):
    """UMA CONVERSA que ela não tem: os jeitos de dizer aquilo, e as respostas. Só passa a cortesia: a que traz número, ou afirma um fato, não"""
    import licoes
    o_que = item.get('assunto') or item['pergunta']
    j, _ = _pergunta(item, PERGUNTA_FRASE % (item['area'], 'espanhol' if (item.get('lingua') or 'pt') == 'es' else 'português', o_que, FRASE_N), lambda j: bool(j.get('respostas')))
    if not j: return {'estado': 'pulou', 'onde_parou': 'o motor não respondeu'}
    jeitos = [t.strip() for t in (j.get('jeitos') or []) if isinstance(t, str) and t.strip()][:15]
    respostas = [t.strip()[:300] for t in (j.get('respostas') or []) if isinstance(t, str) and licoes.cortesia(t, ' '.join([o_que] + jeitos))]
    if not respostas: return {'estado': 'caiu', 'onde_parou': 'nenhuma resposta passou na trava do fato'}
    return {'estado': 'folha', 'onde_parou': 'na folha: %d jeitos, %d respostas esperam a escola' % (len(jeitos), len(respostas)),
            'novo': {'tipo': 'frase', 'de': 'stella', 'colhido': {'jeitos': jeitos, 'respostas': respostas}}}


def faz_escolha(item):
    """DUAS FICHAS: o Intelecto ficou em dúvida ("é esta ou aquela?"). As três escolhem a mesma: vira aula para ele; não escolhem: o dono decide. Nenhuma delas (0) também ensina"""
    import fichas
    opcoes, F = fichas.escolhas(item['fichas'])
    if not opcoes: return {'estado': 'caiu', 'onde_parou': 'uma das fichas da dúvida não existe mais'}
    R, _ = tres_vezes(item, ESCOLHA % (item['area'], item['jeito'], opcoes), lambda j: str(j.get('certa', '')).isdigit())
    if not R: return {'estado': 'pulou', 'onde_parou': 'o motor não respondeu'}
    k = int(R[0]['certa'])
    if any(int(x['certa']) != k for x in R[1:]): return {'estado': 'dono', 'onde_parou': 'as 3 respostas não escolheram a mesma: o dono decide'}
    certa = F[k - 1]['assunto'] if 1 <= k <= len(F) else None
    return {'estado': 'folha', 'onde_parou': 'na folha: %s (%s)' % ('é "%s"' % certa if certa else 'nenhuma delas', (R[0].get('porque') or '')[:120]),
            'novo': {'tipo': 'gaveta', 'de': 'stella', 'jeito': item['jeito'], 'certa': certa, 'nao': [f['assunto'] for f in F if f['assunto'] != certa]}}


# ── A LINHA DE COMANDO (no PC, como pedido 'estuda') ──────────────────────────────────────────────────────────

if __name__ == '__main__':
    que, resto = ''.join(sys.argv[1:2]), sys.argv[2:]; diz = lambda r: json.dumps(r, ensure_ascii=False)
    if que == 'limpa-fila' and resto: print(diz(folha.tira_da_fila(resto[0])))                                   # o que esperava o Estuda sai da folha: "o porquê"
    if que == 'limpa-folha' and resto: print(diz(folha.tira_da_fila(resto[0], folha.aula_sem_materia)))          # as aulas das matérias que saíram da escola: "o porquê"
    elif que == 'tira-fichas' and resto: import atendimento; print(diz(atendimento.tira_colhida(resto)))                 # as fichas colhidas com estes nomes saem da memória, com cópia antes
    elif que == 'para-a-folha' and resto: import leva_a_folha; print(diz(leva_a_folha.leva(resto[0], ja=resto[1:2] == ['estuda'])))      # uma pasta do projeto vai à folha; "estuda" = e o estudo começa já
    elif que == 'na-memoria' and resto: import leva_a_folha; print(diz(leva_a_folha.na_hora(resto[0]))[:1500])   # as situações que o programa cumpre, deste arquivo
    else: print('uso: estudo.py limpa-fila "o porquê"  |  estudo.py tira-fichas "<o nome inteiro da ficha>" …')
