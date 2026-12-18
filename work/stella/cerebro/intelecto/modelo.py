import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O INTELECTO ENTENDE (dono 12/12, falas 343–344; o intelecto TREINADO desde 14/12, a parte C2 aprovada pelo dono 04:11).
# (16/12: na CONVERSA quem lê a frase é o INTELECTO MAIOR — maior.py. 17/12: daqui a conversa usa o CATÁLOGO — proximas(): o menor põe na mesa
# do maior as fichas mais próximas pelo sentido; não decide nada.)
# 1) O INTELECTO TREINADO (o menor): a base aberta multilingual-e5 treinada na escola (escola/treina.py) com a colheita lê a frase INTEIRA
#    — o contexto, não palavras soltas — e diz de que GAVETA ela é. A versão que vale mora no cérebro do PC (casa.pc_cerebro('intelecto'): a
#    meia precisão + as gavetas lidas + a régua da dúvida). Roda no PROCESSADOR, dentro da conversa (0,02–0,07 s por frase; não disputa a
#    placa com a voz; o mesmo código no PC e na nuvem). Sem ele (a nuvem por enquanto, o PC sem o torch), quem acha a gaveta são as
#    palavras (memoria/aprende._achados) — a reserva.
# 2) AS FORMAS E OS SENTIDOS (unidades: a matéria 1 de 12/12, que a escola ainda usa para juntar as situações repetidas da colheita —
#    escola/intelecto/colheita/juntar.py): cada palavra na forma base (simplemma, MIT) e os sentidos dela, os mesmos em pt e es (o Wordnet
#    aberto). O PERFIL de cada situação (os Perfis) saiu em 14/12: work/obsoletos/intelecto-perfis-ate-14-12.py.
import os, re, json, functools, collections, importlib.util
from .porta import lista, lingua, inteira

SENTIDOS_POR_PALAVRA = 3   # os sentidos mais comuns de cada forma (os raros enchem de ruído)
_WN = {}


def _wn(lg):
    if lg not in _WN:
        try:
            import wn
            wn.config.data_directory = os.environ.get('STELLA_WN') or os.path.join(os.path.expanduser('~'), '.stella', 'wn')
            _WN[lg] = wn.Wordnet('omw-%s:1.4' % lg)
        except Exception: _WN[lg] = None
    return _WN[lg]


@functools.lru_cache(maxsize=200000)
def forma(w, lg):
    """a forma base, COM acento (o dicionário de sentidos tem os acentos: "rápido")"""
    try:
        import simplemma; return simplemma.lemmatize(w, lang=(lg, 'es' if lg == 'pt' else 'pt')).lower()
    except Exception: return w


@functools.lru_cache(maxsize=200000)
def sentidos(w, lg):
    """os sentidos de uma palavra: o id do sentido sem a língua ('01146732-a'), o mesmo em pt e es"""
    W = _wn(lg)
    if W is None: return ()
    try: return tuple(s.id.split('-', 2)[-1] for s in W.synsets(w)[:SENTIDOS_POR_PALAVRA])
    except Exception: return ()


def unidades(frase, lg=None):
    """o que a frase diz, em unidades: a FORMA de cada palavra ('f:ir', sem acento) e os SENTIDOS dela ('s:01146732-a') — os da palavra
    como veio E os da forma ("agradecido" é adjetivo; a forma, "agradecer", é verbo: os dois contam). As palavras que contam são as do
    intelecto (porta.lista: as abreviações por extenso, sem as vazias); o acento fica para o dicionário."""
    lg = lg or lingua(frase) or 'pt'; U = []; F = []
    ok = collections.Counter(lista(frase))
    for w0 in re.findall(r'[^\W\d_]+|\d+', (frase or '').lower()):
        k = casa.sem_acento(inteira(w0)); k1 = k[:-1] if len(k) > 4 and k.endswith('s') else k
        if not ok.get(k1): continue
        ok[k1] -= 1; w = w0 if k == casa.sem_acento(w0) else k
        f = forma(w, lg); F.append(casa.sem_acento(f)); U.append('f:' + F[-1])
        U += ['s:' + x for x in dict.fromkeys(sentidos(w, lg) + sentidos(f, lg))]
    return U


# ── 1) O INTELECTO TREINADO ──────────────────────────────────────────────────────────────────────────────────────────────────────────
PESO_CENTRO = 0.7   # a nota de uma gaveta = 0,7 · o centro das frases dela + 0,3 · o contexto dela (o melhor jeito do teste de 12/12)


def cl(t): return 'query: ' + (t or '').replace('{robo}', '').strip(' ,')   # como a base e5 lê uma frase (o treino e a leitura iguais)


