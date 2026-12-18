import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# A ESCOLA DO JUIZ (dono 18/12: "esse juiz é parte do intelecto" · "eu sinto que o B é melhor" · "a dúvida e a certeza vão para dentro do juiz").
# O juiz que a conversa USA mora no Intelecto (cerebro/intelecto/juiz.py): uma camada pequena que olha o estado de dentro dela e a certeza do
# número e dá uma nota — "esta escolha está certa?". AQUI ele APRENDE, com as lições da situação, e é MEDIDO na prova guardada:
#   python3 juiz.py le [N]             LÊ o que ela pensa em cada pergunta (as 2.000 lições + as 300 da PROVA GUARDADA, que nenhum estudo vê), do
#                                      mesmo jeito que a conversa lê (maior.usa: o formulário, a certeza e o estado de dentro depois da resposta),
#                                      num servidor À PARTE — o da conversa sai da placa enquanto isto roda (central/plantao.PLACA_TODA) e, se a
#                                      conversa o chamar de volta, isto PARA e espera. Guarda aos poucos (juiz/estado-conversa.pt) e retoma.
#                                      N = só as N primeiras de cada (um ensaio, noutro arquivo). ~3 s por pergunta.
#   python3 juiz.py treina [entrega]   ENSINA o juiz com o que foi lido (sem a placa: minutos no processador) e MEDE nas 300: ela pura × ela com o
#                                      juiz (a régua e a força escolhidas só nas lições, cada parte julgada por quem não a estudou). A TRAVA: com
#                                      o juiz não pode ficar abaixo dela pura nem do juiz que já está no cérebro. Com "entrega", o que passou na
#                                      trava vai ao CÉREBRO (intelecto.juiz.entrega) — a conversa passa a usá-lo na leitura seguinte.
# (Até 18/12 havia aqui o JUIZ À PARTE, um leitor separado dela — work/obsoletos/juiz-a-parte-ate-18-12.py — e as medidas que levaram a este:
# work/obsoletos/mede-dentro-ate-18-12.py. Os números: work/esbocos/juiz-por-dentro/ESBOCO.md.) Pedido "estuda" (matéria intelecto).
import os, json, glob, time
sys.path[:0] = [casa.cerebro(), casa.escola()]
from intelecto import maior, juiz as do_intelecto
diz = lambda *a: print(*a, flush=True)
DOBRAS, FORCAS = 4, (1e-3, 1e-2, 1e-1, 1.0)   # as partes em que as lições se dividem para escolher a força e a régua · as forças tentadas (quanto o juiz é segurado para não decorar)


def perguntas(n=None):
    """→ (as perguntas, o gabarito de cada uma, quantas são lições): as lições da situação que não são da prova da lista (as 1.000 primeiras, a
    medida antiga) e, depois delas, as 300 da PROVA GUARDADA. n = só as n primeiras de cada."""
    le = lambda nome: [json.loads(l) for l in open(casa.pc_escola('lora', 'situacao', nome, materia='intelecto'), encoding='utf-8')]
    lista = sorted(a for a in glob.glob(os.path.join(casa.pc_escola('lora', 'situacao', 'treino', materia='intelecto'), 'nota-treino-*.json')) if 'fechado' not in a)[-1]
    licoes = le('rotulos-treino.jsonl')[len(json.load(open(lista, encoding='utf-8'))):]; prova = le('rotulos-prova.jsonl')
    if n: licoes, prova = licoes[:int(n)], prova[:int(n)]
    Q = licoes + prova; return Q, [str(q['gabarito']['numero']) for q in Q], len(licoes)


def _lido(Q, n=None):
    """o que já foi lido destas perguntas (o arquivo e o que ele guarda): as frases, o estado, a decisão dela e a certeza — o que é de outras perguntas não serve"""
    import torch
    sai = casa.pc_escola('juiz', materia='intelecto'); os.makedirs(sai, exist_ok=True); arq = os.path.join(sai, 'estado-conversa%s.pt' % ('-ensaio' if n else ''))
    G = torch.load(arq) if os.path.exists(arq) else None; F = [q['frase'] for q in Q]
    return arq, G if G and G.get('frases') == F else {'frases': F, 'X': [], 'ela': [], 'certeza': []}


