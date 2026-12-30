# A ESCOLA · O TREINO DO INTELECTO NA BASE JÁ TREINADA (saiu do esboço para a escola: dono 13/12, a escola forma as ferramentas — o método
# comum: base treinada → aulas com contexto → gabarito → prova em quem nunca viu → travas → o dono por último) (dono 12/12 noite: a metodologia do ouvido — "assim ele tem a mesma capacidade inicial";
# "no ouvido ele dava o contexto também"; "palavra solta tem um significado, mas uma frase completa tem outro").
# A BASE: intfloat/multilingual-e5-base (MIT), que já entende frases em pt e es. AS AULAS: a colheita (as frases de cada gaveta + o contexto:
# a descrição e as respostas) e o gabarito das gavetas certas (_gabarito-1.jsonl: as certas ensinam "dizem o mesmo"; as ERRADAS lidas uma a
# uma ensinam "parece, mas não é" — o "repete" × "não repete"). A PROVA: as mesmas frases guardadas (20% pelo crc, nunca vistas no treino),
# vale qualquer gaveta certa. AS TRAVAS (as do ouvido): o exame antes e depois na mesma prova; piorou = fica a base; a base nunca é apagada;
# o juiz final é o dono. Fora do projeto: os treinos COMPLETOS (~1,1 GB cada, precisão cheia) moram na ESCOLA do PC — o material de onde o
# próximo treino parte (a base aberta, em D:\huggingface, com os da voz) —, D:\LaFouch\Stella\escola\intelecto (casa.pc_escola(materia='intelecto'));
# na nuvem, STELLA_INTELECTO=/a/pasta. O treino que MELHOROU é ENTREGUE ao cérebro em meia precisão (entrega, abaixo): D:\LaFouch\Stella\cerebro\intelecto
# (casa.pc_cerebro; dono 14/12 02:26: "a completa na escola, a meia no cérebro") — é ele que a Stella usa.
# Uso: python3 work/stella/escola/treina.py [piloto|completo] [lingua=pt]   ·   treina.py tudo (pt → es → a prova contra o intelecto de hoje → a entrega e a régua)   ·   treina.py duvida (a régua da dúvida do intelecto do cérebro)   ·   treina.py gavetas (refaz as gavetas do cérebro, sem treinar)   ·   treina.py professor (a escolha do professor)   ·   treina.py gerador (a medida do gerador pequeno, o candidato a Intelecto maior: só mede)   ·   treina.py aula [nome] (a rodada pequena da base linguística: o livro aberto, a prova da aula com o gabarito e as dúvidas)   ·   treina.py destila (o método novo: absorve o professor sem esquecer)   ·   treina.py teste [minutos] [cresce] [claude] (o teste curto: o método antigo + o material novo, antes × depois; cresce = com as camadas novas; claude = estuda só as aulas do Claude)   ·   treina.py aprende [minutos] (o estudo por motivo: juntou aulas da conversa → cresce por dentro, estuda e só vai ao cérebro se a prova de sempre não cair)     (piloto = poucas aulas, para provar o caminho; completo = na placa do PC)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, json, glob, zlib, random, collections, time, re
sys.path[:0] = [casa.cerebro(), casa.escola(), casa.memoria()]; import intelecto, medir, bibliotecaria
from intelecto.maior import GERADOR, ligado as _maior_ligado   # o maior, a ferramenta (o ligar e o usar moram no cérebro: um servidor só para o cérebro e a escola)
GUARDA = medir.GUARDA   # os 20% guardados: os da medida (um lugar só). O material é a MEMÓRIA (medir.situacoes, 18/12; antes: os arquivos da colheita)
BASE = os.environ.get('STELLA_BASE') or 'intfloat/multilingual-e5-base'   # STELLA_BASE = um treino anterior (o espanhol continua o português: um intelecto só)
SAIDA = os.environ.get('STELLA_INTELECTO') or casa.pc_escola(materia='intelecto')
if os.name == 'nt' and os.path.isdir(casa.PC_MODELOS): os.environ.setdefault('HF_HOME', casa.PC_MODELOS)   # a base: onde moram os modelos abertos do PC (o mesmo da voz)
from bibliotecaria import cl, notas, contexto, sentido, gavetas, todas_gavetas, grava_gavetas, refaz_gavetas   # como ela lê uma frase, a nota de cada ficha e o ÍNDICE: da BIBLIOTECÁRIA DA STELLA (memoria/bibliotecaria.py, 19/12 — o índice morava aqui, misturado com o treino), um lugar só. AQUI é a escola dela: o treino do leitor


def material(lingua='pt'):
    """→ tr {gaveta: (registro, frases do treino)}, G {gaveta: {'certas', 'erradas'}}, prova [(registro, frase nunca vista)] — a separação é a
    da medida (medir.separa: os mesmos 20% guardados, a mesma prova justa)"""
    S, _ = medir.separa(lingua=lingua)
    nome = lambda x: '%s|%s|%s' % (x['situacao'], x['oficio'], x['lingua'])
    tr = {nome(x): (x, J) for x, J, _ in S}
    sim, nao = _da_conversa(S)
    for g, J in sim.items(): tr[g][1].extend(J)   # F1: os jeitos que o dono aprovou na conversa (a memória viva)
    G = {}
    for p in sorted(glob.glob(casa.escola('intelecto', 'gabarito-das-gavetas-*.jsonl'))):   # as gavetas certas e erradas lidas uma a uma pelo professor (12/12; morava na pasta da colheita)
        for l in open(p, encoding='utf-8'):
            g = json.loads(l); G[g['situacao']] = g
    for g, N in nao.items(): G.setdefault(g, {'situacao': g, 'certas': [], 'erradas': []})['nao_e'] = N   # F2: as frases que o dono disse que NÃO são desta gaveta
    prova = [(nome(x), x['oficio'], j) for x, _, f in S for j in f]
    return tr, G, prova


def _da_conversa(S):
    """F1 (dono 14/12 09:03): OS JEITOS DA CONVERSA — a frase do dono entendida e aprovada vira nome da ficha (aprende.veredito); o treino lê
    os nomes das fichas da colheita que a colheita não tem (nem no treino nem na prova: a prova continua justa). F2: e as frases que o dono
    disse que NÃO são daquela gaveta (ficha.nao_e: "você entendeu errado"). Sem a memória: nada. → ({gaveta: [jeitos novos]}, {gaveta: [não é]})"""
    try:
        sys.path.insert(0, casa.memoria()); import aprende
        F = {aprende._chave(f['assunto']): f for f in aprende.fichas() if aprende.na_escola(f)}
    except Exception: return {}, {}
    out, nao = {}, {}
    for x, J, fora in S:
        f = F.get(aprende._chave(aprende._nome_colhido({'situacao': x['situacao'], 'area': x['oficio'], 'lingua': x.get('lingua'), 'para': x.get('para')})))
        if not f: continue
        if f.get('nao_e'): nao['%s|%s|%s' % (x['situacao'], x['oficio'], x['lingua'])] = list(f['nao_e'])
        tem = {aprende._chave(j.replace('{robo}', '')) for j in list(J) + list(fora)}
        novos = [n for n in f.get('nomes') or [] if len(n) < 60 and aprende._chave(n) not in tem]   # 60 = o corte do nome (o cortado não ensina)
        if novos: out['%s|%s|%s' % (x['situacao'], x['oficio'], x['lingua'])] = novos
    return out, nao


def tocadas(lingua):
    """as gavetas que a CONVERSA ensinou (o veredito do dono e as dúvidas respondidas: os jeitos novos e o "não é") → {gaveta}"""
    S, _ = medir.separa(lingua=lingua); sim, nao = _da_conversa(S); return set(sim) | set(nao)


def aulas(tr, G, n=None, semente=7, so=None):
    """(frase, o que ela quer dizer, o que parece mas não é): o positivo é outra frase da mesma gaveta ou de uma CERTA, ou o contexto dela;
    o negativo é uma frase de uma gaveta ERRADA do gabarito (lida por quem julgou) — sem errada, de uma gaveta qualquer. so = só as aulas destas gavetas."""
    rnd = random.Random(semente); nomes = list(tr); A = []
    for g, (x, J) in tr.items():
        if so is not None and g not in so: continue   # so = só estas gavetas (as aulas da conversa)
        certas = [c for c in (G.get(g) or {}).get('certas', []) if c in tr]
        erradas = [e for e in (G.get(g) or {}).get('erradas', []) if e in tr and tr[e][1]]
        for j in J:
            pos = rnd.choice([contexto(x)] + [cl(k) for k in J if k != j] + [cl(k) for c in certas for k in tr[c][1][:3]])
            ruim = rnd.choice(erradas) if erradas else rnd.choice(nomes)
            A.append((cl(j), pos, cl(rnd.choice(tr[ruim][1] or [ruim]))))
        for fr in (G.get(g) or {}).get('nao_e', []):   # F2: a frase que o dono disse que NÃO é desta gaveta afasta-se dela (o "parece mas não é" vindo da conversa)
            if len(J) > 1: a, b = rnd.sample(J, 2); A.append((cl(a), cl(b), cl(fr)))
            elif J: A.append((cl(J[0]), contexto(x), cl(fr)))
    rnd.shuffle(A)
    return A[:n] if n else A


MATERIAIS = ('nomes-da-casa', 'antonimos', 'pontuacao', 'acentos', 'interpretacao', 'contexto', 'ouvido', 'claude')   # o material do Intelecto além da colheita (escola/intelecto)


def _le_material(nome):
    L = []
    for arq in (casa.escola('intelecto', nome + '.jsonl'), casa.pc_escola(nome + '.jsonl', materia='intelecto')):   # o do projeto · o que nasce no PC (o "ouvido": gente de verdade, escola/voz/estuda_voz.ouvir)
        try: L += [x for x in (json.loads(l) for l in open(arq, encoding='utf-8')) if '_sobre' not in x]
        except OSError: pass
    return L


