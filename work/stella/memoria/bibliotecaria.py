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
#       maior (memoria/aprende.mesa). Ela não decide nada: quem lê, escolhe e diz o que fazer é ele. E para_montar(): o que a ferramenta que
#       ele disse trouxe agora e as respostas da ficha, para ele MONTAR a fala (19/12; quem diz a ferramenta é a leitura desde 26/12).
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
# O QUE AINDA FALTA DELA (o esboço: work/esbocos/bibliotecaria/ESBOCO.md · o desenho: o circuito da Stella, A MEMÓRIA): trazer por DETALHE do pedido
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
    log('o índice da bibliotecária em %s (fichas, lidas de novo): %s' % (pasta, R)); refaz_paginas(m, pasta, log); return R


# AS AULAS SÃO LIVROS DELA (dono 26/12 22:19: "a memória devia ajudar ela a entender os fundamentos, conceitos, coisas que aprendemos numa escola"): até aqui o que ela estudava ficava na escola, e à conversa só chegavam os
# livros com que ela lê a fala e escolhe. A aula mora num lugar só (escola/intelecto/base): daqui sai a EXPLICAÇÃO dela, lida na hora, sem cópia; o treino de marcar a resposta é da prova e fica lá.
DE_PENSAR = ('situacao', 'tempo-livre', 'montar-frase', 'resposta-do-dono', 'vontade', 'lingua-certa', 'lingua-real')   # as matérias que já são o próprio pensar dela, ou que só leem a fala (intelecto.maior.aula): não são assunto
TITULO = re.compile(r'^[=\s]*[A-ZÀ-Ý¿¡"“][^a-zà-ÿ\n]{4,}')
DA_PROVA = re.compile(r'^[=\s]*(?:AINDA MAIS CASOS|MAIS (?:CASOS|UM GRUPO)|M[ÁA]S CASOS|CASOS? (?:RESOLVIDOS?|DIF[ÍI]CEIS)|TREINO|ENTRENAMIENTO|SEM ARTIGO|SIN ART[ÍI]CULO|A ORDEM D[EA]|ORDEM PARA|M[ÉE]TODO|C[OÓ]MO (?:RESPONDER|ESCOLHER|DECIDIR)|REGRAS DE OURO|EXEMPLOS|FONTE)', re.I)
DE_MARCAR = re.compile(r'\b(?:risque|risca|a certa|op[çc](?:ão|ões)|alternativas?|a que sobr(?:a|ou)|não escolha pel|responda (?:só|uma)|escreva em "|nesta aula|nas provas|en esta lección|formulário|fonte da aula)\b', re.I)
PAGINA = 1200   # quanto cabe numa página: ela leva à conversa a que ajuda, e não a aula inteira


def paginas():
    """A EXPLICAÇÃO DE CADA AULA, em páginas → [(o título da aula, o texto)]: o conceito, os exemplos e o que confunde; sem os casos resolvidos e sem como marcar a resposta"""
    P = []
    for f in sorted(glob.glob(casa.escola('intelecto', 'base', '*', '*.json'))):
        if os.path.basename(os.path.dirname(f)) in DE_PENSAR: continue
        a = json.load(open(f, encoding='utf-8')); fora, folha = False, []
        for l in filter(None, map(str.strip, a['livro'].splitlines())):
            if TITULO.match(l): fora = bool(DA_PROVA.match(l))
            if fora or DE_MARCAR.search(l): continue
            if folha and sum(map(len, folha)) + len(l) > PAGINA:
                cab = [folha.pop()] if len(folha) > 1 and len(folha[-1]) < 60 and TITULO.match(folha[-1]) else []   # o título não fica sozinho no pé da página
                P.append((a['aula'], '\n'.join(folha))); folha = cab
            folha.append(l)
        if folha: P.append((a['aula'], '\n'.join(folha)))
    return P


