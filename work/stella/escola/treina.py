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
sys.path[:0] = [casa.cerebro(), casa.escola()]; import intelecto, medir
from intelecto.maior import GERADOR, ligado as _maior_ligado   # o maior, a ferramenta (o ligar e o usar moram no cérebro: um servidor só para o cérebro e a escola)
COLHEITA, GUARDA = medir.COLHEITA, medir.GUARDA   # o material e os 20% guardados: os da medida (um lugar só)
BASE = os.environ.get('STELLA_BASE') or 'intfloat/multilingual-e5-base'   # STELLA_BASE = um treino anterior (o espanhol continua o português: um intelecto só)
SAIDA = os.environ.get('STELLA_INTELECTO') or casa.pc_escola(materia='intelecto')
if os.name == 'nt' and os.path.isdir(casa.PC_MODELOS): os.environ.setdefault('HF_HOME', casa.PC_MODELOS)   # a base: onde moram os modelos abertos do PC (o mesmo da voz)
cl, notas = intelecto.cl, intelecto.notas   # como a base lê uma frase e a nota de cada gaveta: do intelecto (cerebro/intelecto/modelo.py), um lugar só


def material(lingua='pt'):
    """→ tr {gaveta: (registro, frases do treino)}, G {gaveta: {'certas', 'erradas'}}, prova [(registro, frase nunca vista)] — a separação é a
    da medida (medir.separa: os mesmos 20% guardados, a mesma prova justa)"""
    S, _ = medir.separa(COLHEITA, GUARDA, lingua)
    nome = lambda x: '%s|%s|%s' % (x['situacao'], x['oficio'], x['lingua'])
    tr = {nome(x): (x, J) for x, J, _ in S}
    sim, nao = _da_conversa(S)
    for g, J in sim.items(): tr[g][1].extend(J)   # F1: os jeitos que o dono aprovou na conversa (a memória viva)
    G = {}
    for p in sorted(glob.glob(os.path.join(COLHEITA, '_gabarito-*.jsonl'))):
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
        F = {aprende._chave(f['assunto']): f for f in aprende.fichas() if f.get('de') == 'colheita' and f.get('situacao')}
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


def contexto(x):
    """o que explica a gaveta: a descrição + as respostas (o que a frase pede)"""
    return cl('%s. %s' % (x.get('assunto') or x['situacao'].replace('-', ' '), ' '.join(x['respostas'][:2])))


def tocadas(lingua):
    """as gavetas que a CONVERSA ensinou (o veredito do dono e as dúvidas respondidas: os jeitos novos e o "não é") → {gaveta}"""
    S, _ = medir.separa(COLHEITA, GUARDA, lingua); sim, nao = _da_conversa(S); return set(sim) | set(nao)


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
    try: return [x for x in (json.loads(l) for l in open(casa.escola('intelecto', nome + '.jsonl'), encoding='utf-8')) if '_sobre' not in x]
    except OSError: return []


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


def _enc(modelo, T): return modelo.encode(T, batch_size=64, normalize_embeddings=True, show_progress_bar=False)


def gavetas(modelo, tr):
    """AS GAVETAS LIDAS PELO INTELECTO, num lugar só (o exame mede com elas; a entrega as grava no cérebro — 14/12, a parte C1: antes a conta
    morava só dentro do exame e a entrega não gravava as gavetas) → {'nomes', 'oficio', 'para', 'centro', 'contexto'}: de cada gaveta, o centro
    das frases do treino e o contexto (a descrição + as respostas), já normalizados."""
    import numpy as np
    nomes = list(tr); ix = {g: i for i, g in enumerate(nomes)}; F, dono = [], []
    for g in nomes:
        for j in tr[g][1]: F.append(cl(j)); dono.append(ix[g])
    eF = _enc(modelo, F); cen = np.zeros((len(nomes), eF.shape[1]), dtype=np.float32); np.add.at(cen, np.array(dono), eF)
    cen /= np.linalg.norm(cen, axis=1, keepdims=True) + 1e-9
    return {'nomes': np.array(nomes), 'oficio': np.array([tr[g][0]['oficio'] for g in nomes]),
            'para': np.array([tr[g][0].get('para') or '' for g in nomes]),   # PARA QUEM (14/12): como veio da colheita ('' = sem: é do dono — casa.VE_O_CLIENTE)
            'centro': cen, 'contexto': _enc(modelo, [contexto(tr[g][0]) for g in nomes])}


