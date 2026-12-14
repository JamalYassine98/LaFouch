# A ESCOLA · O TREINO DO LEITOR NA BASE JÁ TREINADA (saiu do esboço para a escola: dono 13/12, a escola forma as ferramentas — o método
# comum: base treinada → aulas com contexto → gabarito → prova em quem nunca viu → travas → o dono por último) (dono 12/12 noite: a metodologia do ouvido — "assim ele tem a mesma capacidade inicial";
# "no ouvido ele dava o contexto também"; "palavra solta tem um significado, mas uma frase completa tem outro").
# A BASE: intfloat/multilingual-e5-base (MIT), que já entende frases em pt e es. AS AULAS: a colheita (as frases de cada gaveta + o contexto:
# a descrição e as respostas) e o gabarito das gavetas certas (_gabarito-1.jsonl: as certas ensinam "dizem o mesmo"; as ERRADAS lidas uma a
# uma ensinam "parece, mas não é" — o "repete" × "não repete"). A PROVA: as mesmas frases guardadas (20% pelo crc, nunca vistas no treino),
# vale qualquer gaveta certa. AS TRAVAS (as do ouvido): o exame antes e depois na mesma prova; piorou = fica a base; a base nunca é apagada;
# o juiz final é o dono. Fora do projeto: os modelos TREINADOS (~1 GB cada) moram na ESCOLA do PC (a base aberta, em D:\huggingface, com os da voz),
# D:\Stella\escola\leitor (casa.pc_escola(materia='leitor'); dono 13/12: a escola num lugar só) — na nuvem, STELLA_LEITOR=/a/pasta.
# Uso: python3 work/stella/escola/treina.py [piloto|completo] [lingua=pt]     (piloto = poucas aulas, para provar o caminho; completo = na placa do PC)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, json, glob, zlib, random, collections, time
sys.path.insert(0, casa.cerebro()); import leitor
COLHEITA = os.path.join(casa.raiz(), 'work/esbocos/stella-estudo/colheita/juntado')   # o material (as aulas e o gabarito; o conteúdo não muda)
BASE = os.environ.get('STELLA_BASE') or 'intfloat/multilingual-e5-base'   # STELLA_BASE = um treino anterior (o espanhol continua o português: um leitor só)
SAIDA = os.environ.get('STELLA_LEITOR') or casa.pc_escola(materia='leitor')
if os.name == 'nt' and os.path.isdir(casa.PC_MODELOS): os.environ.setdefault('HF_HOME', casa.PC_MODELOS)   # a base: onde moram os modelos abertos do PC (o mesmo da voz)
GUARDA = 20   # os mesmos 20% guardados do medir.py
cl = lambda t: 'query: ' + (t or '').replace('{robo}', '').strip(' ,')


def material(lingua='pt'):
    """→ tr {gaveta: (registro, frases do treino)}, G {gaveta: {'certas', 'erradas'}}, prova [(registro, frase nunca vista)]"""
    S = []
    for p in sorted(glob.glob(os.path.join(COLHEITA, '*', '*.jsonl'))):
        if os.path.basename(os.path.dirname(p)) == 'estudo': continue
        for l in open(p, encoding='utf-8'):
            x = json.loads(l)
            if x.get('ao_dono') or x['categoria'] == 'sem-etiqueta' or x.get('lingua') != lingua: continue
            J = x['jeitos']; f = [j for j in J if zlib.crc32(j.encode()) % 100 < GUARDA]
            if len(f) == len(J): f = f[1:]
            S.append((x, [j for j in J if j not in f], f))
    nome = lambda x: '%s|%s|%s' % (x['situacao'], x['oficio'], x['lingua'])
    tr = {nome(x): (x, J) for x, J, _ in S}
    G = {}
    for p in sorted(glob.glob(os.path.join(COLHEITA, '_gabarito-*.jsonl'))):
        for l in open(p, encoding='utf-8'):
            g = json.loads(l); G[g['situacao']] = g
    vistas = {leitor.chave(j) for x, J, _ in S for j in J}
    prova = [(nome(x), x['oficio'], j) for x, _, f in S for j in f if leitor.chave(j) not in vistas]
    return tr, G, prova


def contexto(x):
    """o que explica a gaveta: a descrição + as respostas (o que a frase pede)"""
    return cl('%s. %s' % (x.get('assunto') or x['situacao'].replace('-', ' '), ' '.join(x['respostas'][:2])))


