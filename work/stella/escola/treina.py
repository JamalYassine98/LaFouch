# A ESCOLA · O TREINO DO LEITOR NA BASE JÁ TREINADA (saiu do esboço para a escola: dono 13/12, a escola forma as ferramentas — o método
# comum: base treinada → aulas com contexto → gabarito → prova em quem nunca viu → travas → o dono por último) (dono 12/12 noite: a metodologia do ouvido — "assim ele tem a mesma capacidade inicial";
# "no ouvido ele dava o contexto também"; "palavra solta tem um significado, mas uma frase completa tem outro").
# A BASE: intfloat/multilingual-e5-base (MIT), que já entende frases em pt e es. AS AULAS: a colheita (as frases de cada gaveta + o contexto:
# a descrição e as respostas) e o gabarito das gavetas certas (_gabarito-1.jsonl: as certas ensinam "dizem o mesmo"; as ERRADAS lidas uma a
# uma ensinam "parece, mas não é" — o "repete" × "não repete"). A PROVA: as mesmas frases guardadas (20% pelo crc, nunca vistas no treino),
# vale qualquer gaveta certa. AS TRAVAS (as do ouvido): o exame antes e depois na mesma prova; piorou = fica a base; a base nunca é apagada;
# o juiz final é o dono. Fora do projeto: os treinos COMPLETOS (~1,1 GB cada, precisão cheia) moram na ESCOLA do PC — o material de onde o
# próximo treino parte (a base aberta, em D:\huggingface, com os da voz) —, D:\Stella\escola\leitor (casa.pc_escola(materia='leitor'));
# na nuvem, STELLA_LEITOR=/a/pasta. O treino que MELHOROU é ENTREGUE ao cérebro em meia precisão (entrega, abaixo): D:\Stella\cerebro\leitor
# (casa.pc_cerebro; dono 14/12 02:26: "a completa na escola, a meia no cérebro") — é ele que a Stella usa.
# Uso: python3 work/stella/escola/treina.py [piloto|completo] [lingua=pt]     (piloto = poucas aulas, para provar o caminho; completo = na placa do PC)
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, json, glob, zlib, random, collections, time
sys.path[:0] = [casa.cerebro(), casa.escola()]; import leitor, medir
COLHEITA, GUARDA = medir.COLHEITA, medir.GUARDA   # o material e os 20% guardados: os da medida (um lugar só)
BASE = os.environ.get('STELLA_BASE') or 'intfloat/multilingual-e5-base'   # STELLA_BASE = um treino anterior (o espanhol continua o português: um leitor só)
SAIDA = os.environ.get('STELLA_LEITOR') or casa.pc_escola(materia='leitor')
if os.name == 'nt' and os.path.isdir(casa.PC_MODELOS): os.environ.setdefault('HF_HOME', casa.PC_MODELOS)   # a base: onde moram os modelos abertos do PC (o mesmo da voz)
cl = lambda t: 'query: ' + (t or '').replace('{robo}', '').strip(' ,')


def material(lingua='pt'):
    """→ tr {gaveta: (registro, frases do treino)}, G {gaveta: {'certas', 'erradas'}}, prova [(registro, frase nunca vista)] — a separação é a
    da medida (medir.separa: os mesmos 20% guardados, a mesma prova justa)"""
    S, _ = medir.separa(COLHEITA, GUARDA, lingua)
    nome = lambda x: '%s|%s|%s' % (x['situacao'], x['oficio'], x['lingua'])
    tr = {nome(x): (x, J) for x, J, _ in S}
    G = {}
    for p in sorted(glob.glob(os.path.join(COLHEITA, '_gabarito-*.jsonl'))):
        for l in open(p, encoding='utf-8'):
            g = json.loads(l); G[g['situacao']] = g
    prova = [(nome(x), x['oficio'], j) for x, _, f in S for j in f]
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


PESO_CENTRO = 0.7   # a nota de uma gaveta = 0,7 · o centro das frases dela + 0,3 · o contexto dela (o melhor jeito do teste de 12/12)


def _enc(modelo, T): return modelo.encode(T, batch_size=64, normalize_embeddings=True, show_progress_bar=False)