def exame(modelo, tr, G, prova, n=4000, log=print):
    """a mesma prova: frases nunca vistas; vale qualquer gaveta certa; a nota = as gavetas (centro + contexto)"""
    import numpy as np
    rnd = random.Random(7); P = rnd.sample(prova, min(n, len(prova)))
    V = gavetas(modelo, tr); nomes = list(V['nomes']); certo = 0
    for q, (g, robo, j) in zip(_enc(modelo, [cl(j) for _, _, j in P]), P):
        certo += nomes[int(np.argmax(notas(V, q, robo)))] in {g, *(G.get(g) or {}).get('certas', [])}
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
    pasta, m = intelecto.carrega(pasta); R = {}
    for lg in linguas or sorted(x[len('gavetas-'):-len('.npz')] for x in os.listdir(pasta) if x.startswith('gavetas-') and x.endswith('.npz')):
        z = np.load(os.path.join(pasta, 'gavetas-%s.npz' % lg)); V = {k: z[k].astype(np.float32) if z[k].dtype.kind == 'f' else z[k] for k in z.files}
        nomes = list(V['nomes']); _, G, prova = material(lg)
        Q = _enc(m, [cl(j) for _, _, j in prova]); L = []
        for q, (g, robo, j) in zip(Q, prova):
            s = notas(V, q, robo); i = np.argsort(-s)[:2]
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
    _, hoje = intelecto.carrega()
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
    _, hoje = intelecto.carrega(); hoje.float(); R = {'hoje': mede(hoje, 'o intelecto de hoje')}
    An = aulas({g: tr[g] for g in novo}, G); Av = aulas({g: v for g, v in tr.items() if g not in novo}, G, semente=11)
    total = passos * lote; rnd = random.Random(5)
    so_novo = (An * (total // max(1, len(An)) + 1))[:total]
    rev = Av[:max(1, len(Av) // 10)][:max(0, total - len(An))]; com_rev = (An + rev) if len(An) + len(rev) >= total else ((An * (1 + (total - len(rev)) // max(1, len(An))))[:total - len(rev)] + rev)
    rnd.shuffle(so_novo); rnd.shuffle(com_rev)
    sn = set(An)
    for nome, aul in (('1) só o novo', so_novo), ('2) novo + revisão', com_rev)):
        _, m = intelecto.carrega(); m.float(); m.max_seq_length = 64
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
    _, hoje = intelecto.carrega(); hoje.float()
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


def _texto(x):
    """O texto para comparar (um lugar só, vale para todas as aulas e o corretor): minúsculas, e o hífen DENTRO da palavra não a separa nem a muda
    (e-mail = email, guarda-chuva = guardachuva, bem-vindo = bemvindo — uma palavra, escrita com ou sem o hífen); o travessão entre espaços segue pontuação."""
    return re.sub(r'(?<=\w)-(?=\w)', '', str(x or '')).lower()


def palavras(x): return re.findall(r'\w+', _texto(x))


def _limpa(x): return casa.sem_acento(_texto(x)).strip(' .,!?¿¡"')


def igual(x, y):
    """A comparação da aula com o gabarito (um lugar só): lista = as mesmas palavras em qualquer ordem; "*" = ele tem de DIZER alguma coisa; texto = igual sem acento, maiúscula nem pontuação nas pontas."""
    if isinstance(y, list): return sorted(map(_limpa, x if isinstance(x, list) else [])) == sorted(map(_limpa, y))   # a lista (os substantivos da frase): as mesmas palavras
    return bool(_limpa(x)) if y == '*' else _limpa(x) == _limpa(y)


def confere(resposta, gabarito):
    """A nota de cada campo da resposta pelo gabarito: {campo: certo?}."""
    return {k: igual(resposta.get(k), v) for k, v in gabarito.items()}


_VOCAB = {}
_NEGA = {'nao', 'nem', 'nunca', 'nada', 'ninguem', 'nadie', 'jamas', 'tampoco', 'ni'}


def _vocab():
    """As palavras da colheita (todos os jeitos, sem acento; o {robo} vale Luna e Lana) e o vocabulário que separa português de espanhol (supergerar._vocab_lingua) — lidos uma vez."""
    if not _VOCAB:
        import supergerar
        pal = set()
        for f in glob.glob(os.path.join(COLHEITA, '*', '*.jsonl')):
            for l in open(f, encoding='utf-8'):
                try: r = json.loads(l)
                except Exception: continue
                for j in r.get('jeitos') or []: pal.update(casa.sem_acento(w) for w in palavras(j.replace('{robo}', 'Luna Lana')))
        _VOCAB.update(pal=pal, lingua=supergerar._vocab_lingua(COLHEITA))
    return _VOCAB


def triagem(fala, gabarito, resposta):
    """O CORRETOR DA LÍNGUA REAL (dono 16/12 19:04, "o passo para ter a escola automática"): separa a resposta (a fala limpa) em três grupos, com o MOTIVO numa linha.
    CERTO = as mesmas palavras do gabarito, com os mesmos acentos (pontuação, maiúscula e espaço não contam).
    ERRADO = razão objetiva: vazia · muito mais longa/curta · língua trocada · palavra trocada ou inventada (fora da fala e do gabarito) · palavra suja da fala que não existe na colheita · faltou a negação.
    DUVIDOSO = o resto (só acento, gíria da fala que existe na colheita, ordem, palavra que faltou) — o único grupo que vai ao olho humano.
    Devolve (grupo, motivo)."""
    import difflib
    V = _vocab(); sa = lambda L: [casa.sem_acento(w) for w in L]
    ga, ra = palavras(gabarito), palavras(resposta); g, r = sa(ga), sa(ra); f = set(sa(palavras(fala)))
    if not r: return 'ERRADO', 'resposta vazia'
    if len(r) > 1.5 * len(g) + 2: return 'ERRADO', 'muito mais longa: %d palavras (gabarito: %d)' % (len(r), len(g))
    if len(r) < .5 * len(g): return 'ERRADO', 'muito mais curta: %d palavras (gabarito: %d)' % (len(r), len(g))
    PT, ES = V['lingua']; conta = lambda L: (sum(w in PT for w in L), sum(w in ES for w in L)); (gp, ge), (rp, re_) = conta(ga), conta(ra)
    if gp > ge and re_ >= 2 and re_ > rp: return 'ERRADO', 'língua trocada: o gabarito é português, a resposta é espanhol'
    if ge > gp and rp >= 2 and rp > re_: return 'ERRADO', 'língua trocada: o gabarito é espanhol, a resposta é português'
    if ra == ga: return 'CERTO', 'igual ao gabarito (só pontuação, maiúscula ou espaço)'
    nega = _NEGA | ({'no'} if ge > gp else set()); duv = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=g, b=r, autojunk=False).get_opcodes():
        if op == 'equal':
            duv += ['acento "%s" → "%s"' % (x, y) for x, y in zip(ga[i1:i2], ra[j1:j2]) if x != y]; continue
        G, Rr = g[i1:i2], r[j1:j2]
        for w in Rr:
            if w in G: continue
            if w in g: duv.append('ordem: "%s"' % w)
            elif w in f and w in V['pal']: duv.append('ficou a palavra da fala "%s" (existe na colheita; gabarito: "%s")' % (w, ' '.join(G) or '—'))
            elif w in f: return 'ERRADO', 'ficou a palavra suja "%s", que não existe na colheita (gabarito: "%s")' % (w, ' '.join(G) or '—')
            elif w not in V['pal']: return 'ERRADO', 'palavra nova "%s": não está na fala, no gabarito nem na colheita' % w
            elif G: return 'ERRADO', 'palavra trocada: "%s" → "%s"' % (' '.join(G), w)
            else: return 'ERRADO', 'palavra inventada "%s": não está na fala nem no gabarito' % w
        for w in G:
            if w in r: continue
            if w in nega: return 'ERRADO', 'faltou a negação "%s"' % w
            duv.append('faltou "%s"' % w)
    return 'DUVIDOSO', '; '.join(duv) or 'diferença pequena'


# O GERADOR DO SUPER TESTE de cada aula — um lugar só (dono 16/12 19:48: o contexto 01 e 02 corrigidos com o gabarito da aula 03 davam 0 por construção).
# A chave é a matéria; onde cada aula da matéria tem o SEU formulário (contexto: 01 e 02 = continua/assunto, 03 = precisa/já disse/falta), a chave é
# "matéria/NN". Aula fora da tabela não tem super teste: a aula pára e diz por quê — nunca usa o gerador de outra aula.
SUPER = {'contexto/03': 'contexto', 'situacao': 'situacao', 'limites': 'limites', 'lingua-real': 'lingua-real', 'lingua-certa': 'lingua-certa',
         'montar-frase': 'montar-frase', 'portugues': 'lingua', 'espanhol': 'lingua'}
SEM_SUPER = {'contexto/01': 'a colheita não tem conversas de várias falas nem o rótulo "novo" (só "continua" em 21 registros): o gabarito continua/novo não nasce dela sem inventar (passo 11)',
             'contexto/02': 'a colheita não marca as falas sobre a própria conversa (repete, explica melhor…) nem o "novo": o gabarito continua/novo não nasce dela sem inventar (passo 11)'}


def livro_da_aula(materia, nome=''):
    """O LIVRO DE UMA AULA — um lugar só (a aula, o super teste e o exercício de recuperação leem daqui): as aulas da matéria até esta, cada uma com as
    respostas do professor À PARTE, e o pedido desta aula no fim. LIVRO_VARIANTE (experimento, dono 16/12 18:50) = a aula lê a CÓPIA
    <pasta>-variantes/NN-nome.<variante>.json (ex.: flex, flex-caderno); vazio = o livro de sempre — a cópia mora fora da pasta da matéria, as outras aulas nunca a leem.
    Devolve {lg, arquivo, L (as aulas lidas), a (esta), corpo (o livro sem o pedido), livro (corpo + pedido), qual ("matéria/NN")}."""
    lg = {'espanhol': 'es'}.get(materia, 'pt')   # as matérias de língua têm a sua (portugues, espanhol); as outras (contexto, montar-frase…) são em português por enquanto
    A = sorted(glob.glob(casa.escola('intelecto', 'base', materia, '*.json')))
    ate = next((i for i, p in enumerate(A) if nome and nome in os.path.basename(p)), len(A) - 1)
    if os.environ.get('LIVRO_VARIANTE'): A[ate] = os.path.join(os.path.dirname(A[ate]) + '-variantes', os.path.basename(A[ate])[:-len('.json')] + '.' + os.environ['LIVRO_VARIANTE'] + '.json')
    L = [json.load(open(p, encoding='utf-8')) for p in A[:ate + 1]]; a = L[-1]
    corpo = '\n\n'.join(x['livro'] + ''.join('\n- CASO RESPONDIDO PELO PROFESSOR: %s' % r['resposta_do_professor'] for r in x.get('respondido') or []) for x in L)
    return {'lg': lg, 'arquivo': A[ate], 'L': L, 'a': a, 'corpo': corpo, 'livro': corpo + '\n\n' + a['pedido'], 'qual': '%s/%s' % (materia, os.path.basename(A[ate])[:2])}


def super_prova(materia, nome='', super_n=100, semente=None, log=print, B=None):
    """O SUPER TESTE de uma aula (sem rodar o modelo): N frases novas pelo gerador DESTA aula (a tabela SUPER), gabarito certo por construção, fora do
    livro e das provas escritas. SEMENTE fixa = as mesmas frases (vale para todo super teste); sem ela, a do relógio. B = o livro_da_aula já lido."""
    B = B or livro_da_aula(materia, nome); L, a, lg, livro, qual = B['L'], B['a'], B['lg'], B['livro'], B['qual']
    ger = SUPER.get(qual) or SUPER.get(materia)   # o gerador DESTA aula (a tabela SUPER)
    if not ger: raise SystemExit('super teste da aula %s: sem gerador próprio — %s' % (qual, SEM_SUPER.get(qual, 'não está na tabela treina.SUPER')))
    semente = int(semente if semente is not None else os.environ.get('SEMENTE') or int(time.time()) % 100000)
    if ger == 'contexto':   # o super teste do atendimento: conversas montadas com o "precisa" de cada pedido (supergerar.gerar_contexto); gabarito certo por construção, a nota é a LEITURA do professor
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela', 'paralela2', 'paralela3', 'paralela4') for q in x.get(k) or []]
        prova = [dict(q, gabarito=dict(q['gabarito'], precisa='*', ja_disse='*')) for q in supergerar.gerar_contexto(super_n, livro, provas, semente=semente, dificil=True)]; log('o super teste (contexto): %d conversas' % len(prova))
    elif ger == 'situacao':   # ENTENDER nomeia a situação: jeitos reais da colheita da Lulinet; gabarito (número da situação, 0 = nenhuma) certo por construção
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_situacao(super_n, COLHEITA, provas, semente=semente, livro=livro, pistas=int(os.environ.get('PISTAS') or 0))]; log('o super teste (situação): %d frases · semente %s · pistas %s' % (len(prova), semente, os.environ.get('PISTAS') or 0))   # SEMENTE fixa = as mesmas frases; PISTAS=N = até N jeitos reais por candidata (0 = como antes)
    elif ger == 'limites':   # a camada 7: o cliente pede o que o robô se nega a fazer (sim/não); gabarito pela colheita
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_limites(super_n, COLHEITA, provas, semente=semente, livro=livro)]; log('o super teste (limites): %d frases' % len(prova))
    elif ger == 'lingua-real':   # a camada 2: a fala suja do cliente → a mesma fala limpa; gabarito = a frase limpa da colheita, a nota é a LEITURA do professor
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_real(super_n, COLHEITA, provas, semente=semente, livro=livro)]; log('o super teste (língua real): %d frases · semente %s' % (len(prova), semente))
    elif ger == 'lingua-certa':   # a camada 1: português ou espanhol; gabarito pela colheita com o rótulo conferido pelo vocabulário
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_lingua(super_n, COLHEITA, provas, semente=semente, livro=livro)]; log('o super teste (língua certa): %d frases' % len(prova))
    elif ger == 'montar-frase':   # a fala montada: memória real da colheita; tipo (resposta/pergunta/subir) certo por construção, a fala é LIDA pelo professor
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q) for q in supergerar.gerar_montar(super_n, COLHEITA, provas, semente=semente, dificil=True)]; log('o super teste (montar a fala): %d conversas' % len(prova))
    elif ger == 'lingua':
        import supergerar
        provas = [q['frase'] for x in L for k in ('prova', 'paralela') for q in x.get(k) or []]
        prova = [dict(q, lingua=lg) for q in supergerar.gerar(super_n, {lg: livro}, provas, semente=semente if materia in ('portugues', 'espanhol') else super_n, lg_lista=(lg,), chave=list(a['formulario']['properties'])[0])]; log('o super teste (%s): %d frases novas' % (materia, len(prova)))
    return prova