def aulas(tr, G, n=None, semente=7):
    """(frase, o que ela quer dizer, o que parece mas não é): o positivo é outra frase da mesma gaveta ou de uma CERTA, ou o contexto dela;
    o negativo é uma frase de uma gaveta ERRADA do gabarito (lida por quem julgou) — sem errada, de uma gaveta qualquer."""
    rnd = random.Random(semente); nomes = list(tr); A = []
    for g, (x, J) in tr.items():
        certas = [c for c in (G.get(g) or {}).get('certas', []) if c in tr]
        erradas = [e for e in (G.get(g) or {}).get('erradas', []) if e in tr and tr[e][1]]
        for j in J:
            pos = rnd.choice([contexto(x)] + [cl(k) for k in J if k != j] + [cl(k) for c in certas for k in tr[c][1][:3]])
            ruim = rnd.choice(erradas) if erradas else rnd.choice(nomes)
            A.append((cl(j), pos, cl(rnd.choice(tr[ruim][1] or [ruim]))))
    rnd.shuffle(A)
    return A[:n] if n else A


def exame(modelo, tr, G, prova, n=4000, log=print):
    """a mesma prova: frases nunca vistas; vale qualquer gaveta certa; a nota = frases + contexto (o melhor jeito do teste de 12/12)"""
    import numpy as np
    rnd = random.Random(7); P = rnd.sample(prova, min(n, len(prova)))
    nomes = list(tr); ix = {g: i for i, g in enumerate(nomes)}
    enc = lambda T: modelo.encode(T, batch_size=64, normalize_embeddings=True, show_progress_bar=False)
    F, dono = [], []
    for g in nomes:
        for j in tr[g][1]: F.append(cl(j)); dono.append(ix[g])
    eF, eC, eQ = enc(F), enc([contexto(tr[g][0]) for g in nomes]), enc([cl(j) for _, _, j in P]); dono = np.array(dono)
    cen = np.zeros((len(nomes), eF.shape[1])); np.add.at(cen, dono, eF); cen /= np.linalg.norm(cen, axis=1, keepdims=True) + 1e-9
    of = np.array([tr[g][0]['oficio'] for g in nomes]); certo = 0
    for q, (g, robo, j) in zip(eQ, P):
        s = 0.7 * (cen @ q) + 0.3 * (eC @ q)
        if robo != 'todos': s = np.where((of == robo) | (of == 'todos'), s, -9)
        certo += nomes[int(np.argmax(s))] in {g, *(G.get(g) or {}).get('certas', [])}
    nota = 100 * certo / len(P); log('exame: %.1f%% (%d frases nunca vistas)' % (nota, len(P))); return nota


def treina(modo='piloto', lingua='pt', log=print):
    from sentence_transformers import SentenceTransformer, losses
    from sentence_transformers.trainer import SentenceTransformerTrainer
    from sentence_transformers.training_args import SentenceTransformerTrainingArguments
    from datasets import Dataset
    tr, G, prova = material(lingua)
    base = SentenceTransformer(BASE, device=None); base.max_seq_length = 64
    # o dicionário de palavras da base (192 dos 278 milhões de números) fica PARADO: as aulas ensinam a ler a frase, não palavras novas — e o
    # treino cabe numa máquina pequena (na nuvem, com ele solto, a memória estourou duas vezes)
    for p_ in base[0].auto_model.embeddings.parameters(): p_.requires_grad = False
    n = 4000 if modo == 'piloto' else None
    antes = exame(base, tr, G, prova, n=1500 if modo == 'piloto' else 4000, log=lambda t: log('ANTES ' + t))
    A = aulas(tr, G, n=3000 if modo == 'piloto' else None)
    log('%d aulas (frase · o que quer dizer · o que parece mas não é)' % len(A))
    ds = Dataset.from_dict({'anchor': [a for a, _, _ in A], 'positive': [p for _, p, _ in A], 'negative': [r for _, _, r in A]})
    out = os.path.join(SAIDA, 'treino-%s-%s' % (lingua, time.strftime('%Y%m%d-%H%M')))
    args = SentenceTransformerTrainingArguments(output_dir=out, num_train_epochs=1, per_device_train_batch_size=int(os.environ.get('STELLA_LOTE') or (16 if modo == 'piloto' else 64)),   # a nuvem (pouca memória): STELLA_LOTE=8
                                                dataloader_pin_memory=False,
                                                learning_rate=2e-5, warmup_ratio=0.1, logging_steps=50, save_strategy='no', report_to=[])
    SentenceTransformerTrainer(model=base, args=args, train_dataset=ds, loss=losses.MultipleNegativesRankingLoss(base)).train()
    depois = exame(base, tr, G, prova, n=1500 if modo == 'piloto' else 4000, log=lambda t: log('DEPOIS ' + t))
    if depois > antes: base.save(out); log('melhorou: guardado em %s (a base fica como estava)' % out)
    else: log('não melhorou: nada guardado (a trava do ouvido)')
    return antes, depois


if __name__ == '__main__':
    a = sys.argv[1:]; treina(a[0] if a else 'piloto', next((x.split('=')[1] for x in a if x.startswith('lingua=')), 'pt'))