def refaz_paginas(m, pasta, log=print):
    """O ÍNDICE DAS AULAS, pelo mesmo leitor e ao lado do das fichas (paginas.npz): o sentido de cada página e o de cada LINHA dela (o conceito mora numa linha, e a página inteira o esconde); só a página nova ou mudada é
    lida de novo; nada mudou, nada grava"""
    import numpy as np
    f = os.path.join(pasta, 'paginas.npz'); P = paginas(); mk = [zlib.crc32(json.dumps(x, ensure_ascii=False).encode()) for x in P]; tem = {}
    if os.path.isfile(f):
        with np.load(f) as z: ja, de, S, W = [int(x) for x in z['marca']], z['de'], z['sentido'], z['linha']
        if ja == mk: return 0
        tem = {k: (S[i], W[de == i]) for i, k in enumerate(ja)}
    novas = [i for i, k in enumerate(mk) if k not in tem]; linhas = {i: [l for l in P[i][1].splitlines() if len(l) > 25] or [P[i][1]] for i in novas}
    if novas:
        S, W, n = sentido(m, [cl('%s. %s' % P[i]) for i in novas]), sentido(m, [cl(l) for i in novas for l in linhas[i]]), 0
        for v, i in zip(S, novas): tem[mk[i]] = (v, W[n:n + len(linhas[i])]); n += len(linhas[i])
    np.savez(f + '.novo.npz', marca=np.array(mk, dtype=np.int64), aula=np.array([a for a, _ in P]), texto=np.array([x for _, x in P]), sentido=np.stack([tem[k][0] for k in mk]).astype(np.float16),
             linha=np.concatenate([tem[k][1] for k in mk]).astype(np.float16), de=np.repeat(np.arange(len(mk)), [len(tem[k][1]) for k in mk])); os.replace(f + '.novo.npz', f)
    log('o índice das aulas: %d páginas, %d lidas de novo' % (len(P), len(novas))); return len(novas)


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
    biblioteca tem (proximas, abaixo); quem lê e escolhe é ele. A escola a usa para comparar. → {'m', 'gavetas': {língua: V}, 'regua', 'aulas'} (liga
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
        f = os.path.join(pasta, 'paginas.npz'); A = None
        if os.path.isfile(f):
            with np.load(f) as z: A = {k: z[k].astype(np.float32) if z[k].dtype.kind == 'f' else z[k] for k in z.files}   # as aulas que ela estudou (refaz_paginas)
        _VIVO['intelecto'] = {'m': m, 'gavetas': G, 'regua': regua, 'aulas': A}
    except Exception as e: _VIVO['erro'] = '%s: %s' % (type(e).__name__, e); return None
    return _VIVO['intelecto']


@functools.lru_cache(maxsize=256)
def _proximas(frase, robo, quem, n, marca, assunto=None, lg='pt'):
    import numpy as np, time
    L = _VIVO['intelecto']; V = L['gavetas'].get(lg); t = time.time()
    if V is None: return (), 0.0
    E = L['m'].encode([cl(frase)] + ([cl(assunto)] if assunto else []), normalize_embeddings=True, show_progress_bar=False)
    F = [[i for i in np.argsort(-s)[:n] if s[i] > -9] for s in (notas(V, e, robo, quem) for e in E)]
    # AS PERTO DA FRASE E AS PERTO DO ASSUNTO DA CONVERSA: duas da frase para cada uma do assunto. Até 26/12 era uma nota só, a maior das duas, e um assunto que a memória já conhece tomava a mesa inteira: a fala
    # que mudava de conversa chegava ao Intelecto sem nenhuma ficha dela
    ordem = F[0] if len(F) < 2 else [i for k in range(n) for i in F[0][2 * k:2 * k + 2] + F[1][k:k + 1]]
    return tuple(str(V['nomes'][i]) for i in list(dict.fromkeys(ordem))[:n]), time.time() - t


def proximas(frase, robo, quem, n=14, da_conversa=True):
    """ELA TRAZ (o catálogo da memória — dono 17/12 13:48–14:06: "uma biblioteca organizada, de fácil acesso e que é fácil de se guiar"): a frase é
    comparada PELO SENTIDO com todas as fichas de quem vai responder e para quem fala, na língua em que ele fala (empate = português: a que o dono mais fala), de uma vez e sem leitura → os nomes das
    n fichas mais próximas (o assunto de cada uma: a chave da memória), a mais perto primeiro. None = sem ela nesta máquina (a nuvem, o PC sem o torch).
    da_conversa = False: a escola, que põe uma frase sozinha (sem isso, a prova levava o assunto da última conversa do dono de verdade)."""
    if not ligado(): _VIVO['ultima'] = 'sem a bibliotecária' + (' (%s)' % _VIVO['erro'] if _VIVO.get('erro') else '') + ' · '; return None
    # O INTELECTO DIZ À BIBLIOTECÁRIA O FIO (dono 21/12 21:08 "o intelecto fala para a bibliotecária o fio da conversa"): o assunto que ELE
    # leu na fala anterior (guardado no caso: aprende.caso) vai junto — "Tenta de novo" depois de uma foto traz as fichas de repetir E a da foto
    a_ = None
    try:
        sys.path.insert(0, casa.memoria()); import conversa
        U = max(((x.get('em') or '', (x.get('caso') or {}).get('assunto')) for r in _cadernos(robo)
                 for x in conversa._todas(r)[-2:] if (x.get('caso') or {}).get('assunto')), default=None)
        a_ = U[1][0] if U and da_conversa else None
    except Exception: a_ = None
    N, seg = _proximas(frase or '', robo, quem, n, _VIVO.get('marca'), a_, lingua(frase, fio(robo) if da_conversa else ()) or 'pt')
    _VIVO['ultima'] = 'a bibliotecária trouxe %d em %.2f s%s · ' % (len(N), seg, ' (pela frase e pelo assunto "%s")' % a_[:50] if a_ else '')
    return list(N)


PARECIDA = 0.65   # medido em 79 falas de verdade (22 a 26/12): das 38 frases copiadas que não respondiam, 35 ficam abaixo; das 19 que respondiam, 6


def parecida(frase, f, robo):
    """A FALA DELE É UMA DAS PERGUNTAS DESTA FICHA? Uma frase pronta responde à pergunta para a qual foi escrita: ser do mesmo assunto não basta (dono 26/12: "ele pega uma gaveta que acha que
    ta certo e não resolve"). É um dos jeitos dela, ou chega perto do centro deles, no índice que ela já tem. Sem ela nesta máquina, ou sem a ficha no índice: sim."""
    import aprende, numpy as np
    if aprende._chave(aprende.sem_nome(robo, frase)) in map(aprende._chave, f.get('nomes') or ()): return True
    L = ligado(); V = (L or {}).get('gavetas', {}).get(f.get('lingua') or lingua(frase) or 'pt'); i = np.flatnonzero(V['nomes'] == f['assunto']) if V is not None else ()
    return not len(i) or float(V['centro'][i[0]] @ L['m'].encode([cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0]) >= PARECIDA


def _cadernos(robo):
    """de quem são os cadernos de conversa que quem responde (robo: um nome, ou a mesa inteira) pode abrir: os de quem já conversou, menos o de quem é só do dono
    (casa.SO_DO_DONO: a Elia) — esse, só ela mesma: o que ele lhe conta não vai a outro robô"""
    import conversa
    return [r for r in casa.oficios() if r != casa.TODOS and (r not in casa.SO_DO_DONO or r in casa.donos(robo)) and os.path.exists(conversa._arq(r))]


FORA, DA_LOJA = 'fora do limite', re.compile(r'\b(?:lojas?|tiendas?|estoque|stock|client[ea]s?|[óo]culos|lentes|lafouch|vendas?|ventas?|pedidos?)\b', re.I)   # a estante do que os robôs da loja não comentam (a fé é uma delas, e com a Elia é o assunto), e as falas que são da loja
DELICADOS, PERIGO = ('momentos delicados', 'sentimento'), 'perigo, violência e vício'   # as estantes em que ele conta o que sente: ali a Elia larga a aula e ouve · e o grupo em que é com gente, agora


def para_montar(frase, f, R, robo, aula=None, quem='dono'):
    """O QUE VAI À MESA DA MONTAGEM (maior.monta), um lugar só, para todos os robôs. f = a ficha que o Intelecto leu na frase (None = nenhuma) · R = as respostas dela · aula = a da Elia
    aberta na tela dele → (a situação, as falas, o saber, a fala que responde sozinha, ou ''), ou None: não há o que montar, sobe. QUEM DIZ O QUE FAZER É A LEITURA (aprende.resolve_de; dono 26/12 00:37):
      · UMA FERRAMENTA: o que ela trouxe agora, com a frase do dono (ferramentas.viva), vai à mesa, e as respostas da ficha dão o jeito — é o saber que a memória tem além delas (dono 19/12). A fonte da ELIA (a Bíblia, a aula) já traz as falas escritas (biblia.Mesa);
      · AS RESPOSTAS DA FICHA só vão à mesa quando a fala é a pergunta para a qual foram escritas (parecida) e elas não são só promessa (a marca 'fio' ou 'sobe'): escrita para outra, uma frase pronta corta o
        assunto. Sem elas, ou fala o que a ferramenta trouxe, ou sobe;
      · CONVERSAR: as respostas da ficha. Com a aula da ELIA aberta, a pergunta de hoje que ficou no ar
        volta com elas; quando ele conta o que SENTE (DELICADOS), não: ela ouve; no PERIGO, também: é com gente, agora;
      · o resto sobe: o que nenhuma ferramenta dele faz, e o que está no FIO ("me explica", "repete"; dono 25/12 21:56: "é literalmente o fio da conversa que JÁ EXISTE"), onde as frases prontas só prometem."""
    sys.path[:0] = [casa.memoria(), casa.cerebro()]; import aprende, intelecto; from fonte import biblia, ferramentas
    sit = f and (f.get('situacao') or f['assunto']); dela = f and f.get('oficio') == robo; por, nome = aprende.resolve_de(f, frase if quem == 'dono' else None)
    if f and f.get('grupo') == PERIGO: return sit, R, [], ''
    if por == 'sobe' or por == 'fio' and quem == 'dono' or por == 'sessao' and robo in casa.SO_DO_DONO: return None
    if f and R and ((f.get('resolve') or {}).get('por') in ('fio', 'sobe') or not parecida(frase, f, robo)): R = []; intelecto.maior._MONTOU.diz = ' · as frases prontas de %s não são para esta fala' % sit
    if por == 'ferramenta':
        if not ferramentas.so_consulta(nome, robo, aula): return None   # a que FAZ e a da sessão, quem atende as põe para rodar (pede_stella._segue_a_memoria)
        v = ferramentas.viva(nome, robo, frase, aula); so_dela = dela and f.get('categoria') in biblia.DIA_A_DIA and sit not in biblia.FAZ and nome not in biblia.A_RESPOSTA   # (à pergunta da aula, "os que choram" é resposta, e não choro)
        if not v and not so_dela: return None   # não trouxe nada: as palavras da ficha só prometeriam ("vou ver e lhe digo"); as do dia a dia da Elia perguntam ("qual versículo travou?") e acolhem
        acolhe = [x for x in (re.split(r'(?<=[.!?])\s', r)[0] for r in R) if x[-1:] != '?'] if v and so_dela and nome == biblia.PARA_A_HORA else ()
        if acolhe: v = v._replace(falas=[x.replace('Este, senhor:', random.choice(acolhe)) for x in v.falas])   # "estou triste, lê alguma coisa para mim": primeiro ela ouve
        if isinstance(v, biblia.Mesa): return (v.situacao, v.falas, v.saber, v.falas[0] if v.certa else '') if v.falas else (v.saber[0][0], v.saber[0][1], v.saber[1:], '') if v.saber else None
        if v: P = [p.strip() for p in v.split(' | ') if p.strip()]; return (sit, R, [(nome, P)], '') if R else ('saber-da-memoria-sobre-' + nome, P, [], '')   # (sem ficha, o que ela trouxe é a única peça, com o nome que o livro da montagem dá a isso)
    if not R: return None
    if robo not in casa.SO_DO_DONO or f and f.get('categoria') in DELICADOS: return sit, R, [], ''
    if not dela:   # a ficha é de todos os robôs: as falas prontas não sabem de fé, e as que falam da loja não são dela
        if not f or f.get('categoria') == FORA: return None
        R = [r for r in R if not DA_LOJA.search(r)]
    X = [r for r in R if biblia.MARCA.search(r)] if dela else []   # a ficha dela que já traz o versículo é uma dúvida respondida por escrito: sai como está, e não a que ela acabou de dizer
    if X and aula and biblia.duvida([aula], frase, intelecto.entendeu(frase)): v = ferramentas.viva('aula-duvida-1', robo, frase, aula); return v.situacao, v.falas, v.saber, v.falas[0]   # a aula aberta já espera essa mesma dúvida ("a mulher precisa usar véu?"): a resposta dela, que é do trecho, vem antes da geral
    if X: x = random.choice([r for r in X if not any(q == 'robô' and biblia.marcados(r) == biblia.marcados(t) for q, t in fio(robo))] or X); return sit, X, [], x + (biblia.continua(aula) if biblia.pergunta_no_ar(aula) else '')
    return (sit, [r + biblia.continua(aula) for r in R] if biblia.pergunta_no_ar(aula) and not dela else R, [], '') if R else None   # (as dela já sabem da aula: em "hoje não" a pergunta não se repete)


FIO = 8          # quantas falas da conversa vão à mesa (quatro idas e voltas) — só para a leitura não pesar; o resto está nos planos
VAIVEM = 2       # para a STELLA, da conversa crua vai só o último vaivém (a fala dele e a resposta dela): o resto vem pela FICHA DO ASSUNTO, de qualquer dia (junta, apontada), e a fala antiga, como foi dita, pelo HISTÓRICO DA CONVERSA (foi_dito). Dono 28/12 06:43: "é justamente esse negócio das 8 falas que tá ferrando… tem a bibliotecária, USA ELA" — por contagem, o que ela disse na nona fala sumia da mesa (disse corvo, depois pássaro, e negou o corvo)
FIO_LETRAS = 5000   # e quanto elas somam: da mais nova para trás, cada uma INTEIRA (dono 21/12 22:25) enquanto couber; a mais velha que não cabe vai pelo começo, como antes (o pedido que sobe à cabeça leva o mesmo fio e tem 8.000)


CITOU = {}   # {a fala do dono: a hora da fala que ele arrastou para responder} (vigia.atende põe; as 12 últimas): o fio a traz


def fio(robo, frase=None, aula=None, citou=None):
    """O FIO DA CONVERSA É A CONVERSA (dono 21/12 18:24–18:25: "NÃO é difícil o conceito do fio da conversa" · "Então tire esse corte"): as
    falas da conversa — a mesa inteira, não só as deste robô —, na ordem em que foram ditas, cada uma com QUEM disse, as FIO mais novas. Sem
    corte pelo assunto: o que se elaborou fica nos planos, e o assunto acaba quando o plano é implementado (_plano_do_assunto, na frente).
    A conversa é uma só: os cadernos de quem já conversou (conversa._todas) são lidos juntos, pela hora; nada muda de lugar nem é copiado.
    A fala que chega agora ainda não está guardada (a conversa a lembra depois de responder). frase = a fala de agora já lida pelo Intelecto:
    só para achar o plano aberto do assunto dela. aula = a da Elia, aberta na tela dele: vai na frente, com a pergunta de hoje, para a resposta dele ser lida como
    resposta; enquanto ela só a fez na página (biblia.aula: 'na_pagina'), a pergunta é a última fala dela. Ela só traz; quem lê é o Intelecto (maior.a_conversa).
    → (('o plano', o cartão)? | ('a aula de hoje', …)?, (quem, o texto), …) ou () — quem = QUEM FALOU DE VERDADE: 'dono' ou 'cliente' (a pessoa: o que a porta disse
    daquela fala e o caso guardou — aprende.caso, quem=; fala sem caso: 'cliente', ninguém vira dono por esquecimento) · 'robô' (quem vai
    responder: `robo`) · o NOME de outro da mesa ('Stella', 'Argus')."""
    try:
        a_ = None
        if frase is not None:
            sys.path.insert(0, casa.cerebro()); import intelecto
            a_ = intelecto.assunto(frase)
        plano = _plano_do_assunto(a_[0]) if a_ and robo not in casa.SO_DO_DONO else ()   # O CARTÃO DO PLANO VEM PRIMEIRO (o ponto 2, item 4)
        fez = aula and aula.get('pergunta') and aula.get('na_pagina') and (('robô', aula['pergunta']),) or ()
        if aula and aula.get('pergunta'): plano = (('a aula de hoje', '%s, "%s"' % (aula['trecho'], aula['titulo']) + ('' if fez else '. A pergunta que a %s faz a ele: "%s"%s' % (robo.capitalize(), aula['pergunta'], ' (ele já respondeu)' if aula.get('respondida') else ''))),)
        sys.path.insert(0, casa.memoria()); import conversa
        L, FEZ, PENSOU = [], {}, {}; cit, alvo = CITOU.get(citou or frase), None
        for r in _cadernos(robo):   # só quem já conversou tem caderno
            C = conversa._todas(r)[-4 * FIO:]
            quem_ = {(x.get('em'), x.get('lugar')): (x.get('caso') or {}).get('quem') for x in C if x.get('de') == r}   # quem a pessoa era: o caso da resposta, do mesmo momento
            if cit:   # A FALA QUE ELE ARRASTOU PARA RESPONDER (dono 27/12 04:11: citou a foto do desenho, "E este aqui?", e ela imaginou a foto de uma pessoa): a mais nova deste robô até aquela hora, por mais antiga que seja
                a_ = conversa.dita(r, cit, r)
                if a_ and (not alvo or str(a_['em']) > str(alvo[1]['em'])): alvo = (r, a_)
            for x in C:
                if (x.get('texto') or '').strip(): L.append((str(x.get('em')), 0 if x.get('de') == 'dono' else 1, ('dono' if quem_.get((x.get('em'), x.get('lugar'))) == 'dono' else 'cliente') if x.get('de') == 'dono' else 'robô' if r == robo else r.capitalize(),
                                                             ' '.join(x['texto'].split())[:casa.BALAO]))
                k = x.get('caso') or {}   # O QUE ELA FEZ VEM COM O QUE ELA DISSE (dono 27/12 03:13): só as palavras vinham; ela disse "coelho", tinha desenhado um gato, e não havia como ver o engano
                if x.get('de') == r and k.get('degrau') == 'Vontade' and k.get('resultado'): FEZ[str(x.get('em')), ' '.join(x['texto'].split())[:casa.BALAO]] = ('o que o robô fez' if r == robo else 'o que %s fez' % r.capitalize(), k['resultado'])
                if x.get('de') == r == robo and k.get('pensou'): PENSOU[str(x.get('em')), ' '.join(x['texto'].split())[:casa.BALAO]] = ('o que o robô pensou, e só ele sabe', k['pensou'])   # O QUE ELA PENSOU VOLTA PARA ELA (27/12): só a fala vinha; ela lembrava das dicas, e não da fruta que tinha escolhido
        T_, soma = [], 0
        for em_, _, q, tx in reversed(sorted(set(L))[-(VAIVEM if robo == casa.STELLA else FIO):]):   # no mesmo momento, a fala do dono antes das respostas — e UMA vez só
            f_, p_ = (q not in ('dono', 'cliente') and D.get((em_, tx)) for D in (FEZ, PENSOU)); tx = tx if soma + len(tx) <= FIO_LETRAS else tx[:200]; soma += len(tx); T_ += [(q, tx)] + [f_] * bool(f_) + [p_] * bool(p_)   # de trás para a frente: o feito fica antes da fala que o conta
        if alvo and any(q not in ('dono', 'cliente') and tx[:200] == ' '.join(alvo[1]['texto'].split())[:200] for q, tx in T_): alvo = None   # A FALA MARCADA JÁ ESTÁ NA FRENTE (dono 28/12 07:27: "ela principalmente repete quando eu marco ela"): trazer é para a fala que saiu da frente; a última resposta dela, marcada, ficava duas vezes na mesa, uma com o aviso, e ela a repetia (9 marcações em 28/12, todas da última resposta)
        if alvo:
            r, a_ = alvo; t_ = ' '.join(re.sub(r'ARQUIVO\{[^}]*\}', '(uma foto)', a_['texto']).split())[:600]; k = (a_.get('caso') or {}).get('resultado')
            T_.insert(0, ('robô' if r == robo and r in casa.SO_DO_DONO else '%s, na fala que o dono apontou agora: é a ela que ele responde' % ('robô' if r == robo else r.capitalize()), t_ + (' [%s]' % k if k else '')))
        return plano + tuple(reversed(T_)) + fez
    except Exception: return ()


def perto(T, frase, n, corte=.5):
    """PROCURAR PELO SENTIDO num punhado de textos (as conversas, o diário dela), no leitor que já está ligado → os lugares dos n mais perto de frase, o mais perto primeiro; o que diz quase o mesmo que um já escolhido não
    vem de novo (27/12: a mesma frase vinha dez vezes, e ela a repetia). O que foi lido uma vez não se lê de novo. Sem ele nesta máquina: nenhum."""
    import numpy as np
    L = ligado()
    if not (L and T and frase): return []
    V = _VIVO.setdefault('lembrancas', {}); novos = [t for t in dict.fromkeys(T) if t not in V]
    for t, e in zip(novos, L['m'].encode([cl(t) for t in novos], normalize_embeddings=True, show_progress_bar=False) if novos else ()): V[t] = e
    M = np.stack([V[t] for t in T]); s = M @ L['m'].encode([cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0]; E = []
    for i in np.argsort(-s):
        if len(E) >= n or s[i] <= corte: break
        if all(float(M[i] @ M[j]) < .93 for j in E): E.append(int(i))
    return E


# AS FICHAS DO QUE ELA VIVEU (dono 28/12 04:45–04:48: a ficha não é a resposta pronta, é o CONHECIMENTO do assunto, e o contexto da conversa · "quem escolhe a ficha é o intelecto" · "QUEM ORGANIZA as fichas na biblioteca,
# é a bibliotecária e ela leva até a mesa dele"). O que o dono conta à Stella fica na ficha do assunto, na mesma memória das outras fichas (aprende.fichas: de = VIVEU, oficio = a Stella): ao ouvir, o Intelecto anota o que foi
# contado e aponta de qual ficha é, ou dá o nome de uma nova; ela guarda ali e leva a ficha inteira a quem pensa. Quem sabe que duas falas são do mesmo assunto é quem entende: a bibliotecária só ACHA as fichas que podem ser e as leva, com o que
# está escrito dentro (candidatas, 31/12). Até 31/12 ele escolhia num catálogo só de NOMES (os 60 mais novos), sem ver o conteúdo: em três dias nasceram 216 fichas, umas 150 com uma fala só, e gêmeas ("gosta de chuva" e "gostar de chuva").
# Até 28/12 as conversas de outras horas voltavam pela nota (lembrancas, daqui, e livre.lembra): no teste das cinco falas, 0 de 3; pelas fichas, 3 de 3 (work/esbocos/o-que-fazer/cerebro.py).
# A FICHA DA PESSOA (dono 30/12 01:35: "saber informações importantes que a pessoa compartilha, e guardar na ficha da pessoa" · 01:47: "falar de outra pessoa" · o desenho: o circuito, LEMBRAR, COMO TEM DE FICAR · 1): o que a pessoa
# conta DE SI e que DURA não fica na ficha da conversa em que foi dito: fica na ficha DELA, que vai sempre ao lado da ficha de quem responde (da_pessoa). É uma ficha comum do que ela viveu, com o nome da pessoa. 1ª etapa: só o senhor.
# A ficha guarda o que a pessoa é e gosta, e como quer ser tratada — NUNCA poder: quem é dono vem só do carimbo (casa.ve).
SENHOR = 'o dono'   # o nome da ficha de quem fala, quando é o dono (30/12 02:35: chamava-se "o senhor", e a memória tira "senhor" do nome ao guardar: a ficha ficava sem nome e não nascia — a alergia dita não foi guardada)
DELE, DE_OUTRA, DE_VARIAS, NAO_DISSE, DE_NINGUEM = 'quem fala', 'outra pessoa', 'um conjunto de pessoas', 'não sei', 'ninguém'   # de quem é o fato contado (intelecto.de_quem). A sexta saída, 'quem ouve' (31/12: o fato é do robô com quem ele fala), não é de pessoa nenhuma: não vai à ficha de ninguém
VIVEU, NOVA, NENHUMA = 'viveu', 'nova', 'nenhuma'   # a marca (de) da ficha que nasceu do que ele contou · e as duas saídas que não são um nome do catálogo
COM_QUEM = 'com quem ele fala'   # a saída do livro 'de-quem-e' para o pedido de como tratá-lo: vale para o robô com quem ele fala. Quem é esse robô, diz a leitura "com quem ele fala" (intelecto.com_quem), e não esta
CONHECIDAS, SO_PARA = 30, 'só para %s: '   # quantas pessoas e conjuntos vão à leitura dele · o começo da linha da ficha de uma pessoa que vale para UM robô só (da_pessoa)
DE_AGORA, PARECIDAS, MOSTRA, CONTADO = 2, 4, 6, 30   # as fichas que vão à mesa dele para ele escolher: as mexidas por último (a conversa de agora) e as mais parecidas com a fala · quantas linhas de cada uma ele vê (as mais novas) · e quantas linhas uma ficha guarda
CATEGORIAS = ('pessoas', 'dia a dia', 'saber geral', 'a loja', 'o app e o site', 'a Bíblia', 'os robôs')   # AS SETE CATEGORIAS DAS FICHAS DE INFORMAÇÃO: fixas, outra só o dono cria (31/12 08:13: "se nós darmos as categorias agora, nunca mais ela solta"). O grupo, dentro de cada uma, ela escolhe entre os que existem
_APONTADA = {}   # {a fala: {'nome': a ficha em que o Intelecto a juntou, 'contou': o que ele contou, 'antes': a ficha como estava ANTES desta fala, 'pessoa': de quem é (ficha de pessoa) ou '', 'so': o robô a quem vale, 'fato': o fato da pessoa, 'cita': a pessoa conhecida de que a fala fala, 'estante': (a categoria, o grupo) que ele deu ao assunto, 'corrige': a fala diz que uma coisa de antes está errada (intelecto.de_quem)}}, as 12 últimas: a mesma fala é lida mais de uma vez, e junta-se e guarda-se uma vez só


def _e_pessoa(a):   # a ficha é de uma pessoa ou de um conjunto? (a marca 'pessoa'; a do dono também pelo nome: as de 30/12 02:39 nasceram sem a marca)
    import aprende; return bool(a.get('pessoa')) or aprende._chave(a['assunto']) == aprende._chave(SENHOR)


def candidatas(frase):
    """AS FICHAS QUE PODEM SER A DESTA FALA, para o Intelecto escolher VENDO O QUE ESTÁ DENTRO (dono 31/12 06:39–07:24: "é uma desorganização que o próprio intelecto não tem como saber" · "temos que organizar"; o desenho: o
    circuito, LEMBRAR, ORGANIZAR · 1º) → as fichas do que ela viveu (a de uma pessoa não é escolhida aqui: entra-se nela por de_quem e dura): primeiro as mexidas por último — a conversa de agora, para a fala curta que só continua
    ("e a outra?") —, depois as mais parecidas com a fala pelo sentido (perto, que já existia: o nome e as últimas linhas de cada uma). A bibliotecária não decide nada: acha e leva."""
    sys.path.insert(0, casa.memoria()); import aprende
    V = sorted((a for a in aprende.fichas() if a.get('de') == VIVEU and not _e_pessoa(a)), key=lambda a: str(a.get('em')), reverse=True)
    return [V[i] for i in dict.fromkeys([*range(min(DE_AGORA, len(V))), *perto(['%s. %s' % (a['assunto'], ' '.join((a.get('contou') or [])[-8:])) for a in V], frase, PARECIDAS)])]


def conhecidas():
    """as outras pessoas e os conjuntos de que o dono já contou alguma coisa que dura → os nomes, como ele disse, o mexido por último primeiro"""
    sys.path.insert(0, casa.memoria()); import aprende
    return [a['assunto'] for a in sorted((a for a in aprende.fichas() if a.get('de') == VIVEU and a.get('pessoa') in (DE_OUTRA, DE_VARIAS)), key=lambda a: str(a.get('em')), reverse=True)][:CONHECIDAS]


def ouve_dela(frase=''):
    """O QUE O INTELECTO ANOTA A MAIS QUANDO A STELLA OUVE (intelecto.gaveta: anota), logo depois de interpretar: A INFORMAÇÃO da fala (dono 31/12 07:32–07:41: "O que são as fichas?" — a ficha é informação, e guardava a conversa copiada; a conversa
    mora no histórico: memoria/conversa.py), de fora ("o senhor trocou": lido com "eu", ela repetia "eu troquei"), A ESTANTE do assunto (uma das sete CATEGORIAS, fixas, e o grupo: grupos) e EM QUAL FICHA ele junta
    esta fala — entre as que a bibliotecária achou para ela (candidatas), cada uma com o que já está escrito dentro. O nome de uma ficha nova não é outra linha: é o assunto que ele já diz em toda leitura (assunto_do_pedido). Até 28/12 06:30 havia a linha "nome_da_ficha", que vinha em branco, e nada era guardado.
    DE QUEM é o fato, se dura e para quem vale NÃO se anota aqui: é uma leitura curta, só dela (intelecto.de_quem; 30/12 02:46: pedido aqui dentro, sem exemplos, acertou 5 de 10)."""
    C = candidatas(frase); curta = lambda x: x if len(x) <= 220 else x[:219] + '…'
    G = grupos(); tem = '\n'.join('%s › %s' % (c, ' · '.join(G[c])) for c in CATEGORIAS if G.get(c)) or '(ainda não há nenhum grupo)'
    return (('contou', 300, 'a INFORMAÇÃO que esta fala traz, e só ela: o que fica valendo depois da conversa. Escreva de fora, nunca com "eu": o dono é "o senhor" (ele diz "troquei": escreva "o senhor trocou"); a Stella é "a Stella". '
                            'Um FATO que vale para qualquer um vai sem dono: "o suco de maracujá leva maracujá, água e açúcar". O que é DE ALGUÉM (o que a pessoa fez, tem, acha ou gosta) vai com o nome de quem: '
                            '"o senhor trocou a corrente da bicicleta do sobrinho dele, de manhã", "o senhor acha a chuva boa para dormir". Não troque a coisa pela categoria dela: nunca "comenta sobre um hobby". '
                            'A fala que só PERGUNTA, cumprimenta, agradece ou conversa não traz informação nenhuma: escreva "nada" (ele pergunta "você gosta de chuva?": "nada"; a pergunta e a resposta ficam guardadas na conversa).', 'interpretacao'),
            ('ficha', (*(a['assunto'] for a in C), NOVA, NENHUMA), 'com qual das FICHAS DA MEMÓRIA DELA, abaixo, esta fala se junta. Leia o que está escrito DENTRO de cada uma, e não só o nome. É a do mesmo assunto, a mesma coisa, a mesma pessoa ou o mesmo '
                                           'acontecimento, ainda que dito com outras palavras (perguntar "o que foi que eu consertei?" junta-se à ficha da coisa consertada; perguntar de novo "qual a sua cor favorita?" junta-se à ficha da cor favorita). '
                                           'A fala que CORRIGE ou desmente uma coisa junta-se à ficha em que essa coisa está escrita ("não foi isso que eu falei da cerca" junta-se à ficha em que a cerca está escrita). A fala curta que só continua a conversa '
                                           '("e a outra?", "tanto faz") junta-se à ficha da conversa de agora, que é a primeira da lista. "%s": nenhuma destas fala disto; a ficha nasce com o nome que você '
                                           'escreve em "assunto_do_pedido", que então é a coisa em si ("bicicleta do sobrinho", "suco de maracujá"), e nunca a categoria ("hobby", "pergunta"). "%s": a fala não conta nem pergunta nada que '
                                           'se guarde (um cumprimento, um obrigado).\nAS FICHAS DA MEMÓRIA DELA (o nome de cada uma e, embaixo, o que já está escrito nela):\n%s'
                                           % (NOVA, NENHUMA, '\n'.join('"%s"\n%s' % (a['assunto'], '\n'.join('   - ' + curta(x) for x in (a.get('contou') or [])[-MOSTRA:])) for a in C) or '(ainda não há nenhuma ficha)'), 'interpretacao'),
            ('categoria', CATEGORIAS, 'em qual das SETE CATEGORIAS mora o assunto desta fala (o que você escreve em "assunto_do_pedido"). São fixas, e é sempre uma delas: "pessoas" (alguém: a família, um amigo, um fornecedor como pessoa) · '
                                      '"dia a dia" (comida, bebida, casa, tempo, saúde, passeio, bichos, o que se faz e do que se gosta) · "saber geral" (ciência, história, contas, línguas, o mundo) · "a loja" (óculos, lentes, preços, '
                                      'vendas, estoque, clientes, promoção) · "o app e o site" (telas, botões, defeitos, o que se constrói neles) · "a Bíblia" (versículos, livros, fé) · "os robôs" (a Stella, o Argus, a Elia e os outros: '
                                      'quem são, como falam, como aprendem).', 'interpretacao'),
            ('grupo', 40, 'o GRUPO do assunto dentro da categoria que você escolheu: a prateleira. Escolha um dos que JÁ EXISTEM, escrito igual, sempre que o assunto couber nele ("suco de maracujá" cabe em "bebidas"). '
                          'Só escreva um grupo novo quando nenhum serve; então é uma ou duas palavras comuns, no plural, que sirvam a outros assuntos parecidos ("bebidas", "bichos", "fornecedores"), e nunca o próprio assunto.\n'
                          'OS GRUPOS QUE JÁ EXISTEM (a categoria › os grupos dela):\n%s' % tem, 'interpretacao'))


def grupos():
    """OS GRUPOS QUE JÁ EXISTEM, por categoria, nas fichas de informação (as do que ela viveu; a de uma pessoa mora em "pessoas") → {a categoria: [os grupos]}. É o que o Intelecto vê para escolher: grupo novo, só quando nenhum serve"""
    sys.path.insert(0, casa.memoria()); import aprende; G = {}
    for a in aprende.fichas():
        if a.get('de') == VIVEU and a.get('categoria') in CATEGORIAS and a.get('grupo') and a['grupo'] not in G.setdefault(a['categoria'], []): G[a['categoria']].append(a['grupo'])
    return G


def junta(frase, anotou, assunto, ela=True, pessoa=None, com=''):
    """O INTELECTO JUNTOU (dono 28/12 06:31: "Quem junta é o intelecto, ele entrega a bibliotecaria e ela organiza a biblioteca"). A bibliotecária não entende nada: só acha o lugar e separa a ficha, como está, para quem pensa.
    1) O FATO DE UMA PESSOA QUE DURA (pessoa = intelecto.de_quem(frase); dono 30/12) vai à ficha DA PESSOA, qualquer que seja a conversa: a do dono (SENHOR), a de outra pessoa ou a de um conjunto (o nome que ele escreveu em "quem");
    vale_para = COM_QUEM (um pedido de como tratá-lo): a linha é só do robô com quem ele fala (com: o que a leitura "com quem ele fala" disse — aprende._do_intelecto), e leva SO_PARA. 2) Senão, e só quando a Stella ouve (ela): anotou['ficha'] diz a ficha da conversa — uma das que foram à mesa dele (candidatas), NOVA (o assunto que ele acabou de dizer: `assunto`) ou NENHUMA.
    Guardar é depois, com o momento inteiro (guarda_momento). Uma vez por fala. anotou = intelecto.anotou(frase)"""
    anotou, P = anotou or {}, pessoa or {}
    if frase in _APONTADA or not (anotou or P): return
    sys.path.insert(0, casa.memoria()); import aprende
    limpo = lambda t, k: ' '.join(str(t or '').split())[:k]; V = [a for a in aprende.fichas() if a.get('de') == VIVEU]; fato, dq, K = limpo(P.get('fato'), 300), P.get('de_quem'), conhecidas()
    base = (SENHOR if dq == DELE else limpo(P.get('quem'), 60).strip(' ."').lower() if dq in (DE_OUTRA, DE_VARIAS) else '') if fato and fato.strip(' ."').lower() != 'nada' and P.get('dura') == 'sim' else ''
    if dq in (DE_OUTRA, DE_VARIAS) and P.get('cita') in K: base = P['cita']   # é alguém de quem ele já falou: o nome é o da ficha que já existe (o nome dito de outro jeito faria uma ficha gêmea)
    if dq != DELE and aprende._chave(base) in ('', aprende._chave(SENHOR), aprende._chave(DE_NINGUEM), 'nada'): base = ''   # sem nome que a memória guarde, o nome do próprio dono, ou as saídas "ninguém" e "nada" do formulário: não é ficha de outra pessoa
    qual, F = str(anotou.get('ficha') or '') if ela else '', {aprende._chave(a['assunto']): a for a in V if not _e_pessoa(a)}
    if base: nome, de = base, dq; f = next((a for a in V if _e_pessoa(a) and aprende._chave(a['assunto']) == aprende._chave(nome)), None)
    else:
        de = ''; nome = qual if qual and aprende._chave(qual) in F else limpo(assunto, 60).strip(' ."').lower() if qual == NOVA else ''; f = F.get(aprende._chave(nome)) if nome else None
    _APONTADA[frase] = {'nome': f['assunto'] if f else nome if aprende._chave(nome) else '', 'contou': limpo(anotou.get('contou'), 300), 'fato': fato, 'antes': list((f or {}).get('contou') or []), 'pessoa': de,
                        'so': com if de and P.get('vale_para') == COM_QUEM else '', 'cita': P.get('cita') if P.get('cita') in K else '', 'corrige': P.get('corrige') == 'sim',
                        'estante': ('pessoas', de) if de else (anotou.get('categoria'), limpo(anotou.get('grupo'), 40).strip(' ."').lower()) if anotou.get('categoria') in CATEGORIAS else None}   # a ficha de uma pessoa mora em "pessoas", no grupo do que ela é para quem fala (a marca 'pessoa')
    while len(_APONTADA) > 12: _APONTADA.pop(next(iter(_APONTADA)))


def apontada(frase):
    """a ficha DO ASSUNTO em que esta fala foi juntada, inteira, como estava antes dela (o que foi DITO disto vem do histórico: foi_dito) → o texto para quem pensa, ou '' (nenhuma, a ficha nasce agora, ou a fala foi à ficha de uma pessoa: essa chega por da_pessoa)"""
    a = _APONTADA.get(frase) or {}
    return 'a ficha "%s", com o que eu sei disto:\n%s' % (a['nome'], '\n'.join('- ' + x for x in a['antes'])) if a.get('antes') and not a.get('pessoa') else ''


def da_pessoa(robo=None, frase=''):
    """A FICHA DE COM QUEM SE FALA, COMO FICHA (dono 30/12 03:20: "a ficha é para saber sobre a pessoa"; como se comportar com o que está nela é dos livros) → o texto que vai ao lado da ficha de quem responde (livre.responde),
    para qualquer robô e qualquer assunto, ou '': a de QUEM FALA (o dono), e a de quem esta fala CITA ou de quem ela conta um fato (outra pessoa, um conjunto). Só os fatos, sem ordem nenhuma dentro. Não depende de busca nem de a
    fala apontar para elas. A linha pedida a UM robô (SO_PARA) só chega a ele: o que o senhor pediu à Stella o Argus não lê. Até 03:20 de 30/12 chegava entre as lembranças do dia, com o título "E VALE SEMPRE": ela leu ao pé da
    letra, como um acontecimento novo a cada fala, e voltava a ele em toda resposta."""
    sys.path.insert(0, casa.memoria()); import aprende
    P = {aprende._chave(a['assunto']): a for a in aprende.fichas() if a.get('de') == VIVEU and _e_pessoa(a)}; a_ = _APONTADA.get(frase) or {}; meu = SO_PARA % (robo or casa.STELLA)
    def texto(f, titulo):
        L = list((f or {}).get('contou') or []); T, M = [x for x in L if not x.startswith(SO_PARA.split('%')[0])], [x[len(meu):] for x in L if x.startswith(meu)]   # as de todos · as pedidas a este robô (as pedidas a outro não vão)
        return '\n'.join([titulo] * bool(T or M) + ['- ' + x for x in T] + (['Pediu só a mim:'] + ['- ' + x for x in M] if M else []))
    N = dict.fromkeys(x for x in (a_.get('nome') if a_.get('pessoa') in (DE_OUTRA, DE_VARIAS) else '', a_.get('cita')) if x)
    return '\n\n'.join(t for t in [texto(P.get(aprende._chave(SENHOR)), 'COM QUEM EU FALO:')] + [texto(P.get(aprende._chave(n)), 'O QUE ELE CONTOU DE "%s":' % n) for n in N] if t)


def guarda_momento(frase, robo=None):
    """A ENTREGA, depois de responder: A FICHA GUARDA A INFORMAÇÃO, E NÃO A CONVERSA (dono 31/12; o desenho: o circuito, A MEMÓRIA, casa 2). A ficha DE UMA PESSOA (junta: 1) ganha o fato dela, quem quer que tenha respondido (de outra
    pessoa ou de um conjunto, fica escrito que foi o senhor quem contou). A ficha DO ASSUNTO ganha a informação que a fala trouxe (ouve_dela: contou), quando a Stella ouviu; a fala que só pergunta ou conversa não traz nenhuma
    ("nada"), e nenhuma ficha nasce dela. O que ELA respondeu não é copiado: está no histórico, palavra por palavra, e volta de lá para quem pensa (foi_dito) — até 31/12 ia para a ficha como 'a Stella respondeu: "…"', e o gosto que
    ela dizia voltava como coisa que ele tinha contado. A ficha nova nasce com ENDEREÇO: a categoria e o grupo que ele deu (junta: estante). Uma ficha por nome, as linhas na ordem em que aconteceram. Uma vez por fala."""
    a = _APONTADA.get(frase) or {}; nome, pessoa = a.get('nome'), a.get('pessoa'); contou = a.get('fato') if pessoa else a.get('contou')
    if not nome or not pessoa and (robo or casa.STELLA) != casa.STELLA: return
    import time; sys.path.insert(0, casa.memoria()); import aprende
    k = aprende._chave(nome); e = a.get('estante'); nada = not contou or contou.strip(' ."').lower() == 'nada'
    linhas = [] if nada else [(SO_PARA % a['so'] if a.get('so') else '') + contou + (' (o senhor contou)' if pessoa != DELE else '')] if pessoa else [contou]
    def poe(F):
        f = next((x for x in F if x.get('de') == VIVEU and aprende._chave(x['assunto']) == k and _e_pessoa(x) == bool(pessoa)), None); ja = list((f or {}).get('contou') or [])
        if not linhas or linhas[0] in ja: return None
        if not f: f = aprende._nasce(F, nome, casa.STELLA); f['de'] = VIVEU
        if pessoa: f['pessoa'] = pessoa
        if e and e[1] and not f.get('grupo'):   # o endereço: o grupo que já existe naquela categoria, escrito como está lá; senão, o novo
            g = next((x['grupo'] for x in F if x.get('de') == VIVEU and x.get('categoria') == e[0] and aprende._chave(x.get('grupo') or '') == aprende._chave(e[1])), e[1]); f['categoria'], f['grupo'], f['estante_de'] = e[0], g, 'intelecto'
        f['contou'] = ja + linhas if pessoa else (ja + linhas)[-CONTADO:]; f['em'] = time.strftime('%Y-%m-%dT%H:%M:%S'); return F
    aprende._muda_fichas(poe); _APONTADA[frase] = {}   # entregue: não se guarda outra vez
    if linhas: _MEXIDAS.append(nome)   # esta ficha ganhou linhas nesta conversa: é o motivo para a segunda cadeira olhá-la depois (o_que_vale)
    # ELE CORRIGIU (dono 31/12 06:36–07:52: "toda vez que ela corrige algo, ela TEM que corrigir" · "é a solução PERFEITA"): a leitura disse que esta fala corrige (de_quem: corrige), e o fato foi à ficha DA PESSOA — o lugar fixo, onde
    # a coisa errada também mora. A segunda cadeira recebe a linha nova já dita como correção (o_que_vale), em vez de ter de adivinhar qual das linhas corrige
    if linhas and pessoa and a.get('corrige'): _CORRIGIU[k] = linhas[0]


_CORRIGIU = {}   # {a ficha de uma pessoa: a linha que entrou nela como correção}: a segunda cadeira a lê com "O senhor corrigiu:" na frente, uma vez (o_que_vale)
_MEXIDAS, _ARRUMA, VALE = [], __import__('threading').Lock(), 'o-que-vale.jsonl'   # as fichas que ganharam linhas e ainda não foram olhadas · uma arrumação por vez · o registro do que ela faria, na caixa do PC
def mexidas():
    """as fichas que ganharam linhas desde a última vez, uma vez cada → os nomes (e a lista esvazia)"""
    L = list(dict.fromkeys(_MEXIDAS)); _MEXIDAS.clear(); return L


def o_que_vale(nome, log=print):
    """DEPOIS DA CONVERSA, A SEGUNDA CADEIRA OLHA A FICHA (dono 28/12 15:47 e 29/12 05:48–07:03; o desenho: o circuito, LEMBRAR): o mesmo Intelecto, ligado noutra porta e fora da placa (maior.FORA), lê a ficha que ganhou linhas e diz
    quais deixaram de valer (maior.vale) — e ELAS SAEM DA FICHA (dono 30/12 01:10: "Vamos experimentar. Implementa", depois de o livro reescrito ao pé da letra acertar 10 de 10 fichas inventadas; até ali ela só olhava). Nada se
    perde: o registro da caixa (VALE) guarda a ficha INTEIRA como era antes, e o que saiu. A ficha que ganhou linha enquanto ele lia fica como está e é lida de novo na próxima conversa. Uma por vez; a que chega com outra em curso espera a próxima conversa. Nunca derruba nada."""
    import time, subprocess; sys.path[:0] = [casa.memoria(), casa.cerebro(), casa.central()]; import aprende; from intelecto import maior
    f = next((a for a in aprende.fichas() if a.get('de') == VIVEU and aprende._chave(a['assunto']) == aprende._chave(nome)), None); L = list((f or {}).get('contou') or [])
    if not _ARRUMA.acquire(blocking=False): _MEXIDAS.append(nome); return
    if len(L) < 2: _ARRUMA.release(); return
    c = _CORRIGIU.pop(aprende._chave(nome), '')   # a linha que a leitura da fala disse ser uma correção: só na página que ele lê; a ficha guarda o fato, como sempre
    porta, t = maior.PORTA + 2, time.time()
    try:
        with maior.ligado(log=lambda *_: None, porta=porta, camadas=maior.FORA): r = maior.vale(f['assunto'], ['O senhor corrigiu: ' + x if x == c else x for x in L], porta)
        N = sorted({int(i) for i in r.get('nao_valem') or [] if 1 <= int(i) <= len(L)}) if r.get('corrigiu') == 'sim' else []
        with open(casa.pc_central(VALE), 'a', encoding='utf-8') as a: a.write(json.dumps({'em': time.strftime('%Y-%m-%dT%H:%M:%S'), 'ficha': f['assunto'], 'linhas': L, **({'ele_corrigiu': c} if c else {}), 'corrigiu': r.get('corrigiu'), 'o_que_vale': r.get('o_que_vale'), 'sairam': N, 's': round(time.time() - t, 1)}, ensure_ascii=False) + '\n')
        def tira(F):
            a = next((a for a in F if a.get('de') == VIVEU and aprende._chave(a['assunto']) == aprende._chave(nome)), None)
            if not a or list(a.get('contou') or []) != L: N.clear(); _MEXIDAS.append(nome); c and _CORRIGIU.setdefault(aprende._chave(nome), c); return None   # ela ganhou linha enquanto ele lia: os números já não são os mesmos
            a['contou'] = [x for i, x in enumerate(L, 1) if i not in N]; return F
        if N: aprende._muda_fichas(tira)
        log('a segunda cadeira leu a ficha "%s" (%d linhas) em %.0f s: %s' % (f['assunto'][:60], len(L), time.time() - t, 'saíram %s · vale: "%s"' % (', '.join('%d "%s"' % (i, L[i - 1][:50]) for i in N), str(r.get('o_que_vale'))[:120]) if N else 'nada deixou de valer'))
    except Exception as e: log('a segunda cadeira não leu a ficha "%s" (segue): %s' % (nome[:60], str(e)[:160]))
    finally:
        try:   # o programa é do Windows: o que o plantão ligou do Ubuntu só sai de verdade pelo Windows (como na medida de 28/12)
            import estuda
            for w in estuda._pids_windows('llama-server.exe*--port %d' % porta): subprocess.run(['taskkill.exe', '/PID', str(w), '/T', '/F'], capture_output=True)
        except Exception: pass
        _ARRUMA.release()


ESTUDADA = 0.5   # medido em 45 falas (26/12): cumprimento, carinho e conversa ficam abaixo; a pergunta de uma matéria, o cliente e o sentimento, acima


def estudou(frase, entendi='', n=2):
    """O QUE ELA ESTUDOU VEM JUNTO (dono 26/12 22:35: os estudos dela "não estão ajudando ela em nada agora, e é isso que precisamos resolver"): as páginas das aulas que servem ao que foi dito → [uma frase por página], a
    mais perto primeiro: vão à vontade da Stella com as lembranças (cerebro/livre.responde). A nota: a melhor linha da página, a página inteira, e a palavra rara que as duas têm; pela fala e pelo que ela entendeu, em
    média. O que não chega a ESTUDADA não vem: num bom-dia não há aula. Sem ela nesta máquina, ou sem o índice das aulas: nada."""
    import collections, numpy as np
    from intelecto.porta import palavras
    A = (ligado() or {}).get('aulas')
    if not A: return []
    if 'palavras' not in A: A['palavras'] = [palavras('%s %s' % x) for x in zip(A['aula'], A['texto'])]; A['conta'] = collections.Counter(w for x in A['palavras'] for w in x)
    T = [t for t in (frase, entendi) if t]; s = np.zeros(len(A['texto']))
    for t, v in zip(T, _VIVO['intelecto']['m'].encode([cl(t) for t in T], normalize_embeddings=True, show_progress_bar=False)):
        linha = np.full(len(s), -1.); np.maximum.at(linha, A['de'], A['linha'] @ v); w = palavras(t)
        s += (.6 * linha + .4 * (A['sentido'] @ v) + .1 * np.array([max((min(1, 3 / A['conta'][k]) for k in w & x), default=0) for x in A['palavras']])) / len(T)
    return ['na aula "%s" eu estudei: %s' % (A['aula'][i], ' '.join(str(A['texto'][i]).split())) for i in np.argsort(-s)[:n] if s[i] > ESTUDADA]


RARA = .35   # o peso de uma palavra = o quanto ela é rara no histórico, de 0 (está em todo momento) a 1 (num só): log(momentos / em quantos está) / log(momentos). Abaixo disto ela é de toda hora, e não conta
MESMA, PERTO = .7, .6   # a fala de antes é a MESMA pergunta de agora quando 7 em 10 palavras dela estão na de agora · e do histórico só vem o que chega a 6 décimos do que mais bate
DITO, DITO_SO_A_FALA = .6, 1.3   # quanto um momento guardado tem de bater para vir (a soma dos pesos das palavras em comum): com o que ELA quis lembrar, uma palavra rara basta; só com a fala dele, duas. Até 28/12 19:30 o peso era 3 / em quantos
# momentos a palavra está: um assunto falado sete vezes deixava de ser raro, e quanto mais se falava dele menos ele vinha (a caixa do teste: nada veio, e ela pediu ajuda)


def foi_dito(lembrar, frase='', n=3, robo=casa.STELLA):
    """O QUE FOI DITO, DO HISTÓRICO DA CONVERSA (28/12): a conversa inteira está guardada, palavra por palavra (memoria/conversa.py), e a mesa dela é pequena. Daqui vêm os MOMENTOS que batem com o que ela quis lembrar
    (a linha "lembrar" da vontade) e com a fala dele de agora, COMO FORAM DITOS: a fala dele e, junto, o que ela respondeu — uma ordem antiga sem a resposta parece ordem aberta (18:26) → [uma frase por momento], o que
    mais bate primeiro. Não depende da ficha (a instrução foi guardada numa, o pedido de reler apontado a outra: 18:37) nem de ela ter escrito do que lembrar (escreveu "nada" em três de três: 18:48–18:58).
    robo = QUEM LÊ (dono 30/12 05:42: "todos se transformaram em Stella"): "eu respondi" é só a resposta DELE; a de outro vem com o nome de quem a deu. Até aqui o "eu" era sempre a Stella: o Argus recebia as
    respostas dela como dele ("e eu respondi: Sou a Stella…"), e pensou "Eu sou a Stella, responsável por coordená-los"."""
    import collections, calendar, time, math
    from intelecto.porta import palavras
    wl, wf = palavras(lembrar or ''), palavras(frase or '')
    if not (wl or wf): return []
    sys.path.insert(0, casa.memoria()); import conversa
    agora = ' '.join((frase or '').split()); M = {}   # o momento = a hora da fala dele: {em: [a fala dele, a resposta]}
    for r in _cadernos(casa.STELLA):
        for x in conversa._todas(r):
            if (x.get('texto') or '').strip(): M.setdefault((r, x.get('em')), ['', ''])[x.get('de') != 'dono'] = ' '.join(re.sub(r'ARQUIVO\{[^}]*\}', '(uma foto)', x['texto']).split())
    L = list({v[0]: (k, v) for k, v in M.items() if v[0] != agora}.values()); P = [palavras(' '.join(v)) for _, v in L]; conta = collections.Counter(k for p in P for k in p)   # a mesma fala em dois cadernos é um momento só
    lg = math.log(max(2, len(L))); nota = lambda w, p: sum(v for v in (math.log(len(L) / conta[k]) / lg for k in w & p) if v >= RARA)   # palavra de toda hora não conta: muitas juntas somavam como uma rara (19:03)
    # A MESMA PERGUNTA FEITA ANTES NÃO É A FONTE (19:03: "para quem eu ligo na sexta?" trouxe a instrução E os pedidos de reler de antes, com o "não tenho" que ela tinha respondido, e ela repetiu o "não tenho"): o momento cuja fala
    # dele está quase toda dentro da fala de agora fica de fora; e só vem o que bate perto do que mais bate
    igual = lambda i: bool(wf) and len(palavras(L[i][1][0]) & wf) >= MESMA * max(1, len(palavras(L[i][1][0])))
    N = sorted(((nota(wl, p) + nota(wf, p) / 2, len(L[i][1][0]), i) for i, p in enumerate(P) if (nota(wl, p) >= DITO or nota(wf, p) >= DITO_SO_A_FALA) and not igual(i)), reverse=True)
    if not N: return []
    N = sorted((x for x in N if x[0] >= PERTO * N[0][0]), key=lambda x: str(L[x[2]][0][1]))[:n]   # A FONTE VEM ANTES DAS PERGUNTAS SOBRE ELA (19:21: a pergunta de antes, com o "não tenho" que ela respondeu, batia mais que a instrução, e ela foi atrás do "não tenho"): do que bate perto, o mais antigo primeiro
    def quando(em):
        try: return time.strftime('%d/%m às %H:%M', time.localtime(calendar.timegm(time.strptime(str(em)[:19], '%Y-%m-%dT%H:%M:%S'))))
        except ValueError: return str(em)[:16]
    # DE QUEM É CADA FRASE (dono 31/12 06:18–06:22: "Ele já me contou? Ele quem?" — o gosto que ELA tinha dito em 29/12, "o suco de laranja traz alegria e leveza", voltou nesta linha e ela o deu como coisa que ELE contou; e era desta
    # mesma linha que saía a fala recontada e a frase copiada): o momento vem como foi dito, e a linha DIZ de quem é cada parte. O começo de cada parte não muda (o livro de pensar e livre.tem_isso leem "e eu respondi:")
    def dela(i): return L[i][0][0] == robo
    return ['no histórico da conversa, em %s, %s%s' % (quando(L[i][0][1]), ' e '.join(x for x in ('o senhor disse: "%s"' % L[i][1][0][:600] if L[i][1][0] else '', '%s: "%s"' % ('eu respondi' if dela(i) else '%s respondeu' % L[i][0][0].capitalize(), L[i][1][1][:250]) if L[i][1][1] else '') if x),
            ' (a primeira fala é DELE; a segunda é %s)' % ('MINHA: fui eu que disse, com palavras minhas, e ele já leu' if dela(i) else 'de %s, e não minha nem dele' % L[i][0][0].capitalize()) if L[i][1][0] and L[i][1][1] else '') for _, _, i in N]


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
    é instantânea"): ela não lê nem escolhe; quem pega só o que precisa, e diz o que fazer, é o Intelecto. As ferramentas não são
    escritas na ficha: vêm da Fonte, as de cada um, cada uma na sua linha (ferramentas.lista — o lugar delas). As palavras continuam vindo da memória. Com uma aula aberta,
    a Elia leva o CUIDADO dela, que é só para ela ler.
    → o texto, ou '' (o robô ainda não tem essa parte na ficha: a montagem segue como antes)."""
    t = casa.personalidade(robo, falar=True) if robo else ''
    if not t: return ''
    sys.path.insert(0, casa.cerebro()); from fonte import ferramentas
    return '%s\n%s%s\n\n### Quais ferramentas pode usar (cada linha: "o nome" = o que ela faz)\n%s' % (
        robo.upper(), t, '\n\n### O cuidado de hoje (só para você ler: nunca diga)\n' + aula['cuidado'] if aula and aula.get('cuidado') else '', ferramentas.lista('\n', robo, aula))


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