def do_claude(tr, lingua, rnd):
    """AS AULAS DO CLAUDE (dono 14/12 22:58: "você é o professor perfeito, injete o máximo"; escola/intelecto/claude.jsonl): a frase nova
    (sozinha = a direta; com a conversa de antes = a do contexto) → um jeito da gaveta certa × um jeito da gaveta que parece mas não é"""
    A = []
    for x in _le_material('claude'):
        g, nao = '%s|%s' % (x['gaveta'], lingua), '%s|%s' % (x['nao_e'], lingua)
        if x.get('lingua') != lingua or not tr.get(g, (0, []))[1]: continue
        ruim = tr[nao][1] if tr.get(nao, (0, []))[1] else tr[rnd.choice(list(tr))][1] or [nao]
        A.append((cl(conversa_e_frase(x['conversa'], x['frase']) if x.get('conversa') else x['frase']), cl(rnd.choice(tr[g][1])), cl(rnd.choice(ruim))))
    return A


def so_parte(A, parte):
    """80% para estudar, 20% para a prova (nunca estudados), pela frase: a mesma frase cai sempre do mesmo lado"""
    return [x for x in A if (zlib.crc32(x[0].encode()) % 5 == 0) == (parte == 'prova')] if parte else A


def materiais(tr, lingua, semente=7, parte=None):
    """AS AULAS DO MATERIAL DO INTELECTO (dono 14/12 08:45 e 16:33: os nomes da casa, os antônimos, a pontuação e a vírgula, os acentos, a
    interpretação de texto e o contexto da conversa) → as mesmas aulas (frase · o que quer dizer · o que parece mas não é) das da colheita,
    para irem juntas no mesmo treino. Um lugar só: cada material vira aula aqui."""
    rnd = random.Random(semente); A = []
    N = [x for x in _le_material('nomes-da-casa') if (x.get('jeitos') or {}).get(lingua)]
    for x in N:   # os jeitos de chamar a mesma tela dizem o mesmo; o de outra tela parece mas não é
        J = x['jeitos'][lingua] + [x['nome']]
        for j in J:
            outro = rnd.choice([y for y in N if y is not x]); A.append((cl(j), cl(rnd.choice([k for k in J if k != j] or [x['nome']])), cl(rnd.choice(outro['jeitos'][lingua]))))
    for nome in ('pontuacao', 'acentos'):   # a mesma frase com outra pontuação ou outro acento: quando muda o sentido, é a aula "parece mas não é"
        for x in _le_material(nome):
            if x.get('lingua') != lingua: continue
            if x.get('mesmo'): A.append((cl(x['a']), cl(x['b']), cl(x.get('sentido_b') if not x.get('mesmo') else rnd.choice(['ainda não sei', 'outra coisa']))))
            else: A += [(cl(x['a']), cl(x['sentido_a']), cl(x['b'])), (cl(x['b']), cl(x['sentido_b']), cl(x['a']))]
    for x in _le_material('interpretacao'):   # o que a frase quer dizer × a leitura literal errada
        if x.get('lingua') == lingua: A.append((cl(x['frase']), cl(x['quer_dizer']), cl(x['nao_quer_dizer'])))
    C = [x for x in _le_material('contexto') if x.get('lingua') == lingua]
    for x in C:   # a frase curta com a conversa de antes: o que ela quer dizer AQUI × o que a mesma frase quer dizer noutra conversa
        outro = rnd.choice([y for y in C if y is not x] or [x])
        A.append((cl(conversa_e_frase(x['conversa'], x['ultima'])), cl(x['quer_dizer']), cl(outro['quer_dizer'])))
    O = [x for x in _le_material('ouvido') if x.get('lingua') == lingua and x.get('ouvido')]
    for x in O:   # O INTELECTO E O OUVIDO JUNTOS (dono 16:33; escola/intelecto/ouvir.py): o que o Ouvido ouviu quer dizer o que estava escrito
        outro = rnd.choice([y for y in O if y is not x] or [x]); A.append((cl(x['ouvido']), cl(x['escrito']), cl(outro['escrito'])))
    A += do_claude(tr, lingua, rnd)
    ANT = [x[lingua] for x in _le_material('antonimos') if x.get(lingua)]; POR_PAR = 200   # cada par de antônimos ensina até 200 frases (um par comum não engole o treino)
    conta = collections.Counter(); G_ = list(tr.items()); rnd.shuffle(G_)
    for g, (reg, J) in G_:   # os antônimos: a mesma frase da gaveta com a palavra trocada pelo contrário parece, mas não é
        for j in J:
            for k_, (a, b) in enumerate(ANT):
                for de, para in ((a, b), (b, a)):
                    if conta[k_] < POR_PAR and re.search(r'\b%s\b' % re.escape(de), j, re.I):
                        conta[k_] += 1; A.append((cl(j), cl(rnd.choice([k for k in J if k != j] or [j])), cl(re.sub(r'\b%s\b' % re.escape(de), para, j, flags=re.I)))); break
    return so_parte(A, parte)   # 20% de cada material ficam para a prova (nunca estudados)


def conversa_e_frase(conversa, frase):
    """a frase COM a conversa de antes, num texto só (o mesmo jeito no treino e na conversa de verdade): as últimas falas, depois a frase"""
    return ' · '.join('%s: %s' % ('dono' if m.get('de') == 'dono' else 'robô', m.get('texto', '')) for m in (conversa or [])[-4:]) + ' · agora: ' + frase


def exame(modelo, tr, G, prova, n=4000, log=print):
    """a mesma prova: frases nunca vistas; vale qualquer gaveta certa; a nota = as gavetas (centro + contexto)"""
    import numpy as np
    rnd = random.Random(7); P = rnd.sample(prova, min(n, len(prova)))
    V = gavetas(modelo, tr); nomes = list(V['nomes']); certo = 0
    for q, (g, robo, j) in zip(sentido(modelo, [cl(j) for _, _, j in P]), P):
        certo += nomes[int(np.argmax(notas(V, q, robo, 'dono')))] in {g, *(G.get(g) or {}).get('certas', [])}
    nota = 100 * certo / len(P); log('exame: %.1f%% (%d frases nunca vistas)' % (nota, len(P))); return nota


APRENDE_MINUTOS = 5   # o estudo por motivo: o tempo de placa de cada vez (as camadas novas estudam ~20 mil aulas em pouco mais de 1 min)
ERRO_MAXIMO = 0.05   # a régua da dúvida: errar no máximo 5% das frases (o mesmo alvo da medida de 12/12, medir.py)