def notas(V, q, robo, quem='dono'):
    """A NOTA DE CADA GAVETA para uma frase lida (q), num lugar só (a conversa, o exame e a régua da escola): 0,7 · o centro + 0,3 · o
    contexto; só as gavetas DE QUEM vai responder (o ofício dele e o de todos) e PARA QUEM fala (casa.ve: cada um só recebe o que foi
    escrito para ele ou para todos; '' = sem dizer = do dono)."""
    import numpy as np
    s = PESO_CENTRO * (V['centro'] @ q) + (1 - PESO_CENTRO) * (V['contexto'] @ q)
    if robo != casa.TODOS: s = np.where((V['oficio'] == robo) | (V['oficio'] == casa.TODOS), s, -9)
    s = np.where(np.isin(V['para'], [p for p in casa.ve(quem) if p is not None]), s, -9)
    return s


def carrega(pasta=None, dispositivo=None):
    """o intelecto do cérebro (a meia) → (a pasta, o modelo). dispositivo None = a placa se houver (a escola); 'cpu' = o processador (a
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


def guarda(modelo, pasta):
    """guarda o Intelecto numa pasta: o modelo como sempre foi (quem o abre sem as camadas lê o de antes) + as camadas novas à parte
    (CAMADAS) — o carrega junta os dois. Sem camadas: só o modelo."""
    import torch
    L = [c for c in modelo[0].auto_model.encoder.layer if hasattr(c.output, 'sobe')]
    novas = torch.nn.ModuleList(c.output for c in L)
    for c in L: c.output = c.output.saida   # o modelo volta ao desenho de origem só para ser gravado
    try: modelo.save(pasta)
    finally:
        for c, n in zip(L, novas): c.output = n
    if L: torch.save({k: v for k, v in novas.state_dict().items() if not k.split('.')[1] == 'saida'}, os.path.join(pasta, CAMADAS))


_VIVO = globals().get('_VIVO') or {}   # o intelecto ligado na conversa (a ponte recarrega o código: o intelecto fica na memória)


def _marca(pasta):
    """o que diz se o intelecto do cérebro mudou — (o modelo, o catálogo: as gavetas e a régua) — e se o torch está instalado"""
    try: A = sorted((f, os.path.getmtime(os.path.join(pasta, f))) for f in os.listdir(pasta) if f.endswith(('.safetensors', '.npz', '.json', '.pt')))
    except OSError: A = []
    cat = lambda f: f.endswith('.npz') or f == 'regua.json'
    return tuple(x for x in A if not cat(x[0])), tuple(x for x in A if cat(x[0])), importlib.util.find_spec('sentence_transformers') is not None


def ligado():
    """O MENOR LIGADO: o leitor rápido (no processador) e o CATÁLOGO da memória (as gavetas: a impressão do sentido de cada ficha —
    escola/treina.todas_gavetas, refeitas quando a memória muda). Na CONVERSA ele só põe as candidatas na mesa do MAIOR (proximas, abaixo; dono
    17/12 14:06 "vamos usar o menor, da forma que você disse") — quem lê e escolhe é o maior (15/12 12:46: sozinho, "esse intelecto menor foi
    um fracasso"). A escola o usa para comparar. → {'m', 'gavetas': {língua: V}, 'regua'} (liga uma vez; o catálogo mudou = só ele é relido)
    ou None (sem ele, sem a régua medida, sem o torch)."""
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
def _proximas(frase, robo, quem, n, marca):
    import numpy as np, time
    L = _VIVO['intelecto']; V = L['gavetas'].get(lingua(frase) or 'pt'); t = time.time()
    if V is None: return (), 0.0
    s = notas(V, L['m'].encode([cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0], robo, quem)
    return tuple(str(V['nomes'][i]) for i in np.argsort(-s)[:n] if s[i] > -9), time.time() - t


def proximas(frase, robo, quem='dono', n=14):
    """O CATÁLOGO DA MEMÓRIA (dono 17/12 13:48–14:06: "uma biblioteca organizada, de fácil acesso e que é fácil de se guiar"): a frase é
    comparada PELO SENTIDO com todas as fichas de quem vai responder e para quem fala, na língua dela, de uma vez e sem leitura → os nomes das
    n fichas mais próximas (o assunto de cada uma: a chave da memória), a mais perto primeiro. None = sem o catálogo (a nuvem, o PC sem o torch)."""
    if not ligado(): _VIVO['catalogo'] = 'sem o catálogo' + (' (%s)' % _VIVO['erro'] if _VIVO.get('erro') else '') + ' · '; return None
    N, seg = _proximas(frase or '', robo, quem, n, _VIVO.get('marca'))
    _VIVO['catalogo'] = 'o catálogo trouxe %d em %.2f s · ' % (len(N), seg)
    return list(N)


def catalogo():
    """o que o catálogo fez com a última frase (vai ao registro da conversa, na frente do que o maior leu: maior.ultima)"""
    return _VIVO.get('catalogo') or ''
