import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A BIBLIOTECÁRIA DA STELLA (dono 19/12: "a bibliotecária da Stella vai ser a melhoria da bibliotecária atual e do Intelecto menor: ela
# organiza a biblioteca, sabe onde fica cada coisa, e traz para o Intelecto maior" · "a mesma que organiza é a mesma que traz, é o mais
# lógico"). UMA peça, da MEMÓRIA, num arquivo só — o que até 19/12 morava em três lugares que não se falavam:
#   · o "Intelecto menor" (cerebro/intelecto/modelo.py, a parte 1: o leitor treinado, ligar, a nota de cada ficha, proximas);
#   · o "catálogo" (escola/treina.py: gavetas · todas_gavetas · grava_gavetas · refaz_gavetas — misturado com o treino);
#   · a memória lida ficha a ficha (escola/medir.da_memoria) e o ENDEREÇO de cada ficha (categoria › grupo), que o catálogo recebia e jogava fora.
# O QUE ELA FAZ, COM O MESMO SABER:
#   1 · LÊ A BIBLIOTECA — da_memoria(): cada ficha com os jeitos de dizer, as respostas que valem e a estante dela.
#   2 · ORGANIZA O ÍNDICE — todas_gavetas / refaz_gavetas: de cada ficha, a impressão do sentido (o centro dos jeitos + o contexto) E a
#       estante onde ela mora; refeito sozinho quando a memória muda (cerebro/ciclo.py, o motivo "catálogo"), relendo só a ficha que mudou.
#   3 · TRAZ — proximas(): as fichas que a biblioteca tem mais perto da frase, na hora (0,02–0,07 s, no processador), para a mesa do Intelecto
#       maior (memoria/aprende.mesa). Ela não decide nada: quem lê e escolhe é ele. E sabe(): o SABER que a ficha escolhida aponta (uma
#       consulta da Fonte — as gírias da casa), para ele MONTAR a fala com as palavras que a memória tem (19/12).
# O LEITOR dela é a base aberta multilingual-e5 treinada na ESCOLA (escola/treina.py: é lá que ela aprende a ler melhor, com os jeitos que a
# conversa ensina). A versão que vale mora no cérebro do PC — casa.pc_cerebro('intelecto'): a pasta é a mesma de antes (é um endereço no PC do
# dono; mudar de pasta lá não é coisa de código). Sem ela (a nuvem por enquanto, o PC sem o torch), quem acha a ficha são as palavras
# (memoria/aprende._achados) — a reserva.
#   4 · GUARDA O SABER NOVO — guarda_regra / guarda_frase: quando a folha passa na escola e entra na memória (memoria/estudo.entra), é ela
#       que diz ONDE e COMO, pelas 4 regras do dono. Ela não lê nem reescreve: o que pede leitura (a mesma ideia com um detalhe · uma regra
#       que corrige outra) é decidido pelo PROFESSOR ao ler a folha (estudo.leu, 'guarda'); sem a decisão dele, volta para ele. Nenhum motor
#       junta sozinho, e o que é do dono ou de livro nunca é trocado por aqui.
#   5 · ARRUMA, FORA DA CONVERSA — arruma(): dá estante à ficha que nasce do uso (pelas vizinhas dela no índice; depois de refazer o índice,
#       cerebro/ciclo._catalogo) · estantes(): mostra as estantes grandes demais, as de uma ficha só e o que ficou sem lugar (só mostra: mexer
#       em estante é com o dono vendo antes).
# O QUE AINDA FALTA DELA (o esboço: work/esbocos/bibliotecaria/ESBOCO.md · o desenho: memoria/fluxograma.png): trazer por DETALHE do pedido
# (vem junto com a melhoria do Intelecto maior e do juiz — dono 19/12).
# SOBRA CONHECIDA (não mexida em 19/12): a RÉGUA DA DÚVIDA (regua.json), do tempo em que este leitor escolhia a ficha sozinho — ninguém a usa
# na conversa, mas ligado() ainda a exige e a escola ainda a mede (treina.duvida); sai num passo próprio, com a escola.
import os, re, json, glob, zlib, random, functools, importlib.util
sys.path.insert(0, casa.cerebro()); from intelecto.porta import lingua   # a língua da frase: do Intelecto (a porta de ler), um lugar só


# ── 1) ELA LÊ A BIBLIOTECA ──────────────────────────────────────────────────────────────────────────────────────────────────────────
def da_memoria(lingua=None):
    """A MEMÓRIA COMO A ESCOLA A LÊ, um lugar só (dono 18/12: "a colheita é só nossa folha para alimentar em grande quantidade a memória, os
    testes deviam ser da própria memória" — o índice dela é feito daqui desde 17/12, e a escola lê por aqui: escola/medir.situacoes): cada ficha da
    memória → uma linha no formato das situações da escola {ficha (a chave da memória), oficio, para, lingua, categoria, grupo, situacao,
    assunto (em palavras), dito (o nome em palavras), jeitos, respostas (as que valem), da_escola (é gaveta da escola: aprende.na_escola)}.
    lingua = só as fichas desta língua e as sem língua (as que o dono ensinou); None = todas."""
    sys.path.insert(0, casa.memoria()); import aprende
    R = {}
    for l in aprende._le('licoes.jsonl'):
        if l.get('resposta') and l.get('assunto') and l.get('estado') in ('aprovada', 'provada', 'colhida'): R.setdefault(aprende._chave(l['assunto']), []).append(l['resposta'])
    S = []
    for f in aprende.fichas():
        if lingua and f.get('lingua') not in (None, lingua): continue
        dito = str(f.get('situacao') or f['assunto']).replace('-', ' ')
        S.append({'ficha': f['assunto'], 'oficio': f.get('oficio') or casa.TODOS, 'para': f.get('para') or '', 'lingua': f.get('lingua'), 'categoria': f.get('categoria'), 'grupo': f.get('grupo'),
                  'situacao': f.get('situacao'), 'assunto': f.get('em_palavras') or dito, 'dito': dito, 'jeitos': [n for n in f.get('nomes') or [] if n.strip()],
                  'respostas': R.get(aprende._chave(f['assunto']), []), 'da_escola': aprende.na_escola(f)})
    return S


def _fichas(lingua):
    """AS FICHAS DA MEMÓRIA COMO GAVETAS (dono 17/12 14:03–14:06: o catálogo é feito "da própria memória" — até aqui as gavetas do cérebro
    eram uma cópia da colheita de 14/12 e o livro novo ficava invisível) → tr {o assunto da ficha (a chave da memória): (registro, os jeitos
    de dizer)} das fichas desta língua e das sem língua (as que o dono ensinou). O registro traz o que gavetas() e contexto() leem."""
    return {x['ficha']: ({'oficio': x['oficio'], 'para': x['para'], 'situacao': x['dito'], 'respostas': x['respostas'][:2], 'categoria': x.get('categoria') or '', 'grupo': x.get('grupo') or ''}, x['jeitos'] or [x['dito']]) for x in da_memoria(lingua)}


# ── 2) O LEITOR DELA (o que mede o sentido de uma frase) ─────────────────────────────────────────────────────────────────────────────
PESO_CENTRO = 0.7   # a nota de uma ficha (gaveta) = 0,7 · o centro das frases dela + 0,3 · o contexto dela (o melhor jeito do teste de 12/12)


def cl(t): return 'query: ' + (t or '').replace('{robo}', '').strip(' ,')   # como a base e5 lê uma frase (o treino e a leitura iguais)


def notas(V, q, robo, quem):
    """A NOTA DE CADA GAVETA para uma frase lida (q), num lugar só (a conversa, o exame e a régua da escola): 0,7 · o centro + 0,3 · o
    contexto; só as gavetas DE QUEM vai responder (o ofício dele e o de todos) e PARA QUEM fala (casa.ve: cada um só recebe o que foi
    escrito para ele ou para todos; '' = sem dizer = do dono)."""
    import numpy as np
    s = PESO_CENTRO * (V['centro'] @ q) + (1 - PESO_CENTRO) * (V['contexto'] @ q)
    if robo != casa.TODOS: s = np.where(np.isin(V['oficio'], casa.donos(robo)), s, -9)   # de quem responde (ou da mesa inteira: casa.donos) e de todos
    s = np.where(np.isin(V['para'], [p for p in casa.ve(quem) if p is not None]), s, -9)
    return s


def carrega(pasta=None, dispositivo=None):
    """o leitor dela no cérebro (a meia) → (a pasta, o modelo). dispositivo None = a placa se houver (a escola); 'cpu' = o processador (a
    conversa). No processador, em precisão cheia (a meia no processador não lê)."""
    from sentence_transformers import SentenceTransformer
    pasta = pasta or os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto')
    if not dispositivo:
        try: import torch; dispositivo = 'cuda' if torch.cuda.is_available() else 'cpu'
        except Exception: dispositivo = 'cpu'
    m = SentenceTransformer(pasta, device=dispositivo)
    if os.path.isfile(os.path.join(pasta, CAMADAS)):   # o que ele aprendeu nas camadas novas (cresce, abaixo) volta junto
        import torch; cresce(m).load_state_dict(torch.load(os.path.join(pasta, CAMADAS), map_location=dispositivo), strict=False); m.to(dispositivo)   # strict=False: o arquivo só tem as camadas novas
    if dispositivo == 'cpu': m.float()
    return pasta, m


CAMADAS, LARGURA = 'camadas.pt', 256   # o arquivo das camadas novas, ao lado do modelo · a largura de cada uma


def cresce(modelo, largura=LARGURA):
    """O INTELECTO CRESCE POR DENTRO (dono 14/12 23:09, o jeito 2): uma camada nova ao lado de cada uma das 12 do Intelecto. O que ele já sabe
    fica PARADO (não esquece: o teste de 14/12 23:3x — a prova de sempre caiu só 0,2 a 1,2 ponto); só as camadas novas aprendem. Elas nascem
    caladas (a saída zero: no começo o Intelecto é exatamente o de antes). Já crescido (as camadas voltaram com o carrega): são as mesmas, que
    continuam aprendendo — nunca camada sobre camada. → as camadas novas (num ModuleList)"""
    import torch
    nn, F = torch.nn, torch.nn.functional
    class Camada(nn.Module):
        def __init__(s, saida):
            super().__init__(); s.saida = saida; d = saida.dense.out_features
            s.desce, s.sobe = nn.Linear(d, largura), nn.Linear(largura, d); nn.init.zeros_(s.sobe.weight); nn.init.zeros_(s.sobe.bias)
        def forward(s, h, entrada):
            h = s.saida.dropout(s.saida.dense(h)); return s.saida.LayerNorm(h + s.sobe(F.gelu(s.desce(h))) + entrada)
    for p_ in modelo.parameters(): p_.requires_grad = False
    camadas = nn.ModuleList()
    for c in modelo[0].auto_model.encoder.layer:
        if not hasattr(c.output, 'sobe'): c.output = Camada(c.output).to(next(c.output.parameters()).device)
        camadas.append(c.output)
    for c in camadas:   # só as camadas novas aprendem (a saída antiga de cada camada continua parada)
        for p_ in (*c.desce.parameters(), *c.sobe.parameters()): p_.requires_grad = True
    return camadas


def grava_leitor(modelo, pasta):
    """grava o LEITOR dela numa pasta (até 19/12 chamava-se guarda — hoje "guardar" é o saber novo, abaixo): o modelo como sempre foi (quem o abre sem as camadas lê o de antes) + as camadas novas à parte
    (CAMADAS) — o carrega junta os dois. Sem camadas: só o modelo."""
    import torch
    L = [c for c in modelo[0].auto_model.encoder.layer if hasattr(c.output, 'sobe')]
    novas = torch.nn.ModuleList(c.output for c in L)
    for c in L: c.output = c.output.saida   # o modelo volta ao desenho de origem só para ser gravado
    try: modelo.save(pasta)
    finally:
        for c, n in zip(L, novas): c.output = n
    if L: torch.save({k: v for k, v in novas.state_dict().items() if not k.split('.')[1] == 'saida'}, os.path.join(pasta, CAMADAS))


# ── 3) ELA ORGANIZA O ÍNDICE (o sentido de cada ficha + a estante dela) ─────────────────────────────────────────────────────────────
def contexto(x):
    """o que explica a gaveta: a descrição + as respostas (o que a frase pede)"""
    return cl('%s. %s' % (x.get('assunto') or x['situacao'].replace('-', ' '), ' '.join(x['respostas'][:2])))


def sentido(modelo, T):   # o sentido de cada texto, como o leitor dela o lê (a escola mede e ensina por aqui)
    return modelo.encode(T, batch_size=64, normalize_embeddings=True, show_progress_bar=False)


def gavetas(modelo, tr):
    """AS GAVETAS LIDAS PELO INTELECTO, num lugar só (o exame mede com elas; a entrega as grava no cérebro — 14/12, a parte C1: antes a conta
    morava só dentro do exame e a entrega não gravava as gavetas) → {'nomes', 'oficio', 'para', 'centro', 'contexto'}: de cada gaveta, o centro
    das frases do treino e o contexto (a descrição + as respostas), já normalizados."""
    import numpy as np
    nomes = list(tr); ix = {g: i for i, g in enumerate(nomes)}; F, dono = [], []
    for g in nomes:
        for j in tr[g][1]: F.append(cl(j)); dono.append(ix[g])
    eF = sentido(modelo, F); cen = np.zeros((len(nomes), eF.shape[1]), dtype=np.float32); np.add.at(cen, np.array(dono), eF)
    cen /= np.linalg.norm(cen, axis=1, keepdims=True) + 1e-9
    return {'nomes': np.array(nomes), 'oficio': np.array([tr[g][0]['oficio'] for g in nomes]),
            'para': np.array([tr[g][0].get('para') or '' for g in nomes]),   # PARA QUEM (14/12): como veio da colheita ('' = sem: é do dono — casa.ve)
            'centro': cen, 'contexto': sentido(modelo, [contexto(tr[g][0]) for g in nomes])}


def todas_gavetas(modelo, antes=None):
    """O ÍNDICE DA BIBLIOTECA, lido pelo leitor dela → {língua: gavetas}, cada uma com a 'marca' do que foi lido (os jeitos e o contexto) e a
    estante de cada ficha. antes = o índice que já existe, lido pelo MESMO leitor: só a ficha nova ou mudada é lida de novo (a memória muda a cada conversa;
    o resto é copiado). Sem ele (o intelecto novo, a entrega): tudo."""
    import numpy as np
    sys.path.insert(0, casa.memoria()); import aprende
    G = {}
    for lg in sorted(aprende.LINGUAS):
        tr = _fichas(lg); nomes = list(tr); mk = np.array([zlib.crc32(json.dumps([tr[g][1], contexto(tr[g][0])], ensure_ascii=False).encode()) for g in nomes], dtype=np.int64)
        V = (antes or {}).get(lg); V = V if V is not None and 'marca' in V else None
        pos = {str(n): i for i, n in enumerate(V['nomes'])} if V else {}
        muda = [g for g, k in zip(nomes, mk) if g not in pos or int(V['marca'][pos[g]]) != int(k)]
        N = gavetas(modelo, {g: tr[g] for g in muda}) if muda else None; novo = {g: i for i, g in enumerate(muda)}
        lin = lambda campo: np.stack([np.asarray(N[campo][novo[g]] if g in novo else V[campo][pos[g]], dtype=np.float32) for g in nomes]) if nomes else np.zeros((0, 1), dtype=np.float32)
        G[lg] = {'nomes': np.array(nomes), 'oficio': np.array([tr[g][0]['oficio'] for g in nomes]), 'para': np.array([tr[g][0]['para'] for g in nomes]),
                 'categoria': np.array([tr[g][0]['categoria'] for g in nomes]), 'grupo': np.array([tr[g][0]['grupo'] for g in nomes]),   # A ESTANTE de cada ficha, no MESMO índice (19/12: antes o catálogo recebia o endereço e não guardava)
                 'centro': lin('centro'), 'contexto': lin('contexto'), 'marca': mk, 'mudaram': len(muda)}
    return G


def grava_gavetas(pasta, G):
    """grava gavetas-<língua>.npz (em meia) na pasta dela no cérebro; cada arquivo troca o anterior de uma vez (quem lê nunca pega um pela metade)."""
    import numpy as np
    for lg, V in G.items():
        f = os.path.join(pasta, 'gavetas-%s.npz' % lg); t = f + '.novo.npz'
        np.savez(t, nomes=V['nomes'], oficio=V['oficio'], para=V['para'], categoria=V['categoria'], grupo=V['grupo'], marca=V['marca'],
                 centro=V['centro'].astype(np.float16), contexto=np.asarray(V['contexto']).astype(np.float16))
        os.replace(t, f)


def refaz_gavetas(pasta=None, log=print, ligado=None):
    """REFAZ O ÍNDICE dela no cérebro, sem treinar: a MEMÓRIA mudou (uma ficha nova, um jeito novo, uma estante nova) e o leitor é o mesmo — só
    o que mudou é lido de novo; o que não mudou nada, nada grava. ligado = a bibliotecária já ligada na conversa (ligado(): o ciclo do
    cérebro usa o mesmo, sem carregar outro). → {língua: (quantas gavetas, quantas lidas de novo)}"""
    import numpy as np
    pasta = pasta or os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto')
    antes = {}
    for f in glob.glob(os.path.join(pasta, 'gavetas-*.npz')):
        with np.load(f) as z: antes[os.path.basename(f)[len('gavetas-'):-len('.npz')]] = {k: z[k] for k in z.files}   # fechado: o arquivo aberto não deixa trocar (Windows)
    m = ligado['m'] if ligado else carrega(pasta)[1]
    G = todas_gavetas(m, antes); R = {lg: (len(V['nomes']), V['mudaram']) for lg, V in G.items()}
    if any(V['mudaram'] or len(V['nomes']) != len((antes.get(lg) or {}).get('nomes', ())) or list(V['grupo']) != [str(g) for g in (antes.get(lg) or {}).get('grupo', ())] for lg, V in G.items()): grava_gavetas(pasta, G)   # (o índice de antes de 19/12 não tinha a estante: é gravado de novo uma vez, sem reler nada)
    log('o índice da bibliotecária em %s (fichas, lidas de novo): %s' % (pasta, R)); return R


# ── 4) ELA TRAZ (na conversa, na hora) ──────────────────────────────────────────────────────────────────────────────────────────────
_VIVO = globals().get('_VIVO') or {}   # ela ligada na conversa (a ponte recarrega o código: o leitor dela fica na memória)


def _marca(pasta):
    """o que diz se ela mudou no cérebro — (o leitor, o índice: as gavetas e a régua) — e se o torch está instalado"""
    try: A = sorted((f, os.path.getmtime(os.path.join(pasta, f))) for f in os.listdir(pasta) if f.endswith(('.safetensors', '.npz', '.json', '.pt')))
    except OSError: A = []
    cat = lambda f: f.endswith('.npz') or f == 'regua.json'
    return tuple(x for x in A if not cat(x[0])), tuple(x for x in A if cat(x[0])), importlib.util.find_spec('sentence_transformers') is not None


def ligado():
    """A BIBLIOTECÁRIA LIGADA: o leitor rápido dela (no processador) e o ÍNDICE da biblioteca (as gavetas: a impressão do sentido de cada
    ficha e a estante onde ela mora — todas_gavetas, refeitas quando a memória muda). Na CONVERSA ela põe na mesa do Intelecto maior o que a
    biblioteca tem (proximas, abaixo); quem lê e escolhe é ele. A escola a usa para comparar. → {'m', 'gavetas': {língua: V}, 'regua'} (liga
    uma vez; o índice mudou = só ele é relido) ou None (sem ela nesta máquina, sem a régua medida, sem o torch)."""
    pasta = os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto'); mk = _marca(pasta)
    if _VIVO.get('marca') == mk: return _VIVO.get('intelecto')
    m = (_VIVO.get('intelecto') or {}).get('m') if (_VIVO.get('marca') or ())[:1] == mk[:1] else None   # o mesmo modelo: fica na memória
    _VIVO.clear(); _VIVO['marca'] = mk
    if not (mk[2] and os.path.isfile(os.path.join(pasta, 'regua.json'))): return None
    try:
        import numpy as np
        regua = json.load(open(os.path.join(pasta, 'regua.json'), encoding='utf-8')); G = {}
        if m is None: _, m = carrega(pasta, 'cpu')
        for lg in regua:
            with np.load(os.path.join(pasta, 'gavetas-%s.npz' % lg)) as z: G[lg] = {k: z[k].astype(np.float32) if z[k].dtype.kind == 'f' else z[k] for k in z.files}   # fechado: quem refaz o catálogo precisa trocar o arquivo
        _VIVO['intelecto'] = {'m': m, 'gavetas': G, 'regua': regua}
    except Exception as e: _VIVO['erro'] = '%s: %s' % (type(e).__name__, e); return None
    return _VIVO['intelecto']


@functools.lru_cache(maxsize=256)
def _proximas(frase, robo, quem, n, marca, assunto=None):
    import numpy as np, time
    L = _VIVO['intelecto']; V = L['gavetas'].get(lingua(frase) or 'pt'); t = time.time()
    if V is None: return (), 0.0
    E = L['m'].encode([cl(frase)] + ([cl(assunto)] if assunto else []), normalize_embeddings=True, show_progress_bar=False)
    s = notas(V, E[0], robo, quem)
    if assunto: s = np.maximum(s, notas(V, E[1], robo, quem))   # a ficha perto da FRASE ou do ASSUNTO da conversa — uma lista só, a mais perto primeiro
    return tuple(str(V['nomes'][i]) for i in np.argsort(-s)[:n] if s[i] > -9), time.time() - t


def proximas(frase, robo, quem, n=14):
    """ELA TRAZ (o catálogo da memória — dono 17/12 13:48–14:06: "uma biblioteca organizada, de fácil acesso e que é fácil de se guiar"): a frase é
    comparada PELO SENTIDO com todas as fichas de quem vai responder e para quem fala, na língua dela, de uma vez e sem leitura → os nomes das
    n fichas mais próximas (o assunto de cada uma: a chave da memória), a mais perto primeiro. None = sem ela nesta máquina (a nuvem, o PC sem o torch)."""
    if not ligado(): _VIVO['ultima'] = 'sem a bibliotecária' + (' (%s)' % _VIVO['erro'] if _VIVO.get('erro') else '') + ' · '; return None
    # O INTELECTO DIZ À BIBLIOTECÁRIA O FIO (dono 21/12 21:08 "o intelecto fala para a bibliotecária o fio da conversa"): o assunto que ELE
    # leu na fala anterior (guardado no caso: aprende.caso) vai junto — "Tenta de novo" depois de uma foto traz as fichas de repetir E a da foto
    a_ = None
    try:
        sys.path.insert(0, casa.memoria()); import conversa
        U = max(((x.get('em') or '', (x.get('caso') or {}).get('assunto')) for r in _cadernos(robo)
                 for x in conversa._todas(r)[-2:] if (x.get('caso') or {}).get('assunto')), default=None)
        a_ = U[1][0] if U else None
    except Exception: a_ = None
    N, seg = _proximas(frase or '', robo, quem, n, _VIVO.get('marca'), a_)
    _VIVO['ultima'] = 'a bibliotecária trouxe %d em %.2f s%s · ' % (len(N), seg, ' (pela frase e pelo assunto "%s")' % a_[:50] if a_ else '')
    return list(N)


VIDA, DA_VIDA = 'minha_vida', ('gostos e vida pessoal', 'trabalho e descanso')   # a ferramenta que conta o que a Stella viveu, e os grupos da estante "sobre o robô" em que é dela que se fala


def _cadernos(robo):
    """de quem são os cadernos de conversa que quem responde (robo: um nome, ou a mesa inteira) pode abrir: os de quem já conversou, menos o de quem é só do dono
    (casa.SO_DO_DONO: a Elia) — esse, só ela mesma: o que ele lhe conta não vai a outro robô"""
    import conversa
    return [r for r in casa.oficios() if r != casa.TODOS and (r not in casa.SO_DO_DONO or r in casa.donos(robo)) and os.path.exists(conversa._arq(r))]


def sabe(frase, f, robo, nome=None):
    """O QUE A MEMÓRIA SABE ALÉM DAS RESPOSTAS DA FICHA (dono 19/12: "por que você não pega algo que tá na própria memória?"): a ficha diz
    qual SABER a completa (aprende.resolve_de: a consulta da Fonte que ela aponta — hoje as gírias; amanhã o prazo, o frete) e ela o leva à
    mesa do Intelecto maior, feito na hora com a frase do dono (a mesma resposta viva de sempre: ferramentas.viva). Só o que se CONSULTA: a
    ferramenta que FAZ (tocar, conferir) e a que é da sessão não são saber de mesa. nome = a ferramenta que o INTELECTO MAIOR determinou ao
    ler a ficha do robô (dono 19/12: "quem determina qual ferramenta usar é o intelecto maior"); sem ele, a que a ficha da situação aponta.
    → [(o nome do saber, [as peças])] ou []."""
    if robo in casa.SO_DO_DONO: return []   # quem é só do dono não usa as ferramentas da loja: a fonte da Elia é a Bíblia (para_montar)
    sys.path[:0] = [casa.memoria(), casa.cerebro()]; import aprende; from fonte import ferramentas
    nome = str(nome).strip().lower() if nome else aprende.resolve_de(f)[1]
    if not nome and robo == casa.STELLA and f.get('grupo') in DA_VIDA: nome = VIDA   # o que ela gosta, faz no descanso, quer: está no caderno dela (dono 24/12 13:09: "eu vi que você costuma desenhar, não?" — e ela: "folga é para quem cansa")
    if not nome or nome in ferramentas.FAZEM or ferramentas.da_sessao(nome): return []
    t = ferramentas.viva(nome, robo, frase)
    return [(nome, [p.strip() for p in t.split(' | ') if p.strip()])] if t else []


FORA, DA_LOJA = 'fora do limite', re.compile(r'\b(?:lojas?|tiendas?|estoque|stock|client[ea]s?|[óo]culos|lentes|lafouch|vendas?|ventas?|pedidos?)\b', re.I)   # a estante do que os robôs da loja não comentam (a fé é uma delas, e com a Elia é o assunto), e as falas que são da loja
DELICADOS, PERIGO = ('momentos delicados', 'sentimento'), 'perigo, violência e vício'   # as estantes em que ele conta o que sente: ali a Elia larga a aula e ouve · e o grupo em que é com gente, agora


def para_montar(frase, f, R, robo, aula=None, quem='dono'):
    """O QUE VAI À MESA DA MONTAGEM (maior.monta), um lugar só. f = a ficha que o Intelecto leu na frase (None = nenhuma) · R = as respostas dela · aula = a da Elia
    aberta na tela dele → (a situação, as falas, o saber, a fala que responde sozinha se ninguém montar, ou ''), ou None: não há o que montar, sobe.
      · O QUE ELE PEDE ESTÁ NO FIO (o dono, a qualquer robô: "me explica", "repete", "não foi isso que eu perguntei"; a ficha o diz: aprende.resolve_de, 'fio'; dono 25/12 21:56: "todos os robôs deviam
        entender isso, é literalmente o fio da conversa que JÁ EXISTE"): as frases prontas só prometem ("vou explicar", "qual era a pergunta?") e não saem. Sobe, com o fio, e quem pensa o faz; a Elia
        olha antes na fonte dela;
      · perguntam da vida da STELLA: as falas são o que ela viveu, e não as frases feitas para os robôs ("folga é para quem cansa");
      · a ELIA tem fonte própria — a Bíblia e a aula do dono (cerebro/fonte/biblia.pecas): quando é isso que ele pede, as falas são as que a fonte trouxe;
        numa conversa, as da ficha, e a pergunta da aula que ficou no ar volta com elas. Quando ele conta o que SENTE (DELICADOS), a aula sai da mesa: ela ouve,
        com as palavras da casa (o versículo, ou a oração, é outro pedido, com a ficha dele); no PERIGO, também: é com gente, agora."""
    sit = f and (f.get('situacao') or f['assunto'])
    sys.path[:0] = [casa.memoria(), casa.cerebro()]; import aprende; por, fonte = aprende.resolve_de(f) if f else (None, None)
    if robo not in casa.SO_DO_DONO:
        if por == 'fio' and quem == 'dono': return None
        mais = sabe(frase, f, robo) if f else []
        return (sit, mais[0][1], [], '') if mais and mais[0][0] == VIDA else (sit, R, mais, '')
    if f and f.get('grupo') == PERIGO: return sit, R, [], ''
    import intelecto; from fonte import biblia
    if f and f.get('categoria') in DELICADOS: return sit, R, [], ''
    dela = f and f.get('oficio') == robo; da_fonte = fonte == 'biblia'   # a ficha é dela e diz quem responde: o que está escrito (não achou, sobe), ou quem pensa
    if dela and por == 'sessao': return None
    m = biblia.pecas(frase, fio(robo), aula, f, intelecto.anotou(frase), intelecto.entendeu(frase))
    if m and m.falas: return m.situacao, m.falas, m.saber, m.falas[0] if m.certa else ''
    if not dela:   # a ficha é de todos os robôs
        if m is None or por == 'fio' or f and f.get('categoria') == FORA: return None   # ele falou do que está escrito e a fonte não tem, ou de fé: as falas prontas de todos não sabem disso
        R = [r for r in R if not DA_LOJA.search(r)]   # e as que falam da loja não são dela
    X = [r for r in R if biblia.MARCA.search(r)] if dela else []   # a ficha dela que já traz o versículo é uma dúvida respondida por escrito: sai como está, e não a que ela acabou de dizer
    if X: x = random.choice([r for r in X if not any(q == 'robô' and biblia.marcados(r) == biblia.marcados(t) for q, t in fio(robo))] or X); return sit, X, [], x + (biblia.continua(aula) if biblia.pergunta_no_ar(aula) else '')
    if R and not da_fonte: return sit, [r + biblia.continua(aula) for r in R] if biblia.pergunta_no_ar(aula) and not dela else R, m.saber if m else [], ''   # (as dela já sabem da aula: em "hoje não" a pergunta não se repete)
    return (m.saber[0][0], m.saber[0][1], m.saber[1:], '') if m and m.saber else None


FIO = 8          # quantas falas da conversa vão à mesa (quatro idas e voltas) — só para a leitura não pesar; o resto está nos planos
FIO_LETRAS = 5000   # e quanto elas somam: da mais nova para trás, cada uma INTEIRA (dono 21/12 22:25) enquanto couber; a mais velha que não cabe vai pelo começo, como antes (o pedido que sobe à cabeça leva o mesmo fio e tem 8.000)


def fio(robo, frase=None, aula=None):
    """O FIO DA CONVERSA É A CONVERSA (dono 21/12 18:24–18:25: "NÃO é difícil o conceito do fio da conversa" · "Então tire esse corte"): as
    falas da conversa — a mesa inteira, não só as deste robô —, na ordem em que foram ditas, cada uma com QUEM disse, as FIO mais novas. Sem
    corte pelo assunto: o que se elaborou fica nos planos, e o assunto acaba quando o plano é implementado (_plano_do_assunto, na frente).
    A conversa é uma só: os cadernos de quem já conversou (conversa._todas) são lidos juntos, pela hora; nada muda de lugar nem é copiado.
    A fala que chega agora ainda não está guardada (a conversa a lembra depois de responder). frase = a fala de agora já lida pelo Intelecto:
    só para achar o plano aberto do assunto dela. aula = a da Elia, aberta na tela dele: vai na frente, com a pergunta de hoje, para a resposta dele ser lida como
    resposta. Ela só traz; quem lê é o Intelecto (maior.a_conversa).
    → (('o plano', o cartão)? | ('a aula de hoje', …)?, (quem, o texto), …) ou () — quem = QUEM FALOU DE VERDADE: 'dono' ou 'cliente' (a pessoa: o que a porta disse
    daquela fala e o caso guardou — aprende.caso, quem=; fala sem caso: 'cliente', ninguém vira dono por esquecimento) · 'robô' (quem vai
    responder: `robo`) · o NOME de outro da mesa ('Stella', 'Argus')."""
    try:
        a_ = None
        if frase is not None:
            sys.path.insert(0, casa.cerebro()); import intelecto
            a_ = intelecto.assunto(frase)
        plano = _plano_do_assunto(a_[0]) if a_ and robo not in casa.SO_DO_DONO else ()   # O CARTÃO DO PLANO VEM PRIMEIRO (o ponto 2, item 4)
        if aula and aula.get('pergunta'): plano = (('a aula de hoje', '%s, "%s". A pergunta que a %s faz a ele: "%s"%s' % (aula['trecho'], aula['titulo'], robo.capitalize(), aula['pergunta'], ' (ele já respondeu)' if aula.get('respondida') else '')),)
        sys.path.insert(0, casa.memoria()); import conversa
        L = []
        for r in _cadernos(robo):   # só quem já conversou tem caderno
            C = conversa._todas(r)[-4 * FIO:]
            quem_ = {(x.get('em'), x.get('lugar')): (x.get('caso') or {}).get('quem') for x in C if x.get('de') == r}   # quem a pessoa era: o caso da resposta, do mesmo momento
            for x in C:
                if (x.get('texto') or '').strip(): L.append((str(x.get('em')), 0 if x.get('de') == 'dono' else 1, ('dono' if quem_.get((x.get('em'), x.get('lugar'))) == 'dono' else 'cliente') if x.get('de') == 'dono' else 'robô' if r == robo else r.capitalize(),
                                                             ' '.join(x['texto'].split())[:casa.BALAO]))
        T_, soma = [], 0
        for _, _, q, tx in reversed(sorted(set(L))[-FIO:]):   # no mesmo momento, a fala do dono antes das respostas — e UMA vez só
            tx = tx if soma + len(tx) <= FIO_LETRAS else tx[:200]; soma += len(tx); T_.append((q, tx))
        return plano + tuple(reversed(T_))
    except Exception: return ()


def _plano_do_assunto(assunto):
    """O CARTÃO DO PLANO NO FIO (o ponto 2, itens 3 e 4 — aprovado pelo dono 21/12 17:48, work/esbocos/planos-fio): o plano ABERTO cujo
    assunto é o da fala (o que o Intelecto leu) → (('o plano', o cartão dele),) ou (). O plano fechado (implementada, publicada, recusada,
    superada) não volta. Quem são os planos e o cartão: memoria/planos.py (mapa, cartao); as palavras: o mesmo corte do índice (indice.palavras)."""
    try:
        sys.path.insert(0, casa.memoria()); import planos, indice
        import math
        w = set(indice.palavras(assunto)); A = [(m, set(indice.palavras(m['assunto']))) for m in planos.mapa() if m['aberto']]
        if not w or not A: return ()
        # o peso de cada palavra é o quanto ela é rara entre os títulos (a mesma ideia do índice): "status" aparece em vários e pesa pouco;
        # ".txt", em um, pesa muito — o plano é o que leva as palavras que PESAM, pelo menos metade do peso do assunto lido
        peso = {x: math.log(1 + len(A) / (1 + sum(x in t for _, t in A))) for x in w}; tudo = sum(peso.values())
        nota, _, m = max(((sum(peso[x] for x in w & t) / tudo, m['ate'], m) for m, t in A), key=lambda x: (x[0], x[1]))
        if nota < 0.5: return ()
        c = ' '.join(planos.cartao(m['oficio'], m['assunto']).split())
        return (('o plano', c[:700]),) if c else ()
    except Exception: return ()


def quem_responde(robo, aula=None):
    """QUEM VAI RESPONDER (dono 19/12: "a bibliotecária pega essas fichas, o intelecto sabe qual a ficha do robô, e monta as palavras de acordo
    com o que a ficha diz"): a parte de FALAR da ficha do robô — as regras dele, poucas linhas (casa.personalidade, um lugar só) —, levada à
    mesa do Intelecto maior em TODA fala, com o nome dele na frente — COMPLETA (dono 19/12: "a bibliotecária traz a ficha completinha. Ela
    é instantânea"): ela não lê nem escolhe; quem pega só o que precisa, e determina a ferramenta, é o Intelecto. As ferramentas não são
    escritas na ficha: vêm da Fonte, cada uma separada (ferramentas.lista — o lugar delas). As palavras continuam vindo da memória. Quem é só do dono (a Elia)
    não tem as ferramentas da loja; com uma aula aberta, leva o CUIDADO dela, que é só para ela ler.
    → o texto, ou '' (o robô ainda não tem essa parte na ficha: a montagem segue como antes)."""
    t = casa.personalidade(robo, falar=True) if robo else ''
    if not t: return ''
    if robo in casa.SO_DO_DONO: return '%s\n%s%s' % (robo.upper(), t, '\n\n### O cuidado de hoje (só para você ler: nunca diga)\n' + aula['cuidado'] if aula and aula.get('cuidado') else '')
    sys.path.insert(0, casa.cerebro()); from fonte import ferramentas
    return '%s\n%s\n\n### Quais ferramentas pode usar (cada linha: "o nome" = o que ela faz)\n%s' % (robo.upper(), t, ferramentas.lista('\n'))


def ultima():
    """o que ela fez com a última frase (vai ao registro da conversa, na frente do que o Intelecto maior leu: maior.ultima)"""
    return _VIVO.get('ultima') or ''


# ── 5) ELA GUARDA O SABER NOVO (as 4 regras do dono, 19/12 — memoria/LEIA.md §9.6) ──────────────────────────────────────────────────
# 1 diz o mesmo → a nova não entra · 2 é outra ideia → entra separada · 3 a mesma ideia com um detalhe novo → UMA só, limpa (quem escreve a
# regra única é o professor) · 4 corrige ou contradiz → fica a certa, nunca as duas. A do DONO e a de LIVRO nunca são trocadas por aqui.
DO_DONO = ('dono', 'livro')   # os carimbos do que ela nunca troca


def vizinha(L, area, texto):
    """ONDE A REGRA NOVA SE PENDURARIA: a regra VALENDO da mesma área que fala da mesma coisa (palavras em comum), ou None. (Até 19/12:
    estudo.parecida — e quem juntava as duas era um motor, sozinho: saiu.)"""
    from intelecto import MESMA, semelhanca
    cands = [(semelhanca(texto, l.get('texto')), l) for l in L
             if l.get('robo') == area and not l.get('resposta') and l.get('estado') in ('aprovada', 'provada', 'pendente')]
    cands = [c for c in cands if c[0] >= MESMA]
    return max(cands, key=lambda c: c[0])[1] if cands else None


def guarda_regra(L, area, texto, decisao=None):
    """COMO UMA REGRA NOVA ENTRA, pelas 4 regras → (o que fazer, a vizinha, o texto que entra, por quê). O que fazer: 'entra' (separada) ·
    'troca' (entra no lugar da vizinha, que sai) · 'fica' (não entra: a memória fica como está) · 'professor' (precisa de leitura: volta à
    folha) · 'dono' (mexeria no que é dele ou de livro: ele decide). decisao = o que o PROFESSOR disse ao ler a folha:
    {'regra': 1 | 2 | 3 | 4, 'texto': a regra única (na 3), 'vale': 'nova' | 'velha' (na 4)}. Sozinha ela só decide o que NÃO pede leitura:
    não há regra vizinha → é outra ideia, entra separada. Havendo vizinha, dizer se é o mesmo, um detalhe ou uma correção é LER — e ler é
    do professor (palavras parecidas enganam: "troca em 7 dias" e "troca em 30 dias" têm as mesmas palavras e dizem o contrário)."""
    v = vizinha(L, area, texto); d = decisao or {}; r = d.get('regra')
    if not v or r == 2: return 'entra', None, texto, 'é outra ideia: entra separada'
    ela = '"%s" (%s)' % (v['texto'][:80], 'do dono' if v.get('de') == 'dono' else 'de livro' if v.get('de') == 'livro' else 'de %s' % (v.get('de') or '?'))
    if r == 1: return 'fica', v, None, 'diz o mesmo que %s: não entra' % ela
    if r in (3, 4) and v.get('de') in DO_DONO:   # a do dono e a de livro nunca são trocadas por aqui
        return ('dono', v, None, 'completa %s, que nunca é reescrita por aqui: o dono decide' % ela) if r == 3 else ('fica', v, None, 'contradiz %s: a dele vale; a nova não entra' % ela)
    unica = (d.get('texto') or '').strip()
    if r == 3 and unica: return 'troca', v, unica, 'a mesma ideia com o detalhe novo: uma regra só, no lugar de %s' % ela
    if r == 4 and d.get('vale') == 'nova': return 'troca', v, texto, 'corrige %s: fica a nova' % ela
    if r == 4 and d.get('vale') == 'velha': return 'fica', v, None, 'contradiz %s: fica a que já valia' % ela
    return 'professor', v, None, 'parece com %s: o professor diz se é o mesmo (1), outra ideia (2), a mesma com um detalhe (3, com a regra única) ou se corrige (4, e qual vale)' % ela


def estante(jeitos, robo, quem, votos=5, minimo=3):
    """A ESTANTE DE UMA FICHA NOVA, pelas vizinhas dela no índice → (a categoria, o grupo) ou None. De cada jeito de dizer, as fichas mais
    próximas que JÁ têm estante votam; só vale se a maioria concorda (minimo de cada votos). Ela NUNCA põe sozinha na estante do TRABALHO
    (a ficha de trabalho sai da mesa do Intelecto maior: errar aqui esconderia uma ficha de conversa) — nesse caso fica sem estante e aparece
    em estantes(). None também sem ela ligada nesta máquina."""
    import numpy as np, collections
    sys.path.insert(0, casa.memoria()); import aprende
    L = ligado(); V = (L or {}).get('gavetas', {}).get(lingua(' '.join(jeitos)) or 'pt') if L else None
    if V is None or 'grupo' not in V or not jeitos: return None
    conta = collections.Counter()
    for j in list(jeitos)[:5]:
        s = notas(V, L['m'].encode([cl(j)], normalize_embeddings=True, show_progress_bar=False)[0], robo, quem); n = 0
        for i in np.argsort(-s):
            if s[i] <= -9 or n >= votos: break
            if str(V['grupo'][i]): conta[(str(V['categoria'][i]), str(V['grupo'][i]))] += 1; n += 1
    if not conta: return None
    (cat, grp), n = conta.most_common(1)[0]
    return (cat, grp) if n >= minimo * min(len(jeitos), 5) and cat != aprende.TRABALHO else None


def guarda_frase(x, decisao=None):
    """ONDE UMA SITUAÇÃO DE CONVERSA NOVA ENTRA (x = o item que vai à entrada única da frase, aprende.colhe) → x com o lugar dele. O professor
    disse que é de uma ficha que já existe (decisao = {'ficha': o nome dela}): a nova leva a identidade dessa ficha e a entrada SOMA nela os
    jeitos e as respostas — a ficha CRESCE (a regra 3). Senão é ficha nova (a regra 2) e nasce JÁ com estante, se as vizinhas concordam."""
    sys.path.insert(0, casa.memoria()); import aprende
    f = aprende._ficha(aprende.fichas(), (decisao or {}).get('ficha') or '') if (decisao or {}).get('ficha') else None
    if f and f.get('situacao'):
        return dict(x, area=f.get('oficio') or x.get('area'), **{c: f[c] for c in ('lingua', 'para', 'situacao', 'categoria', 'grupo') if f.get(c)})
    if not x.get('grupo'):
        e = estante((x.get('colhido') or {}).get('jeitos') or [], x.get('area'), 'dono')   # arrumar a casa é com os olhos do dono (as fichas dele e as de todos votam, como sempre foi)
        if e: x = dict(x, categoria=e[0], grupo=e[1])
    return x


def lugar(item):
    """O QUE O PROFESSOR VÊ AO LER A FOLHA: onde este item novo se penduraria → {'tipo', 'vizinha' (a regra parecida e de quem é) | 'estante'}."""
    sys.path.insert(0, casa.memoria()); import aprende
    novo = item.get('novo') or {}
    if novo.get('tipo') == 'regra':
        v = vizinha(aprende._le('licoes.jsonl'), item.get('area'), novo.get('texto') or '')
        return {'tipo': 'regra', 'vizinha': {'texto': v['texto'], 'de': v.get('de'), 'fonte': v.get('fonte')} if v else None}
    if novo.get('tipo') == 'frase': return {'tipo': 'frase', 'estante': estante((novo.get('colhido') or {}).get('jeitos') or [], item.get('area'), 'dono')}
    return {'tipo': novo.get('tipo')}


# ── 6) ELA ARRUMA, FORA DA CONVERSA ─────────────────────────────────────────────────────────────────────────────────────────────────
GRANDE = 120   # a estante com mais fichas do que isto é grande demais para ir inteira à mesa: aparece em estantes() para o dono olhar


def _sem_estante():
    """as fichas que nasceram do uso e ainda não têm estante — só as que têm jeito de dizer (sem jeito não há o que medir) e que NÃO são
    capa de livro (dono 19/12, das capas dos livros: "nem mexe nisso")."""
    sys.path.insert(0, casa.memoria()); import aprende
    return [f for f in aprende.fichas() if not f.get('grupo') and (f.get('nomes') or []) and not str(f.get('fonte') or '').startswith('livro')]


def arruma(log=print):
    """ELA DÁ ESTANTE AO QUE NASCEU DO USO (depois de o índice ser refeito: cerebro/ciclo._catalogo) → quantas fichas ganharam lugar. A que
    as vizinhas não decidem fica como está (aparece em estantes())."""
    sys.path.insert(0, casa.memoria()); import aprende
    n = 0
    for f in _sem_estante():
        e = estante(f['nomes'], f.get('oficio') or casa.TODOS, 'dono')
        if e: aprende.ficha(f['assunto'], endereco=e); n += 1; log('a bibliotecária pôs "%s" em %s › %s' % (f['assunto'][:60], e[0], e[1]))
    return n


def estantes():
    """AS ESTANTES COMO ESTÃO (só mostra; mexer é com o dono vendo antes) → {'estantes': quantas, 'grandes': [(a categoria, o grupo, quantas
    fichas)], 'de_uma': [(a categoria, o grupo)], 'sem_lugar': [os nomes das fichas do uso que ela não soube onde pôr]}"""
    import collections
    sys.path.insert(0, casa.memoria()); import aprende
    C = collections.Counter((f.get('categoria'), f['grupo']) for f in aprende.fichas() if f.get('grupo'))
    return {'estantes': len(C), 'grandes': sorted(((c, g, n) for (c, g), n in C.items() if n > GRANDE), key=lambda x: -x[2]),
            'de_uma': sorted((c, g) for (c, g), n in C.items() if n == 1), 'sem_lugar': [f['assunto'] for f in _sem_estante()]}


if __name__ == '__main__':   # python3 bibliotecaria.py estantes  ·  python3 bibliotecaria.py arruma
    if sys.argv[1:2] == ['arruma']: print('ganharam estante: %d' % arruma())
    else: print(json.dumps(estantes(), ensure_ascii=False, indent=1))
