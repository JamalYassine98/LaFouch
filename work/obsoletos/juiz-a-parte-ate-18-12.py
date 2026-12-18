import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O JUIZ À PARTE (dono 17/12 21:43–21:47: "a saída é uma só, ver alternativas para lora" · "vamos com esse juiz, tira o lora"; a pesquisa e o
# porquê: memoria/planos/argus.md, "alternativas ao LoRA para o Intelecto maior"). O JUIZ é um leitor pequeno, SEPARADO do Intelecto maior,
# que lê a frase do cliente e UMA ficha juntas e diz quanto a ficha responde à frase — a peça que aprende com as correções no lugar do LoRA,
# sem tocar na cabeça do maior (que por isso não tem o que esquecer). A base: BAAI/bge-reranker-v2-m3 (aberto, Apache 2.0, várias línguas,
# 0,6 bi de parâmetros), baixado uma vez para a escola do PC (candidatos\). TUDO AQUI É ESCOLA: nada vai ao cérebro, a conversa não muda.
#   python3 juiz.py pronto   PASSO 1 (17/12, medido): o juiz como veio, sem treino, nas 1.000 perguntas da prova da lista em que ela pura
#                            fez 860 — pura + o juiz confere 425 × 425 na 2ª metade (ganho zero); o juiz sozinho 376 (pior).
#   python3 juiz.py treina   PASSO 2 (dono 18/12 05:06 "sim"): a BASE PARADA e só o TOPO aprende (as últimas TOPO camadas + a cabeça) — o
#                            jeito que o menor já usa e que quase não esquece. Cada pergunta dá 6 pares frase × ficha: a ficha certa
#                            vale 1, as outras 0; "nenhuma serve" = as seis valem 0. MEDE nas 1.000 primeiras lições, que ele nunca vê
#                            (as mesmas do passo 1 e dos 860 dela pura). Medido 18/12 05:12 com 3 voltas nas lições 1.001–2.800 e a
#                            régua das 2.801–3.000: pura 860 → pura + o juiz confere 878 (2ª metade: 446 de 500).
#                            MAIS VOLTAS + TODAS AS LIÇÕES + A RÉGUA (dono 18/12 05:24): as 2.000 lições fora da prova entram TODAS no
#                            treino. Para saber quantas voltas dar sem gastar lição nenhuma, elas se dividem em DOBRAS partes: cada
#                            parte é julgada por um juiz que estudou só as outras — a volta em que esses juízes mais acertam é a que
#                            vale; aí o juiz final estuda as 2.000 com esse número de voltas. A RÉGUA: a de 05:12 saiu dura demais
#                            (0,08 × 0,013) porque foi escolhida com a resposta dela NA AULA, e na prova (e na conversa) ela responde
#                            PURA; a régua certa escolhe-se com a resposta pura — CRUZADA: a de cada metade da prova vale na outra.
#   python3 juiz.py treina entende [voltas]   A PROVA DO "A" (dono 18/12: "é como se o juiz e o intelecto da stella fossem separados" · "esse
#                            juiz é parte do intelecto" · "pq não ambas?"): o juiz passa a LER O QUE ELA ENTENDEU — a interpretação e o
#                            assunto do pedido que o maior já escreve a cada pergunta (nas lições: a resposta dela na aula; na prova: a
#                            resposta dela pura) vão junto com a fala. Só esses dois campos: os que falam da candidata que ela escolheu
#                            ficam de fora (seria soprar a resposta). Com [voltas] dado, não reparte as lições para escolher as voltas.
#                            Fica em situacao-entende.pt; o juiz de antes não é tocado. É prova de ESCOLA, não é para a conversa.
#   python3 juiz.py guardada O JUIZ NA PROVA GUARDADA (dono 18/12: aperfeiçoar o juiz "para o intelecto poder avançar"; o passo 2 dele: fichas nunca
#                            vistas): as 300 perguntas que a escola separou para ninguém estudar (lora/situacao/rotulos-prova.jsonl — nenhuma
#                            fala das lições, nenhuma situação certa estudada). Precisa da resposta dela PURA com a certeza nessas 300
#                            (mede_dentro.py certeza 300 guardada, antes). A régua do juiz vem de FORA: a melhor nas 1.000 da lista. Conta
#                            quatro leituras: ela pura · pura + a DÚVIDA dela (a que a conversa usa desde 18/12, maior.DUVIDA) · pura + o juiz
#                            · as duas juntas — o que o juiz ainda acrescenta por cima da dúvida é o que diz o que aperfeiçoar nele.
#   python3 juiz.py derruba  POR QUE ELE DERRUBA O QUE ELA ACERTOU (dono 18/12: "não devíamos primeiro ver pq o juiz derruba o q ela acertou?"):
#                            só LÊ — o juiz guardado dá as notas das 1.000 da prova e mostra, uma a uma, as que ela acertou e ele passou
#                            para "nenhuma" (a fala, a ficha certa e a nota dela, as outras cinco, se o par coube nas LETRAS).
# As três leituras da medida: ela pura · ela pura + o juiz CONFERE (a ficha que ela escolheu tem nota abaixo da régua → "nenhuma") · o juiz
# SOZINHO (a ficha de maior nota, se passa da régua; senão "nenhuma"). Pedido "estuda" (matéria intelecto).
import os, re, json, glob, copy, random

JUIZ = ('bge-reranker-v2-m3', 'BAAI/bge-reranker-v2-m3')   # a pasta dele na escola do PC (candidatos\) · de onde vem
TOPO, LETRAS, EPOCAS, LOTE, DOBRAS = 4, 96, 8, 32, 4       # as camadas de cima que aprendem · o tamanho do par (tokens) · o máximo de voltas · os pares por passo · as partes das lições
diz = lambda *a: print(*a, flush=True)


def pasta():
    p = casa.pc_escola('candidatos', JUIZ[0], materia='intelecto')
    if not os.path.isfile(os.path.join(p, 'config.json')):
        from huggingface_hub import snapshot_download
        diz('baixando o juiz %s para %s (uma vez só, ~2,3 GB)' % (JUIZ[1], p)); snapshot_download(JUIZ[1], local_dir=p, allow_patterns=['*.json', '*.safetensors', '*.model', '*.txt'])
    return p


def pares(q, entendeu=None):
    """uma pergunta da situação → (a fala do cliente, [(o número, o texto da ficha)] das 6 candidatas). entendeu = a resposta do maior a esta
    pergunta: a fala leva junto o que ELA entendeu (a interpretação e o assunto do pedido — nada sobre a candidata que ela escolheu)."""
    C = re.findall(r'\[(\d)\] (\S+) — ([^\n]+)', q['frase']); assert len(C) == 6, q['frase']; fala = re.search(r'cliente: (.*)', q['frase']).group(1)
    if entendeu is not None: fala = '%s — ela entendeu: %s (%s)' % (fala, str(entendeu.get('interpretacao') or '').strip(), str(entendeu.get('assunto_do_pedido') or '').strip())
    return fala, [(k, '%s. %s' % (n.replace('-', ' '), a)) for k, n, a in C]


def da_prova(qual='lista'):
    """as 1.000 perguntas da prova da lista com a resposta dela PURA (a régua consertada, 17/12 20:07) → (as perguntas, o gabarito, a decisão dela).
    qual='guardada': as 300 da PROVA GUARDADA (as situações que nenhum estudo vê) → (as perguntas, o gabarito, None em cada: a resposta
    dela pura nelas é quem mede que tira — escola/mede_dentro.py certeza)."""
    if qual == 'guardada':
        N = [json.loads(l) for l in open(casa.pc_escola('lora', 'situacao', 'rotulos-prova.jsonl', materia='intelecto'), encoding='utf-8')]
        diz('a prova GUARDADA: rotulos-prova.jsonl (%d perguntas)' % len(N)); return N, [q['gabarito']['numero'] for q in N], [None] * len(N)
    arq = sorted(a for a in glob.glob(os.path.join(casa.pc_escola('lora', 'situacao', 'treino', materia='intelecto'), 'nota-treino-*.json')) if 'fechado' not in a)[-1]
    N = json.load(open(arq, encoding='utf-8')); diz('a prova: %s (%d perguntas)' % (os.path.basename(arq), len(N)))
    return N, [q['gabarito']['numero'] for q in N], [str(q['sem']['resposta'].get('mais_proxima')) if q['sem']['resposta'].get('bate') == 'sim' else '0' for q in N]


def conta(S, g, ela, AB, nome_da_regua):
    """as três leituras. AB = [(A, B)…]: a régua escolhida em A conta em B (escolher e contar nas mesmas perguntas seria enganar); com os dois
    pares cruzados [(A, B), (B, A)] a soma é a prova inteira. S = as 6 notas de cada pergunta. Devolve a régua de cada leitura (uma por par)."""
    confere = lambda i, t: ela[i] if ela[i] == '0' or S[i][int(ela[i]) - 1] >= t else '0'
    def sozinho(i, t): k = max(range(6), key=lambda j: S[i][j]); return str(k + 1) if S[i][k] >= t else '0'
    T = sorted({round(x, 4) for s in S for x in s}); T = T[::max(1, len(T) // 400)]
    certas = lambda d, I, t=None, tipo=None: sum((d(i, t) if t is not None else d[i]) == g[i] for i in I if tipo is None or (g[i] == '0') == tipo)
    quantas = lambda tipo=None: sum(1 for _A, B in AB for i in B if tipo is None or (g[i] == '0') == tipo)
    def linha(nome, d, R=None):
        c = lambda tipo=None: sum(certas(d, B, None if R is None else R[k], tipo) for k, (_A, B) in enumerate(AB))
        diz('   %-28s %3d de %d · a situação estava na lista: %3d de %d · não estava: %3d de %d%s' % (nome, c(), quantas(), c(False), quantas(False), c(True), quantas(True),
            '' if R is None else ' · régua ' + ' e '.join('%.4f' % t for t in R)))
    diz('%d perguntas (a régua escolhida %s):' % (quantas(), nome_da_regua)); linha('ela pura', ela); R = {}
    for nome, d in (('ela pura + o juiz confere', confere), ('o juiz sozinho', sozinho)):
        R[nome] = [max(T, key=lambda t: certas(d, A, t)) for A, _B in AB]; linha(nome, d, R[nome])
    return R


def pronto():
    from sentence_transformers import CrossEncoder
    m = CrossEncoder(pasta(), max_length=256); N, g, ela = da_prova(); P = [pares(q) for q in N]
    S = m.predict([(fala, t) for fala, C in P for _k, t in C], batch_size=64, show_progress_bar=False); S = [[float(x) for x in S[6 * i:6 * i + 6]] for i in range(len(N))]
    meio = len(N) // 2; conta(S, g, ela, [(range(meio), range(meio, len(N)))], 'na primeira metade')


def liga():
    """o juiz como veio, na placa → (torch, dev, tok, o juiz inteiro, K = onde começa o topo, base(), acima())"""
    import torch
    from transformers import AutoTokenizer, AutoModelForSequenceClassification
    dev = 'cuda' if torch.cuda.is_available() else 'cpu'; p = pasta(); tok = AutoTokenizer.from_pretrained(p)
    m = AutoModelForSequenceClassification.from_pretrained(p, torch_dtype=torch.float16 if dev == 'cuda' else torch.float32).to(dev).eval()
    K = len(m.roberta.encoder.layer) - TOPO; diz('o juiz: %d camadas, as %d de cima aprendem · %s' % (K + TOPO, TOPO, dev))
    def base(P):   # a BASE PARADA lida uma vez: o que sai da camada K para cada par (guardado na memória do PC, não na placa)
        H, M = [], []
        for i in range(0, len(P), 64):
            e = tok([a for a, _b in P[i:i + 64]], [b for _a, b in P[i:i + 64]], truncation=True, max_length=LETRAS, padding='max_length', return_tensors='pt').to(dev)
            with torch.no_grad(): h = m.roberta(**e, output_hidden_states=True).hidden_states[K]
            H.append(h.to('cpu', torch.float16)); M.append(e['attention_mask'].to('cpu').bool())
        return torch.cat(H), torch.cat(M)
    def acima(h, mask, topo, cab):   # o TOPO que aprende: as últimas camadas + a cabeça → a nota (antes do 0–1)
        h = h.to(dev, torch.float32); ext = (~mask.to(dev))[:, None, None, :].to(h.dtype) * torch.finfo(h.dtype).min
        for l in topo:
            o = l(h, attention_mask=ext); h = o[0] if isinstance(o, (tuple, list)) else o
        return cab(h).squeeze(-1)
    return torch, dev, tok, m, K, base, acima


def treina(modo=None, voltas=None):
    global LETRAS
    entende = modo == 'entende'; assert modo in (None, 'entende'), modo; voltas = int(voltas) if voltas else None
    if entende: LETRAS = 128   # o par ficou maior: a fala + o que ela entendeu
    torch, dev, tok, m, K, base, acima = liga()
    topo = copy.deepcopy(m.roberta.encoder.layer[K:]).float(); cab = copy.deepcopy(m.classifier).float()
    # a conferência: o topo à mão dá a mesma nota que o juiz inteiro? (se não der, a conta acima está errada para esta versão do programa)
    L = [json.loads(l) for l in open(casa.pc_escola('lora', 'situacao', 'rotulos-treino.jsonl', materia='intelecto'), encoding='utf-8')]
    am = [(pares(q)[0], t) for q in L[:4] for _k, t in pares(q)[1]]; e = tok([a for a, _ in am], [b for _, b in am], truncation=True, max_length=LETRAS, padding='max_length', return_tensors='pt').to(dev)
    with torch.no_grad(): inteiro = m(**e).logits.squeeze(-1).float().cpu(); h, mk = base(am); meu = acima(h, mk, topo.eval(), cab.eval()).cpu()
    dif = float((inteiro - meu).abs().max()); diz('conferência do topo à mão × o juiz inteiro: maior diferença %.3f (notas de %.2f a %.2f)' % (dif, float(inteiro.min()), float(inteiro.max())))
    if dif > 0.6: sys.exit('o topo à mão não reproduz o juiz inteiro: paro antes de treinar')
    N, g, ela = da_prova(); assert [q['frase'] for q in N] == [q['frase'] for q in L[:len(N)]], 'a prova não são as primeiras lições'
    def monta(Q, E): P = [pares(q, e if entende else None) for q, e in zip(Q, E)]; return [(fala, t) for fala, C in P for _k, t in C], [1.0 if k == q['gabarito']['numero'] else 0.0 for q, (_f, C) in zip(Q, P) for k, _t in C]
    li = L[len(N):]; Pli, Yli = monta(li, [q['resposta'] for q in li]); Pte, _ = monta(N, [q['sem']['resposta'] for q in N])
    if entende: diz('o juiz lê o que ela entendeu · um par: %s | %s · pares que passam de %d tokens: %d de %d' % (Pte[0][0], Pte[0][1], LETRAS, sum(len(tok(a, b)['input_ids']) > LETRAS for a, b in Pli + Pte), len(Pli) + len(Pte)))
    diz('lições do treino: TODAS as %d fora da prova (%d pares, %d certos), em %d partes · da medida: %d' % (len(li), len(Pli), int(sum(Yli)), DOBRAS, len(N)))
    Hli, Mli = base(Pli); Hte, Mte = base(Pte); del m; torch.cuda.empty_cache() if dev == 'cuda' else None
    como_veio = (copy.deepcopy(topo.state_dict()), copy.deepcopy(cab.state_dict())); topo.to(dev); cab.to(dev); Y = torch.tensor(Yli)
    def notas(H, M):
        topo.eval(); cab.eval(); out = []
        with torch.no_grad():
            for i in range(0, len(H), 128): out.append(torch.sigmoid(acima(H[i:i + 128], M[i:i + 128], topo, cab)).cpu())
        s = torch.cat(out).tolist(); return [s[6 * i:6 * i + 6] for i in range(len(s) // 6)]
    dos_pares = lambda Q: [6 * q + j for q in Q for j in range(6)]   # as lições → os 6 pares de cada uma
    gli = [q['gabarito']['numero'] for q in li]; ela_li = [str(q['resposta'].get('mais_proxima')) if q['resposta'].get('bate') == 'sim' else '0' for q in li]
    def sozinho(S):   # o juiz sozinho, na melhor régua, nas lições → (as certas, a régua)
        T = sorted({round(x, 3) for s in S for x in s}); dec = lambda s, t: (lambda k: str(k + 1) if s[k] >= t else '0')(max(range(6), key=lambda j: s[j]))
        return max((sum(dec(s, t) == gi for s, gi in zip(S, gli)), t) for t in T)
    perda = torch.nn.BCEWithLogitsLoss(pos_weight=torch.tensor(3.0, device=dev))
    def aprende(Q, voltas, cada):   # o topo começa SEMPRE do juiz como veio e estuda as lições Q; cada(volta, perda) ao fim de cada volta
        topo.load_state_dict(como_veio[0]); cab.load_state_dict(como_veio[1]); R = random.Random(7); I = dos_pares(Q)
        opt = torch.optim.AdamW([{'params': topo.parameters(), 'lr': 2e-5}, {'params': cab.parameters(), 'lr': 1e-4}], weight_decay=0.01)
        for ep in range(1, voltas + 1):
            topo.train(); cab.train(); R.shuffle(I); soma = 0.0
            for b in range(0, len(I), LOTE):
                ix = torch.tensor(I[b:b + LOTE]); z = acima(Hli[ix], Mli[ix], topo, cab); l = perda(z, Y[ix].to(dev)); opt.zero_grad(); l.backward()
                torch.nn.utils.clip_grad_norm_(list(topo.parameters()) + list(cab.parameters()), 1.0); opt.step(); soma += float(l)
            cada(ep, soma / (len(I) / LOTE))
    diz('antes de treinar · nas %d lições, o juiz sozinho: %d' % (len(li), sozinho(notas(Hli, Mli))[0]))
    de_fora = None
    if not voltas:
        # QUANTAS VOLTAS: cada parte das lições julgada, volta a volta, por um juiz que estudou só as outras partes
        de_fora = {ep: [None] * len(li) for ep in range(1, EPOCAS + 1)}
        for d in range(DOBRAS):
            fora = [q for q in range(len(li)) if q % DOBRAS == d]; ix = torch.tensor(dos_pares(fora)); Hf, Mf = Hli[ix], Mli[ix]
            def cada(ep, p):
                for q, s in zip(fora, notas(Hf, Mf)): de_fora[ep][q] = s
                diz('parte %d de %d, volta %d: perda %.4f' % (d + 1, DOBRAS, ep, p))
            aprende([q for q in range(len(li)) if q % DOBRAS != d], EPOCAS, cada)
        V = {ep: sozinho(de_fora[ep]) for ep in de_fora}
        for ep in V: diz('%d volta(s): nas %d lições, cada uma julgada por um juiz que NÃO a estudou, o juiz sozinho: %d (régua %.3f)' % (ep, len(li), V[ep][0], V[ep][1]))
        voltas = max(V, key=lambda ep: (V[ep][0], -ep)); diz('as voltas que valem: %d · o juiz final estuda as %d lições' % (voltas, len(li)))
    aprende(range(len(li)), voltas, lambda ep, p: diz('o juiz final, volta %d: perda %.4f' % (ep, p)))
    S = notas(Hte, Mte); meio = len(N) // 2; A, B = range(meio), range(meio, len(N))
    diz('==== O JUIZ TREINADO, nas 1.000 perguntas que ele nunca viu (ela pura: 860 · o juiz de 18/12 05:12: confere 446 de 500 e 878 de 1.000; sozinho 415 e 843)')
    conta(S, g, ela, [(A, B)], 'na primeira metade — a mesma conta dos 446 de 500')
    rc = conta(S, g, ela, [(A, B), (B, A)], 'CRUZADA, com a resposta dela PURA: a de cada metade vale na outra — a régua certa')
    rf = conta(de_fora[voltas] + S, gli + g, ela_li + ela, [(range(len(li)), range(len(li), len(li) + len(N)))], 'nas %d lições fora da prova, com a resposta dela NA AULA — a mesma conta dos 878' % len(li)) if de_fora else None
    sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True)
    nome = 'situacao-entende' if entende else 'situacao'
    torch.save({'topo': topo.state_dict(), 'cab': cab.state_dict(), 'K': K, 'voltas': voltas, 'reguas': {'cruzada': rc, 'de_fora': rf}, 'base': JUIZ[1], 'letras': LETRAS}, os.path.join(sai, nome + '.pt'))
    json.dump({'reguas': rc['ela pura + o juiz confere'], 'gabarito': g, 'ela': ela, 'notas': S}, open(os.path.join(sai, nome + '-notas.json'), 'w', encoding='utf-8'))
    diz('o topo treinado e as notas das %d ficaram na ESCOLA: %s (.pt e -notas.json; não vão ao cérebro)' % (len(N), os.path.join(sai, nome)))


def _guardado():
    """o juiz que está guardado na escola (situacao.pt), de pé → (o que foi guardado, a pasta, o leitor de pedaços, notas(perguntas) → as 6 notas de cada uma)"""
    torch, dev, tok, m, K, base, acima = liga(); sai = casa.pc_escola('juiz', materia='intelecto'); G = torch.load(os.path.join(sai, 'situacao.pt'), map_location='cpu')
    topo = copy.deepcopy(m.roberta.encoder.layer[K:]).float(); cab = copy.deepcopy(m.classifier).float(); topo.load_state_dict(G['topo']); cab.load_state_dict(G['cab']); topo.to(dev).eval(); cab.to(dev).eval()
    def notas(Q):
        P = [pares(q) for q in Q]; H, M = base([(fala, t) for fala, C in P for _k, t in C]); out = []
        with torch.no_grad():
            for i in range(0, len(H), 128): out.append(torch.sigmoid(acima(H[i:i + 128], M[i:i + 128], topo, cab)).cpu())
        s = torch.cat(out).tolist(); return [s[6 * i:6 * i + 6] for i in range(len(Q))]
    return G, sai, tok, notas


def derruba():
    G, sai, tok, notas = _guardado(); N, g, ela = da_prova(); P = [pares(q) for q in N]; S = notas(N); meio = len(N) // 2; rg = G['reguas']['cruzada']['ela pura + o juiz confere']
    regua = lambda i: rg[0] if i >= meio else rg[1]   # a cruzada: a régua da 1ª metade vale na 2ª e a da 2ª na 1ª
    cabe = lambda fala, t: len(tok(fala, t)['input_ids'])
    dela = lambda i: S[i][int(ela[i]) - 1]
    certa = sorted(dela(i) for i in range(len(N)) if ela[i] != '0' and ela[i] == g[i]); errada = sorted(dela(i) for i in range(len(N)) if ela[i] != '0' and ela[i] != g[i])
    q = lambda V, f: V[min(len(V) - 1, int(f * len(V)))]
    diz('as réguas: %.4f e %.4f · a nota do juiz para a ficha que ELA escolheu — quando ela acertou (%d): a menor %.4f · 5%% %.4f · 10%% %.4f · meio %.4f · quando errou (%d): meio %.4f · 90%% %.4f · a maior %.4f' % (
        rg[0], rg[1], len(certa), certa[0], q(certa, .05), q(certa, .10), q(certa, .5), len(errada), q(errada, .5), q(errada, .9), errada[-1]))
    D = []
    for i in range(len(N)):
        if ela[i] == '0' or ela[i] != g[i] or dela(i) >= regua(i): continue
        fala, C = P[i]; k = int(g[i]) - 1; ordem = sorted(range(6), key=lambda j: -S[i][j])
        D.append({'pergunta': i + 1, 'fala': fala, 'certa': C[k][1], 'nota': S[i][k], 'regua': regua(i), 'lugar': ordem.index(k) + 1, 'tokens': cabe(fala, C[k][1]),
                  'outras': [{'ficha': C[j][1], 'nota': S[i][j]} for j in ordem if j != k]})
    diz('==== ELA ACERTOU E O JUIZ PASSOU PARA "NENHUMA": %d' % len(D))
    for d in sorted(D, key=lambda d: d['nota']):
        diz('\n#%d · cliente: %s\n   A CERTA (nota %.4f · régua %.4f · %dº lugar das 6 · o par tem %d de %d tokens): %s' % (d['pergunta'], d['fala'], d['nota'], d['regua'], d['lugar'], d['tokens'], LETRAS, d['certa']))
        for o in d['outras']: diz('      %.4f  %s' % (o['nota'], o['ficha'][:150]))
    json.dump({'derrubadas': D, 'reguas': rg, 'gabarito': g, 'ela': ela, 'notas': S}, open(os.path.join(sai, 'derruba.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); diz('\nguardado na ESCOLA, com as notas das 1.000: %s' % os.path.join(sai, 'derruba.json'))



def guardada():
    sys.path[:0] = [casa.cerebro()]; from intelecto import maior
    G, sai, tok, notas = _guardado(); Q, g, _ = da_prova('guardada')
    C = json.load(open(os.path.join(sai, 'certeza-guardada.json'), encoding='utf-8')); assert [x['pergunta'] for x in C] == list(range(1, len(Q) + 1)), 'falta a resposta dela pura nas %d (mede_dentro.py certeza %d guardada)' % (len(Q), len(Q))
    ela = [x['ela_agora'] for x in C]; fn = [x['forca_numero'] for x in C]; S = notas(Q)
    D = json.load(open(os.path.join(sai, 'derruba.json'), encoding='utf-8')); Sl, gl, el = D['notas'], D['gabarito'], D['ela']   # a régua do juiz vem de FORA: as 1.000 da lista
    conf = lambda S_, e, i, t: e[i] if e[i] == '0' or S_[i][int(e[i]) - 1] >= t else '0'
    T = sorted({round(x, 4) for s_ in Sl for x in s_}); T = T[::max(1, len(T) // 400)]; tj = max(T, key=lambda t: sum(conf(Sl, el, i, t) == gl[i] for i in range(len(gl))))
    duv = lambda i: '0' if ela[i] != '0' and fn[i] is not None and fn[i] < maior.DUVIDA else ela[i]   # a dúvida dela: o "sim" sem certeza não responde
    L = {'ela pura': lambda i: ela[i], 'pura + a DÚVIDA dela': duv, 'pura + o juiz': lambda i: conf(S, ela, i, tj), 'pura + a dúvida + o juiz': lambda i: '0' if duv(i) == '0' else conf(S, ela, i, tj)}
    I = range(len(Q)); n1 = sum(g[i] != '0' for i in I); n0 = len(Q) - n1
    diz('==== A PROVA GUARDADA: %d perguntas de situações que ninguém estudou · a régua do juiz %.4f (a melhor nas 1.000 da lista) · a régua da dúvida %.2f' % (len(Q), tj, maior.DUVIDA))
    for nome, d in L.items():
        diz('   %-26s %3d de %d · a situação estava na lista: %3d de %d · não estava: %3d de %d · derrubou %2d · consertou %2d' % (nome, sum(d(i) == g[i] for i in I), len(Q),
            sum(d(i) == g[i] for i in I if g[i] != '0'), n1, sum(d(i) == g[i] for i in I if g[i] == '0'), n0, sum(ela[i] == g[i] != d(i) for i in I), sum(ela[i] != g[i] == d(i) for i in I)))
    so_j = [i for i in I if duv(i) != '0' and conf(S, ela, i, tj) == '0']
    diz('   o que SÓ o juiz barra (a dúvida deixou passar): %d — %d eram erro dela (consertos) e %d eram acerto (derrubadas)' % (len(so_j), sum(ela[i] != g[i] for i in so_j), sum(ela[i] == g[i] for i in so_j)))
    top = lambda i: max(range(6), key=lambda j: S[i][j]) == int(g[i]) - 1; K1 = [i for i in I if g[i] != '0']
    diz('   o juiz, na ficha que nunca estudou: põe a certa em 1º lugar das 6 em %d de %d · dá nota ≥ 0,5 à certa em %d · ela pura acerta %d' % (sum(top(i) for i in K1), len(K1), sum(S[i][int(g[i]) - 1] >= .5 for i in K1), sum(ela[i] == g[i] for i in K1)))
    json.dump({'gabarito': g, 'ela': ela, 'forca_numero': fn, 'notas': S, 'regua_juiz': tj, 'regua_duvida': maior.DUVIDA}, open(os.path.join(sai, 'guardada-notas.json'), 'w', encoding='utf-8'))
    diz('guardado na ESCOLA: %s' % os.path.join(sai, 'guardada-notas.json'))


if __name__ == '__main__':
    {'pronto': pronto, 'treina': treina, 'derruba': derruba, 'guardada': guardada}[(sys.argv[1:] or ['pronto'])[0]](*sys.argv[2:])