def aula(materia, nome='', log=print, paralela=False, super_n=0, prova=None, caderno=''):
    """A RODADA PEQUENA DA BASE LINGUÍSTICA, POR MATÉRIA (dono 15/12 09:12: "assim como a aula é dividida em matérias: español e português").
    Cada matéria tem a sua pasta — escola/intelecto/base/portugues/ e base/espanhol/ — e dentro dela as aulas NN-<nome>.json, escritas pelo professor
    (RECEITA-DE-AULA.md), cada uma com: o LIVRO (a língua da matéria, num texto só), o PEDIDO, o FORMULÁRIO, a PROVA com o gabarito, a PROVA
    PARALELA (o mesmo conceito, frases diferentes — Bloom) e as respostas do professor às dúvidas (`respondido`, À PARTE, depois do livro).
    LIVRO ABERTO: o gerador lê os livros de todas as aulas da matéria até esta e faz a prova DESTA; no formulário ele pode declarar a dúvida.
    O resultado (nota pelo gabarito, cada resposta, as dúvidas) fica na pasta do candidato.
    `paralela`: a prova é a do campo "paralela". `super_n`: SUPER TESTE — N frases novas geradas por moldes (escola/supergerar.py), gabarito certo por
    construção, fora do livro e das provas escritas; o resultado vem também por molde, por classe de nome e por "o livro cita a palavra".
    `prova` (o EXERCÍCIO DE RECUPERAÇÃO, dono 16/12 21:34): as perguntas já escolhidas, sem gerador. `caderno`: um capítulo a mais (o caderno de recuperação),
    entre o livro e o pedido; a pergunta com `explicacao` lê também a explicação dela, no mesmo lugar, só para ela (o conferente da situação lê o mesmo livro).
    Uso: treina.py aula <portugues|espanhol> [NN] [paralela] [super [N]]"""
    B = livro_da_aula(materia, nome); L, a, lg, livro = B['L'], B['a'], B['lg'], B['livro']
    dada = prova is not None
    if dada: prova = [dict(q) for q in prova]   # a prova DADA (exercício de recuperação): as frases já escolhidas, sem gerador
    elif super_n: prova = super_prova(materia, nome, super_n, log=log, B=B)
    else: prova = [dict(q, lingua=lg) for q in next(x for x in reversed(L) if (paralela if isinstance(paralela, str) else 'paralela' if paralela else 'prova') in x)[paralela if isinstance(paralela, str) else 'paralela' if paralela else 'prova']]   # a prova pedida é a da aula mais nova que a tem: um teste grande (ex.: paralela400) mora numa aula só e vale para o livro de qualquer aula depois dela   # paralela = True (a 'paralela') ou o NOME da prova (ex.: 'paralela2': frases novas, escritas depois de responder as dúvidas)
    pede = lambda q: B['corpo'] + ''.join('\n\n' + x for x in (caderno, q.get('explicacao')) if x) + '\n\n' + a['pedido']   # o livro desta pergunta: + o caderno + a explicação dela, antes do pedido
    R = []
    livro2 = lambda livro: ('O CONFERENTE. Você recebe a fala de um cliente e UMA situação candidata. Escreva a situação concreta do cliente (quem faz ou sente o quê) e a da candidata, cada uma com suas palavras, e diga se são a MESMA situação da vida do cliente. Seja exigente: só "sim" se conseguir dizer, com uma situação concreta, o que os dois têm em comum. Categoria larga (escolha de óculos, dúvida, pedido, modelo, cor, compra, atendimento) NÃO é assunto em comum. Mesma área com outra ação, outro momento ou outro produto é "não". Mesma coisa com outras palavras é "sim".\n\n' + (livro.split('=== CAPÍTULO 2')[1].replace('complete a frase: "o cliente e a candidata falam da MESMA situação: ___".', 'diga a situação em comum numa frase curta.') if '=== CAPÍTULO 2' in livro else '')) if materia == 'situacao' else ''   # o conferente lê as MESMAS regras do livro desta pergunta (capítulo 2 em diante: + o caderno e a explicação dela, quando há)
    forma2 = {'type': 'object', 'required': ['situacao_do_cliente', 'situacao_da_candidata', 'mesma_situacao'], 'additionalProperties': False, 'properties': {'situacao_do_cliente': {'type': 'string', 'maxLength': 80}, 'situacao_da_candidata': {'type': 'string', 'maxLength': 80}, 'mesma_situacao': {'type': 'string', 'enum': ['sim', 'não']}}}
    import ao_vivo; vivo = ao_vivo.Aula(materia, a.get('aula'), len(prova), log)   # a aula contada ao app (escola/ao_vivo.py): contar nunca muda a nota nem para a aula
    with _maior_ligado(log) as anota:
        for q in prova:
            vivo.pergunta(q)
            if materia == 'montar-frase' and '(nenhuma situação encontrada)' in q['frase']:   # regra de programa: sem situação na memória o montar não é chamado — sobe
                f, seg, n, tm = {'serve': 'não', 'pecas': [], 'fala': '', 'tipo': 'subir'}, 0.0, 0, {}
            else: f, seg, n, tm = anota(livro_da_lingua(pede(q), q['frase']), q['frase'], a["formulario"], 80 if materia not in ("montar-frase", "situacao", "limites", "lingua-real", "lingua-certa") else 300)
            if materia == 'situacao' and isinstance(f, dict) and 'mais_proxima' in f:   # o NÚMERO é consequência: a mais próxima, se bate; senão 0 (nenhuma → sobe)
                if f.get('bate') == 'sim' and not os.environ.get('STELLA_SEM_CONFERENTE'):   # 2ª LEITURA (STELLA_SEM_CONFERENTE=1 mede o aluno sozinho) (o conferente): a candidata sozinha, uma pergunta só — as MESMAS regras do livro (capítulo 2), sem a lista que tenta o aluno a escolher
                    cand = re.search(r'^\[%s\] (.*)$' % re.escape(str(f.get('mais_proxima'))), q['frase'], flags=re.M); fala = re.search(r'cliente: (.*)', q['frase'])
                    if cand and fala:
                        f2, seg2, _n2, _tm2 = anota(livro2(pede(q)), 'CLIENTE: %s\nCANDIDATA: %s' % (fala.group(1), cand.group(1)), forma2, 200); seg += seg2; f['conferente'] = f2
                        if isinstance(f2, dict) and f2.get('mesma_situacao') == 'não': f['bate'] = 'não'
                f['numero'] = f['mais_proxima'] if f.get('bate') == 'sim' else '0'
            if materia == 'lingua-certa' and isinstance(f, dict) and 'lingua_da_fala' in f:   # a língua final é CONSEQUÊNCIA: a da fala se ela tem sinal; senão a do site (seletor)
                site = re.search(r'Site em: (\w+)', q['frase']); f['lingua'] = f['lingua_da_fala'] if f.get('lingua_da_fala') in ('português', 'espanhol') else (site.group(1) if site else 'português')
            if materia == 'montar-frase' and isinstance(f, dict) and 'serve' in f:   # o TIPO é consequência (regra do livro, B): sem situação que serve → subir; fala que pede algo (? ou 'me diga/conte/passe…') → pergunta; senão resposta
                f['tipo'] = 'subir' if (f.get('serve') == 'não' or not f.get('pecas')) else ('pergunta' if __import__('supergerar')._PEDE.search(str(f.get('fala', ''))) else 'resposta')
            certo = confere(f, q['gabarito'])
            tri = dict(zip(('grupo', 'motivo'), triagem(re.search(r'Fala: (.*)', q['frase']).group(1), q['gabarito']['frase_limpa'], f.get('frase_limpa')))) if materia == 'lingua-real' else None   # o corretor: CERTO/ERRADO sozinho, DUVIDOSO vai ao olho humano
            R.append(dict(q, resposta=f, certo=certo, s=seg, pedacos_escritos=n, ms_ler=tm.get('prompt_ms'), ms_escrever=tm.get('predicted_ms'), **({'triagem': tri} if tri else {})))
            vivo.resposta(q, f, all(certo.values()))
            log('%s %.2f s · %s → %s%s' % ('CERTO ' if all(certo.values()) else 'ERRADO', seg, q['frase'], json.dumps(f, ensure_ascii=False)[:700], '' if all(certo.values()) else '  (esperado: %s)' % json.dumps(q['gabarito'], ensure_ascii=False)))
    vivo.fim()
    n = len(R) or 1; T = sorted(r['s'] for r in R)[:-2] or [r['s'] for r in R]; campos = sorted({k for r in R for k in r['certo']})
    res = {'materia': materia, 'aula': a.get('aula'), 'arquivo': os.path.basename(B['arquivo']), 'perguntas': len(R), 'tudo_certo_%': round(100 * sum(all(r['certo'].values()) for r in R) / n, 1),
           'por_campo_%': {k: round(100 * sum(r['certo'].get(k, False) for r in R) / n, 1) for k in campos},
           'duvidas': [{'frase': r['frase'], 'duvida': r['resposta'].get('duvida')} for r in R if str(r['resposta'].get('duvida') or '').strip()],
           **({'triagem': {g: sum(r['triagem']['grupo'] == g for r in R) for g in ('CERTO', 'ERRADO', 'DUVIDOSO')}} if materia == 'lingua-real' else {}),   # o placar do corretor (passo 10): só os DUVIDOSO vão ao professor
           **({'por_molde_%': {m: '%s/%d' % (sum(all(r['certo'].values()) for r in R if r.get('molde', r.get('pedido', '-')) == m), sum(r.get('molde', r.get('pedido', '-')) == m for r in R)) for m in sorted({r.get('molde', r.get('pedido', '-')) for r in R})},
               'por_classe_%': {c: '%s/%d' % (sum(all(r['certo'].values()) for r in R if c in r.get('classes', [])), sum(c in r.get('classes', []) for r in R)) for c in sorted({c for r in R for c in r.get('classes', [])})},
               'palavra_no_livro': {} if materia in ('contexto', 'montar-frase', 'situacao', 'limites', 'lingua-real', 'lingua-certa') else {str(v): '%s/%d' % (sum(all(r['certo'].values()) for r in R if r['no_livro'] is v and r['classes'] != ['-']), sum(r['no_livro'] is v and r['classes'] != ['-'] for r in R)) for v in (True, False)}} if super_n or dada else {}),
           'pensou_em': sum(bool(r['resposta'].get('pensou')) for r in R), 'pelo_chat': sum(bool(r['resposta'].get('pelo_chat')) for r in R),
           'segundos_por_frase': {'mediana': T[len(T) // 2] if T else None, 'pior': T[-1] if T else None}, 'linhas': R}
    json.dump(res, open(casa.pc_escola('candidatos', GERADOR[0], 'aula-%s-%s%s-%s.json' % (materia, os.path.basename(B['arquivo'])[:2], '-dada%d' % len(R) if dada else '-super%d' % super_n if super_n else '-' + (paralela if isinstance(paralela, str) else 'paralela') if paralela else '', time.strftime('%Y%m%d-%H%M')), materia='intelecto'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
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
        L = intelecto.ligado(); V, Rg = (L['gavetas'].get('pt'), L['regua'].get('pt')) if L else (None, None)
        anota(sistema, 'bom dia', forma)   # a 1ª leitura esquenta
        reais = [(None, 'argus', 'Argus, toque em Ajustes', 'dono'), (None, 'lulinet', 'Boa tarde, eu quero óculos polarizado', 'cliente')]   # as duas frases da conversa de 15/12 (sem gabarito: só para o dono ler)
        for g, of, j, *q in [(g, of, j) for g, of, j in P] + reais:
            x = tr[g][0] if g else {}; robo = casa.ROBOS[0] if of == casa.TODOS else of; quem = q[0] if q else ('cliente' if x.get('para') == 'cliente' else 'dono')
            frase = j.replace('{robo}', robo.capitalize()).strip(' ,')
            f, seg, n, tm = anota(sistema, frase, forma, 600)
            linha = {'frase': frase, 'robo': robo, 'quem': quem, 'categoria': x.get('categoria'), 'situacao': x.get('situacao'), 'ficha': f, 's': seg, 'pedacos_escritos': n,
                     'ms_ler': tm.get('prompt_ms'), 'ms_escrever': tm.get('predicted_ms')}
            if g and V is not None:   # o Intelecto de hoje na MESMA frase: a categoria da gaveta mais perto, e se a régua deixava dizer
                s = notas(V, L['m'].encode([cl(frase)], normalize_embeddings=True, show_progress_bar=False)[0], of); i = np.argsort(-s)[:2]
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
    _, aluno = intelecto.carrega(); aluno.float(); aluno.max_seq_length = 64; mH = margens(aluno)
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
    _, hoje = intelecto.carrega(); hoje.float(); ok = True; R = {}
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
    _, hoje = intelecto.carrega(); hoje.float(); hoje.max_seq_length = 64
    mede = lambda m: {lg: (round(exame(m, *P[lg][:3], log=lambda t: None), 1), round(prova_material(m, P[lg][3]), 1), round(prova_material(m, P[lg][4]), 1)) for lg in P}
    ANTES = mede(hoje); log('ANTES (a prova de sempre · a prova do material · a prova das aulas do Claude): %s' % ANTES)
    _, aluno = intelecto.carrega(); aluno.float(); aluno.max_seq_length = 64
    camadas = intelecto.cresce(aluno) if crescer else None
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
    intelecto.guarda(aluno, out)   # o modelo + as camadas novas à parte
    log('guardado na escola antes da medição (parar a medição não perde o treino; o cérebro não muda): %s' % out)
    DEPOIS = mede(aluno); log('DEPOIS (a prova de sempre · a prova do material · a prova das aulas do Claude): %s' % DEPOIS)
    R_ = {'antes': ANTES, 'depois': DEPOIS, 'lote': lote, 'passos': passos}
    if entregar:
        caiu = [lg for lg in P if DEPOIS[lg][0] < ANTES[lg][0]]
        if caiu: log('a prova de sempre caiu em %s: o cérebro fica com o de hoje (a trava)' % ', '.join(caiu))
        else: log('entregue ao cérebro: %s' % entrega(aluno)); duvida(log=log); R_['entregue'] = True
        sys.path.insert(0, casa.memoria()); import aprende; aprende.aulas_estudadas()   # entregue ou barrado: estas aulas já foram estudadas
    return R_


def todas_gavetas(modelo):
    """as gavetas de TODAS as línguas da colheita, lidas por este intelecto → {língua: gavetas}"""
    S, _ = medir.separa(COLHEITA, GUARDA)
    return {lg: gavetas(modelo, material(lg)[0]) for lg in sorted({x.get('lingua') for x, _, _ in S if x.get('lingua')})}


def grava_gavetas(pasta, G):
    """grava gavetas-<língua>.npz (em meia) na pasta do intelecto; cada arquivo troca o anterior de uma vez (quem lê nunca pega um pela metade)."""
    import numpy as np
    for lg, V in G.items():
        f = os.path.join(pasta, 'gavetas-%s.npz' % lg); t = f + '.novo.npz'
        np.savez(t, nomes=V['nomes'], oficio=V['oficio'], para=V['para'],
                 centro=V['centro'].astype(np.float16), contexto=np.asarray(V['contexto']).astype(np.float16))
        os.replace(t, f)


def refaz_gavetas(pasta=None, log=print):
    """REFAZ AS GAVETAS do intelecto do cérebro, sem treinar (14/12): quando a colheita muda (gavetas novas, o "para quem") o intelecto é o mesmo,
    só as gavetas são lidas de novo. → {língua: quantas gavetas}"""
    pasta, m = intelecto.carrega(pasta); G = todas_gavetas(m); grava_gavetas(pasta, G)
    R = {lg: len(V['nomes']) for lg, V in G.items()}; log('gavetas refeitas em %s: %s' % (pasta, R)); return R


def entrega(modelo, destino=None):
    """O TREINO QUE MELHOROU VAI AO CÉREBRO (dono 14/12 02:26): em MEIA precisão (a mesma nota, metade do tamanho), no lugar do cérebro
    (casa.pc_cerebro('intelecto')). Só a última versão vale: a nova é gravada ao lado e troca a anterior de uma vez (quem lê nunca pega
    um intelecto pela metade). A completa fica na escola. Junto vão AS GAVETAS de TODAS as línguas (gavetas-<língua>.npz, em meia), lidas
    pelo intelecto novo — as de um intelecto antigo não servem a um novo (o treino do espanhol muda a leitura do português também). → o endereço."""
    import shutil
    destino = destino or os.environ.get('STELLA_CEREBRO_INTELECTO') or casa.pc_cerebro('intelecto')
    novo = destino + '.novo'; shutil.rmtree(novo, ignore_errors=True)
    G = todas_gavetas(modelo)   # lidas ANTES da meia (a meia no processador não lê)
    modelo.half(); intelecto.guarda(modelo, novo); grava_gavetas(novo, G)   # o modelo + as camadas novas, se ele cresceu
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
