import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O QUE SAI DE DENTRO DO INTELECTO MAIOR (dono 18/12: "é como se o juiz e o intelecto da stella fossem separados" · "esse juiz é parte do
# intelecto" · "Sim" ao teste pequeno do B). Só LÊ e MEDE, na escola: faz ao maior que JÁ ESTÁ ligado (o da conversa; não liga, não desliga, não
# muda nada nele) as primeiras N perguntas da prova da situação, do mesmo jeito que a conversa faz (cerebro/intelecto/maior._entende), e pede junto
# 1) A CERTEZA DELA: a força com que ela escreveu o número da ficha e o "bate: sim/não" (as probabilidades de cada pedaço, n_probs);
# 2) O ESTADO DE DENTRO: se este servidor entrega o que ela pensa por dentro (o caminho /embedding) do jeito que está ligado.
# Responde: a certeza separa o que ela acerta do que ela erra? (se separa, a nota pode vir DELA, sem juiz de fora.) Pedido "estuda" (intelecto).
#   python3 mede_dentro.py certeza [N]   (N = quantas perguntas; 150) — medido 18/12 07:27: a certeza sai (pura 125 → 131 em 150, sem treino);
#                                        o estado de dentro NÃO sai do servidor do jeito que ela está ligada (falta --embeddings).
# O "B" DE VERDADE (dono 18/12: "eu sinto que o B é melhor" · "vamos testar o B antes"): a parte que aprende fica EM CIMA do pensamento dela.
#   python3 mede_dentro.py estado [N]    lê o ESTADO DE DENTRO dela nas 3.000 perguntas da situação (as 1.000 da prova + as 2.000 lições), com o
#                                        modelo cheio da escola (o mesmo que o lora.py carregava; ela NÃO é mexida: nada treina aqui). O pedido é
#                                        o da conversa (o livro + a fala + as 6 candidatas) e depois a resposta que ELA deu (na prova a pura; nas
#                                        lições a da aula): guarda o estado em dois pontos — ANTES de ela escrever e DEPOIS da resposta dela —
#                                        em algumas camadas. O livro é igual em todas as perguntas: lido uma vez e reaproveitado (conferido na
#                                        1ª pergunta contra a leitura inteira). Guarda aos poucos (escola/intelecto/juiz/estado.pt) e retoma.
#   python3 mede_dentro.py topo          treina o TOPO pequeno em cima desse estado, com as 2.000 lições, e mede nas 1.000 da prova (a camada e
#                                        a força escolhidas repartindo as lições em 4): (a) CONFERE — "a resposta que ela deu está certa?";
#                                        (b) SOZINHO — qual das 6 ou nenhuma, só pelo estado. As mesmas contas do juiz (juiz.conta), a régua
#                                        cruzada, e separado: a fala que também está nas lições × a fala NOVA.
import os, re, json, math, time, urllib.error
sys.path[:0] = [casa.cerebro(), casa.escola()]
import juiz
from intelecto import maior
diz = juiz.diz


def pede(caminho, corpo=None, prazo=120):
    """o pedido ao maior → (a resposta, None) ou (None, o erro como ele veio)"""
    try: return maior._pede(maior.PORTA, caminho, corpo, prazo), None
    except urllib.error.HTTPError as e: return None, 'HTTP %s: %s' % (e.code, e.read().decode('utf-8', 'replace')[:300])
    except Exception as e: return None, '%s: %s' % (type(e).__name__, str(e)[:300])


def mede(n=150, qual='lista'):
    n = int(n)   # qual='guardada': as 300 da prova guardada (juiz.da_prova) — fica em certeza-guardada.json, para o juiz.py guardada
    if not maior.vivo(): sys.exit('o maior não está ligado: este teste não o liga (é só leitura do que está de pé)')
    props, e = pede('/props'); diz('o servidor: %s' % (json.dumps({k: props.get(k) for k in ('build_info', 'model_path', 'total_slots')}, ensure_ascii=False) if props else e))
    # 2) o estado de dentro, do jeito que ela está ligada
    for caminho, corpo in (('/embedding', {'content': 'cliente: caso quebre o meu'}), ('/v1/embeddings', {'input': 'cliente: caso quebre o meu'})):
        r, e = pede(caminho, corpo, 60)
        diz('O ESTADO DE DENTRO por %s: %s' % (caminho, e if e else 'VEIO — %s' % json.dumps(r, ensure_ascii=False)[:200]))
    # 1) a certeza dela
    N, g, ela = juiz.da_prova(qual); N, g, ela = N[:n], g[:n], ela[:n]; livro, forma = maior.aula('situacao')
    forma = dict(forma, properties=dict(forma['properties'], mais_proxima={'type': 'string', 'enum': [str(i + 1) for i in range(6)]}))
    C = maior.carregados(); L = {'lora': [{'id': j, 'scale': 0.0} for j in C.values()]} if C else {}; diz('LoRAs carregados no servidor (todos em dose 0 neste teste): %s' % (sorted(C) or 'nenhum'))
    R = []; t0 = time.time()
    for i, q in enumerate(N):
        M = [{'role': 'system', 'content': livro}, {'role': 'user', 'content': q['frase']}]
        pr, e = pede('/apply-template', {'messages': M})
        r, e = pede('/completion', dict({'prompt': pr['prompt'], 'json_schema': forma, 'temperature': 0, 'n_predict': 300, 'cache_prompt': True, 'n_probs': 5}, **L)) if pr else (None, e)
        if not r: diz('pergunta %d: %s' % (i + 1, e)); continue
        txt = r.get('content') or ''
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {}
        agora = str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0'
        fb = maior.forca(r, 'bate', '[sn]'); fn = maior.forca(r, 'mais_proxima', r'\d')   # a força lida num lugar só: a mesma que a conversa usa
        R.append({'pergunta': i + 1, 'gabarito': g[i], 'ela_na_prova': ela[i], 'ela_agora': agora, 'bate': f.get('bate'), 'forca_bate': fb and fb[0], 'alt_bate': fb and fb[1], 'forca_numero': fn and fn[0], 'alt_numero': fn and fn[1]})
        if i < 2: diz('pergunta %d, os primeiros pedaços como vieram: %s' % (i + 1, json.dumps((r.get('completion_probabilities') or [])[:2], ensure_ascii=False)[:600])); diz('   a força do "bate": %s · do número: %s' % (fb, fn))
    diz('%d perguntas em %.0f s · iguais à resposta dela na prova: %d · com a força do "bate" lida: %d · do número: %d' % (len(R), time.time() - t0, sum(x['ela_agora'] == x['ela_na_prova'] for x in R),
        sum(x['forca_bate'] is not None for x in R), sum(x['forca_numero'] is not None for x in R)))
    V = [x for x in R if x['forca_bate'] is not None and x['forca_numero'] is not None]
    def grupo(nome, X):
        if not X: diz('   %-58s nenhuma' % nome); return
        b = sorted(x['forca_bate'] for x in X); k = sorted(x['forca_numero'] for x in X); meio = lambda v: v[len(v) // 2]
        diz('   %-58s %3d · força do "bate": a menor %.3f · meio %.3f · abaixo de 0,9: %d · força do número: a menor %.3f · meio %.3f · abaixo de 0,9: %d' % (nome, len(X), b[0], meio(b), sum(v < .9 for v in b), k[0], meio(k), sum(v < .9 for v in k)))
    diz('==== A CERTEZA DELA separa o certo do errado?')
    grupo('ela disse SIM e ACERTOU a ficha', [x for x in V if x['ela_agora'] != '0' and x['ela_agora'] == x['gabarito']])
    grupo('ela disse SIM e a ficha era OUTRA', [x for x in V if x['ela_agora'] != '0' and x['gabarito'] not in ('0', x['ela_agora'])])
    grupo('ela disse SIM e NENHUMA servia (forçou)', [x for x in V if x['ela_agora'] != '0' and x['gabarito'] == '0'])
    grupo('ela disse NÃO e de fato nenhuma servia', [x for x in V if x['ela_agora'] == '0' and x['gabarito'] == '0'])
    grupo('ela disse NÃO e HAVIA a ficha', [x for x in V if x['ela_agora'] == '0' and x['gabarito'] != '0'])
    sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True)
    arq = os.path.join(sai, 'certeza%s.json' % ('' if qual == 'lista' else '-' + qual))
    json.dump(R, open(arq, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); diz('guardado na ESCOLA: %s' % arq)


def _todas():
    """as 3.000 perguntas da situação (as 1.000 primeiras = a prova) → (as perguntas, o gabarito, a decisão dela, a resposta que ela escreveu)"""
    L = [json.loads(l) for l in open(casa.pc_escola('lora', 'situacao', 'rotulos-treino.jsonl', materia='intelecto'), encoding='utf-8')]
    N, g, ela = juiz.da_prova(); assert [q['frase'] for q in N] == [q['frase'] for q in L[:len(N)]], 'a prova não são as primeiras lições'
    R = [q['sem']['resposta'] for q in N] + [q['resposta'] for q in L[len(N):]]
    dec = lambda r: str(r.get('mais_proxima')) if r.get('bate') == 'sim' else '0'
    return L, [q['gabarito']['numero'] for q in L], ela + [dec(r) for r in R[len(N):]], R, len(N)


def estado(n=None):
    import torch, copy, lora
    from transformers import AutoTokenizer
    L, _g, _ela, R, _np = _todas(); n = int(n) if n else len(L); sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True); arq = os.path.join(sai, 'estado.pt')
    lora.espera_o_maior(diz)   # o plantão tira o maior da placa para este estudo (central/plantao.PLACA_TODA): os dois não cabem juntos
    tok = AutoTokenizer.from_pretrained(lora.GEMMA); pm = lora.carregar(diz); pm.eval(); livro, _forma = maior.aula('situacao')
    def ids_de(i):
        p = tok.apply_chat_template([{'role': 'system', 'content': livro}, {'role': 'user', 'content': L[i]['frase']}], add_generation_prompt=True, tokenize=False)
        return tok(p, add_special_tokens=False)['input_ids'], tok(json.dumps(R[i], ensure_ascii=False), add_special_tokens=False)['input_ids']
    a0, b0 = ids_de(0); a1, _ = ids_de(1); a2, _ = ids_de(len(L) - 1)
    P = next((k for k in range(min(len(a0), len(a1), len(a2))) if not a0[k] == a1[k] == a2[k]), 0); diz('o pedido: %d tokens antes da resposta · o começo igual em todas (o livro): %d · a resposta dela: %d' % (len(a0), P, len(b0)))
    def roda(ids, antes=0, past=None, guarda=False):
        x = torch.tensor([ids], device='cuda'); T = antes + len(ids)
        with torch.no_grad(), torch.autocast('cuda', dtype=torch.bfloat16):
            return pm(input_ids=x, attention_mask=torch.ones((1, T), dtype=torch.long, device='cuda'), position_ids=torch.arange(antes, T, device='cuda')[None], past_key_values=past,
                      output_hidden_states=True, use_cache=guarda or past is not None, logits_to_keep=torch.tensor([len(ids) - 1], device='cuda'))
    def pontos(hs, onde): return torch.stack([torch.stack([hs[c][0, k].float().cpu() for c in CAM]) for k in onde])   # [os pontos, as camadas, a largura]
    t0 = time.time(); o = roda(a0 + b0); CAM = sorted({(len(o.hidden_states) - 1) * f // 6 for f in (2, 3, 4, 5)} | {len(o.hidden_states) - 2, len(o.hidden_states) - 1})
    inteiro = pontos(o.hidden_states, (len(a0) - 1, len(a0) + len(b0) - 1)); t_int = time.time() - t0; del o
    diz('a leitura inteira de uma pergunta: %.1f s · as camadas guardadas: %s (a última é a %d) · a placa: %s MiB' % (t_int, CAM, CAM[-1], maior.placa()))
    livro_lido = None
    try:   # o livro lido UMA vez e reaproveitado: confere com a leitura inteira antes de confiar
        base = roda(a0[:P], guarda=True).past_key_values
        def com_livro(a, b):
            past = copy.deepcopy(base); o = roda(a[P:] + b, P, past); return pontos(o.hidden_states, (len(a) - P - 1, len(a) - P + len(b) - 1))
        t0 = time.time(); r = com_livro(a0, b0); dif = float((r - inteiro).abs().mean()) / max(float(inteiro.abs().mean()), 1e-6)
        diz('com o livro reaproveitado: %.1f s · diferença média para a leitura inteira: %.1f%% do tamanho do estado' % (time.time() - t0, 100 * dif))
        if dif < 0.05: livro_lido = com_livro   # a folga é a da meia precisão; fora disso não confio e leio inteiro
    except Exception as e: diz('o livro reaproveitado não funcionou nesta versão (%s: %s): leio inteiro a cada pergunta' % (type(e).__name__, str(e)[:160]))
    if not livro_lido: diz('SIGO PELA LEITURA INTEIRA: ~%.0f min para %d perguntas' % (t_int * n / 60, n))
    le = livro_lido or (lambda a, b: pontos(roda(a + b).hidden_states, (len(a) - 1, len(a) + len(b) - 1)))
    G = torch.load(arq) if os.path.isfile(arq) else None
    if not G or G['camadas'] != CAM or len(G['estado']) != len(L): G = {'camadas': CAM, 'feitas': 0, 'estado': torch.zeros((len(L), 2, len(CAM), inteiro.shape[-1]), dtype=torch.float16), 'pelo_livro': bool(livro_lido)}
    diz('já feitas: %d de %d' % (G['feitas'], n)); t0 = time.time(); k0 = G['feitas']
    for i in range(G['feitas'], n):
        a, b = ids_de(i); G['estado'][i] = le(a, b).to(torch.float16); G['feitas'] = i + 1
        if (i + 1) % 250 == 0 or i + 1 == n: torch.save(G, arq); diz('%d de %d · %.2f s por pergunta · a placa: %s MiB' % (i + 1, n, (time.time() - t0) / (i + 1 - k0), maior.placa()))
    diz('o estado de dentro ficou na ESCOLA: %s (ANTES de escrever e DEPOIS da resposta dela; não vai ao cérebro)' % arq)


def aprende_topo(X, Y, classes, forca, dev='cpu'):
    """O TOPO: uma camada só (linear) em cima do estado de dentro, a entrada na mesma escala; forca = quanto ele é segurado (para não decorar).
    → (a função que dá a aposta de cada classe, o que ele aprendeu: W, b e a escala — para guardar)"""
    import torch
    X = X.to(dev); mu, sd = X.mean(0, keepdim=True), X.std(0, keepdim=True) + 1e-6; Xn = (X - mu) / sd; Y = Y.to(dev)
    W = torch.zeros((X.shape[1], classes), device=dev, requires_grad=True); b = torch.zeros(classes, device=dev, requires_grad=True); opt = torch.optim.LBFGS([W, b], max_iter=200, line_search_fn='strong_wolfe')
    def passo(): opt.zero_grad(); l = torch.nn.functional.cross_entropy(Xn @ W + b, Y) + forca * (W ** 2).sum(); l.backward(); return l
    opt.step(passo); W, b = W.detach(), b.detach()
    return (lambda Z: torch.softmax(((Z.to(dev) - mu) / sd) @ W + b, 1).cpu()), {'W': W.cpu(), 'b': b.cpu(), 'mu': mu.cpu(), 'sd': sd.cpu()}


def topo():
    import torch
    L, g, ela, _R, npv = _todas(); sai = casa.pc_escola('juiz', materia='intelecto'); G = torch.load(os.path.join(sai, 'estado.pt')); n = G['feitas']; assert n == len(L), 'o estado só tem %d de %d perguntas' % (n, len(L))
    E = G['estado'].float(); dev = 'cuda' if torch.cuda.is_available() else 'cpu'; te, li = list(range(npv)), list(range(npv, len(L)))
    fala = lambda q: re.search(r'cliente: (.*)', q['frase']).group(1).strip().lower(); nas_licoes = {fala(L[i]) for i in li}; nova = [fala(L[i]) not in nas_licoes for i in te]
    aprende = lambda X, Y, classes, forca: aprende_topo(X, Y, classes, forca, dev)[0]
    def escolhe(ponto, Y, classes):   # a camada e a força: as lições em 4 partes, cada parte julgada por um topo que estudou só as outras
        melhor = None
        for c in range(E.shape[2]):
            for forca in (1e-3, 1e-2, 1e-1):
                ok = 0
                for d in range(4):
                    tr = [i for k, i in enumerate(li) if k % 4 != d]; fo = [i for k, i in enumerate(li) if k % 4 == d]
                    ok += int((aprende(E[tr, ponto, c], Y[tr], classes, forca)(E[fo, ponto, c]).argmax(1) == Y[fo]).sum())
                diz('      camada %d · força %g: %d de %d nas lições (julgadas por quem não as estudou)' % (G['camadas'][c], forca, ok, len(li)))
                if not melhor or ok > melhor[0]: melhor = (ok, c, forca)
        return melhor
    def separa(nome, S):   # a mesma conta do juiz, e a fala nova à parte
        gp, ep = g[:npv], ela[:npv]; meio = npv // 2; A, B = range(meio), range(meio, npv)
        rc = juiz.conta(S, gp, ep, [(A, B), (B, A)], 'CRUZADA, com a resposta dela PURA — %s' % nome)['ela pura + o juiz confere']
        conf = lambda i: ep[i] if ep[i] == '0' or S[i][int(ep[i]) - 1] >= (rc[0] if i >= meio else rc[1]) else '0'
        for rot, I in (('a fala TAMBÉM está nas lições', [i for i in te if not nova[i]]), ('fala NOVA', [i for i in te if nova[i]])):
            diz('   %-30s %3d · ela pura %3d · ela + o topo confere %3d · derrubou %2d · consertou %2d' % (rot, len(I), sum(ep[i] == gp[i] for i in I), sum(conf(i) == gp[i] for i in I),
                sum(ep[i] == gp[i] != conf(i) for i in I), sum(ep[i] != gp[i] == conf(i) for i in I)))
        return rc
    saida = {'gabarito': g[:npv], 'ela': ela[:npv], 'nova': nova, 'camadas': G['camadas']}
    diz('==== (a) O TOPO CONFERE — lê o estado DEPOIS da resposta dela: "essa resposta está certa?" (nas lições ela acertou %d de %d)' % (sum(ela[i] == g[i] for i in li), len(li)))
    Y = torch.tensor([int(ela[i] == g[i]) for i in range(len(L))]); ok, c, forca = escolhe(1, Y, 2); diz('   vale: a camada %d, força %g' % (G['camadas'][c], forca))
    p = aprende(E[li, 1, c], Y[li], 2, forca)(E[te, 1, c])[:, 1].tolist(); S = [[p[i] if str(k + 1) == ela[i] else 0.0 for k in range(6)] for i in te]
    saida['confere'] = {'notas': S, 'reguas': separa('o topo confere', S)}
    for ponto, nome in ((0, 'ANTES de ela escrever'), (1, 'DEPOIS da resposta dela')):
        diz('==== (b) O TOPO SOZINHO — lê o estado %s: qual das 6, ou nenhuma' % nome)
        Y = torch.tensor([int(x) for x in g]); ok, c, forca = escolhe(ponto, Y, 7); diz('   vale: a camada %d, força %g' % (G['camadas'][c], forca))
        P7 = aprende(E[li, ponto, c], Y[li], 7, forca)(E[te, ponto, c]); diz('   o topo sozinho, pela maior aposta (sem régua): %d de %d' % (int((P7.argmax(1) == Y[te]).sum()), npv))
        S = [[float(P7[i, k + 1]) for k in range(6)] for i in te]; saida['sozinho-%d' % ponto] = {'notas': S, 'nenhuma': P7[:, 0].tolist(), 'reguas': separa('o topo sozinho, %s' % nome, S)}
    json.dump(saida, open(os.path.join(sai, 'topo-notas.json'), 'w', encoding='utf-8')); diz('as notas do topo ficaram na ESCOLA: %s (o topo não foi guardado: é só a medida)' % os.path.join(sai, 'topo-notas.json'))


def servidor(n=3):
    """O JUIZ POR DENTRO NA CONVERSA — as medidas 1 e 2 (dono 18/12 "Sim"; work/esbocos/juiz-por-dentro): o programa que roda o Intelecto da
    conversa (llama-server), ligado com a opção de entregar o ESTADO DE DENTRO, (1) ainda RESPONDE o pedido da conversa (o /completion com o
    formulário e as forças)? (2) entrega o estado da ÚLTIMA palavra, cru? Só MEDE, num servidor À PARTE (outra porta), que liga e desliga
    aqui; o da conversa não é mexido (o plantão só o tira da placa enquanto isto roda: PLACA_TODA). Cada jeito de pedir o estado é uma ligada."""
    import lora, math
    n = int(n); lora.espera_o_maior(diz); N, g, _e = juiz.da_prova('guardada'); livro, forma = maior.aula('situacao'); porta = maior.PORTA + 1
    forma = dict(forma, properties=dict(forma['properties'], mais_proxima={'type': 'string', 'enum': [str(i + 1) for i in range(6)]}))
    def p(caminho, corpo=None, prazo=180):
        t = time.time()
        try: return maior._pede(porta, caminho, corpo, prazo), None, time.time() - t
        except urllib.error.HTTPError as e: return None, 'HTTP %s: %s' % (e.code, e.read().decode('utf-8', 'replace')[:300]), time.time() - t
        except Exception as e: return None, '%s: %s' % (type(e).__name__, str(e)[:300]), time.time() - t
    def forma_de(v):   # o que veio: o tamanho de cada nível da lista e a "norma" do último vetor (1,0 = veio normalizado)
        d = []; x = v
        while isinstance(x, list) and x: d.append(len(x)); x = x[0]
        u = v
        while isinstance(u, list) and u and isinstance(u[0], list): u = u[-1]
        return d, (math.sqrt(sum(float(y) ** 2 for y in u)) if isinstance(u, list) and u and isinstance(u[0], (int, float)) else None), (u[:4] if isinstance(u, list) else u)
    for nome, mais in (('SEM a opção (como a conversa está hoje)', ()), ('--embeddings --pooling last', ('--embeddings', '--pooling', 'last')), ('--embeddings --pooling none', ('--embeddings', '--pooling', 'none'))):
        diz('\n==== o servidor ligado %s' % nome)
        try:
            with maior.ligado(diz, porta=porta, mais=mais):
                pr0 = None
                for i, q in enumerate(N[:n]):
                    pr, e, _t = p('/apply-template', {'messages': [{'role': 'system', 'content': livro}, {'role': 'user', 'content': q['frase']}]})
                    if not pr: diz('   pergunta %d: o molde não veio: %s' % (i + 1, e)); continue
                    r, e, t = p('/completion', {'prompt': pr['prompt'], 'json_schema': forma, 'temperature': 0, 'n_predict': 300, 'cache_prompt': True, 'n_probs': 5})
                    if not r: diz('   (1) RESPONDE? pergunta %d: NÃO — %s' % (i + 1, e)); continue
                    txt = r.get('content') or ''
                    try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
                    except ValueError: f = {}
                    fn = maior.forca(r, 'mais_proxima', r'\d')
                    diz('   (1) RESPONDE? pergunta %d: SIM em %.1f s — a ficha %s, bate %s (o gabarito: %s) · a força do número: %s' % (i + 1, t, f.get('mais_proxima'), f.get('bate'), g[i], fn and round(fn[0], 3)))
                    pr0 = pr0 or (pr['prompt'], txt)
                    for caminho, corpo in (('/embedding', {'content': pr['prompt'] + txt, 'embd_normalize': -1}), ('/v1/embeddings', {'input': pr['prompt'] + txt})):
                        v, e, t = p(caminho, corpo)
                        if not v: diz('   (2) O ESTADO por %s: NÃO — %s' % (caminho, e)); continue
                        x = v[0].get('embedding') if isinstance(v, list) and v and isinstance(v[0], dict) else (v.get('data') or [{}])[0].get('embedding') if isinstance(v, dict) and 'data' in v else v.get('embedding') if isinstance(v, dict) else v
                        d, norma, comeco = forma_de(x)
                        diz('   (2) O ESTADO por %s: VEIO em %.1f s — a forma %s · a norma do último vetor %s · começa %s · %d letras de resposta' % (caminho, t, d, norma and round(norma, 3), comeco, len(json.dumps(v))))
                if pr0:   # o mesmo pedido duas vezes: o estado é sempre o mesmo? e depois de pedir o estado ela ainda responde?
                    a, _e1, t1 = p('/embedding', {'content': pr0[0] + pr0[1], 'embd_normalize': -1}); b, _e2, t2 = p('/embedding', {'content': pr0[0] + pr0[1], 'embd_normalize': -1})
                    if a and b: diz('   o mesmo pedido duas vezes dá o MESMO estado: %s (%.1f s e %.1f s)' % (json.dumps(a) == json.dumps(b), t1, t2))
                    r, e, t = p('/completion', {'prompt': pr0[0], 'json_schema': forma, 'temperature': 0, 'n_predict': 300, 'cache_prompt': True, 'n_probs': 5})
                    diz('   depois de pedir o estado, ela responde de novo: %s' % ('SIM em %.1f s, a mesma resposta: %s' % (t, (r.get('content') or '') == pr0[1]) if r else 'NÃO — %s' % e))
        except Exception as e: diz('   o servidor não ligou ou caiu: %s: %s' % (type(e).__name__, str(e)[:300]))
    diz('\nFIM das medidas 1 e 2 (nada foi guardado nem mudado; o servidor à parte foi desligado).')


OPCAO = ('--embeddings', '--pooling', 'last')   # o jeito de ligar o programa da conversa para ele entregar o estado da última palavra (medido em 18/12: responde igual e o estado vem em 0,7 s)


def treina_topo(n=None):
    """O TOPO DO JUIZ POR DENTRO, FEITO COM O PENSAMENTO DO INTELECTO DA CONVERSA (dono 18/12: "Sim" — work/esbocos/juiz-por-dentro). O topo do
    teste (topo, acima) leu o modelo cheio da escola e não foi guardado; este lê o MESMO programa e o MESMO arquivo que a conversa usa, ligado
    com OPCAO num servidor À PARTE (o da conversa não é mexido; sai da placa enquanto isto roda — PLACA_TODA — e, se a conversa o chamar de
    volta, este PARA e espera). Em cada pergunta: ela responde (o pedido da conversa: o formulário e a certeza) e o estado é lido DEPOIS da
    resposta dela. As 2.000 lições ensinam o topo ("essa resposta está certa?") e escolhem a força e a régua, julgadas por quem não as estudou;
    as 300 da PROVA GUARDADA só medem — a trava: com o topo não pode ficar abaixo de ela pura + a dúvida. Guarda o estado aos poucos (retoma) e,
    no fim, o topo na ESCOLA (topo-conversa.pt). NADA vai ao cérebro aqui. n = só as n primeiras lições e as n primeiras da prova (um ensaio)."""
    import torch, lora
    todas = [json.loads(l) for l in open(casa.pc_escola('lora', 'situacao', 'rotulos-treino.jsonl', materia='intelecto'), encoding='utf-8')]
    licoes = todas[len(juiz.da_prova()[0]):]; Np, gp, _e = juiz.da_prova('guardada')
    if n: licoes, Np, gp = licoes[:int(n)], Np[:int(n)], gp[:int(n)]
    Q = [(q['frase'], str(q['gabarito']['numero'])) for q in licoes] + [(q['frase'], str(gp[i])) for i, q in enumerate(Np)]; nl = len(licoes); Qo = list(licoes) + list(Np)
    sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True); arq = os.path.join(sai, 'estado-conversa%s.pt' % ('-ensaio' if n else ''))
    G = torch.load(arq) if os.path.exists(arq) else None
    if not G or G.get('frases') != [f for f, _ in Q]: G = {'frases': [f for f, _ in Q], 'X': [], 'ela': [], 'certeza': []}
    diz('%d lições + %d da prova guardada · já lidas: %d · o estado fica em %s' % (nl, len(Q) - nl, len(G['ela']), arq))
    livro, forma = maior.aula('situacao'); porta = maior.PORTA + 1
    forma = dict(forma, properties=dict(forma['properties'], mais_proxima={'type': 'string', 'enum': [str(i + 1) for i in range(6)]}))
    fora = lambda: not maior.vivo() or maior.camadas() == maior.FORA   # o da conversa saiu da placa (ou está sendo religado)?
    def um(frase):   # → (a decisão dela, a certeza do número, o estado depois da resposta, o formulário que ela preencheu)
        pr = maior._pede(porta, '/apply-template', {'messages': [{'role': 'system', 'content': livro}, {'role': 'user', 'content': frase}]})['prompt']
        r = maior._pede(porta, '/completion', {'prompt': pr, 'json_schema': forma, 'temperature': 0, 'n_predict': 300, 'cache_prompt': True, 'n_probs': 5}, 180)
        txt = r.get('content') or ''
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {}
        fn = maior.forca(r, 'mais_proxima', r'\d'); v = maior._pede(porta, '/embedding', {'content': pr + txt, 'embd_normalize': -1}, 180)
        x = v[0]['embedding'] if isinstance(v, list) else v['embedding']
        while isinstance(x[0], list): x = x[-1]
        return (str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0'), (fn[0] if fn else None), torch.tensor(x, dtype=torch.float32), f
    t0 = time.time(); k0 = len(G['ela']); falhas = 0
    import ao_vivo; vivo = ao_vivo.Aula('situacao', 'O juiz por dentro: qual é a situação', len(Q), diz, faz='prova'); vivo.e['feitas'] = k0; vivo.e['certas'] = sum(G['ela'][i] == Q[i][1] for i in range(k0))   # a Central mostra, pergunta a pergunta (o detalhe; o começo e o fim são de quem liga) — retomando, a conta dos acertos também retoma (18/12: recomeçava do zero e a tela mostrava erros que não houve)
    def conta(passo, *a):   # contar nunca atrapalha o estudo
        try: passo(*a)
        except Exception: pass
    while len(G['ela']) < len(Q):
        esperou = 0
        while not fora():   # os dois não cabem juntos na placa: a conversa vem primeiro
            if esperou % 600 == 0: diz('   o Intelecto da conversa está na placa: espero ele sair (a conversa calada há %d s)' % maior.SILENCIO)
            time.sleep(30); esperou += 30
        with maior.ligado(diz, porta=porta, mais=OPCAO):
            while len(G['ela']) < len(Q):
                k = len(G['ela'])
                conta(vivo.pergunta, Qo[k])
                try: d, c, x, f_ = um(Q[k][0]); falhas = 0
                except Exception as e:
                    falhas += 1; diz('   pergunta %d: %s: %s' % (k + 1, type(e).__name__, str(e)[:200]))
                    if falhas >= 5: torch.save(G, arq); sys.exit('5 falhas seguidas: paro (o que foi lido está guardado; rodar de novo retoma)')
                    time.sleep(5); continue
                G['ela'].append(d); G['certeza'].append(c); G['X'].append(x); conta(lambda: vivo.resposta(*lora._na_tela(dict(Qo[k], gabarito={'numero': Q[k][1]}), f_), d == Q[k][1]))   # no quadro, o NOME do livro que ela escolheu e o do certo (como a prova conta: lora._na_tela)
                k += 1
                if k % 100 == 0 or k == len(Q):
                    torch.save(G, arq); seg = (time.time() - t0) / max(k - k0, 1); diz('   %d de %d · %.1f s cada · faltam ~%.0f min' % (k, len(Q), seg, (len(Q) - k) * seg / 60))
                if k % 10 == 0 and not fora(): diz('   a conversa chamou o Intelecto de volta à placa: paro e espero (li %d)' % k); torch.save(G, arq); break
    conta(vivo.fim)
    X = torch.stack(G['X']); g = [x for _, x in Q]; ela, cz = G['ela'], G['certeza']; li, te = list(range(nl)), list(range(nl, len(Q)))
    Y = torch.tensor([int(ela[i] == g[i]) for i in range(len(Q))])
    diz('==== o estado lido: %d × %d · nas lições ela acertou %d de %d · na prova guardada %d de %d' % (X.shape[0], X.shape[1], int(Y[li].sum()), nl, int(Y[te].sum()), len(te)))
    duvida = lambda i: ela[i] != '0' and cz[i] is not None and cz[i] < maior.DUVIDA   # a dúvida que a conversa já tem (a certeza do número)
    def decide(i, nota=None, regua=None, com_duvida=False):   # o que sai: a ficha dela, ou "nenhuma" (0) quando a dúvida ou o topo a derrubam
        if ela[i] == '0' or (com_duvida and duvida(i)) or (regua is not None and nota < regua): return '0'
        return ela[i]
    acertos = lambda I, N=None, regua=None, com_duvida=False: sum(decide(i, N and N[i], regua, com_duvida) == g[i] for i in I)
    melhor = None; D = 4
    for forca in (1e-3, 1e-2, 1e-1, 1.0):   # a força: as lições em 4 partes, cada parte julgada por um topo que estudou só as outras
        N = {}
        for d in range(D):
            tr = [i for k, i in enumerate(li) if k % D != d]; fo = [i for k, i in enumerate(li) if k % D == d]
            p = aprende_topo(X[tr], Y[tr], 2, forca)[0](X[fo])[:, 1].tolist(); N.update(zip(fo, p))
        ok = sum((N[i] >= 0.5) == bool(Y[i]) for i in li); diz('   força %g: o topo diz certo/errado igual ao gabarito em %d de %d lições (julgadas por quem não as estudou)' % (forca, ok, nl))
        if not melhor or ok > melhor[0]: melhor = (ok, forca, N)
    _ok, forca, N = melhor
    R = [r / 100 for r in range(0, 100)]   # a régua: a nota mínima do topo para a ficha dela valer, escolhida NAS LIÇÕES
    r_so = max(R, key=lambda r: acertos(li, N, r)); r_dv = max(R, key=lambda r: acertos(li, N, r, True))
    diz('   vale: a força %g · a régua do topo sozinho %.2f · com a dúvida %.2f (escolhidas nas lições: pura %d · + a dúvida %d · + o topo %d · + os dois %d de %d)'
        % (forca, r_so, r_dv, acertos(li), acertos(li, com_duvida=True), acertos(li, N, r_so), acertos(li, N, r_dv, True), nl))
    f, P = aprende_topo(X[li], Y[li], 2, forca); nota = dict(zip(te, f(X[te])[:, 1].tolist()))
    pura, dv, tp, os2 = acertos(te), acertos(te, com_duvida=True), acertos(te, nota, r_so), acertos(te, nota, r_dv, True)
    diz('==== A PROVA GUARDADA (%d, nunca estudadas; a régua veio das lições)' % len(te))
    diz('   ela pura %d · ela + a dúvida %d · ela + o topo %d · ela + a dúvida + o topo %d' % (pura, dv, tp, os2))
    muda = lambda a, b: (sum(a(i) == g[i] != b(i) for i in te), sum(a(i) != g[i] == b(i) for i in te))
    der, con = muda(lambda i: decide(i, com_duvida=True), lambda i: decide(i, nota[i], r_dv, True)); diz('   o topo, em cima da dúvida: derrubou %d certas · consertou %d erradas' % (der, con))
    der, con = muda(lambda i: ela[i], lambda i: decide(i, nota[i], r_dv, True)); diz('   a dúvida + o topo, em cima dela pura: derrubou %d certas · consertou %d erradas' % (der, con))
    passou = os2 >= dv; diz('   A TRAVA (com o topo não pode ficar abaixo de ela + a dúvida): %s' % ('PASSOU' if passou else 'NÃO PASSOU — o topo não serve assim'))
    if n: diz('(ensaio com %s: nada guardado além do estado do ensaio)' % n); return
    json.dump({'gabarito': [g[i] for i in te], 'ela': [ela[i] for i in te], 'certeza': [cz[i] for i in te], 'nota': [nota[i] for i in te], 'regua': r_dv, 'regua_sozinho': r_so, 'forca': forca,
               'acertos': {'pura': pura, 'duvida': dv, 'topo': tp, 'duvida+topo': os2, 'de': len(te)}, 'passou': passou}, open(os.path.join(sai, 'topo-conversa-notas.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    torch.save(dict(P, regua=r_dv, regua_sozinho=r_so, forca=forca, licoes=nl, opcao=list(OPCAO), modelo=list(maior.GERADOR), passou=passou, em=time.strftime('%Y-%m-%d %H:%M')), os.path.join(sai, 'topo-conversa.pt'))
    diz('o topo ficou na ESCOLA: %s (NÃO foi ao cérebro: isso é outro passo, com o sim do dono)' % os.path.join(sai, 'topo-conversa.pt'))


if __name__ == '__main__': {'certeza': mede, 'estado': estado, 'topo': topo, 'servidor': servidor, 'treina_topo': treina_topo}[(sys.argv[1:] or ['certeza'])[0]](*sys.argv[2:4])
