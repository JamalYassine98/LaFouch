import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O JUIZ À PARTE (dono 17/12 21:43–21:47: "a saída é uma só, ver alternativas para lora" · "vamos com esse juiz, tira o lora"; a pesquisa e o
# porquê: memoria/planos/argus.md, "alternativas ao LoRA para o Intelecto maior"). O JUIZ é um leitor pequeno, SEPARADO do Intelecto maior,
# que lê a frase do cliente e UMA ficha juntas e diz quanto a ficha responde à frase — a peça que aprende com as correções no lugar do LoRA,
# sem tocar na cabeça do maior (que por isso não tem o que esquecer). A base: BAAI/bge-reranker-v2-m3 (aberto, Apache 2.0, várias línguas,
# 0,6 bi de parâmetros), baixado uma vez para a escola do PC (candidatos\). TUDO AQUI É ESCOLA: nada vai ao cérebro, a conversa não muda.
#   python3 juiz.py pronto   PASSO 1 (17/12, medido): o juiz como veio, sem treino, nas 1.000 perguntas da prova da lista em que ela pura
#                            fez 860 — pura + o juiz confere 425 × 425 na 2ª metade (ganho zero); o juiz sozinho 376 (pior).
#   python3 juiz.py treina   PASSO 2 (dono 18/12 05:06 "sim"): a BASE PARADA e só o TOPO aprende (as últimas TOPO camadas + a cabeça) — o
#                            jeito que o menor já usa e que quase não esquece. Treina com as lições 1.001–2.800 (cada pergunta dá 6 pares
#                            frase × ficha: a ficha certa vale 1, as outras 0; "nenhuma serve" = as seis valem 0), escolhe a época e a régua
#                            nas 2.801–3.000 e MEDE nas 1.000 primeiras, que ele nunca viu (as mesmas do passo 1 e dos 860 dela pura).
# As três leituras da medida: ela pura · ela pura + o juiz CONFERE (a ficha que ela escolheu tem nota abaixo da régua → "nenhuma") · o juiz
# SOZINHO (a ficha de maior nota, se passa da régua; senão "nenhuma"). Pedido "estuda" (matéria intelecto).
import os, re, json, glob, copy, random

JUIZ = ('bge-reranker-v2-m3', 'BAAI/bge-reranker-v2-m3')   # a pasta dele na escola do PC (candidatos\) · de onde vem
TOPO, LETRAS, EPOCAS, LOTE = 4, 96, 3, 32                  # as camadas de cima que aprendem · o tamanho do par (tokens) · as voltas · os pares por passo
diz = lambda *a: print(*a, flush=True)


def pasta():
    p = casa.pc_escola('candidatos', JUIZ[0], materia='intelecto')
    if not os.path.isfile(os.path.join(p, 'config.json')):
        from huggingface_hub import snapshot_download
        diz('baixando o juiz %s para %s (uma vez só, ~2,3 GB)' % (JUIZ[1], p)); snapshot_download(JUIZ[1], local_dir=p, allow_patterns=['*.json', '*.safetensors', '*.model', '*.txt'])
    return p


def pares(q):
    """uma pergunta da situação → (a fala do cliente, [(o número, o texto da ficha)] das 6 candidatas)"""
    C = re.findall(r'\[(\d)\] (\S+) — ([^\n]+)', q['frase']); assert len(C) == 6, q['frase']
    return re.search(r'cliente: (.*)', q['frase']).group(1), [(k, '%s. %s' % (n.replace('-', ' '), a)) for k, n, a in C]


def da_prova():
    """as 1.000 perguntas da prova da lista com a resposta dela PURA (a régua consertada, 17/12 20:07) → (as perguntas, o gabarito, a decisão dela)"""
    arq = sorted(a for a in glob.glob(os.path.join(casa.pc_escola('lora', 'situacao', 'treino', materia='intelecto'), 'nota-treino-*.json')) if 'fechado' not in a)[-1]
    N = json.load(open(arq, encoding='utf-8')); diz('a prova: %s (%d perguntas)' % (os.path.basename(arq), len(N)))
    return N, [q['gabarito']['numero'] for q in N], [str(q['sem']['resposta'].get('mais_proxima')) if q['sem']['resposta'].get('bate') == 'sim' else '0' for q in N]


def conta(S, g, ela, A, B, nome_da_regua):
    """as três leituras em B, com a régua escolhida em A (escolher e contar nas mesmas perguntas seria enganar). S = as 6 notas de cada pergunta."""
    confere = lambda i, t: ela[i] if ela[i] == '0' or S[i][int(ela[i]) - 1] >= t else '0'
    def sozinho(i, t): k = max(range(6), key=lambda j: S[i][j]); return str(k + 1) if S[i][k] >= t else '0'
    T = sorted({round(x, 4) for s in S for x in s}); T = T[::max(1, len(T) // 400)]
    certas = lambda d, I, t=None, tipo=None: sum((d(i, t) if t is not None else d[i]) == g[i] for i in I if tipo is None or (g[i] == '0') == tipo)
    def linha(nome, d, t=None):
        diz('   %-28s %3d de %d · a situação estava na lista: %3d de %d · não estava: %3d de %d%s' % (nome, certas(d, B, t), len(B), certas(d, B, t, False), sum(g[i] != '0' for i in B),
            certas(d, B, t, True), sum(g[i] == '0' for i in B), '' if t is None else ' · régua %.4f' % t))
    diz('%d perguntas (a régua escolhida %s):' % (len(B), nome_da_regua)); linha('ela pura', ela); R = {}
    for nome, d in (('ela pura + o juiz confere', confere), ('o juiz sozinho', sozinho)):
        R[nome] = max(T, key=lambda t: certas(d, A, t)); linha(nome, d, R[nome])
    return R


def pronto():
    from sentence_transformers import CrossEncoder
    m = CrossEncoder(pasta(), max_length=256); N, g, ela = da_prova(); P = [pares(q) for q in N]
    S = m.predict([(fala, t) for fala, C in P for _k, t in C], batch_size=64, show_progress_bar=False); S = [[float(x) for x in S[6 * i:6 * i + 6]] for i in range(len(N))]
    meio = len(N) // 2; conta(S, g, ela, range(meio), range(meio, len(N)), 'na primeira metade')


def treina():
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
    topo = copy.deepcopy(m.roberta.encoder.layer[K:]).float(); cab = copy.deepcopy(m.classifier).float()
    # a conferência: o topo à mão dá a mesma nota que o juiz inteiro? (se não der, a conta acima está errada para esta versão do programa)
    L = [json.loads(l) for l in open(casa.pc_escola('lora', 'situacao', 'rotulos-treino.jsonl', materia='intelecto'), encoding='utf-8')]
    am = [(pares(q)[0], t) for q in L[:4] for _k, t in pares(q)[1]]; e = tok([a for a, _ in am], [b for _, b in am], truncation=True, max_length=LETRAS, padding='max_length', return_tensors='pt').to(dev)
    with torch.no_grad(): inteiro = m(**e).logits.squeeze(-1).float().cpu(); h, mk = base(am); meu = acima(h, mk, topo.eval(), cab.eval()).cpu()
    dif = float((inteiro - meu).abs().max()); diz('conferência do topo à mão × o juiz inteiro: maior diferença %.3f (notas de %.2f a %.2f)' % (dif, float(inteiro.min()), float(inteiro.max())))
    if dif > 0.6: sys.exit('o topo à mão não reproduz o juiz inteiro: paro antes de treinar')
    N, g, ela = da_prova(); assert [q['frase'] for q in N] == [q['frase'] for q in L[:len(N)]], 'a prova não são as primeiras lições'
    def monta(Q): P = [pares(q) for q in Q]; return [(fala, t) for fala, C in P for _k, t in C], [1.0 if k == q['gabarito']['numero'] else 0.0 for q, (_f, C) in zip(Q, P) for k, _t in C]
    tr, va = L[len(N):2800], L[2800:]; Ptr, Ytr = monta(tr); Pva, _ = monta(va); Pte, _ = monta(N)
    diz('lições do treino: %d (%d pares, %d certos) · da escolha da época: %d · da medida: %d' % (len(tr), len(Ptr), int(sum(Ytr)), len(va), len(N)))
    Htr, Mtr = base(Ptr); Hva, Mva = base(Pva); Hte, Mte = base(Pte); del m; torch.cuda.empty_cache() if dev == 'cuda' else None
    topo.to(dev); cab.to(dev); Y = torch.tensor(Ytr)
    def notas(H, M):
        topo.eval(); cab.eval(); out = []
        with torch.no_grad():
            for i in range(0, len(H), 128): out.append(torch.sigmoid(acima(H[i:i + 128], M[i:i + 128], topo, cab)).cpu())
        s = torch.cat(out).tolist(); return [s[6 * i:6 * i + 6] for i in range(len(s) // 6)]
    gva = [q['gabarito']['numero'] for q in va]; ela_va = [str(q['resposta'].get('mais_proxima')) if q['resposta'].get('bate') == 'sim' else '0' for q in va]
    def nota_va(S):   # a escolha da época: o juiz sozinho, na melhor régua, nas lições 2.801–3.000
        T = sorted({round(x, 3) for s in S for x in s}); dec = lambda s, t: (lambda k: str(k + 1) if s[k] >= t else '0')(max(range(6), key=lambda j: s[j]))
        return max((sum(dec(s, t) == gi for s, gi in zip(S, gva)), t) for t in T)
    diz('antes de treinar · nas lições da escolha, o juiz sozinho: %d de %d' % (nota_va(notas(Hva, Mva))[0], len(va)))
    opt = torch.optim.AdamW([{'params': topo.parameters(), 'lr': 2e-5}, {'params': cab.parameters(), 'lr': 1e-4}], weight_decay=0.01)
    perda = torch.nn.BCEWithLogitsLoss(pos_weight=torch.tensor(3.0, device=dev)); R = random.Random(7); melhor = (-1, None, None)
    for ep in range(1, EPOCAS + 1):
        topo.train(); cab.train(); I = list(range(len(Ptr))); R.shuffle(I); soma = 0.0
        for b in range(0, len(I), LOTE):
            ix = torch.tensor(I[b:b + LOTE]); z = acima(Htr[ix], Mtr[ix], topo, cab); l = perda(z, Y[ix].to(dev)); opt.zero_grad(); l.backward()
            torch.nn.utils.clip_grad_norm_(list(topo.parameters()) + list(cab.parameters()), 1.0); opt.step(); soma += float(l)
        n, t = nota_va(notas(Hva, Mva)); diz('volta %d: perda %.4f · nas lições da escolha, o juiz sozinho: %d de %d (régua %.3f)' % (ep, soma / (len(I) / LOTE), n, len(va), t))
        if n > melhor[0]: melhor = (n, copy.deepcopy(topo.state_dict()), copy.deepcopy(cab.state_dict()))
    topo.load_state_dict(melhor[1]); cab.load_state_dict(melhor[2])
    S = notas(Hte, Mte); Sva = notas(Hva, Mva); meio = len(N) // 2
    diz('==== O JUIZ TREINADO, nas 1.000 perguntas que ele nunca viu (ela pura: 860)')
    conta(S, g, ela, range(meio), range(meio, len(N)), 'na primeira metade — como no passo 1: pura 425 · confere 425 · sozinho 376')
    # a régua vinda de FORA da prova (as lições 2.801–3.000, com a resposta dela na aula) e a nota nas 1.000 inteiras
    Sj = Sva + S; gj = gva + g; ej = ela_va + ela; rg = conta(Sj, gj, ej, range(len(va)), range(len(va), len(Sj)), 'nas lições 2.801–3.000, fora da prova')
    sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True)
    torch.save({'topo': topo.state_dict(), 'cab': cab.state_dict(), 'K': K, 'reguas': rg, 'base': JUIZ[1]}, os.path.join(sai, 'situacao.pt')); diz('o topo treinado ficou na ESCOLA: %s (não vai ao cérebro)' % os.path.join(sai, 'situacao.pt'))


if __name__ == '__main__':
    {'pronto': pronto, 'treina': treina}[(sys.argv[1:] or ['pronto'])[0]]()
