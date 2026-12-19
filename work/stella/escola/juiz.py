import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A ESCOLA DO JUIZ (dono 18/12: "esse juiz é parte do intelecto" · "eu sinto que o B é melhor" · "a dúvida e a certeza vão para dentro do juiz").
# O juiz que a conversa USA mora no Intelecto (cerebro/intelecto/juiz.py): uma camada pequena que olha o estado de dentro dela e a certeza do
# número e dá uma nota — "esta escolha está certa?". AQUI ele APRENDE, com as lições da situação, e é MEDIDO na prova guardada:
#   python3 juiz.py le [N]             LÊ o que ela pensa em cada pergunta (LICOES lições + a PROVA GUARDADA — perguntas(): tiradas da MEMÓRIA e
#                                      montadas como a conversa, feitas uma vez e paradas na escola do PC), do mesmo jeito que a conversa lê
#                                      (maior.usa: o formulário, a certeza e o estado de dentro depois da resposta), no Intelecto que está de
#                                      pé (a conversa continua a ser atendida entre uma pergunta e outra). Guarda aos poucos e retoma
#                                      (juiz/estado-memoria.pt). N = só as N primeiras de cada (um ensaio, noutro arquivo). ~3 s por pergunta.
#   python3 juiz.py treina [entrega]   ENSINA o juiz com o que foi lido (sem a placa: minutos no processador) e MEDE nas 300: ela pura × ela com o
#                                      juiz (a régua e a força escolhidas só nas lições, cada parte julgada por quem não a estudou). A TRAVA: com
#                                      o juiz não pode ficar abaixo dela pura nem do juiz que já está no cérebro. Com "entrega", o que passou na
#                                      trava vai ao CÉREBRO (intelecto.juiz.entrega) — a conversa passa a usá-lo na leitura seguinte.
# (Até 18/12 havia aqui o JUIZ À PARTE, um leitor separado dela — work/obsoletos/juiz-a-parte-ate-18-12.py — e as medidas que levaram a este:
# work/obsoletos/mede-dentro-ate-18-12.py. Até 18/12 à noite as lições e a prova eram as do LoRA, feitas dos ARQUIVOS da colheita — só a
# Lulinet, para cliente, 6 candidatas: juiz/estado-conversa.pt, o juiz dos 280 de 300. Os números: work/esbocos/juiz-por-dentro/ESBOCO.md.)
# Pedido "estuda" (matéria intelecto).
import os, re, json, zlib, time
sys.path[:0] = [casa.cerebro(), casa.escola()]
from intelecto import maior, juiz as do_intelecto
diz = lambda *a: print(*a, flush=True)
DOBRAS, FORCAS = 4, (1e-3, 1e-2, 1e-1, 1.0)   # as partes em que as lições se dividem para escolher a força e a régua · as forças tentadas (quanto o juiz é segurado para não decorar)


LICOES, PROVA = 2000, 300   # quantas perguntas ensinam o juiz · quantas só medem (a prova guardada)


def perguntas(n=None):
    """→ (as perguntas, o gabarito de cada uma, quantas são lições): as lições do juiz e, depois delas, a PROVA GUARDADA — tiradas da MEMÓRIA e
    montadas como a conversa (supergerar.gerar_situacao: quem fala, a mesa do catálogo; a prova = as fichas que nenhuma lição vê). São feitas
    UMA vez e ficam paradas na escola do PC (juiz/perguntas-<parte>.jsonl): a memória muda todo dia, a prova guardada não — é com a mesma
    lista que uma nota se compara com a outra. n = só as n primeiras de cada."""
    import supergerar
    sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True)
    def parte(p, quantas, semente):
        arq = os.path.join(sai, 'perguntas-%s.jsonl' % p)
        if not os.path.exists(arq):
            P = supergerar.gerar_situacao(quantas, semente=semente, livro=maior.aula('situacao')[0], parte=p); diz('feitas da memória: %d perguntas de %s → %s' % (len(P), p, arq))
            if len(P) < quantas: sys.exit('a memória só deu %d de %d perguntas de %s (sem o catálogo ligado nesta máquina?): nada guardado' % (len(P), quantas, p))
            open(arq + '.novo', 'w', encoding='utf-8').write(''.join(json.dumps(q, ensure_ascii=False) + '\n' for q in P)); os.replace(arq + '.novo', arq)
        return [json.loads(l) for l in open(arq, encoding='utf-8')]
    licoes, prova = parte('treino', LICOES, 1), parte('prova', PROVA, 2)
    if n: licoes, prova = licoes[:int(n)], prova[:int(n)]
    Q = licoes + prova; return Q, [str(q['gabarito']['numero']) for q in Q], len(licoes)


