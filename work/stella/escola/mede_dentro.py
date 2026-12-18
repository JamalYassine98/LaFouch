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


def pedacos(r):
    """a resposta → [(o pedaço escrito, a força dele 0–1, [(a alternativa, a força)])], em qualquer dos formatos que o servidor usa"""
    P = []
    for it in r.get('completion_probabilities') or []:
        alt = it.get('top_probs') or it.get('top_logprobs') or it.get('probs') or []
        A = [(a.get('token', a.get('tok_str')), a['prob'] if 'prob' in a else math.exp(a['logprob'])) for a in alt if 'prob' in a or 'logprob' in a]
        t = it.get('token', it.get('content')); p = it['prob'] if 'prob' in it else math.exp(it['logprob']) if 'logprob' in it else dict(A).get(t)
        P.append((t, p, A))
    return P


def forca(P, campo, valor):
    """a força do pedaço em que o valor do campo começa a ser escrito ("bate": "s… · "mais_proxima": "3…) → (a força, as alternativas) ou None"""
    acc = ''
    for t, p, A in P:
        antes = acc; acc += t or ''
        if re.search(r'"%s"\s*:\s*"%s' % (campo, valor), acc) and not re.search(r'"%s"\s*:\s*"%s' % (campo, valor), antes): return p, A
    return None


def mede(n=150):
    n = int(n)
    if not maior.vivo(): sys.exit('o maior não está ligado: este teste não o liga (é só leitura do que está de pé)')
    props, e = pede('/props'); diz('o servidor: %s' % (json.dumps({k: props.get(k) for k in ('build_info', 'model_path', 'total_slots')}, ensure_ascii=False) if props else e))
    # 2) o estado de dentro, do jeito que ela está ligada
    for caminho, corpo in (('/embedding', {'content': 'cliente: caso quebre o meu'}), ('/v1/embeddings', {'input': 'cliente: caso quebre o meu'})):
        r, e = pede(caminho, corpo, 60)
        diz('O ESTADO DE DENTRO por %s: %s' % (caminho, e if e else 'VEIO — %s' % json.dumps(r, ensure_ascii=False)[:200]))
    # 1) a certeza dela
    N, g, ela = juiz.da_prova(); N, g, ela = N[:n], g[:n], ela[:n]; livro, forma = maior.aula('situacao')
    forma = dict(forma, properties=dict(forma['properties'], mais_proxima={'type': 'string', 'enum': [str(i + 1) for i in range(6)]}))
    C = maior.carregados(); L = {'lora': [{'id': j, 'scale': 0.0} for j in C.values()]} if C else {}; diz('LoRAs carregados no servidor (todos em dose 0 neste teste): %s' % (sorted(C) or 'nenhum'))
    R = []; t0 = time.time()
    for i, q in enumerate(N):
        M = [{'role': 'system', 'content': livro}, {'role': 'user', 'content': q['frase']}]
        pr, e = pede('/apply-template', {'messages': M})
        r, e = pede('/completion', dict({'prompt': pr['prompt'], 'json_schema': forma, 'temperature': 0, 'n_predict': 300, 'cache_prompt': True, 'n_probs': 5}, **L)) if pr else (None, e)
        if not r: diz('pergunta %d: %s' % (i + 1, e)); continue
        txt = r.get('content') or ''; P = pedacos(r)
        try: f = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
        except ValueError: f = {}
        agora = str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0'
        fb = forca(P, 'bate', '[sn]'); fn = forca(P, 'mais_proxima', r'\d')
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
    json.dump(R, open(os.path.join(sai, 'certeza.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); diz('guardado na ESCOLA: %s' % os.path.join(sai, 'certeza.json'))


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


def topo():
    import torch
    L, g, ela, _R, npv = _todas(); sai = casa.pc_escola('juiz', materia='intelecto'); G = torch.load(os.path.join(sai, 'estado.pt')); n = G['feitas']; assert n == len(L), 'o estado só tem %d de %d perguntas' % (n, len(L))
    E = G['estado'].float(); dev = 'cuda' if torch.cuda.is_available() else 'cpu'; te, li = list(range(npv)), list(range(npv, len(L)))
    fala = lambda q: re.search(r'cliente: (.*)', q['frase']).group(1).strip().lower(); nas_licoes = {fala(L[i]) for i in li}; nova = [fala(L[i]) not in nas_licoes for i in te]
    def aprende(X, Y, classes, forca):   # o topo: uma camada só (linear), a entrada na mesma escala; forca = quanto ele é segurado (para não decorar)
        X = X.to(dev); mu, sd = X.mean(0, keepdim=True), X.std(0, keepdim=True) + 1e-6; Xn = (X - mu) / sd; Y = Y.to(dev)
        W = torch.zeros((X.shape[1], classes), device=dev, requires_grad=True); b = torch.zeros(classes, device=dev, requires_grad=True); opt = torch.optim.LBFGS([W, b], max_iter=200, line_search_fn='strong_wolfe')
        def passo(): opt.zero_grad(); l = torch.nn.functional.cross_entropy(Xn @ W + b, Y) + forca * (W ** 2).sum(); l.backward(); return l
        opt.step(passo); W, b = W.detach(), b.detach()
        return lambda Z: torch.softmax(((Z.to(dev) - mu) / sd) @ W + b, 1).cpu()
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


if __name__ == '__main__': {'certeza': mede, 'estado': estado, 'topo': topo}[(sys.argv[1:] or ['certeza'])[0]](*sys.argv[2:3])
