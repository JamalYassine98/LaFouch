"""▤ A FOLHA: o que a Stella ainda não sabe, e o que achou de novo e espera a escola. Uma lista só (estudo.jsonl, na nuvem como o resto da memória).

    põe: o que ela não soube (poe) · uma conversa colhida (poe_frases) · a aula que o dono aprovou (poe_aula) · o livro em que ela errou a prova (poe_ajuste) · o jeito de perguntar de um
         cliente (poe_jeito) · a resposta que o dono elogiou (poe_resposta) · o que a colheita não decide sozinha (poe_colhidas)
    'fila'   → o Estuda vai atrás (estudo) → o que ele achou fica no 'novo' da linha, e ela passa a 'folha'
    'folha'  → tira o repetido (limpa) → o professor lê (leu) → a escola prova (escola/provas_da_folha) → entra_na_memoria
    'duvida' → com o professor na sala: ele diz qual das situações é a certa (separou), e ela passa à prova; a conversa sem categoria entra na leitura (sem_categoria)
    'dono'   espera a palavra dele (do_dono, o_dono_disse) · 'feito' entrou · 'recusada' saiu sem entrar, e fica guardada

Todos gravam pela vez (muda): o que outro mexeu no meio fica. São as páginas "folha" e "folha_sai" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import collections, json, os, re, time, zlib

PASTA = None                     # a pasta que vale: None = a desta máquina; a de quem atende; ou a de ensaio da escola
AREAS = casa.oficios()           # de quem pode ser uma linha: um robô, a Stella, ou todos
DIFICULDADES = ('repetitivo', 'medio', 'dificil')
TIPOS = ('regra', 'frase')       # o que se estuda: um fato ou uma regra, com uma resposta só · uma conversa, com várias
CHEIA = 100                      # com estas linhas à espera da leitura, o professor lê tudo de uma vez
NOVO = 4                         # a conversa só é nova se trouxer pelo menos estes jeitos e estas respostas que a memória não tem
DE_UM_CLIENTE = 3                # de uma pessoa só: quantos jeitos de perguntar podem esperar, e quantos recusados seguidos a calam


def so_palavras(t): return ' '.join(re.findall(r'\w+', (t or '').lower()))      # para comparar dois textos sem olhar a pontuação


# ── LER E MUDAR ─────────────────────────────────────────────────────────────────────────

def arquivo():
    p = PASTA or casa.pc_central('aprendizado'); os.makedirs(p, exist_ok=True); return os.path.join(p, 'estudo.jsonl')


def le():
    """as linhas de agora (sem internet: a cópia desta máquina). A nota de um exercício que tenha caído aqui volta ao placar da escola, e sai"""
    import guarda
    L = [x for x in guarda.le('stellaAprendizado', 'estudo', arquivo()) if isinstance(x, dict)]
    fila = [x for x in L if 'pergunta' in x]; notas = [x for x in L if 'pergunta' not in x]
    if notas:
        import placar; placar.anota('exercicio', 'argus', *notas)
        muda(lambda F: [x for x in F if isinstance(x, dict) and 'pergunta' in x])
    return fila


def muda(mudanca):
    """O ÚNICO JEITO DE GRAVAR: mudanca(as linhas de agora) → as novas, ou None (nada a mudar) → as que ficaram"""
    import guarda; return guarda.muda('stellaAprendizado', 'estudo', arquivo(), mudanca)


def _em_cada(quais, faz):
    """faz(linha) em cada linha que quais(a folha de agora) der → (quantas, a folha como ficou). Nenhuma: não grava"""
    n = [0]
    def vai(F):
        L = quais(F); n[0] = len(L)
        for x in L: faz(x)
        return F if L else None
    F = muda(vai); return n[0], F


def esperam(fila=None, lidas=None):
    """O QUE ESPERA A ESCOLA: as linhas em 'folha', cada uma com o 'novo' dela ({'tipo': regra · frase · gaveta · aula, 'de': o carimbo, …}). lidas = True: só as que
    o professor leu, e servem · False: só as que ele ainda não leu"""
    F = [x for x in (le() if fila is None else fila) if x.get('estado') == 'folha' and x.get('novo')]
    return F if lidas is None else [x for x in F if (x['novo'].get('lido') == 'serve') == lidas]


# ── PÔR ─────────────────────────────────────────────────────────────────────────────────

def poe(fila, area, pergunta, dificuldade='medio', prioridade=3, de='', assunto='', tipo='regra'):
    """uma linha do que ela NÃO sabe → a linha, ou None: a mesma pergunta daquela área já espera. assunto = o nome da coisa, nas palavras do dono: a lição o herda,
    e é por ele que ela reaprende quando a coisa muda (reaprende)"""
    if dificuldade not in DIFICULDADES: raise ValueError('dificuldade: %s' % ', '.join(DIFICULDADES))
    if tipo not in TIPOS: raise ValueError('tipo: %s' % ', '.join(TIPOS))
    if any(x['area'] == area and x['pergunta'] == pergunta and x['estado'] != 'feito' for x in fila): return None
    it = {'id': '%s-%d' % (area, int(time.time() * 1000) % 10 ** 9 + len(fila)), 'area': area, 'pergunta': pergunta, 'dificuldade': dificuldade,
          'prioridade': prioridade, 'de': de, 'assunto': assunto, 'tipo': tipo, 'estado': 'fila', 'tentativas': 0, 'onde_parou': None}
    fila.append(it); return it


ESPERA = 'na folha: espera a escola'


def _ja_com_o_novo(i, area, pergunta, assunto, tipo, prioridade, de, novo, onde=ESPERA, **mais):
    """a linha que já nasce com o que ensina: espera a escola, e o Estuda não a pega"""
    return {'id': i, 'area': area, 'pergunta': pergunta, 'assunto': assunto, 'tipo': tipo, 'dificuldade': 'medio', 'prioridade': prioridade, 'de': de, **mais,
            'estado': 'folha', 'tentativas': 0, 'onde_parou': onde, 'quando': time.time(), 'novo': novo}


def _poe_uma(linha, tira=lambda F: None, ja=lambda x: x.get('estado') != 'recusada'):
    """a linha entra, se não há já uma com o nome dela (ja = qual conta); tira = o que sai para ela entrar → True; False: já estava"""
    pos = [False]
    def poe_(F):
        pos[0] = not any(x.get('id') == linha['id'] and ja(x) for x in F)
        if not pos[0]: return None
        F[:] = [x for x in F if x.get('id') != linha['id']]; tira(F); F.append(linha); return F
    muda(poe_); return pos[0]


def poe_aula(pid, titulo, material, de='stella'):
    """O MATERIAL ESCOLAR QUE O DONO APROVOU. material = {'materia', 'nome', 'arquivo': onde a aula está no PC}. A mesma aula, corrigida, entra no lugar da que
    esperava → True; False: ela já estava"""
    novo = dict(material, tipo='aula', de=de, titulo=titulo)
    def no_lugar_da_outra(F):
        for x in F:
            n = x.get('novo') or {}
            if x.get('estado') in ('folha', 'dono') and n.get('tipo') == 'aula' and not n.get('ajusta') and (n['materia'], n['nome']) == (novo['materia'], novo['nome']): x['estado'] = 'recusada'; x['onde_parou'] = 'trocada pelo rascunho novo'
    return _poe_uma(_ja_com_o_novo('aula-' + pid, de, titulo, titulo, 'aula', 1, 'aprovada pelo dono', novo), no_lugar_da_outra)


def poe_ajuste(materia, nome, titulo, arquivo, prova, errou):
    """O LIVRO EM QUE ELA ERROU VOLTA À FOLHA: a aula já está na escola, e o professor vai ajustar uma CÓPIA dela (escola/ajusta_o_livro), que refaz a mesma prova. prova = o arquivo do resultado em que
    ela errou: uma vez só por prova · errou = [{'caso', 'disse'}] → True; False: por esta prova ele já voltou, ou ainda espera"""
    novo = {'tipo': 'aula', 'ajusta': True, 'materia': materia, 'nome': nome, 'arquivo': arquivo, 'titulo': titulo, 'de': casa.STELLA, 'prova': prova, 'errou': list(errou)[:20], 'lido': 'serve'}
    return _poe_uma(_ja_com_o_novo('ajuste-%s-%s' % (materia, nome), casa.STELLA, 'Ajustar o livro "%s": ela errou %d na prova' % (titulo, len(errou)), titulo, 'aula', 2, 'o boletim', novo, 'na folha: o professor vai ajustar uma cópia do livro', prova=prova),
                    ja=lambda x: x.get('estado') == 'folha' or x.get('prova') == prova)


def da_frase(x): return 'frase-%d' % (zlib.crc32(('%s|%s|%s|%s' % (x['oficio'], x.get('lingua'), x.get('para'), x.get('situacao'))).encode()) % 10 ** 9)      # o nome da linha de uma situação: a mesma, sempre o mesmo


def poe_frases(linhas, de='colheita', lido=False):
    """A CONVERSA COLHIDA: linhas = as situações {oficio, lingua, para, categoria, grupo, situacao, assunto, jeitos, respostas}. A mesma, com os mesmos jeitos e respostas, não volta, esteja onde estiver; a
    que mudou toma o lugar da que esperava. Numa língua que a memória não lê, não há como achá-la. lido = quem a ensinou já disse que serve (a cabeça, na conversa) → quantas ficaram na folha"""
    import atendimento, fichas; n = [0]
    def poe_(F):
        n[0] = 0; tem = {x.get('id'): x for x in F if str(x.get('id')).startswith('frase-')}
        for x in linhas:
            if x.get('oficio') not in AREAS or (x.get('lingua') or 'pt') not in fichas.LINGUAS or not x.get('respostas') or not x.get('jeitos'): continue
            i = da_frase(x); marca = zlib.crc32(json.dumps([x['jeitos'], x['respostas']], ensure_ascii=False).encode()); velha = tem.get(i)
            if velha and velha.get('marca', marca if velha.get('estado') == 'feito' else None) == marca: continue
            F[:] = [y for y in F if y.get('id') != i]; mais = {**{c: x.get(c) for c in atendimento.DA_COLHEITA}, 'em_palavras': (x.get('assunto') or '').strip()[:120] or None, 'marca': marca}
            tem[i] = _ja_com_o_novo(i, x['oficio'], x.get('assunto') or x['situacao'], x.get('assunto') or '', 'frase', x.get('prioridade') or 3, de,
                                    {'tipo': 'frase', 'de': de, 'colhido': {'jeitos': x['jeitos'], 'respostas': x['respostas']}, **({'lido': 'serve'} if lido else {})}, **mais); F.append(tem[i]); n[0] += 1
        return F if n[0] else None
    muda(poe_); return n[0]


def poe_colhidas(duvidas, fora):
    """O QUE A COLHEITA NÃO DECIDE SOZINHA: duvidas = os jeitos que servem a várias situações [{jeito, lingua, area, fichas}] · fora = as conversas que não entraram: a marcada para o dono olhar, com o porquê
    ('dono'), e a que ninguém pôs numa categoria ('duvida'). Cada uma vem uma vez só, mesmo que a colheita seja relida: a que já foi respondida não volta → quantas entraram"""
    import atendimento; n = [0]
    def poe_(F):
        n[0] = 0; ja = {(x.get('area'), x.get('lingua'), x['jeito']) for x in F if x.get('jeito') and x.get('fichas')} | {(x.get('area'), x['pergunta']) for x in F}
        def nova(chave, area, pergunta, assunto='', **mais):
            if chave in ja: return
            ja.add(chave); it = poe(F, area, pergunta, 'medio', 3, 'colheita', assunto, tipo='frase')
            if it: it.update(mais); n[0] += 1
        for d in duvidas: nova((d['area'], d['lingua'], d['jeito']), d['area'], 'O jeito "%s" serve a %d situações (%s): %s. Qual é a certa?' % (d['jeito'], len(d['fichas']), d['lingua'], ' · '.join(d['fichas'])[:400]), estado='duvida', jeito=d['jeito'], lingua=d['lingua'], fichas=d['fichas'])
        for x in fora:
            p = 'A situação colhida "%s" (%s, para %s) %s.' % (x.get('situacao') or x.get('assunto'), x.get('lingua'), x.get('para'), 'foi marcada para o dono olhar' if x.get('ao_dono') else 'não tem etiqueta: a que categoria ela pertence?')
            nova((x['area'], p), x['area'], p, x.get('assunto') or '', estado='dono' if x.get('ao_dono') else 'duvida', onde_parou=' '.join(str(x.get('ao_dono') or 'ninguém a pôs numa categoria').split())[:300], colhido=x.get('colhido'), **{c: x.get(c) for c in atendimento.DA_COLHEITA})
        return F if n[0] else None
    if duvidas or fora: muda(poe_)
    return n[0]


def poe_jeito(jeito, certa, quem, area, lingua='pt'):
    """O CLIENTE ENSINA SÓ O JEITO DE PERGUNTAR (dono 24/12): a frase dele, e a ficha que lhe respondeu. Nunca o que responder. quem = um número que diz que é a mesma pessoa, e não quem ela é. QUEM ESCREVE
    BESTEIRA EM QUANTIDADE PARA SOZINHO: com DE_UM_CLIENTE à espera, os outros não entram; e com os últimos DE_UM_CLIENTE recusados pelo professor, os dele já não entram mais → True: está na folha"""
    de = 'cliente:%s' % quem; novo = {'tipo': 'gaveta', 'de': 'cliente', 'jeito': (jeito or '').strip()[:120], 'certa': certa, 'nao': []}; k = _so_letras(novo['jeito'])
    deste = [x for x in le() if x.get('de') == de]; ultimas = sorted(deste, key=lambda x: x.get('quando') or 0)[-DE_UM_CLIENTE:]
    if not k or not certa or sum(x.get('estado') == 'folha' for x in deste) >= DE_UM_CLIENTE or len(ultimas) == DE_UM_CLIENTE and all(x.get('estado') == 'recusada' for x in ultimas): return False
    return _poe_uma(_ja_com_o_novo('jeito-%d' % zlib.crc32(('%s|%s|%s' % (area, lingua, k)).encode()), area, 'Um cliente disse "%s": é "%s"?' % (novo['jeito'], certa), '', 'frase', 3, de, novo, lingua=lingua), ja=lambda x: True)


def poe_resposta(robo, pergunta, resposta, certa, prova):
    """A RESPOSTA QUE O SENHOR ELOGIOU ("bom"): a frase dele, a ficha a que ela pertence, e o que um motor respondeu. O "bom" dele já diz que serve → o nome da linha"""
    i = 'elogio-%d' % zlib.crc32(('%s|%s|%s' % (robo, _so_letras(pergunta), _so_letras(resposta))).encode())
    _poe_uma(_ja_com_o_novo(i, robo, 'O senhor gostou da resposta a "%s"' % pergunta[:120], certa, 'frase', 1, 'elogio', {'tipo': 'gaveta', 'de': 'uso', 'jeito': pergunta, 'certa': certa, 'nao': [], 'resposta': resposta, 'prova': prova, 'lido': 'serve'})); return i


# ── TIRAR O REPETIDO, antes de o professor ler ───────────────────────────────────────────────────────────

def _so_letras(t): return casa.sem_acento(so_palavras(re.sub(r'\{robo\}', ' ', t or '')))      # a mesma frase, com outra vírgula ou sem o acento, é a mesma


def _ja_tem():
    """o que a memória já diz → ({(a língua, um jeito)}, {(a língua, uma resposta)}, {(de quem, uma regra)}, {(a ficha, um jeito dela)})"""
    import fichas, intelecto, cadernos
    A, L = fichas.todas(), cadernos.le('licoes.jsonl'); lingua = {intelecto.chave(a['assunto']): a.get('lingua') for a in A}
    return ({(a.get('lingua'), _so_letras(j)) for a in A for j in a.get('nomes') or []}, {(lingua.get(intelecto.chave(l.get('assunto'))), _so_letras(l['resposta'])) for l in L if l.get('resposta')},
            {(l.get('robo'), _so_letras(l.get('texto'))) for l in L if not l.get('resposta') and l.get('estado') in ('aprovada', 'provada', 'pendente')}, {(intelecto.chave(a['assunto']), _so_letras(j)) for a in A for j in a.get('nomes') or []})


def _so_o_novo(x, ja):
    """desta conversa, os jeitos e as respostas que ninguém disse ainda; daqui em diante, estão ditos"""
    D = {}
    for c, ditos in zip(('jeitos', 'respostas'), ja):
        D[c] = []
        for t in x['novo']['colhido'].get(c) or []:
            k = (x.get('lingua'), _so_letras(t))
            if k[1] and k not in ditos: ditos.add(k); D[c].append(t)
    return D


def limpa():
    """TIRA O REPETIDO → quantas linhas saíram. Repetido é a MESMA frase, com outra vírgula ou outro acento: a que só se parece com outra pode dizer outra coisa ("custa 20" e "custa 25", "nunca ofereça" e
    "ofereça"), e quem diz é o professor. De uma conversa, sai só o que a memória ou outra linha já diz; sobrou pouco, ela não é nova. A regra, ou a dúvida respondida, que a memória ou outra linha já
    tem, sai"""
    import intelecto
    tem = _ja_tem() if esperam(lidas=False) else ((),) * 4; n = [0]
    def sai(x, porque): x['estado'] = 'recusada'; x['onde_parou'] = 'a limpeza da folha: ' + porque; n[0] += 1
    def tira(F):
        n[0] = 0; mexeu = False; jeitos, respostas, regras, das_fichas = map(set, tem)
        for x in esperam(F, lidas=False):
            v = x['novo']; tipo = v.get('tipo')
            if tipo == 'frase':
                C = v['colhido']; D = _so_o_novo(x, (jeitos, respostas))
                if D != {c: C.get(c) for c in D}: x['novo'] = dict(v, colhido=dict(C, **D)); mexeu = True
                if min(map(len, D.values())) < NOVO: sai(x, 'a memória já tem quase tudo isto'); x.pop('novo')
                continue
            if tipo not in ('regra', 'gaveta'): continue
            ja, k = (regras, (x.get('area'), _so_letras(v.get('texto')))) if tipo == 'regra' else (das_fichas, (intelecto.chave(v.get('certa')), _so_letras(v.get('jeito'))))
            if k in ja or tipo == 'regra' and (casa.TODOS, k[1]) in ja: sai(x, 'a memória, ou outra linha, já diz isto')
            else: ja.add(k)
        return F if n[0] or mexeu else None
    muda(tira); return n[0]


# ── O QUE O PROFESSOR LEU ────────────────────────────────────────────────────────────────────

def leu(ids, serve=True, guarda=None):
    """O PROFESSOR LEU estas linhas. Servem: ficam marcadas, e só elas vão à prova; guarda = {o id: o que ele decidiu do LUGAR dela} (o que a bibliotecária precisa de quem
    lê: saber_novo.regra, frase). Não servem: saem da folha; guarda = {o id: o motivo}. A aula o dono aprovou: não some, espera por ele com o motivo, e a corrigida toma o
    lugar dela → quantas marcou"""
    ids = set(ids); guarda = guarda or {}
    def marca(x):
        if serve: x['novo'] = dict(x['novo'], lido='serve', **({'guarda': guarda[x['id']]} if x['id'] in guarda else {})); x['novo'].pop('errou', None); return
        motivo = guarda.get(x['id']); x['onde_parou'] = 'o professor leu: não serve' + (' — %s' % motivo if motivo else '')
        x['estado'] = 'dono' if x['novo'].get('tipo') == 'aula' else 'recusada'
    return _em_cada(lambda F: [x for x in esperam(F) if x.get('id') in ids], marca)[0]


def desle():
    """O DONO CANCELOU: o que o professor leu, e ainda não entrou, volta a esperar a leitura → quantas voltaram"""
    def volta(x): x['novo'] = {k: v for k, v in x['novo'].items() if k not in ('lido', 'guarda')}
    return _em_cada(lambda F: esperam(F, lidas=True), volta)[0]


# ── AS DÚVIDAS DA COLHEITA: o professor as lê junto com a folha ─────────────────────────────────────────────

def duvidas(quantas=CHEIA):
    """os jeitos que servem a várias situações, e esperam que alguém diga qual é a certa; os de menos fichas na frente, que são os mais fáceis"""
    return sorted((x for x in le() if x.get('estado') == 'duvida' and x.get('jeito') and x.get('fichas')), key=lambda x: len(x['fichas']))[:quantas]


def separou(certas, de):
    """O PROFESSOR DISSE QUAL É A CERTA. certas = {o id: o nome da ficha, ou None: a frase serve igual a mais de uma, e não ensina nenhuma}. Com a certa, a dúvida está respondida, e vai à prova
    → quantas"""
    def faz(x):
        certa = certas[x['id']]; x['quando'] = time.time()
        if not certa: x['estado'], x['onde_parou'] = 'recusada', 'serve igual a mais de uma situação: fica fora de todas'; return
        x['estado'], x['onde_parou'] = 'folha', ESPERA; x['novo'] = dict(_a_escolhida(x, certa), de=de, lido='serve')
    return _em_cada(lambda F: [x for x in F if x.get('estado') == 'duvida' and x.get('id') in certas], faz)[0]


def _a_escolhida(x, certa): return {'tipo': 'gaveta', 'jeito': x['jeito'], 'certa': certa, 'nao': [f for f in x['fichas'] if f != certa]}


def sem_categoria():
    """AS CONVERSAS QUE NINGUÉM PÔS NUMA CATEGORIA entram na leitura, com as outras: quem lhes dá a estante são as vizinhas (saber_novo.frase). Só quando o professor já está na sala: são muitas, e sozinhas
    encheriam a folha → quantas"""
    def faz(x): _vira_conversa(x, 'colheita')
    return _em_cada(lambda F: [x for x in F if x.get('estado') == 'duvida' and x.get('colhido')], faz)[0]


def _vira_conversa(x, de, **mais):
    """a situação colhida que esperava uma palavra passa a esperar a escola, como as outras conversas"""
    x['novo'] = dict({'tipo': 'frase', 'de': de, 'colhido': x.pop('colhido')}, **mais); x['estado'], x['onde_parou'], x['quando'] = 'folha', ESPERA, time.time()
    x['situacao'] = x.get('situacao') or (re.search(r'colhida "(.+?)"', x['pergunta']) or [None, x.get('assunto')])[1]; x['em_palavras'] = x.get('em_palavras') or (x.get('assunto') or '').strip()[:120] or None


# ── O QUE ESPERA O SENHOR ───────────────────────────────────────────────────────────────────

def do_dono(fila=None):
    """O QUE SÓ ELE RESOLVE, a mais nova primeiro → [{'id', 'tipo': 'conversa' · 'regra' · 'aula' · 'escolha' · 'pergunta', 'o_que': a pergunta, 'traz': [o que entraria], 'porque': por que espera,
    'escolhas': [as fichas entre as quais ele escolhe]}]"""
    def uma(x):
        v, C = x.get('novo') or {}, x.get('colhido') or {}; tipo = 'conversa' if C else v['tipo'] if v.get('tipo') in ('regra', 'aula') else 'escolha' if x.get('jeito') and x.get('fichas') else 'pergunta'
        traz = ['Ele diz: %s' % ' | '.join((C.get('jeitos') or [])[:4]), 'Ela responde: %s' % ' | '.join((C.get('respostas') or [])[:4])] if C else [v.get('texto')] if tipo == 'regra' else ['"%s" → %s' % (e.get('caso'), e.get('disse')) for e in (v.get('errou') or [])[:6]] if tipo == 'aula' else []
        return {'id': x['id'], 'tipo': tipo, 'o_que': x.get('pergunta'), 'traz': [t for t in traz if t], 'porque': x.get('onde_parou') or '', 'escolhas': list(x['fichas']) if tipo == 'escolha' else []}
    return [uma(x) for x in sorted((x for x in (le() if fila is None else fila) if x.get('estado') == 'dono'), key=lambda x: x.get('quando') or 0, reverse=True)]


def o_dono_disse(id_, sim, certa=None):
    """A PALAVRA DELE. Sim: a linha volta a andar, e o sim dele vale pela leitura do professor; nada entra sem prova, e ela faz a dela como todas (a que não trazia nada volta à fila do Estuda). certa = a ficha
    que ele escolheu. Não: sai, e fica guardada → True; False: já não o espera"""
    def faz(x):
        x['quando'], x['tentativas'] = time.time(), 0
        if not sim: x['estado'], x['onde_parou'] = 'recusada', 'o dono disse que não'; return
        if x.get('colhido'): _vira_conversa(x, 'dono', lido='serve'); return
        v = _a_escolhida(x, certa) if certa and x.get('jeito') and x.get('fichas') else {k: y for k, y in (x.get('novo') or {}).items() if k not in ('errou', 'voltou')}
        if not v: x['estado'], x['onde_parou'] = 'fila', 'o dono mandou continuar procurando'; return
        if v['tipo'] == 'regra': v['guarda'] = dict(v.get('guarda') or {}, do_dono=True)
        x['novo'] = dict(v, de='dono', lido='serve'); x['estado'], x['onde_parou'] = 'folha', ESPERA
    return bool(_em_cada(lambda F: [x for x in F if x.get('estado') == 'dono' and x.get('id') == id_], faz)[0])


# ── O DONO LIMPA ─────────────────────────────────────────────────────────────────────────

def tira_da_fila(porque, sai=lambda x: x.get('estado') == 'fila'):
    """sai = quais saem (sem dizer: o que esperava o Estuda). Saem como 'recusada', com o porquê, e a linha fica guardada: é por ela que o mesmo caso não volta a entrar. Antes,
    a folha inteira é copiada ao lado (backup-estudo-<a hora>.jsonl) → {'antes': {estado: quantos}, 'depois', 'tirados', 'copia'}"""
    conta = lambda F: dict(collections.Counter(x.get('estado') for x in F))
    F = le(); antes = conta(F); copia = os.path.join(os.path.dirname(arquivo()), 'backup-estudo-%s.jsonl' % time.strftime('%Y-%m-%d-%H%M%S'))
    open(copia, 'w', encoding='utf-8').writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in F)
    n, ficou = _em_cada(lambda F: [x for x in F if sai(x)], lambda x: x.update(estado='recusada', onde_parou=porque)) if any(map(sai, F)) else (0, F)
    return {'antes': antes, 'depois': conta(ficou), 'tirados': n, 'copia': copia}


def aula_sem_materia(x):
    """◇ é uma aula de uma matéria que saiu da escola? Não tem para onde entrar"""
    n = x.get('novo') or {}
    return x.get('estado') == 'folha' and n.get('tipo') == 'aula' and not any(os.path.isdir(casa.escola(e, 'base', str(n.get('materia')))) for e in ('intelecto', 'voz'))