def _lido(Q, arq, campos):
    """o que já foi lido destas perguntas (o que o arquivo guarda: as frases e, de cada uma, os campos) — o que é de outras perguntas não serve"""
    import torch
    G = torch.load(arq) if os.path.exists(arq) else None; F = [q['frase'] for q in Q]
    return G if G and G.get('frases') == F and all(c in G for c in campos) else dict({'frases': F}, **{c: [] for c in campos})


def leitura(Q, arq, campos, uma, acertou, nome):
    """A LEITURA DO QUE ELA PENSA, um lugar só (o juiz de uma aula ou de outra lê por aqui): faz as perguntas Q ao Intelecto que está de pé (o
    da conversa: o mesmo programa, ligado do mesmo jeito — maior.ESTADO; se não houver, liga um e desliga ao sair) e guarda, de cada uma, os
    campos que uma(anota, q) devolve → ({o campo: o valor}, (a pergunta e a resposta como o quadro da Central mostra)). acertou(G, k) = ela
    acertou a pergunta k? (a conta do quadro, que também retoma). Guarda aos poucos em arq e retoma de onde parou. → o que foi lido."""
    import torch, aula_ao_vivo
    G = _lido(Q, arq, campos); feitas = lambda: len(G[campos[0]]); k0 = feitas(); t0 = time.time(); falhas = 0
    diz('%d perguntas · já lidas: %d · o estado fica em %s' % (len(Q), k0, arq))
    vivo = aula_ao_vivo.Aula('situacao', nome, len(Q), diz, faz='prova'); vivo.e['feitas'] = k0; vivo.e['certas'] = sum(acertou(G, i) for i in range(k0))   # a Central mostra, pergunta a pergunta — retomando, a conta dos acertos também retoma
    def conta(passo, *a):   # contar nunca atrapalha o estudo
        try: passo(*a)
        except Exception: pass
    with maior.ligado(diz) as anota:
        while feitas() < len(Q):
            k = feitas(); conta(vivo.pergunta, Q[k])
            try: lido, quadro = uma(anota, Q[k]); falhas = 0
            except Exception as e:
                falhas += 1; diz('   pergunta %d: %s: %s' % (k + 1, type(e).__name__, str(e)[:200]))
                if falhas >= 5: torch.save(G, arq); sys.exit('5 falhas seguidas: paro (o que foi lido está guardado; rodar de novo retoma)')
                time.sleep(5); continue
            for c in campos: G[c].append(lido[c])
            conta(lambda: vivo.resposta(*quadro, acertou(G, k))); k += 1
            if k % 100 == 0 or k == len(Q):
                torch.save(G, arq); seg = (time.time() - t0) / max(k - k0, 1); diz('   %d de %d · %.1f s cada · faltam ~%.0f min' % (k, len(Q), seg, (len(Q) - k) * seg / 60))
    conta(vivo.fim); return G


def _mesa():
    """A MESA COM QUE A CONVERSA LÊ HOJE → (o que vai na frente de cada pergunta, a marca dela). Desde 19/12 a bibliotecária põe a ficha do
    robô na mesa antes de ele ler (maior.na_mesa, bibliotecaria.quem) e o juiz, ensinado com leituras SEM ela, ficou para trás: barrou leituras
    certas. Por isso a escola lê do MESMO jeito que a conversa, e o que foi lido com outra mesa ou outro livro NÃO SERVE: a marca (do livro +
    da frente) vai no nome do arquivo do que se leu e na prova em que o juiz é medido — mudou a mesa, lê-se de novo; o de antes fica onde está."""
    sys.path.insert(0, casa.memoria()); import bibliotecaria
    frente = maior.na_mesa(bibliotecaria.quem('argus')); return frente, '%08x' % zlib.crc32((maior.aula('situacao')[0] + frente).encode())


def _arquivo(n=None):
    sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True); return os.path.join(sai, 'estado-memoria-%s%s.pt' % (_mesa()[1], '-ensaio' if n else ''))


CAMPOS = ('X', 'ela', 'certeza')   # o que se guarda de cada pergunta: o estado de dentro depois da resposta, a decisão dela e a certeza do número


