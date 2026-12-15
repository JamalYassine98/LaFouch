import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O INTELECTO ENTENDE (dono 12/12, falas 343–344; o intelecto TREINADO desde 14/12, a parte C2 aprovada pelo dono 04:11).
# 1) O INTELECTO TREINADO (gaveta, abaixo): a base aberta multilingual-e5 treinada na escola (escola/treina.py) com a colheita lê a frase INTEIRA
#    — o contexto, não palavras soltas — e diz de que GAVETA ela é. A versão que vale mora no cérebro do PC (casa.pc_cerebro('intelecto'): a
#    meia precisão + as gavetas lidas + a régua da dúvida). Roda no PROCESSADOR, dentro da conversa (0,02–0,07 s por frase; não disputa a
#    placa com a voz; o mesmo código no PC e na nuvem). Sem ele (a nuvem por enquanto, o PC sem o torch), quem acha a gaveta são as
#    palavras (memoria/aprende._achados) — a reserva.
# 2) AS FORMAS E OS SENTIDOS (unidades: a matéria 1 de 12/12, que a escola ainda usa para juntar as situações repetidas da colheita —
#    escola/intelecto/colheita/juntar.py): cada palavra na forma base (simplemma, MIT) e os sentidos dela, os mesmos em pt e es (o Wordnet
#    aberto). O PERFIL de cada situação (os Perfis) saiu em 14/12: work/obsoletos/intelecto-perfis-ate-14-12.py.
import os, re, json, functools, collections, importlib.util
from .porta import lista, lingua, _ABREV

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
        k = casa.sem_acento(w0); k = _ABREV.get(k, k); k1 = k[:-1] if len(k) > 4 and k.endswith('s') else k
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
    contexto; só as gavetas DE QUEM vai responder (o ofício dele e o de todos) e PARA QUEM fala (casa.VE_O_CLIENTE: o cliente só vê o que
    é para ele ou para os dois; o dono vê tudo)."""
    import numpy as np
    s = PESO_CENTRO * (V['centro'] @ q) + (1 - PESO_CENTRO) * (V['contexto'] @ q)
    if robo != casa.TODOS: s = np.where((V['oficio'] == robo) | (V['oficio'] == casa.TODOS), s, -9)
    if quem != 'dono': s = np.where(np.isin(V['para'], casa.VE_O_CLIENTE), s, -9)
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
    """o que diz se o intelecto do cérebro mudou: o modelo, as gavetas, a régua — e se o torch está instalado"""
    try: arqs = tuple(sorted((f, os.path.getmtime(os.path.join(pasta, f))) for f in os.listdir(pasta) if f.endswith(('.safetensors', '.npz', '.json', '.pt'))))
    except OSError: arqs = ()
    return arqs, importlib.util.find_spec('sentence_transformers') is not None


LIGADO = False   # O INTELECTO MENOR ESTÁ DESLIGADO (dono 15/12 12:46: "o intelecto não interpreta nada, esse intelecto menor foi um fracasso" ·
                 # "Desativa ele"): na conversa vale a reserva das palavras, como já era sem ele. A escola (carrega, notas) não muda. Religar = True.


def ligado():
    """o intelecto do cérebro, pronto para ler (liga uma vez; liga de novo se o cérebro mudou) → {'m', 'gavetas': {língua: V}, 'regua'} ou
    None (desligado pelo dono, sem o intelecto, sem a régua medida, sem o torch: as palavras respondem)."""
    if not LIGADO: return None
    pasta = os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto'); mk = _marca(pasta)
    if _VIVO.get('marca') == mk: return _VIVO.get('intelecto')
    _VIVO.clear(); _VIVO['marca'] = mk
    if not (mk[1] and os.path.isfile(os.path.join(pasta, 'regua.json'))): return None
    try:
        import numpy as np
        regua = json.load(open(os.path.join(pasta, 'regua.json'), encoding='utf-8')); _, m = carrega(pasta, 'cpu'); G = {}
        for lg in regua:
            z = np.load(os.path.join(pasta, 'gavetas-%s.npz' % lg)); G[lg] = {k: z[k].astype(np.float32) if z[k].dtype.kind == 'f' else z[k] for k in z.files}
        _VIVO['intelecto'] = {'m': m, 'gavetas': G, 'regua': regua}
    except Exception as e: _VIVO['erro'] = '%s: %s' % (type(e).__name__, e); return None
    return _VIVO['intelecto']


@functools.lru_cache(maxsize=256)
def _le(frase, robo, quem, marca):
    import numpy as np
    L = ligado(); lg = lingua(frase) or 'pt'
    V, R = (L['gavetas'].get(lg), L['regua'].get(lg)) if L else (None, None)
    if V is None or not R: return None
    s = notas(V, L['m'].encode([cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0], robo, quem); i = np.argsort(-s)[:2]
    def qual(k): sit, of, lgg = str(V['nomes'][k]).split('|'); return {'situacao': sit, 'oficio': of, 'lingua': lgg, 'para': str(V['para'][k]) or None}
    g = dict(qual(i[0]), nota=round(float(s[i[0]]), 3), margem=round(float(s[i[0]] - s[i[1]]), 3), segunda=qual(i[1]))   # a segunda: entre quais ele hesitou
    return g, s[i[0]] >= R['minimo'] and s[i[0]] - s[i[1]] >= R['margem']   # A RÉGUA DA DÚVIDA: sem certeza, não diz


def gaveta(frase, robo, quem='dono'):
    """DE QUE GAVETA É A FRASE (a conversa: memoria/aprende._achados) → {'situacao', 'oficio', 'lingua', 'para', 'nota'} quando o intelecto
    tem certeza (a régua da dúvida, medida na escola: errar ≤ 5%), ou None (dúvida, ou sem o intelecto: vale a reserva das palavras)."""
    _VIVO['hesitou'] = None
    if not ligado(): _VIVO['ultima'] = 'desligado' + (' (%s)' % _VIVO['erro'] if _VIVO.get('erro') else ''); return None
    r = _le(frase or '', robo, quem, _VIVO.get('marca'))
    if not r: _VIVO['ultima'] = 'sem gaveta nesta língua'; return None
    g, certo = r
    _VIVO['ultima'] = '%s %s (nota %.3f, margem %.3f)' % ('leu' if certo else 'DÚVIDA, o mais perto:', g['situacao'], g['nota'], g['margem'])
    _VIVO['hesitou'] = None if certo else [g, g['segunda']]
    return g if certo else None


def hesitou():
    """A DÚVIDA DO INTELECTO VIRA ESTUDO (dono 14/12 23:56: "quando ele diz dúvida, você atende as dúvidas dele?"): as duas gavetas entre
    as quais ele hesitou na última frase lida (a mais perto e a segunda), ou None (leu com certeza, ou não leu). A conversa guarda no caso;
    o Estuda pergunta "é a X ou a Y?" e a resposta volta a ele como aula (memoria/estudo.lista e faz_escolha)."""
    return _VIVO.get('hesitou')


def ultima():
    """o que o intelecto fez com a última frase (o registro da conversa: a prova na mesa mostra se foi ele ou as palavras)"""
    return _VIVO.get('ultima') or 'não leu'