def gavetas(modelo, tr):
    """AS GAVETAS LIDAS PELO LEITOR, num lugar só (o exame mede com elas; a entrega as grava no cérebro — 14/12, a parte C1: antes a conta
    morava só dentro do exame e a entrega não gravava as gavetas) → {'nomes', 'oficio', 'centro', 'contexto'}: de cada gaveta, o centro
    das frases do treino e o contexto (a descrição + as respostas), já normalizados."""
    import numpy as np
    nomes = list(tr); ix = {g: i for i, g in enumerate(nomes)}; F, dono = [], []
    for g in nomes:
        for j in tr[g][1]: F.append(cl(j)); dono.append(ix[g])
    eF = _enc(modelo, F); cen = np.zeros((len(nomes), eF.shape[1]), dtype=np.float32); np.add.at(cen, np.array(dono), eF)
    cen /= np.linalg.norm(cen, axis=1, keepdims=True) + 1e-9
    return {'nomes': np.array(nomes), 'oficio': np.array([tr[g][0]['oficio'] for g in nomes]),
            'centro': cen, 'contexto': _enc(modelo, [contexto(tr[g][0]) for g in nomes])}


def exame(modelo, tr, G, prova, n=4000, log=print):
    """a mesma prova: frases nunca vistas; vale qualquer gaveta certa; a nota = as gavetas (centro + contexto)"""
    import numpy as np
    rnd = random.Random(7); P = rnd.sample(prova, min(n, len(prova)))
    V = gavetas(modelo, tr); nomes, of = list(V['nomes']), V['oficio']; certo = 0
    for q, (g, robo, j) in zip(_enc(modelo, [cl(j) for _, _, j in P]), P):
        s = PESO_CENTRO * (V['centro'] @ q) + (1 - PESO_CENTRO) * (V['contexto'] @ q)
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
    if depois > antes:
        base.save(out); log('melhorou: a completa guardada na escola, em %s (a base fica como estava)' % out)
        log('entregue ao cérebro: %s' % entrega(base))
    else: log('não melhorou: nada guardado (a trava do ouvido)')
    return antes, depois


def entrega(modelo, destino=None):
    """O TREINO QUE MELHOROU VAI AO CÉREBRO (dono 14/12 02:26): em MEIA precisão (a mesma nota, metade do tamanho), no lugar do cérebro
    (casa.pc_cerebro('leitor')). Só a última versão vale: a nova é gravada ao lado e troca a anterior de uma vez (quem lê nunca pega
    um leitor pela metade). A completa fica na escola. Junto vão AS GAVETAS de TODAS as línguas (gavetas-<língua>.npz, em meia), lidas
    pelo leitor novo — as de um leitor antigo não servem a um novo (o treino do espanhol muda a leitura do português também). → o endereço."""
    import shutil, numpy as np
    destino = destino or os.environ.get('STELLA_CEREBRO_LEITOR') or casa.pc_cerebro('leitor')
    novo = destino + '.novo'; shutil.rmtree(novo, ignore_errors=True)
    S, _ = medir.separa(COLHEITA, GUARDA)
    G = {lg: gavetas(modelo, material(lg)[0]) for lg in sorted({x.get('lingua') for x, _, _ in S if x.get('lingua')})}   # lidas ANTES da meia (a meia no processador não lê)
    modelo.half(); modelo.save(novo)
    for lg, V in G.items():
        np.savez(os.path.join(novo, 'gavetas-%s.npz' % lg), nomes=V['nomes'], oficio=V['oficio'],
                 centro=V['centro'].astype(np.float16), contexto=np.asarray(V['contexto']).astype(np.float16))
    velho = destino + '.velho'; shutil.rmtree(velho, ignore_errors=True)
    if os.path.isdir(destino): os.replace(destino, velho)
    os.replace(novo, destino); shutil.rmtree(velho, ignore_errors=True)
    return destino


if __name__ == '__main__':
    a = sys.argv[1:]; treina(a[0] if a else 'piloto', next((x.split('=')[1] for x in a if x.startswith('lingua=')), 'pt'))