def le(n=None):
    import torch, lora
    Q, g, nl = perguntas(n); G = dict(zip((q['frase'] for q in Q), g)); livro, forma = maior.aula('situacao'); frente = _mesa()[0]
    so = lambda q: dict(forma, properties=dict(forma['properties'], mais_proxima={'type': 'string', 'enum': re.findall(r'^\[(\d+)\] ', q['frase'], re.M)}))   # só os números que existem na mesa desta pergunta (como a conversa: maior._entende)
    def uma(anota, q):
        f = anota(livro, frente + q['frase'], so(q), 300, forcas={'mais_proxima': r'\d'}, estado=True)[0]   # a MESMA leitura da conversa (maior._entende), com a mesma mesa (_mesa)
        if not f.get('_estado'): raise RuntimeError('o estado de dentro não veio (%s)' % (f.get('sem_estado') or f.get('pelo_chat')))
        c = (f.get('_forca') or {}).get('mais_proxima')
        return ({'X': torch.tensor(f['_estado'][0], dtype=torch.float32), 'ela': str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0', 'certeza': c[0][0] if c else None},
                lora._na_tela(dict(q, gabarito={'numero': G[q['frase']]}), f))   # no quadro, o NOME do livro que ela escolheu e o do certo (como a prova conta: lora._na_tela)
    leitura(Q, _arquivo(n), CAMPOS, uma, lambda L, k: L['ela'][k] == g[k], 'O juiz: o que ela pensa em cada pergunta'); diz('lido. Agora: python3 juiz.py treina')


def aprende(X, Y, forca):
    """O JUIZ APRENDE: uma camada só em cima da entrada (na mesma escala), a resposta certa ou errada; forca = quanto ele é segurado.
    → (a função que dá a nota de cada linha, o que ele aprendeu para entregar: os pesos, o viés, a média e o desvio)"""
    import torch
    mu, sd = X.mean(0, keepdim=True), X.std(0, keepdim=True) + 1e-6; Xn = (X - mu) / sd
    W = torch.zeros((X.shape[1], 2), requires_grad=True); b = torch.zeros(2, requires_grad=True); opt = torch.optim.LBFGS([W, b], max_iter=200, line_search_fn='strong_wolfe')
    def passo(): opt.zero_grad(); l = torch.nn.functional.cross_entropy(Xn @ W + b, Y) + forca * (W ** 2).sum(); l.backward(); return l
    opt.step(passo); w, v = (W[:, 1] - W[:, 0]).detach(), float(b[1] - b[0])   # certo contra errado: uma nota só
    return (lambda Z: torch.sigmoid(((Z - mu) / sd) @ w + v).tolist()), {'pesos': w.tolist(), 'vies': v, 'media': mu[0].tolist(), 'desvio': sd[0].tolist()}


def ensina(X, Y):
    """ENSINA O JUIZ com os exemplos (X = a entrada de cada um, Y = 1 certo · 0 errado), escolhendo a FORÇA sem gastar exemplo: eles se dividem
    em DOBRAS partes e cada parte é julgada por um juiz que estudou só as outras — a força em que esses juízes mais acertam é a que vale.
    → (a força, a nota CRUZADA de cada exemplo — a de quem não o estudou, para escolher a régua —, a função do juiz final, o que entregar)"""
    melhor = None; I = range(len(Y))
    for forca in FORCAS:
        N = [None] * len(Y)
        for d in range(DOBRAS):
            tr = [i for i in I if i % DOBRAS != d]; fo = [i for i in I if i % DOBRAS == d]
            for i, v in zip(fo, aprende(X[tr], Y[tr], forca)[0](X[fo])): N[i] = v
        ok = sum((N[i] >= 0.5) == bool(Y[i]) for i in I); diz('   força %g: o juiz diz certo/errado igual ao gabarito em %d de %d exemplos (julgados por quem não os estudou)' % (forca, ok, len(Y)))
        if not melhor or ok > melhor[0]: melhor = (ok, forca, N)
    _ok, forca, N = melhor; f, P = aprende(X, Y, forca); return forca, N, f, P


def treina(entrega=None):
    import torch
    Q, g, nl = perguntas(); arq = _arquivo(); G = _lido(Q, arq, CAMPOS)
    if len(G['ela']) < len(Q): sys.exit('só %d de %d perguntas lidas: antes, python3 juiz.py le' % (len(G['ela']), len(Q)))
    ela = G['ela']; E = [do_intelecto.entrada(x.tolist(), c) for x, c in zip(G['X'], G['certeza'])]   # o que o juiz olha: a mesma entrada da conversa
    tem = [i for i in range(len(Q)) if E[i]]; li = [i for i in tem if i < nl]; te = list(range(nl, len(Q)))
    X = {i: torch.tensor(E[i]) for i in tem}; Y = {i: int(ela[i] == g[i]) for i in tem}; mont = lambda I: (torch.stack([X[i] for i in I]), torch.tensor([Y[i] for i in I]))
    diz('==== lido: %d perguntas · sem a certeza (o juiz não julga): %d · a entrada do juiz: %d números · ela acertou %d de %d lições e %d de %d da prova guardada'
        % (len(Q), len(Q) - len(tem), len(E[tem[0]]), sum(ela[i] == g[i] for i in range(nl)), nl, sum(ela[i] == g[i] for i in te), len(te)))
    def decide(i, N, regua):   # o que sai: a ficha dela, ou "nenhuma" (0) quando o juiz não a confirma; sem nota, a escolha dela vale
        return '0' if ela[i] != '0' and i in N and N[i] < regua else ela[i]
    acertos = lambda I, N={}, regua=0: sum(decide(i, N, regua) == g[i] for i in I)
    forca, Nc, f, P = ensina(*mont(li)); N = dict(zip(li, Nc)); L = list(range(nl))
    regua = max((r / 100 for r in range(100)), key=lambda r: acertos(L, N, r))   # a régua: a nota mínima para a ficha dela valer, escolhida NAS LIÇÕES
    diz('   vale: a força %g · a régua %.2f (nas lições: ela pura %d · com o juiz %d de %d)' % (forca, regua, acertos(L), acertos(L, N, regua), nl))
    T = [i for i in te if i in X]; nota = dict(zip(T, f(mont(T)[0])))
    pura, com = acertos(te), acertos(te, nota, regua)
    derrubou = sum(ela[i] == g[i] != decide(i, nota, regua) for i in te); consertou = sum(ela[i] != g[i] == decide(i, nota, regua) for i in te)
    diz('==== A PROVA GUARDADA (%d, nunca estudadas; a régua veio das lições)' % len(te))
    diz('   ela pura %d · ela com o juiz %d · o juiz derrubou %d certas e consertou %d erradas' % (pura, com, derrubou, consertou))
    qual = zlib.crc32((''.join(Q[i]['frase'] for i in te) + _mesa()[1]).encode())   # a prova guardada em que se mediu, lida com ESTA mesa: só se compara nota da MESMA prova, lida do mesmo jeito
    antes = do_intelecto.entregue(); a = ((antes or {}).get('prova') or {}); mesma = a.get('qual') == qual; piso = max(pura, a.get('com', 0) if mesma else 0); passou = com >= piso
    diz('   A TRAVA (não ficar abaixo dela pura%s): %s' % (' nem do juiz que está no cérebro, %d' % a['com'] if mesma else ' — o juiz que está no cérebro foi medido noutra prova: não se compara' if a else '', 'PASSOU' if passou else 'NÃO PASSOU — este juiz não serve'))
    sai = os.path.dirname(arq); prova = {'pura': pura, 'com': com, 'derrubou': derrubou, 'consertou': consertou, 'de': len(te), 'qual': qual}
    json.dump({'gabarito': [g[i] for i in te], 'ela': [ela[i] for i in te], 'certeza': [G['certeza'][i] for i in te], 'nota': [nota.get(i) for i in te], 'regua': regua, 'forca': forca, 'prova': prova, 'passou': passou},
              open(os.path.join(sai, 'juiz-notas.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    if entrega != 'entrega': diz('medido, nada entregue (as notas: %s). Para o que passou ir ao cérebro: python3 juiz.py treina entrega' % os.path.join(sai, 'juiz-notas.json')); return
    if not passou: sys.exit('não passou na trava: nada vai ao cérebro')
    onde = do_intelecto.entrega(regua=regua, forca=forca, licoes=len(li), prova=prova, intelecto=list(maior.GERADOR), ligado_com=list(maior.ESTADO), em=time.strftime('%Y-%m-%d %H:%M'), **P)
    n = do_intelecto.nota(G['X'][te[0]].tolist(), G['certeza'][te[0]]) if te[0] in nota else None   # conferido: o juiz entregue dá a mesma nota que o da escola
    diz('o juiz foi ao CÉREBRO: %s%s' % (onde, ' · a 1ª da prova, lida de volta: %.4f (a escola: %.4f)' % (n[0], nota[te[0]]) if n else ''))


if __name__ == '__main__': {'le': le, 'treina': treina}[(sys.argv[1:] or ['treina'])[0]](*sys.argv[2:3])