def le(n=None):
    import torch, lora, ao_vivo
    Q, g, nl = perguntas(n); arq, G = _lido(Q, n); diz('%d lições + %d da prova guardada · já lidas: %d · o estado fica em %s' % (nl, len(Q) - nl, len(G['ela']), arq))
    livro, forma = maior.aula('situacao'); porta = maior.PORTA + 1
    forma = dict(forma, properties=dict(forma['properties'], mais_proxima={'type': 'string', 'enum': [str(i + 1) for i in range(maior.CANDIDATAS)]}))
    fora = lambda: not maior.vivo() or maior.camadas() == maior.FORA   # o da conversa saiu da placa (ou está sendo religado)?
    t0 = time.time(); k0 = len(G['ela']); falhas = 0
    vivo = ao_vivo.Aula('situacao', 'O juiz: o que ela pensa em cada pergunta', len(Q), diz, faz='prova'); vivo.e['feitas'] = k0; vivo.e['certas'] = sum(G['ela'][i] == g[i] for i in range(k0))   # a Central mostra, pergunta a pergunta — retomando, a conta dos acertos também retoma
    def conta(passo, *a):   # contar nunca atrapalha o estudo
        try: passo(*a)
        except Exception: pass
    while len(G['ela']) < len(Q):
        esperou = 0
        while not fora():   # os dois não cabem juntos na placa: a conversa vem primeiro
            if esperou % 600 == 0: diz('   o Intelecto da conversa está na placa: espero ele sair (a conversa calada há %d s)' % maior.SILENCIO)
            time.sleep(30); esperou += 30
        with maior.ligado(diz, porta=porta) as anota:
            while len(G['ela']) < len(Q):
                k = len(G['ela']); conta(vivo.pergunta, Q[k])
                try:
                    f = anota(livro, Q[k]['frase'], forma, 300, forcas={'mais_proxima': r'\d'}, estado=True)[0]; falhas = 0   # a MESMA leitura da conversa (maior._entende)
                    if '_estado' not in f: raise RuntimeError('o estado de dentro não veio (%s)' % (f.get('sem_estado') or f.get('pelo_chat')))
                except Exception as e:
                    falhas += 1; diz('   pergunta %d: %s: %s' % (k + 1, type(e).__name__, str(e)[:200]))
                    if falhas >= 5: torch.save(G, arq); sys.exit('5 falhas seguidas: paro (o que foi lido está guardado; rodar de novo retoma)')
                    time.sleep(5); continue
                d = str(f.get('mais_proxima')) if f.get('bate') == 'sim' else '0'; c = (f.get('_forca') or {}).get('mais_proxima')
                G['ela'].append(d); G['certeza'].append(c[0] if c else None); G['X'].append(torch.tensor(f['_estado'], dtype=torch.float32))
                conta(lambda: vivo.resposta(*lora._na_tela(dict(Q[k], gabarito={'numero': g[k]}), f), d == g[k]))   # no quadro, o NOME do livro que ela escolheu e o do certo (como a prova conta: lora._na_tela)
                k += 1
                if k % 100 == 0 or k == len(Q):
                    torch.save(G, arq); seg = (time.time() - t0) / max(k - k0, 1); diz('   %d de %d · %.1f s cada · faltam ~%.0f min' % (k, len(Q), seg, (len(Q) - k) * seg / 60))
                if k % 10 == 0 and not fora(): diz('   a conversa chamou o Intelecto de volta à placa: paro e espero (li %d)' % k); torch.save(G, arq); break
    conta(vivo.fim); diz('lido: %d perguntas. Agora: python3 juiz.py treina' % len(Q))


def aprende(X, Y, forca):
    """O JUIZ APRENDE: uma camada só em cima da entrada (na mesma escala), a resposta certa ou errada; forca = quanto ele é segurado.
    → (a função que dá a nota de cada linha, o que ele aprendeu para entregar: os pesos, o viés, a média e o desvio)"""
    import torch
    mu, sd = X.mean(0, keepdim=True), X.std(0, keepdim=True) + 1e-6; Xn = (X - mu) / sd
    W = torch.zeros((X.shape[1], 2), requires_grad=True); b = torch.zeros(2, requires_grad=True); opt = torch.optim.LBFGS([W, b], max_iter=200, line_search_fn='strong_wolfe')
    def passo(): opt.zero_grad(); l = torch.nn.functional.cross_entropy(Xn @ W + b, Y) + forca * (W ** 2).sum(); l.backward(); return l
    opt.step(passo); w, v = (W[:, 1] - W[:, 0]).detach(), float(b[1] - b[0])   # certo contra errado: uma nota só
    return (lambda Z: torch.sigmoid(((Z - mu) / sd) @ w + v).tolist()), {'pesos': w.tolist(), 'vies': v, 'media': mu[0].tolist(), 'desvio': sd[0].tolist()}