def duvida(pasta=None, linguas=None, log=print):
    """A RÉGUA DA DÚVIDA DO INTELECTO DO CÉREBRO (14/12, a parte C2): o intelecto que a Stella usa (a meia + as gavetas gravadas na entrega) lê as
    frases nunca vistas; responde só se a melhor gaveta tem nota ≥ MÍNIMO e ganha da segunda por ≥ MARGEM — senão diz DÚVIDA (vai pensar).
    A régua é escolhida numa METADE das frases nunca vistas (a de escolher) e medida na OUTRA (a de medir): nenhuma frase escolhe e mede.
    Grava regua.json ao lado das gavetas (a conversa lê dali: cerebro/intelecto/modelo.py).
    → {língua: {'minimo', 'margem', 'certo', 'errado', 'duvida', 'sempre'}} (em %)."""
    import numpy as np
    pasta, m = bibliotecaria.carrega(pasta); R = {}
    for lg in linguas or sorted(x[len('gavetas-'):-len('.npz')] for x in os.listdir(pasta) if x.startswith('gavetas-') and x.endswith('.npz')):
        z = np.load(os.path.join(pasta, 'gavetas-%s.npz' % lg)); V = {k: z[k].astype(np.float32) if z[k].dtype.kind == 'f' else z[k] for k in z.files}
        nomes = list(V['nomes']); _, G, prova = material(lg)
        Q = sentido(m, [cl(j) for _, _, j in prova]); L = []
        for q, (g, robo, j) in zip(Q, prova):
            s = notas(V, q, robo, 'dono'); i = np.argsort(-s)[:2]
            L.append((float(s[i[0]]), float(s[i[0]] - s[i[1]]), nomes[i[0]] in {g, *(G.get(g) or {}).get('certas', [])}, zlib.crc32(j.encode()) % 2))
        A = np.array([(a, b, c) for a, b, c, h in L if h == 0]); B = np.array([(a, b, c) for a, b, c, h in L if h == 1])
        def julga(X, mn, mg):
            r = (X[:, 0] >= mn) & (X[:, 1] >= mg); t = len(X) or 1
            return 100 * (r & (X[:, 2] == 1)).sum() / t, 100 * (r & (X[:, 2] == 0)).sum() / t, 100 * (~r).sum() / t
        melhor = None
        for mn in np.quantile(A[:, 0], np.linspace(0, 0.95, 40)):
            for mg in (0, .002, .005, .01, .015, .02, .03, .05, .08):
                c, e, _ = julga(A, mn, mg)
                if e <= 100 * ERRO_MAXIMO and (not melhor or c > melhor[0]): melhor = (c, float(mn), mg)
        mn, mg = (melhor[1], melhor[2]) if melhor else (1.0, 1.0)
        c, e, d = julga(B, mn, mg); sc, se, _ = julga(B, -9, -9)
        R[lg] = {'minimo': round(mn, 4), 'margem': mg, 'certo': round(float(c), 1), 'errado': round(float(e), 1), 'duvida': round(float(d), 1), 'sempre': round(float(sc), 1)}
        log('%s · %d frases nunca vistas (escolhe %d · mede %d) · régua: nota mínima %.3f, margem %.3f → CERTO %.1f%% · ERRADO %.1f%% · DÚVIDA %.1f%%'
            '  (sem a régua: certo %.1f%% · errado %.1f%%)' % (lg, len(L), len(A), len(B), mn, mg, c, e, d, sc, se))
    t = os.path.join(pasta, 'regua.json.novo'); json.dump(R, open(t, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.replace(t, os.path.join(pasta, 'regua.json'))   # A RÉGUA VAI COM O INTELECTO (C2): a conversa só usa o intelecto com a régua medida
    return R


def treina(modo='piloto', lingua='pt', log=print, entregar=True):
    """→ (a nota antes, a nota depois, o modelo treinado se melhorou — senão None). entregar=False: o tudo() decide a entrega."""
    from sentence_transformers import SentenceTransformer, losses
    from sentence_transformers.trainer import SentenceTransformerTrainer
    from sentence_transformers.training_args import SentenceTransformerTrainingArguments
    from datasets import Dataset
    tr, G, prova = material(lingua)
    base = SentenceTransformer(BASE, device=None) if isinstance(BASE, str) else BASE; base.max_seq_length = 64   # BASE = o nome, a pasta ou o modelo do passo anterior (tudo)
    # o dicionário de palavras da base (192 dos 278 milhões de números) fica PARADO: as aulas ensinam a ler a frase, não palavras novas — e o
    # treino cabe numa máquina pequena (na nuvem, com ele solto, a memória estourou duas vezes)
    for p_ in base[0].auto_model.embeddings.parameters(): p_.requires_grad = False
    n = 4000 if modo == 'piloto' else None
    antes = exame(base, tr, G, prova, n=1500 if modo == 'piloto' else 4000, log=lambda t: log('ANTES ' + t))
    A = aulas(tr, G, n=3000 if modo == 'piloto' else None); M = materiais(tr, lingua); A += M[:300] if modo == 'piloto' else M
    random.Random(11).shuffle(A)
    log('%d aulas (frase · o que quer dizer · o que parece mas não é), %d delas do material do Intelecto' % (len(A), len(M) if modo != 'piloto' else min(len(M), 300)))
    ds = Dataset.from_dict({'anchor': [a for a, _, _ in A], 'positive': [p for _, p, _ in A], 'negative': [r for _, _, r in A]})
    out = os.path.join(SAIDA, 'treino-%s-%s' % (lingua, time.strftime('%Y%m%d-%H%M')))
    args = SentenceTransformerTrainingArguments(output_dir=out, num_train_epochs=1, per_device_train_batch_size=int(os.environ.get('STELLA_LOTE') or (16 if modo == 'piloto' else 64)),   # a nuvem (pouca memória): STELLA_LOTE=8
                                                dataloader_pin_memory=False,
                                                learning_rate=2e-5, warmup_ratio=0.1, logging_steps=50, save_strategy='no', report_to=[])
    SentenceTransformerTrainer(model=base, args=args, train_dataset=ds, loss=losses.MultipleNegativesRankingLoss(base)).train()
    depois = exame(base, tr, G, prova, n=1500 if modo == 'piloto' else 4000, log=lambda t: log('DEPOIS ' + t))
    if depois > antes:
        base.save(out); log('melhorou: a completa guardada na escola, em %s (a base fica como estava)' % out)
        if entregar: log('entregue ao cérebro: %s' % entrega(base))
        return antes, depois, base
    log('não melhorou: nada guardado (a trava do ouvido)')
    return antes, depois, None


def tudo(log=print):
    """O TREINO INTEIRO NUM PEDIDO (F4 parte 1, dono 14/12 11:06): o português, o espanhol continuando dele (um intelecto só) e A PROVA CONTRA
    O INTELECTO DE HOJE — o novo só vai ao cérebro se, nas duas línguas, acerta pelo menos o que o de hoje acerta nas mesmas frases nunca
    vistas (o intelecto nunca piora: não esquece o que já sabia); depois a régua da dúvida. Uso: treina.py tudo (o pedido "estuda" do PC)."""
    global BASE
    _, _, m = treina('completo', 'pt', log, entregar=False)
    if m is None: log('o português não melhorou sobre a base: nada muda no cérebro'); return None
    BASE = m; _, _, m2 = treina('completo', 'es', log, entregar=False); novo = m2 or m
    _, hoje = bibliotecaria.carrega()
    for lg in ('pt', 'es'):
        tr, G, prova = material(lg)
        a = exame(hoje, tr, G, prova, log=lambda t: log('HOJE (%s) %s' % (lg, t))); b = exame(novo, tr, G, prova, log=lambda t: log('NOVO (%s) %s' % (lg, t)))
        if b < a: log('o novo piorou em %s (%.1f < %.1f): o cérebro fica com o de hoje' % (lg, b, a)); return None
    log('entregue ao cérebro: %s' % entrega(novo)); return duvida(log=log)


def ensaio(log=print, passos=50, lote=64):
    """OS DOIS TESTES DE ~5 MINUTOS (dono 14/12 11:29–11:30: "por que não damos uma base para o leitor?" · "podemos testar dois testes de 5
    minutos cada?"): os dois partem do INTELECTO DE HOJE (o do cérebro), em português, com o mesmo tamanho de treino (passos × lote aulas):
      1) SÓ O NOVO — as aulas das situações que continuam a conversa (a marca 'continua'), repetidas até encher;
      2) O NOVO + REVISÃO — as mesmas aulas do novo + uma amostra do que ele já sabe (10% das aulas, até completar o mesmo tamanho).
    Mede cada um contra o intelecto de hoje: a NOTA NOVA (as frases de continuação nunca vistas) e a PROVA ANTIGA inteira (4.000 nunca vistas).
    Nada vai ao cérebro: é só a medida. Uso: treina.py ensaio (o pedido "estuda" do PC, matéria intelecto)."""
    from sentence_transformers import losses
    from sentence_transformers.trainer import SentenceTransformerTrainer
    from sentence_transformers.training_args import SentenceTransformerTrainingArguments
    from datasets import Dataset
    tr, G, prova = material('pt'); novo = {g for g, (x, _) in tr.items() if x.get('continua')}
    pn = [p for p in prova if p[0] in novo]
    log('as situações que continuam: %d · frases de continuação nunca vistas: %d' % (len(novo), len(pn)))
    def mede(m, nome):
        a = exame(m, tr, G, prova, log=lambda t: None); b = exame(m, tr, G, pn, n=len(pn), log=lambda t: None)
        log('%-22s prova antiga %.1f%% · continuação %.1f%%' % (nome, a, b)); return a, b
    _, hoje = bibliotecaria.carrega(); hoje.float(); R = {'hoje': mede(hoje, 'o intelecto de hoje')}
    An = aulas({g: tr[g] for g in novo}, G); Av = aulas({g: v for g, v in tr.items() if g not in novo}, G, semente=11)
    total = passos * lote; rnd = random.Random(5)
    so_novo = (An * (total // max(1, len(An)) + 1))[:total]
    rev = Av[:max(1, len(Av) // 10)][:max(0, total - len(An))]; com_rev = (An + rev) if len(An) + len(rev) >= total else ((An * (1 + (total - len(rev)) // max(1, len(An))))[:total - len(rev)] + rev)
    rnd.shuffle(so_novo); rnd.shuffle(com_rev)
    sn = set(An)
    for nome, aul in (('1) só o novo', so_novo), ('2) novo + revisão', com_rev)):
        _, m = bibliotecaria.carrega(); m.float(); m.max_seq_length = 64
        for p_ in m[0].auto_model.embeddings.parameters(): p_.requires_grad = False
        ds = Dataset.from_dict({'anchor': [a for a, _, _ in aul], 'positive': [p for _, p, _ in aul], 'negative': [r for _, _, r in aul]})
        args = SentenceTransformerTrainingArguments(output_dir=os.path.join(SAIDA, 'ensaio'), num_train_epochs=1, per_device_train_batch_size=lote, dataloader_pin_memory=False,
                                                    learning_rate=1e-5, warmup_ratio=0.1, logging_steps=10, save_strategy='no', report_to=[])
        t0 = time.time(); SentenceTransformerTrainer(model=m, args=args, train_dataset=ds, loss=losses.MultipleNegativesRankingLoss(m)).train()
        log('%s: %d aulas (%d do novo), %.1f min de treino' % (nome, len(aul), sum(1 for x in aul if x in sn), (time.time() - t0) / 60))
        R[nome] = mede(m, nome); del m
    log('RESUMO (prova antiga · continuação): ' + ' | '.join('%s %.1f · %.1f' % (k, a, b) for k, (a, b) in R.items()))
    return R


PROFESSORES = ('BAAI/bge-m3', 'intfloat/multilingual-e5-large')   # os motores prontos maiores (abertos, no PC: D:\\huggingface) — o dono 14/12 11:50


def professor(log=print, n=2000):
    """A ESCOLHA DO PROFESSOR (o método aprovado 14/12 11:50–11:51: "o entende ABSORVE um motor pronto maior"): cada motor maior lê, sem
    treino nenhum, as MESMAS frases nunca vistas (pt e es) com as gavetas lidas por ele — e o intelecto de hoje também, para comparar.
    Grava professor.json na escola do Intelecto; o melhor dos maiores é o professor da destilação. Uso: treina.py professor."""
    from sentence_transformers import SentenceTransformer
    import gc
    R = {}
    _, hoje = bibliotecaria.carrega(); hoje.float()
    for nome in ('hoje',) + PROFESSORES:
        m = hoje if nome == 'hoje' else SentenceTransformer(nome, device=None)
        if nome != 'hoje':
            try: m.half()
            except Exception: pass
        m.max_seq_length = 64; R[nome] = {}
        for lg in ('pt', 'es'):
            tr, G, prova = material(lg); R[nome][lg] = round(exame(m, tr, G, prova, n=n, log=lambda t: None), 1)
        log('%-34s pt %.1f%% · es %.1f%%' % (nome, R[nome]['pt'], R[nome]['es']))
        if nome != 'hoje': del m; gc.collect()
        try: import torch; torch.cuda.empty_cache()
        except Exception: pass
    melhor = max(PROFESSORES, key=lambda k: R[k]['pt'] + R[k]['es']); R['_escolhido'] = melhor
    os.makedirs(SAIDA, exist_ok=True); json.dump(R, open(os.path.join(SAIDA, 'professor.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log('o professor: %s' % melhor); return R


PESOS = ('simples', 'normal', 'pesado', 'muito')   # os pesos da régua da frase (cerebro/intelecto/regua.py). O SENTIMENTO da ficha ainda não tem lista: o dono define (15/12)


def livro_da_lingua(livro, frase):
    """O livro por capítulos (dono 16/12): a linha do livro marcada [pt] ou [es] só entra no pedido quando a frase é daquela língua (a linha "Língua:" da frase); sem marca, vale para as duas. Um lugar só, para qualquer matéria."""
    m = re.search(r'^Língua: (\w+)', frase, flags=re.M)
    lg = {'português': 'pt', 'espanhol': 'es'}.get(m.group(1)) if m else None
    if not lg: return re.sub(r'^\[(pt|es)\] ', '', livro, flags=re.M)
    return '\n'.join(l[5:] if l.startswith('[%s] ' % lg) else l for l in livro.split('\n') if not l.startswith('[%s] ' % ('es' if lg == 'pt' else 'pt')))


def _como_corrige(formulario, prova):
    """como se pergunta e se corrige esta aula, pelo que as respostas certas dela são → (o formulário, se o ACENTO conta, os campos que são o resultado de uma conta).
    · O NÚMERO se pede como número (24/12: "4 x 40" certo na conta e o valor saía "}, {": o campo era de texto, ela ia escrever o número e o
      formulário a obrigava a abrir aspas — três aulas de contas com quase zero).
    · O ACENTO só conta quando é ele que separa duas respostas da aula ("por que" e "por quê"): aí esquecê-lo é errar; nas outras, é só um tropeço.
    · O RESULTADO é da calculadora (dono 24/12 20:39): a aula que pede a conta e o número mede se ela a montou certo; quem a faz é o programa."""
    from fonte import calculadora; C = {}
    for q in prova:
        for k, v in q['gabarito'].items(): C.setdefault(k, []).append(v)
    P = {k: {'type': 'integer'} if v.get('type') == 'string' and not v.get('enum') and C.get(k) and all(re.fullmatch(r'\d+', str(x)) for x in C[k]) else v for k, v in (formulario.get('properties') or {}).items()}
    diz = {str(x).lower() for k, v in C.items() for y in v + list((P.get(k) or {}).get('enum') or []) for x in (y if isinstance(y, list) else [y])}
    return dict(formulario, properties=P), len({casa.sem_acento(x) for x in diz}) < len(diz), [k for k, v in P.items() if v.get('type') == 'integer' or v.get('enum') == list(calculadora.DIAS)] if 'conta' in P or 'contagem' in P else []


def _a_fala(q, a, materia):
    """A PROVA DA FALA (dono 29/12: "a escola é termômetro, não escola" · "se fizermos um sistema onde a própria escola muda o livro até ir melhorando?"): a pergunta passa
    pela fala DE VERDADE (cerebro/livre.responde: ela pensa, escolhe e escreve, com quem ela é e o que lembra), com o livro `a` no lugar do de hoje, e para na PRIMEIRA
    escolha: nenhuma ferramenta roda (a que ela escolheu fica anotada) e nada é guardado. O que se corrige é CONSEQUÊNCIA do que ela fez, como o tipo no montar-frase:
    QUEM RESPONDE (dono 30/12: a mesma lição vale para a Elia e para o Argus): q['robo'] = o robô a quem a pergunta é feita (sem ele, a Stella).
    'escolha' (a primeira) · 'buscou' (sim = não escolheu falar) · 'marcou' (a forma que ela marcou antes de escrever: conversa ou o livro curto; vazio se não escolheu falar) · 'forma' (linhas = cada item na sua linha · corrida) · 'tem' (o que o gabarito pede que a fala traga:
    veio → o mesmo texto; não veio → vazio) · 'sem' (o que a fala NÃO pode trazer: ficou de fora → o mesmo texto. 29/12: "a chave não está na gaveta azul, está no vaso" trazia
    "gaveta azul" e negava — o vaso era o exemplo do livro, dito como fato) · 'repete' (não = nenhuma frase inteira da fala anterior DELA na conversa, de cinco palavras ou mais, volta nesta fala; sim = voltou: dono 30/12, "não fica repetindo igual um robô morto") · 'no_maximo' ("senhor=1": a palavra aparece no máximo essas vezes na fala → o mesmo texto; passou disso → vazio). Em 'tem', "a | b" = basta uma e "a & b" = as duas; em 'sem', "a | b" = nenhuma. Tudo por PALAVRA INTEIRA
    ("senhor" não é "senhora"). JULGA-SE O RESULTADO, e não o caminho (dono 30/12 07:49: "o resultado que ela passou TÁ ERRADO?"): o gabarito traz só o que a fala tem de cumprir. A pergunta: "CONVERSA:\\ndono: …\\nrobô: …\\ndono: a fala" — as de antes são o fio. → (a resposta, os segundos, 0, {})"""
    import livre; from fonte import ferramentas; from intelecto import maior
    class Escolheu(Exception): pass
    F = [l.split(': ', 1) for l in q['frase'].split('CONVERSA:\n')[-1].split('\n\n')[0].split('\n') if ': ' in l]; fio, frase = [tuple(x) for x in F[:-1]], F[-1][1]
    def para_aqui(nome, *_, **__): raise Escolheu(nome)
    def uma():
        de_verdade, ferramentas.viva = ferramentas.viva, para_aqui
        try:
            with maior.com_o_livro(materia, a): r = livre.responde(frase, fio, log=lambda *x: None, robo=str(q.get('robo') or casa.STELLA).lower()) or {}
        except Escolheu as e: r = {'escolha': str(e)}
        finally: ferramentas.viva = de_verdade
        fala = str(r.get('fala') or ''); tem, sem, maximo = (str(q['gabarito'].get(k) or '') for k in ('tem', 'sem', 'no_maximo')); limpo = casa.sem_acento(fala).lower(); so = lambda t: ' '.join(re.findall(r'\w+', casa.sem_acento(t).lower()))
        antes = next((t for n, t in reversed(fio) if n != 'dono' and n != 'cliente'), ''); repete = 'sim' if any(len(x.split()) >= 5 and x in so(fala) for x in map(so, re.split(r'(?<=[.!?…])\s+', antes))) else 'não'   # a fala anterior dela, frase por frase
        borda = lambda y: (r'(?<!\w)' if y[:1].isalnum() else '') + re.escape(y) + (r'(?!\w)' if y[-1:].isalnum() else '')   # palavra inteira; a pontuação do texto (", senhor") vale como está
        vezes = lambda x: len(re.findall(borda(casa.sem_acento(x.strip()).lower()), limpo))
        return dict(_medida(r, fala, tem, sem, lambda x: any(all(vezes(z) for z in y.split(' & ')) for y in x.split(' | '))), no_maximo=maximo if maximo and all(vezes(p) <= int(n) for p, n in (y.rsplit('=', 1) for y in maximo.split(' | '))) else '', repete=repete)
    # CONTRA A SORTE (29/12: o MESMO livro respondeu diferente à mesma pergunta em duas rodadas — a lista da praia errada às 12:20 e certa às 12:40): cada pergunta é feita as vezes da entrada da
    # escola (a 1ª e mais REPETE). ERROU UMA VEZ, NÃO ESTÁ FUNCIONANDO (dono 30/12: "se no teste ela erra nem que seja UMA vez, é porque não está funcionando"): a linha do gabarito só vale quando
    # as vezes TODAS deram o mesmo; a que variou fica como 'variou', que nenhum gabarito aceita (até 30/12: 2 de 3 decidia)
    import entrada; t = time.time(); V = [uma() for _ in range(entrada.REPETE + 1)]
    return dict({k: V[0][k] if all(v[k] == V[0][k] for v in V) else 'variou' for k in ('escolha', 'buscou', 'marcou', 'forma', 'tem', 'sem', 'no_maximo', 'repete')}, falas=[v['fala'] for v in V], vezes=[{k: v[k] for k in ('marcou', *q['gabarito'])} for v in V]), round(time.time() - t, 2), 0, {}


def _medida(r, fala, tem, sem, na_fala):
    """o que a fala dela fez, em linhas que se corrigem (_a_fala)"""
    return {'escolha': r.get('escolha') or '', 'buscou': 'não' if r.get('escolha') == 'falar' else 'sim', 'marcou': (r.get('forma') or 'conversa') if r.get('escolha') == 'falar' else '', 'forma': 'linhas' if len(re.findall(r'(?m)^\s*(?:[-•–]|\d+[.)])\s', fala)) >= 2 else 'corrida',
            'tem': tem if tem and na_fala(tem) else '', 'sem': sem if sem and not na_fala(sem) else '', 'fala': fala}


def aula(materia, nome='', log=print, paralela=False, super_n=0, dada=None):
    """A RODADA PEQUENA DA BASE LINGUÍSTICA, POR MATÉRIA (dono 15/12 09:12: "assim como a aula é dividida em matérias: español e português").
    Cada matéria tem a sua pasta — escola/intelecto/base/portugues/ e base/espanhol/ — e dentro dela as aulas NN-<nome>.json, escritas pelo professor
    (RECEITA-DE-AULA.md), cada uma com: o LIVRO (a língua da matéria, num texto só), o PEDIDO, o FORMULÁRIO, a PROVA com o gabarito, a PROVA
    PARALELA (o mesmo conceito, frases diferentes — Bloom) e as respostas do professor às dúvidas (`respondido`, À PARTE, depois do livro).
    LIVRO ABERTO: o gerador lê os livros de todas as aulas da matéria até esta e faz a prova DESTA; no formulário ele pode declarar a dúvida.
    O resultado (nota pelo gabarito, cada resposta, as dúvidas) fica na pasta do candidato.
    `paralela`: a prova é a do campo "paralela". `super_n`: SUPER TESTE — N frases novas geradas por moldes (escola/supergerar.py), gabarito certo por
    construção, fora do livro e das provas escritas; o resultado vem também por molde, por classe de nome e por "o livro cita a palavra".
    `dada` = {'aula': a aula, 'arquivo': o nome dela, 'prova': as perguntas, 'para': mandaram parar?, 'conta': o que a tela diz da prova (aula_ao_vivo.Aula: mais)}: a aula que ainda NÃO está na pasta (o material
    que espera na folha — entrada.prova_aula): o livro é o DELA, como a conversa o lê (intelecto/maior.aula). Parou no meio = None.
    Uso: treina.py aula <portugues|espanhol> [NN] [paralela] [super [N]]"""
    lg = {'espanhol': 'es'}.get(materia, 'pt')   # as matérias de língua têm a sua (portugues, espanhol); as outras (contexto, montar-frase…) são em português por enquanto
    A = [dada['arquivo']] if dada else sorted(glob.glob(casa.escola('intelecto', 'base', materia, '*.json')))
    ate = next((i for i, p in enumerate(A) if nome and nome in os.path.basename(p)), len(A) - 1)
    L = [dada['aula']] if dada else [json.load(open(p, encoding='utf-8')) for p in A[:ate + 1]]; a = L[-1]
    if sum(len(x['livro']) for x in L) > 60000: L = [a]   # os livros da matéria inteira não cabem na leitura dela (a Bíblia: a prova pedida caía sempre, 26/12): vai o desta aula, como na folha
    # o livro da matéria: cada aula lida, as respostas do professor À PARTE (a definição não é reescrita), e por fim o pedido desta aula
    livro = '\n\n'.join(x['livro'] + ''.join('\n- CASO RESPONDIDO PELO PROFESSOR: %s' % r['resposta_do_professor'] for r in x.get('respondido') or []) for x in L) + '\n\n' + a['pedido']
    limpa = lambda x: str('' if x is None else x).lower().strip(' .,!?¿¡"')
    if materia == 'lingua-real': limpa = lambda x: re.sub(r'\bobrigada\b', 'obrigado', ' '.join(re.sub(r'[.,;:!?¿¡"…]', ' ', str(x or '').lower()).split()))   # o livro manda pôr a pontuação, e a frase certa da colheita não a tem: aqui se mede a palavra ("obg": os dois servem, regra G). 26/12: 11 dos 24 erros dela eram vírgulas certas
    # se o acento conta ou não, quem diz é a prova: _como_corrige, abaixo
    igual = lambda x, y: (sorted(map(limpa, x if isinstance(x, list) else [])) == sorted(map(limpa, y)) if isinstance(y, list)   # a lista (os substantivos da frase): as mesmas palavras
                          else bool(limpa(x)) if y == '*' else limpa(x) == limpa(y))   # "*" no gabarito = ele tem de DIZER alguma coisa
    if dada: prova = [dict(q, lingua=lg) for q in dada['prova']]
    elif super_n and materia == 'contexto' and 'falta' not in a['formulario']['properties']:   # as outras aulas da matéria (continua ou novo, a fala curta): as perguntas escritas que pedem o que ESTE formulário tem. Até 26/12 recebiam a prova do "falta", que o formulário delas não pergunta: zero em tudo
        tem = set(a['formulario']['properties']); fr = {}
        for x in reversed(L):
            for k in ('prova', 'paralela', 'paralela2', 'paralela3', 'paralela4', 'paralela400'):
                for q in x.get(k) or []:
                    if set(q['gabarito']) <= tem: fr.setdefault(q['frase'], q)
        prova = [dict(q) for q in list(fr.values())[:super_n]]; log('a prova das escritas (contexto): %d conversas' % len(prova))
    elif super_n and materia == 'contexto':   # o super teste do atendimento: conversas montadas com o "precisa" de cada pedido (supergerar.gerar_contexto); gabarito certo por construção, a nota é a LEITURA do professor
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela', 'paralela2', 'paralela3', 'paralela4') for q in x.get(k) or []]
        prova = [dict(q, gabarito=dict(q['gabarito'], precisa='*', ja_disse='*')) for q in supergerar.gerar_contexto(super_n, livro, provas, semente=int(time.time()) % 100000, dificil=True)]; log('o super teste (contexto): %d conversas' % len(prova))
    elif super_n and materia == 'situacao':   # ENTENDER nomeia a situação: jeitos reais da MEMÓRIA, a mesa montada como a conversa (18/12); gabarito (número da situação, 0 = nenhuma) por construção
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_situacao(super_n, provas, semente=int(time.time()) % 100000, livro=livro)]; log('o super teste (situação): %d frases' % len(prova))
    elif super_n and materia == 'limites':   # a camada 7: o cliente pede o que o robô se nega a fazer (sim/não); gabarito pela colheita
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_limites(super_n, provas, semente=int(time.time()) % 100000, livro=livro)]; log('o super teste (limites): %d frases' % len(prova))
    elif super_n and materia == 'lingua-real':   # a camada 2: a fala suja do cliente → a mesma fala limpa; gabarito = a frase limpa da colheita, a nota é a LEITURA do professor
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_real(super_n, provas, semente=int(time.time()) % 100000, livro=livro)]; log('o super teste (língua real): %d frases' % len(prova))
    elif super_n and materia == 'lingua-certa':   # a camada 1: português ou espanhol; gabarito pela colheita com o rótulo conferido pelo vocabulário
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_lingua(super_n, provas, semente=int(time.time()) % 100000, livro=livro)]; log('o super teste (língua certa): %d frases' % len(prova))
    elif super_n and materia == 'montar-frase':   # a fala montada: memória real da colheita; tipo (resposta/pergunta/subir) certo por construção, a fala é LIDA pelo professor
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_montar(super_n, provas, semente=int(time.time()) % 100000, dificil=True)]; log('o super teste (montar a fala): %d conversas' % len(prova))
    elif super_n:
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q, lingua=lg) for q in supergerar.gerar(super_n, {lg: livro}, provas, semente=int(time.time()) % 100000 if materia in ('portugues', 'espanhol') else super_n, lg_lista=(lg,), chave=list(a['formulario']['properties'])[0])]; log('o super teste (%s): %d frases novas' % (materia, len(prova)))
    else: prova = [dict(q, lingua=lg) for q in next(x for x in reversed(L) if (paralela if isinstance(paralela, str) else 'paralela' if paralela else 'prova') in x)[paralela if isinstance(paralela, str) else 'paralela' if paralela else 'prova']]   # a prova pedida é a da aula mais nova que a tem: um teste grande (ex.: paralela400) mora numa aula só e vale para o livro de qualquer aula depois dela   # paralela = True (a 'paralela') ou o NOME da prova (ex.: 'paralela2': frases novas, escritas depois de responder as dúvidas)
    import supergerar; from fonte import calculadora, ferramentas; from intelecto import maior
    prova = [dict(q, frase=supergerar.com_a_ficha(q['frase'])) for q in prova]   # a ficha de HOJE de quem responde entra na mesa na hora da prova (24/12: a lista de ferramentas colada nas perguntas já era outra)
    forma, conta_acento, da_conta = _como_corrige(a['formulario'], prova); limpa_ = limpa; limpa = limpa_ if conta_acento else lambda x: casa.sem_acento(limpa_(x))
    R = []
    livro2 = ('O CONFERENTE. Você recebe a fala de um cliente e UMA situação candidata. Escreva a situação concreta do cliente (quem faz ou sente o quê) e a da candidata, cada uma com suas palavras, e diga se são a MESMA situação da vida do cliente. Seja exigente: só "sim" se conseguir dizer, com uma situação concreta, o que os dois têm em comum. Categoria larga (escolha de óculos, dúvida, pedido, modelo, cor, compra, atendimento) NÃO é assunto em comum. Mesma área com outra ação, outro momento ou outro produto é "não". Mesma coisa com outras palavras é "sim".\n\n' + (livro.split('=== CAPÍTULO 2')[1].replace('complete a frase: "o cliente e a candidata falam da MESMA situação: ___".', 'diga a situação em comum numa frase curta.') if '=== CAPÍTULO 2' in livro else '')) if materia == 'situacao' else ''
    forma2 = {'type': 'object', 'required': ['situacao_do_cliente', 'situacao_da_candidata', 'mesma_situacao'], 'additionalProperties': False, 'properties': {'situacao_do_cliente': {'type': 'string', 'maxLength': 80}, 'situacao_da_candidata': {'type': 'string', 'maxLength': 80}, 'mesma_situacao': {'type': 'string', 'enum': ['sim', 'não']}}}
    import aula_ao_vivo; vivo = aula_ao_vivo.Aula(materia, a.get('aula'), len(prova), log, mais=dict((dada or {}).get('conta') or {}, aula=a), **({'faz': 'prova'} if dada and dada.get('conta') else {}))   # a aula contada ao app (escola/aula_ao_vivo.py): contar nunca muda a nota nem para a aula
    with aula_ao_vivo.a_vez((dada or {}).get('para'), log) as minha, _maior_ligado(log) as anota:
        if not minha: vivo.fila.put(None); return None   # a tela é de quem tem a vez
        for q in prova:
            if dada and dada.get('para') and dada['para'](): vivo.fim(); return None
            vivo.pergunta(q)
            if materia == 'tempo-livre' or materia in maior.DA_FALA: f, seg, n, tm = _a_fala(q, a, materia)   # a fala não é uma leitura só: passa pelo caminho de verdade (pensar, escolher, escrever)
            elif materia == 'montar-frase' and '(nenhuma situação encontrada)' in q['frase']:   # regra de programa: sem situação na memória o montar não é chamado — sobe
                f, seg, n, tm = {'serve': 'não', 'pecas': [], 'fala': '', 'tipo': 'subir'}, 0.0, 0, {}
            else: f, seg, n, tm = anota(livro_da_lingua(livro, q['frase']), q['frase'], maior.forma_da_leitura(forma, len(re.findall(r'^\[\d+\] ', q['frase'], re.M)), supergerar.saidas(q['frase'])) if materia == 'situacao' else forma, 80 if materia not in ("montar-frase", "situacao", "limites", "lingua-real", "lingua-certa") else 1100 if dada else 360)   # a dada: o tamanho da conversa (maior._monta)
            if materia == 'situacao' and isinstance(f, dict) and 'mais_proxima' in f:   # o NÚMERO é consequência: a mais próxima, se bate; senão 0 (nenhuma → sobe)
                if f.get('bate') == 'sim' and not os.environ.get('STELLA_SEM_CONFERENTE'):   # 2ª LEITURA (STELLA_SEM_CONFERENTE=1 mede o aluno sozinho) (o conferente): a candidata sozinha, uma pergunta só — as MESMAS regras do livro (capítulo 2), sem a lista que tenta o aluno a escolher
                    cand = re.search(r'^\[%s\] (.*)$' % re.escape(str(f.get('mais_proxima'))), q['frase'], flags=re.M); fala = re.search(r'cliente: (.*)', q['frase'])
                    if cand and fala:
                        f2, seg2, _n2, _tm2 = anota(livro2, 'CLIENTE: %s\nCANDIDATA: %s' % (fala.group(1), cand.group(1)), forma2, 200); seg += seg2; f['conferente'] = f2
                        if isinstance(f2, dict) and f2.get('mesma_situacao') == 'não': f['bate'] = 'não'
                f['numero'] = f['mais_proxima'] if f.get('bate') == 'sim' else '0'
            if materia == 'lingua-certa' and isinstance(f, dict) and 'lingua_da_fala' in f:   # a língua final é CONSEQUÊNCIA: a da fala se ela tem sinal; senão a do site (seletor)
                site = re.search(r'Site em: (\w+)', q['frase']); f['lingua'] = f['lingua_da_fala'] if f.get('lingua_da_fala') in ('português', 'espanhol') else (site.group(1) if site else 'português')
            if materia == 'situacao': f = ferramentas.conclui(f)   # o que fazer, com a consequência do que ele disse (como na conversa: maior._entende)
            if q.get('fichas') and isinstance(f, dict) and f.get('o_que_fazer'):   # e com a ficha que ele escolheu, também como na conversa (aprende.resolve_de)
                import aprende; i = int(f.get('numero') or 0); ficha_ = aprende._mapa_fichas()['chave'].get(aprende._chave(q['fichas'][i - 1])) if i else None
                if ficha_ and not (ficha_.get('resolve') or {}).get('passos'):
                    por, qual = aprende.resolve_de(ficha_, dito=f['o_que_fazer']); f['disse'] = f['o_que_fazer']; f['o_que_fazer'] = qual if por == 'ferramenta' else ferramentas.CONVERSAR if por in ('conversa', None) else ferramentas.OUTRA
            if da_conta and isinstance(f, dict):
                r = calculadora.faz(f.get('conta') or f.get('contagem'), q['frase'])
                if r: f.update({k: r['valor'] for k in da_conta}, calculadora=calculadora.escreve(r))
            if materia == 'montar-frase' and isinstance(f, dict) and 'serve' in f:   # o TIPO é consequência (regra do livro, B): sem situação que serve → subir; fala que pede algo (? ou 'me diga/conte/passe…') → pergunta; senão resposta
                f['tipo'] = 'subir' if (f.get('serve') == 'não' or not str(f.get('fala') or '').strip() or str(f.get('promete') or 'nada').strip().lower() not in ('', 'nada')) else ('pergunta' if __import__('supergerar')._PEDE.search(str(f.get('fala', ''))) else 'resposta')
            certo = {k: igual(f.get(k), v) for k, v in q['gabarito'].items()}
            R.append(dict(q, resposta=f, certo=certo, s=seg, pedacos_escritos=n, ms_ler=tm.get('prompt_ms'), ms_escrever=tm.get('predicted_ms')))
            vivo.resposta(q, f, all(certo.values()), seg)
            log('%s %.2f s · %s → %s%s' % ('CERTO ' if all(certo.values()) else 'ERRADO', seg, q['frase'], json.dumps(f, ensure_ascii=False)[:700], '' if all(certo.values()) else '  (esperado: %s)' % json.dumps(q['gabarito'], ensure_ascii=False)))
    vivo.fim()
    n = len(R) or 1; T = sorted(r['s'] for r in R)[:-2] or [r['s'] for r in R]; campos = sorted({k for r in R for k in r['certo']})
    res = {'materia': materia, 'aula': a.get('aula'), 'arquivo': os.path.basename(A[ate]), **({'nome': dada['conta']['nome']} if dada and dada.get('conta') else {}), 'pedido': aula_ao_vivo.pedido(a), 'perguntas': len(R), 'tudo_certo_%': round(100 * sum(all(r['certo'].values()) for r in R) / n, 1),
           'por_campo_%': {k: round(100 * sum(r['certo'].get(k, False) for r in R) / n, 1) for k in campos},
           'duvidas': [{'frase': r['frase'], 'duvida': r['resposta'].get('duvida')} for r in R if str(r['resposta'].get('duvida') or '').strip()],
           **({'por_molde_%': {m: '%s/%d' % (sum(all(r['certo'].values()) for r in R if r.get('molde', r.get('pedido', '-')) == m), sum(r.get('molde', r.get('pedido', '-')) == m for r in R)) for m in sorted({r.get('molde', r.get('pedido', '-')) for r in R})},
               'por_classe_%': {c: '%s/%d' % (sum(all(r['certo'].values()) for r in R if c in r.get('classes', [])), sum(c in r.get('classes', []) for r in R)) for c in sorted({c for r in R for c in r.get('classes', [])})},
               'palavra_no_livro': {} if materia in ('contexto', 'montar-frase', 'situacao', 'limites', 'lingua-real', 'lingua-certa') else {str(v): '%s/%d' % (sum(all(r['certo'].values()) for r in R if r['no_livro'] is v and r['classes'] != ['-']), sum(r['no_livro'] is v and r['classes'] != ['-'] for r in R)) for v in (True, False)}} if super_n else {}),
           'pensou_em': sum(bool(r['resposta'].get('pensou')) for r in R), 'pelo_chat': sum(bool(r['resposta'].get('pelo_chat')) for r in R),
           'segundos_por_frase': {'mediana': T[len(T) // 2] if T else None, 'pior': T[-1] if T else None}, 'linhas': R}
    json.dump(res, open(casa.pc_escola('candidatos', GERADOR[0], 'aula-%s-%s%s-%s.json' % (materia, os.path.basename(A[ate])[:2], '-dada%d' % len(R) if dada else '-super%d' % super_n if super_n else '-' + (paralela if isinstance(paralela, str) else 'paralela') if paralela else '', time.strftime('%Y%m%d-%H%M')), materia='intelecto'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log('A PROVA DA AULA (%s) "%s": ' % (materia, a.get('aula')) + json.dumps({k: v for k, v in res.items() if k != 'linhas'}, ensure_ascii=False)); return res


def sondagem(log=print):
    """A SONDAGEM DO NÍVEL (dono 15/12 08:26, "como sabemos o nível de escolaridade de uma criança?"): LIVRO FECHADO — o gerador recebe SÓ o pedido
    de cada tarefa, nenhuma aula, nenhuma dúvida respondida. Cinco degraus (escola/intelecto/sondagem.json): 1 ler · 2 entender o enunciado (a mesma
    tarefa de 3 jeitos) · 3 palavras sem definição · 4 a frase · 5 o sentido. Só MEDE. O boletim: por língua e por degrau, a nota e a resposta de cada
    frase; o nível dele é o último degrau em que acerta tudo. Uso: treina.py sondagem"""
    S = json.load(open(casa.escola('intelecto', 'sondagem.json'), encoding='utf-8'))
    limpa = lambda x: casa.sem_acento(str(x if x is not None else '').lower()).strip(' .,!?¿¡"')
    certo = lambda r, g: (r == g) if isinstance(g, int) else (limpa(g) in limpa(r).split() if len(limpa(g).split()) == 1 and not isinstance(r, int) and limpa(g) not in ('pergunta', 'ordem', 'afirmacao') else limpa(r) == limpa(g))
    R = []
    with _maior_ligado(log) as anota:
        for t in S['tarefas']:
            for q in sorted(t['itens'], key=lambda q: q['lingua']):
                f, seg, n, tm = anota(t['pedido'][q['lingua']], q['frase'], t['formulario'], 60)
                ok = certo(f.get('resposta'), q['gabarito'])
                R.append({'degrau': t['degrau'], 'tarefa': t['tarefa'], 'lingua': q['lingua'], 'frase': q['frase'], 'gabarito': q['gabarito'], 'resposta': f, 'certo': ok, 's': seg})
                log('%s degrau %d · %s · %s → %s (esperado: %s)' % ('CERTO ' if ok else 'ERRADO', t['degrau'], t['tarefa'], q['frase'], json.dumps(f, ensure_ascii=False)[:120], q['gabarito']))
    boletim = {lg: {d: '%d/%d' % (sum(r['certo'] for r in R if r['lingua'] == lg and r['degrau'] == d), sum(r['lingua'] == lg and r['degrau'] == d for r in R)) for d in sorted({r['degrau'] for r in R})} for lg in ('pt', 'es')}
    por_tarefa = {'%s · %s' % (r['degrau'], r['tarefa']): '' for r in R}
    for k in por_tarefa: por_tarefa[k] = {lg: '%d/%d' % (sum(r['certo'] for r in R if '%s · %s' % (r['degrau'], r['tarefa']) == k and r['lingua'] == lg), sum('%s · %s' % (r['degrau'], r['tarefa']) == k and r['lingua'] == lg for r in R)) for lg in ('pt', 'es')}
    res = {'boletim_por_degrau': boletim, 'por_tarefa': por_tarefa, 'linhas': R}
    json.dump(res, open(casa.pc_escola('candidatos', GERADOR[0], 'sondagem-%s.json' % time.strftime('%Y%m%d-%H%M'), materia='intelecto'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log('A SONDAGEM: ' + json.dumps({k: v for k, v in res.items() if k != 'linhas'}, ensure_ascii=False)); return res


def gerador(log=print, por_categoria=4, porta=8137):
    """A MEDIDA DO GERADOR PEQUENO (dono 15/12 05:35 "vamos de gerador pequeno"; 06:05 "Sim"): o candidato a Intelecto maior — um modelo que LÊ
    e INTERPRETA em vez de decorar — lê frases NUNCA VISTAS da colheita (as mesmas guardadas do exame) e preenche a FICHA da frase (o plano de
    12/12: os pedaços, a categoria de cada um, sobre o quê e o peso — o sentimento espera a lista do dono), com a saída TRAVADA no formulário: ele só anota, nunca
    escreve resposta. Conta: a categoria certa (o gabarito é a da colheita) e o TEMPO de cada frase na placa. O Intelecto de hoje lê as
    MESMAS frases (a categoria da gaveta mais perto, com e sem a régua da dúvida), para comparar. Só mede: nada vai ao cérebro.
    O programa que roda o arquivo é o llama.cpp (casa.pc_ferramenta('intelecto', 'llama-cpp'): uma pasta, sem instalar). Uso: treina.py gerador"""
    import numpy as np
    tr, G, prova = material('pt'); rnd = random.Random(7); por = collections.defaultdict(list)
    for g, of, j in prova: por[tr[g][0].get('categoria')].append((g, of, j))
    CAT = sorted(c for c in por if c)
    P = [x for c in CAT for x in rnd.sample(por[c], min(por_categoria, len(por[c])))]
    sistema = 'Leia e interprete a frase.'   # UMA REGRA SÓ (dono 15/12 07:03: "você tinha que dar uma única regra: ler e interpretar a frase apenas" — a 1ª instrução dava um
    # papel, "você é o Intelecto da Stella", e ele gastava o limite pensando no papel: 22 de 50 respostas vazias). O que anotar é o formulário (a trava) que diz.
    forma = {'type': 'object', 'required': ['pedacos', 'peso'], 'additionalProperties': False, 'properties': {   # CURTA: cada pedaço escrito custa tempo (a 1ª medida: ~54 por segundo)
        'pedacos': {'type': 'array', 'minItems': 1, 'maxItems': 4, 'items': {'type': 'object', 'required': ['categoria', 'sobre'], 'additionalProperties': False,
                    'properties': {'categoria': {'type': 'string', 'enum': CAT}, 'sobre': {'type': 'string', 'maxLength': 60}}}},
        'peso': {'type': 'string', 'enum': list(PESOS)}}}
    pasta = casa.pc_escola('candidatos', GERADOR[0], materia='intelecto'); R = []
    with _maior_ligado(log, porta) as anota:
        L = bibliotecaria.ligado(); V, Rg = (L['gavetas'].get('pt'), L['regua'].get('pt')) if L else (None, None)
        anota(sistema, 'bom dia', forma)   # a 1ª leitura esquenta
        reais = [(None, 'argus', 'Argus, toque em Ajustes', 'dono'), (None, 'lulinet', 'Boa tarde, eu quero óculos polarizado', 'cliente')]   # as duas frases da conversa de 15/12 (sem gabarito: só para o dono ler)
        for g, of, j, *q in [(g, of, j) for g, of, j in P] + reais:
            x = tr[g][0] if g else {}; robo = casa.quem_le(of); quem = q[0] if q else ('cliente' if x.get('para') == 'cliente' else 'dono')
            frase = j.replace('{robo}', robo.capitalize()).strip(' ,')
            f, seg, n, tm = anota(sistema, frase, forma, 600)
            linha = {'frase': frase, 'robo': robo, 'quem': quem, 'categoria': x.get('categoria'), 'situacao': x.get('situacao'), 'ficha': f, 's': seg, 'pedacos_escritos': n,
                     'ms_ler': tm.get('prompt_ms'), 'ms_escrever': tm.get('predicted_ms')}
            if g and V is not None:   # o Intelecto de hoje na MESMA frase: a categoria da gaveta mais perto, e se a régua deixava dizer
                s = notas(V, L['m'].encode([cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0], of, 'dono'); i = np.argsort(-s)[:2]
                hoje = tr.get(str(V['nomes'][i[0]]), ({},))[0].get('categoria')
                linha.update(hoje=hoje, hoje_certeza=bool(s[i[0]] >= Rg['minimo'] and s[i[0]] - s[i[1]] >= Rg['margem']))
            R.append(linha); log('%.2f s · %s · %s → %s' % (seg, frase[:60], x.get('categoria') or '—', json.dumps(f, ensure_ascii=False)[:200]))
    M = [r for r in R if r['categoria']]; n = len(M) or 1; T = sorted(r['s'] for r in R)
    peds = lambda r: [p for p in (r['ficha'].get('pedacos') or []) if isinstance(p, dict)]; cats = lambda r: [p.get('categoria') for p in peds(r)]
    S = [(casa.sem_acento(str(p.get('sobre') or '').lower()), casa.sem_acento(r['frase'].lower())) for r in R for p in peds(r) if str(p.get('sobre') or '').strip()]
    res = {'candidato': GERADOR[1], 'frases': len(M), 'gerador_categoria_certa_%': round(100 * sum(r['categoria'] in cats(r) for r in M) / n, 1),
           'gerador_1o_pedaco_certo_%': round(100 * sum(cats(r)[:1] == [r['categoria']] for r in M) / n, 1), 'gerador_ilegiveis': sum('ilegivel' in r['ficha'] for r in R),
           'gerador_pensou_em': sum(bool(r['ficha'].get('pensou')) for r in R), 'segundos_sem_pensar': (lambda Q: Q[len(Q) // 2] if Q else None)(sorted(r['s'] for r in R if not r['ficha'].get('pensou'))), 'sobre_escritos': len(S), 'sobre_inventados': sum(s not in f for s, f in S),   # inventado = palavras que não estão na frase
           'hoje_categoria_certa_%': round(100 * sum(r.get('hoje') == r['categoria'] for r in M) / n, 1),
           'hoje_com_a_regua_%': {'certo': round(100 * sum(r.get('hoje_certeza') and r.get('hoje') == r['categoria'] for r in M) / n, 1),
                                  'errado': round(100 * sum(bool(r.get('hoje_certeza')) and r.get('hoje') != r['categoria'] for r in M) / n, 1),
                                  'duvida': round(100 * sum(not r.get('hoje_certeza') for r in M) / n, 1)},
           'segundos_por_frase': {'mediana': T[len(T) // 2] if T else None, 'pior': T[-1] if T else None, 'melhor': T[0] if T else None}, 'linhas': R}
    json.dump(res, open(os.path.join(pasta, 'medida-%s.json' % time.strftime('%Y%m%d-%H%M')), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log('A MEDIDA DO GERADOR (%d frases nunca vistas): ' % len(M) + json.dumps({k: v for k, v in res.items() if k != 'linhas'}, ensure_ascii=False)); return res


def destila(log=print, maximo=40000, professor_=None):
    """O MÉTODO NOVO (aprovado 14/12 11:50–11:51): o intelecto de hoje ABSORVE o professor sem esquecer o que sabe.
    As aulas são as de sempre (a colheita) + todo o material do Intelecto (materiais: os nomes da casa, os antônimos, a pontuação e a vírgula,
    os acentos, a interpretação, o contexto, o que o Ouvido ouviu). Para cada aula (frase · o que quer dizer · o que parece mas não é) a
    nota-alvo é a MARGEM (o quanto o certo ganha do que parece): a do PROFESSOR quando ele acerta o lado; senão a do INTELECTO DE HOJE
    (ele ensina o velho, para não esquecer); se nenhum acerta, uma margem fixa a favor do certo (o gabarito manda). As leituras dos dois
    são feitas UMA vez antes do treino. Trava: o novo só vai ao cérebro se não piorar em NENHUMA língua (as mesmas frases nunca vistas);
    depois, a régua da dúvida. Uso: treina.py destila (o "Claude nos erros" vem na rodada seguinte, com os erros desta)."""
    import numpy as np, gc
    from sentence_transformers import SentenceTransformer, losses
    from sentence_transformers.trainer import SentenceTransformerTrainer
    from sentence_transformers.training_args import SentenceTransformerTrainingArguments
    from datasets import Dataset
    nome = professor_ or (json.load(open(os.path.join(SAIDA, 'professor.json'), encoding='utf-8')).get('_escolhido') if os.path.exists(os.path.join(SAIDA, 'professor.json')) else PROFESSORES[0])
    rnd = random.Random(3); A = []
    for lg, k in (('pt', 0.62), ('es', 0.38)):   # as duas línguas num treino só (um Intelecto só); o português tem mais situações
        tr, G, _ = material(lg); M = materiais(tr, lg); C = aulas(tr, G); rnd.shuffle(C)
        A += M + C[:max(0, int(maximo * k) - len(M))]
    rnd.shuffle(A); T = sorted({t for x in A for t in x}); ix = {t: i for i, t in enumerate(T)}
    log('%d aulas, %d frases a ler; o professor: %s' % (len(A), len(T), nome))
    def margens(m):
        E = m.encode(T, batch_size=128, normalize_embeddings=True, show_progress_bar=False, convert_to_numpy=True).astype(np.float32)
        return np.array([float(E[ix[a]] @ E[ix[p]] - E[ix[a]] @ E[ix[n]]) for a, p, n in A], dtype=np.float32)
    pr = SentenceTransformer(nome, device=None)
    try: pr.half()
    except Exception: pass
    pr.max_seq_length = 64; mP = margens(pr); del pr; gc.collect()
    try: import torch; torch.cuda.empty_cache()
    except Exception: pass
    _, aluno = bibliotecaria.carrega(); aluno.float(); aluno.max_seq_length = 64; mH = margens(aluno)
    escala = float(np.std(mH) / (np.std(mP) + 1e-9))   # as duas réguas na mesma escala (cada motor espalha as notas do seu jeito)
    alvo = np.where(mP > 0, mP * escala, np.where(mH > 0, mH, 0.2 * float(np.std(mH) + 1e-3)))
    log('o professor acerta o lado em %.1f%% das aulas, o de hoje em %.1f%%; a escala %.2f' % (100 * (mP > 0).mean(), 100 * (mH > 0).mean(), escala))
    for p_ in aluno[0].auto_model.embeddings.parameters(): p_.requires_grad = False
    ds = Dataset.from_dict({'anchor': [a for a, _, _ in A], 'positive': [p for _, p, _ in A], 'negative': [n for _, _, n in A], 'label': [float(x) for x in alvo]})
    out = os.path.join(SAIDA, 'destila-%s' % time.strftime('%Y%m%d-%H%M'))
    args = SentenceTransformerTrainingArguments(output_dir=out, num_train_epochs=1, per_device_train_batch_size=int(os.environ.get('STELLA_LOTE') or 32), dataloader_pin_memory=False,
                                                learning_rate=2e-5, warmup_ratio=0.1, logging_steps=50, save_strategy='no', report_to=[])
    t0 = time.time(); SentenceTransformerTrainer(model=aluno, args=args, train_dataset=ds, loss=losses.MarginMSELoss(aluno)).train()
    log('treino: %.1f min' % ((time.time() - t0) / 60))
    _, hoje = bibliotecaria.carrega(); hoje.float(); ok = True; R = {}
    for lg in ('pt', 'es'):
        tr, G, prova = material(lg)
        a = exame(hoje, tr, G, prova, log=lambda t: log('HOJE (%s) %s' % (lg, t))); b = exame(aluno, tr, G, prova, log=lambda t: log('NOVO (%s) %s' % (lg, t)))
        R[lg] = (round(a, 1), round(b, 1)); ok = ok and b >= a
    aluno.save(out); log('a completa guardada na escola: %s' % out)
    if not ok: log('o novo piorou numa língua %s: o cérebro fica com o de hoje (a trava)' % R); return R
    log('entregue ao cérebro: %s' % entrega(aluno)); duvida(log=log); return R


def prova_material(modelo, A):
    """a prova do MATERIAL (as aulas guardadas, nunca estudadas): quantas vezes o Intelecto põe o que a frase quer dizer mais perto dela do
    que o que parece mas não é — por material não dá (as aulas já vêm misturadas); é a nota do material inteiro"""
    import numpy as np
    if not A: return 0.0
    T = sorted({t for x in A for t in x}); ix = {t: i for i, t in enumerate(T)}
    E = modelo.encode(T, batch_size=128, normalize_embeddings=True, show_progress_bar=False, convert_to_numpy=True)
    return 100.0 * float(np.mean([E[ix[a]] @ E[ix[p]] > E[ix[a]] @ E[ix[n]] for a, p, n in A]))


def estudo_curto(minutos=3, log=print, crescer=False, so_claude=False, entregar=False):
    """O TESTE CURTO (dono 14/12 22:22: "teste de 3 minutos, metodologia antiga, rodando o máximo que puder na minha placa"): o método
    que fez o Intelecto de hoje (as aulas frase · o que quer dizer · o que parece mas não é, cada uma contra as do lote inteiro) com o
    material novo — metade material, metade revisão da colheita —, o lote o maior que a placa aguenta, meia precisão, parando no tempo.
    Mede ANTES e DEPOIS: a prova de sempre (frases nunca vistas, pt e es) e a prova do material (os 20% guardados). O teste (entregar=False):
    o cérebro não muda; o resultado fica na escola. O ESTUDO POR MOTIVO (entregar=True, dono 15/12 00:01 — juntou aulas: aprende): cresce
    por dentro, estuda também as aulas da conversa (o veredito do dono e as dúvidas respondidas: as gavetas que elas tocaram) e só vai ao
    cérebro se a prova de sempre NÃO CAIR nas duas línguas (a trava); depois, a régua da dúvida. Uso: treina.py teste [minutos] · aprende"""
    import torch
    from sentence_transformers import losses
    from sentence_transformers.trainer import SentenceTransformerTrainer
    from sentence_transformers.training_args import SentenceTransformerTrainingArguments
    from transformers import TrainerCallback
    from datasets import Dataset
    rnd = random.Random(5); N, P, R = [], {}, []
    for lg in ('pt', 'es'):
        tr, G, prova = material(lg); C_ = do_claude(tr, lg, random.Random(7)); M_ = C_ if so_claude else materiais(tr, lg)
        N += so_parte(M_, 'treino'); P[lg] = (tr, G, prova, so_parte(M_, 'prova'), so_parte(C_, 'prova'))
        if entregar: N += aulas(tr, G, so=tocadas(lg))   # as aulas da conversa: as gavetas que o dono e as dúvidas respondidas ensinaram
        C = aulas(tr, G); rnd.shuffle(C); R += C[:6000]
    rnd.shuffle(N); rnd.shuffle(R); A = []
    for k in range(max(len(N), 10000)): A += [N[k % len(N)], R[k % len(R)]]   # metade material, metade revisão, alternados (o material repete até o tempo acabar)
    A = A[:20000]
    log('%d aulas do material + revisão (%d do material); a prova do material: %s' % (len(A), len(N), {lg: len(P[lg][3]) for lg in P}))
    _, hoje = bibliotecaria.carrega(); hoje.float(); hoje.max_seq_length = 64
    mede = lambda m: {lg: (round(exame(m, *P[lg][:3], log=lambda t: None), 1), round(prova_material(m, P[lg][3]), 1), round(prova_material(m, P[lg][4]), 1)) for lg in P}
    ANTES = mede(hoje); log('ANTES (a prova de sempre · a prova do material · a prova das aulas do Claude): %s' % ANTES)
    _, aluno = bibliotecaria.carrega(); aluno.float(); aluno.max_seq_length = 64
    camadas = bibliotecaria.cresce(aluno) if crescer else None
    if camadas is None:
        for p_ in aluno[0].auto_model.embeddings.parameters(): p_.requires_grad = False
    else: log('cresceu por dentro: %d números novos (o que ele já sabia fica parado)' % sum(p_.numel() for p_ in camadas.parameters() if p_.requires_grad))
    lote = int(os.environ.get('STELLA_LOTE') or 0)
    if not lote:   # o lote o maior que a placa aguenta (mais frases no lote = mais "parece mas não é" em cada aula)
        livre = torch.cuda.mem_get_info()[0] / 2 ** 30 if torch.cuda.is_available() else 0
        lote = 128 if livre > 6 else 96 if livre > 4 else 64 if livre > 2.5 else 32
    class Relogio(TrainerCallback):
        def on_step_end(self, args, state, control, **k):
            if time.time() - t0 > minutos * 60: control.should_training_stop = True
    ds = Dataset.from_dict({'anchor': [a for a, _, _ in A], 'positive': [p for _, p, _ in A], 'negative': [n for _, _, n in A]})
    out = os.path.join(SAIDA, 'teste-%s' % time.strftime('%Y%m%d-%H%M'))
    args = SentenceTransformerTrainingArguments(output_dir=out, num_train_epochs=1, per_device_train_batch_size=lote, dataloader_pin_memory=False,
                                                learning_rate=5e-4 if crescer else 2e-5, warmup_ratio=0.1, logging_steps=10, save_strategy='no', report_to=[],
                                                fp16=torch.cuda.is_available())   # as camadas novas nascem caladas: aprendem com passo maior
    tr_ = SentenceTransformerTrainer(model=aluno, args=args, train_dataset=ds, loss=losses.MultipleNegativesRankingLoss(aluno), callbacks=[Relogio()])
    t0 = time.time(); tr_.train(); passos = tr_.state.global_step
    log('treino: %.1f min, %d passos de %d aulas (%d aulas estudadas; o lote %d)' % ((time.time() - t0) / 60, passos, lote, passos * lote, lote))
    bibliotecaria.grava_leitor(aluno, out)   # o modelo + as camadas novas à parte
    log('guardado na escola antes da medição (parar a medição não perde o treino; o cérebro não muda): %s' % out)
    DEPOIS = mede(aluno); log('DEPOIS (a prova de sempre · a prova do material · a prova das aulas do Claude): %s' % DEPOIS)
    R_ = {'antes': ANTES, 'depois': DEPOIS, 'lote': lote, 'passos': passos}
    if entregar:
        caiu = [lg for lg in P if DEPOIS[lg][0] < ANTES[lg][0]]
        if caiu: log('a prova de sempre caiu em %s: o cérebro fica com o de hoje (a trava)' % ', '.join(caiu))
        else: log('entregue ao cérebro: %s' % entrega(aluno)); duvida(log=log); R_['entregue'] = True
        sys.path.insert(0, casa.memoria()); import aprende; aprende.aulas_estudadas()   # entregue ou barrado: estas aulas já foram estudadas
    return R_


def entrega(modelo, destino=None):
    """O TREINO QUE MELHOROU VAI AO CÉREBRO (dono 14/12 02:26): em MEIA precisão (a mesma nota, metade do tamanho), no lugar do cérebro
    (casa.pc_cerebro('intelecto')). Só a última versão vale: a nova é gravada ao lado e troca a anterior de uma vez (quem lê nunca pega
    um intelecto pela metade). A completa fica na escola. Junto vão AS GAVETAS de TODAS as línguas (gavetas-<língua>.npz, em meia), lidas
    pelo intelecto novo — as de um intelecto antigo não servem a um novo (o treino do espanhol muda a leitura do português também). → o endereço."""
    import shutil
    destino = destino or os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto')
    novo = destino + '.novo'; shutil.rmtree(novo, ignore_errors=True)
    G = todas_gavetas(modelo)   # lidas ANTES da meia (a meia no processador não lê)
    modelo.half(); bibliotecaria.grava_leitor(modelo, novo); grava_gavetas(novo, G)   # o modelo + as camadas novas, se ele cresceu
    velho = destino + '.velho'; shutil.rmtree(velho, ignore_errors=True)
    if os.path.isdir(destino): os.replace(destino, velho)
    os.replace(novo, destino); shutil.rmtree(velho, ignore_errors=True)
    return destino


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['duvida']: print(json.dumps(duvida(), ensure_ascii=False)); sys.exit()
    if a[:1] == ['gavetas']: refaz_gavetas(); sys.exit()
    if a[:1] == ['tudo']: tudo(); sys.exit()
    if a[:1] == ['ensaio']: ensaio(); sys.exit()
    if a[:1] == ['professor']: professor(); sys.exit()
    if a[:1] == ['gerador']: gerador(); sys.exit()
    if a[:1] == ['aula']:
        materias = sorted(os.path.basename(d) for d in glob.glob(casa.escola('intelecto', 'base', '*')) if os.path.isdir(d))   # cada pasta de base/ é uma matéria
        mat = next((x for x in a[1:] if x in materias), None)
        if not mat: sys.exit('uso: treina.py aula <%s> [NN] [paralela|paralela2…] [super [N]]' % '|'.join(materias))
        ns = next((int(a[k + 1]) for k in range(len(a) - 1) if a[k] == 'super' and a[k + 1].isdigit()), 5000) if 'super' in a else 0
        nome = next((x for k, x in enumerate(a[1:], 1) if x not in materias and x not in ('super', 'sem-conferente') and not x.startswith('paralela') and not (k and a[k - 1] == 'super')), '')
        if 'sem-conferente' in a: os.environ['STELLA_SEM_CONFERENTE'] = '1'
        aula(mat, nome, paralela=next((x for x in a if x.startswith('paralela')), False), super_n=ns); sys.exit()
    if a[:1] == ['destila']: destila(); sys.exit()
    minutos = next((float(x) for x in a[1:] if x.replace('.', '').isdigit()), None)
    if a[:1] == ['teste']: estudo_curto(minutos or 3, crescer='cresce' in a, so_claude='claude' in a); sys.exit()
    if a[:1] == ['aprende']: estudo_curto(minutos or APRENDE_MINUTOS, crescer=True, entregar=True); sys.exit()
    treina(a[0] if a else 'piloto', next((x.split('=')[1] for x in a if x.startswith('lingua=')), 'pt'))