def treina(entrega=None):
    import torch
    Q, g, nl = perguntas(); arq, G = _lido(Q)
    if len(G['ela']) < len(Q): sys.exit('só %d de %d perguntas lidas: antes, python3 juiz.py le' % (len(G['ela']), len(Q)))
    ela = G['ela']; E = [do_intelecto.entrada(x.tolist(), c) for x, c in zip(G['X'], G['certeza'])]   # o que o juiz olha: a mesma entrada da conversa
    tem = [i for i in range(len(Q)) if E[i]]; li = [i for i in tem if i < nl]; te = list(range(nl, len(Q)))
    X = {i: torch.tensor(E[i]) for i in tem}; Y = {i: int(ela[i] == g[i]) for i in tem}; mont = lambda I: (torch.stack([X[i] for i in I]), torch.tensor([Y[i] for i in I]))
    diz('==== lido: %d perguntas · sem a certeza (o juiz não julga): %d · a entrada do juiz: %d números · ela acertou %d de %d lições e %d de %d da prova guardada'
        % (len(Q), len(Q) - len(tem), len(E[tem[0]]), sum(ela[i] == g[i] for i in range(nl)), nl, sum(ela[i] == g[i] for i in te), len(te)))
    def decide(i, N, regua):   # o que sai: a ficha dela, ou "nenhuma" (0) quando o juiz não a confirma; sem nota, a escolha dela vale
        return '0' if ela[i] != '0' and i in N and N[i] < regua else ela[i]
    acertos = lambda I, N={}, regua=0: sum(decide(i, N, regua) == g[i] for i in I)
    melhor = None
    for forca in FORCAS:   # a força: as lições em DOBRAS partes, cada parte julgada por um juiz que estudou só as outras
        N = {}
        for d in range(DOBRAS):
            tr = [i for k, i in enumerate(li) if k % DOBRAS != d]; fo = [i for k, i in enumerate(li) if k % DOBRAS == d]
            N.update(zip(fo, aprende(*mont(tr), forca)[0](mont(fo)[0])))
        ok = sum((N[i] >= 0.5) == bool(Y[i]) for i in li); diz('   força %g: o juiz diz certo/errado igual ao gabarito em %d de %d lições (julgadas por quem não as estudou)' % (forca, ok, len(li)))
        if not melhor or ok > melhor[0]: melhor = (ok, forca, N)
    _ok, forca, N = melhor; L = list(range(nl))
    regua = max((r / 100 for r in range(100)), key=lambda r: acertos(L, N, r))   # a régua: a nota mínima para a ficha dela valer, escolhida NAS LIÇÕES
    diz('   vale: a força %g · a régua %.2f (nas lições: ela pura %d · com o juiz %d de %d)' % (forca, regua, acertos(L), acertos(L, N, regua), nl))
    f, P = aprende(*mont(li), forca); T = [i for i in te if i in X]; nota = dict(zip(T, f(mont(T)[0])))
    pura, com = acertos(te), acertos(te, nota, regua)
    derrubou = sum(ela[i] == g[i] != decide(i, nota, regua) for i in te); consertou = sum(ela[i] != g[i] == decide(i, nota, regua) for i in te)
    diz('==== A PROVA GUARDADA (%d, nunca estudadas; a régua veio das lições)' % len(te))
    diz('   ela pura %d · ela com o juiz %d · o juiz derrubou %d certas e consertou %d erradas' % (pura, com, derrubou, consertou))
    antes = do_intelecto.entregue(); a = ((antes or {}).get('prova') or {}); piso = max(pura, a.get('com', 0) if a.get('de') == len(te) else 0); passou = com >= piso
    diz('   A TRAVA (não ficar abaixo dela pura%s): %s' % (' nem do juiz que está no cérebro, %d' % a['com'] if a.get('de') == len(te) else '', 'PASSOU' if passou else 'NÃO PASSOU — este juiz não serve'))
    sai = os.path.dirname(arq); prova = {'pura': pura, 'com': com, 'derrubou': derrubou, 'consertou': consertou, 'de': len(te)}
    json.dump({'gabarito': [g[i] for i in te], 'ela': [ela[i] for i in te], 'certeza': [G['certeza'][i] for i in te], 'nota': [nota.get(i) for i in te], 'regua': regua, 'forca': forca, 'prova': prova, 'passou': passou},
              open(os.path.join(sai, 'juiz-notas.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    if entrega != 'entrega': diz('medido, nada entregue (as notas: %s). Para o que passou ir ao cérebro: python3 juiz.py treina entrega' % os.path.join(sai, 'juiz-notas.json')); return
    if not passou: sys.exit('não passou na trava: nada vai ao cérebro')
    onde = do_intelecto.entrega(regua=regua, forca=forca, licoes=len(li), prova=prova, intelecto=list(maior.GERADOR), ligado_com=list(maior.ESTADO), em=time.strftime('%Y-%m-%d %H:%M'), **P)
    n = do_intelecto.nota(G['X'][te[0]].tolist(), G['certeza'][te[0]]) if te[0] in nota else None   # conferido: o juiz entregue dá a mesma nota que o da escola
    diz('o juiz foi ao CÉREBRO: %s%s' % (onde, ' · a 1ª da prova, lida de volta: %.4f (a escola: %.4f)' % (n[0], nota[te[0]]) if n else ''))


if __name__ == '__main__': {'le': le, 'treina': treina}[(sys.argv[1:] or ['treina'])[0]](*sys.argv[2:3])
