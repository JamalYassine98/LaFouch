# O OUVIDO QUE ENTENDE GENTE — a 1ª medida (dono 10/12 19:55–20:00: "a laulinet e a lulinet vão ser expostas constantemente a pessoas que
# falam diferentes idiomas" · "dois ouvidos de uma pessoa normal, gostei"). Hoje o ouvido do Intelecto (Whisper small, na CPU) só ouve na
# língua que lhe DIZEM. Pergunta: a MESMA peça, sem ninguém dizer a língua, acerta a língua de uma frase CURTA e escreve as palavras?
# Quanto tempo leva? Só LÊ os áudios dos professores (frase e língua conhecidas) e mede — não grava nada, não muda o Intelecto.
#   pedido 'estuda' → script work/stella/escola/voz/estudos/ouvido_gente.py   (args: quantos por língua, padrão 60)
# A 2ª MEDIDA, DE PRECAUÇÃO (dono 11/12: "o que acha de fazermos mais uma medida extra de precaução?"): args ['falas'] = em vez dos
# professores, ela escuta AS FALAS QUE O ARGUS GEROU (a caixa do PC, resultados/fala-*/fala.wav, com a frase e a língua PEDIDA ao
# estúdio). Pergunta: sem ninguém dizer a língua, ela ouve espanhol nas falas boas em espanhol, português nas boas em português — e o
# quê nas duas erradas de 10/12 (texto em espanhol lido como português: 'La saludo con respeto…' e 'Quedo atento…')? Só lê e mede.
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
# A 4ª MEDIDA (matéria A, passo 2, 11/12): args ['sotaque', N] = o INVENTÁRIO do sotaque marcado (frases e pessoas por língua e por sotaque) e a
# língua certa (pt×es, sem dizer a língua) SEPARADA POR SOTAQUE, só nas frases que têm o sotaque marcado (até N por sotaque, padrão 150; até 3 por pessoa).
# O texto livre do campo 'sotaque' do Common Voice é agrupado por palavras-chave (sotaque_grupos); marcas misturadas ('misto') ficam de fora.
# A 3ª MEDIDA (matéria A, passo 1, 11/12): args ['livro', N] = PESSOAS DE VERDADE: o livro do Common Voice (<escola>/entonacao/{pt,es}.tsv + clips/),
# N frases CURTAS (2 a 8 palavras) por língua (padrão 300), de pessoas diferentes (no máximo 2 frases por pessoa), sem dizer a língua. Mede: a língua
# certa por língua, a 'folga' entre es e pt nos acertos e nos erros, o ponto de 'DÚVIDA' (≥ 99% nas respondidas) e a lista dos erros. Só lê; não grava áudio.
import os, re, json, time, random, unicodedata, collections
import torch, librosa
from transformers import WhisperProcessor, WhisperForConditionalGeneration
FALAS = sys.argv[1:2] == ['falas']; LIVRO = sys.argv[1:2] == ['livro']; SOT = sys.argv[1:2] == ['sotaque']
N = int(sys.argv[1]) if len(sys.argv) > 1 and not (FALAS or LIVRO or SOT) else 60
PASTA = casa.pc_escola('professores-eleven'); I = [] if (FALAS or LIVRO or SOT) else json.load(open(os.path.join(PASTA, 'indice.json'), encoding='utf-8'))
def escolhe(lg):   # v4, afirmação e pergunta, as vozes alternadas: frases de 2 a 6 palavras
    L = [x for x in I if x['lingua'] == lg and x['modelo'] == 'eleven_v4' and x['tipo'] in ('afirma', 'pergunta')]
    L.sort(key=lambda x: (x['arquivo'].split('/')[-1], x['voz'])); return L[::max(1, len(L) // N)][:N]
def limpa(s): return re.sub(r'[^a-z0-9ñ ]', '', ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '\0')) if unicodedata.category(c) != 'Mn').replace('\0', 'ñ')).split()
proc = WhisperProcessor.from_pretrained('openai/whisper-small'); tok = proc.tokenizer
LG_ID = {l: tok.convert_tokens_to_ids('<|%s|>' % l) for l in ('pt', 'es', 'en', 'gl', 'ca', 'it', 'fr', 'gn')}; LG_ID = {l: i for l, i in LG_ID.items() if i is not None and i != tok.unk_token_id}
def roda(nome, model, dev, A, fios=None):
    if fios: torch.set_num_threads(fios)
    R = []; t_tudo = time.time()
    for x, y in A:
        t = time.time()
        f = proc(y, sampling_rate=16000, return_tensors='pt').input_features.to(dev)
        if dev == 'cuda': f = f.half()
        with torch.no_grad():
            lg = model(f, decoder_input_ids=torch.tensor([[model.config.decoder_start_token_id]], device=dev)).logits[0, -1].float()
            livre = max(LG_ID, key=lambda l: lg[LG_ID[l]].item()); dois = 'es' if lg[LG_ID['es']] > lg[LG_ID['pt']] else 'pt'
            ids = model.generate(f, language={'pt': 'portuguese', 'es': 'spanish'}[dois], task='transcribe', max_new_tokens=48)
        txt = proc.batch_decode(ids, skip_special_tokens=True)[0].strip()
        R.append({'x': x, 'livre': livre, 'dois': dois, 'txt': txt, 's': time.time() - t})
    print('\n== %s == (%d áudios, %.0f s no total)' % (nome, len(R), time.time() - t_tudo))
    for lgc in ('es', 'pt'):
        S = [r for r in R if r['x']['lingua'] == lgc]
        if not S: continue
        igual = [r for r in S if limpa(r['txt']) == limpa(r['x']['frase'])]
        pal = sum(len(set(limpa(r['txt'])) & set(limpa(r['x']['frase']))) for r in S) / max(1, sum(len(set(limpa(r['x']['frase']))) for r in S))
        print(' %s: língua certa (só pt×es) %d/%d · língua certa (entre %d línguas) %d/%d · frase escrita igual %d/%d · palavras certas %.0f%% · tempo por frase: mediana %.2f s, pior %.2f s' % (
            lgc, sum(r['dois'] == lgc for r in S), len(S), len(LG_ID), sum(r['livre'] == lgc for r in S), len(S), len(igual), len(S), 100 * pal, sorted(r['s'] for r in S)[len(S) // 2], max(r['s'] for r in S)))
        print('   confundiu com:', dict(collections.Counter(r['livre'] for r in S if r['livre'] != lgc)))
        for r in [r for r in S if r['dois'] != lgc or limpa(r['txt']) != limpa(r['x']['frase'])][:8]:
            print('   · %-34s → [%s] %s' % (r['x']['frase'], r['dois'], r['txt']))
    return R
if FALAS:   # a 2ª medida: as falas geradas do Argus, uma linha por fala — o que foi pedido × o que ela ouviu
    import glob
    A = []
    for d in sorted(glob.glob(os.path.join(casa.pc_central('resultados'), 'fala-*'))):
        try: p = json.load(open(os.path.join(d, 'resultado.json'), encoding='utf-8'))['pedido']['fala']; y, _ = librosa.load(os.path.join(d, 'fala.wav'), sr=16000)
        except Exception: continue
        A.append(({'frase': p['frase'], 'lingua': p['lingua']}, y))
    dev = 'cuda' if torch.cuda.is_available() else 'cpu'
    m = WhisperForConditionalGeneration.from_pretrained('openai/whisper-small').eval(); m = m.half().to('cuda') if dev == 'cuda' else m
    print('falas geradas do Argus: %d · onde rodou: %s' % (len(A), dev))
    print('pedida | ouviu (só pt×es) | ouviu (entre %d línguas) | a frase pedida → o que ela escreveu' % len(LG_ID))
    for x, y in A:
        f = proc(y, sampling_rate=16000, return_tensors='pt').input_features.to(dev); f = f.half() if dev == 'cuda' else f
        with torch.no_grad():
            lg = m(f, decoder_input_ids=torch.tensor([[m.config.decoder_start_token_id]], device=dev)).logits[0, -1].float()
            livre = max(LG_ID, key=lambda l: lg[LG_ID[l]].item()); dois = 'es' if lg[LG_ID['es']] > lg[LG_ID['pt']] else 'pt'
            folga = abs(lg[LG_ID['es']].item() - lg[LG_ID['pt']].item())
            txt = proc.batch_decode(m.generate(f, language={'pt': 'portuguese', 'es': 'spanish'}[dois], task='transcribe', max_new_tokens=64), skip_special_tokens=True)[0].strip()
        print('%s | %s (folga %.1f) | %s | %s → %s' % (x['lingua'], dois, folga, livre, x['frase'][:70], txt[:80]))
    sys.exit(0)
def sotaque_grupos(lg, t):   # texto livre do Common Voice → grupos (uma frase pode estar num sotaque e na sua região)
    t = t.lower(); g = set()
    if lg == 'pt':
        if re.search(r'portugal|lisb|duriense|porto|portuense|alentejo|minhoto|galiza', t): return ['Portugal']
        if re.search(r'paulist|são paulo|sao paulo|santista', t): g.add('Brasil: paulista')
        if re.search(r'nordest|baiano|ceará|fortaleza|potiguar|paraíb|alagoan|sertanej|paraense', t): g.add('Brasil: nordeste')
        if re.search(r'gaúcho|gaucho|sul do|sulista|catarinense|manezinho|curitibano|paranaense|região sul|southern', t): g.add('Brasil: sul')
        if 'carioca' in t: g.add('Brasil: carioca')
        if re.search(r'mineiro|minas', t): g.add('Brasil: mineiro')
        if len(g) > 1: return ['misto']
        return (['Brasil'] + list(g)) if (g or 'brasil' in t or 'brasiliense' in t) else ['outro']
    ks = {'Espanha: norte': 'norte peninsular', 'Espanha: centro-sul (Madrid)': 'centro-sur peninsular', 'Espanha: sul (Andaluzia)': 'sur peninsular', 'Espanha: Canárias': 'canarias', 'Espanha: Catalunha/Valência/Galiza': r'catalu|cataluña|valencia|galicia|catalan',
          'México': r'méxico|mexico|norteño', 'Andino (Colômbia, Peru, Equador)': 'andino|colombia|bogot|perú', 'Caribe (Cuba, Venezuela, Porto Rico…)': r'caribe|cuba|panamá|panameño', 'Rio da Prata (Argentina, Uruguai, Paraguai)': r'rioplatense|argentina|cordob', 'Chile': 'chile', 'América central': r'américa central|costa rica'}
    for k, rx in ks.items():
        if re.search(rx, t): g.add(k)
    if len(g) != 1: return ['misto' if g else 'outro']
    return [next(iter(g))] + (['Espanha (todas)'] if next(iter(g)).startswith('Espanha') else [])
if SOT:
    import csv; NS = int(sys.argv[2]) if len(sys.argv) > 2 else 150; MAXP = 3; G = collections.defaultdict(list); INV = collections.defaultdict(lambda: [0, set(), 0, set()])
    for lg in ('pt', 'es'):
        for r in csv.reader(open(casa.pc_escola('entonacao/%s.tsv' % lg), encoding='utf-8'), delimiter='\t', quotechar=None):
            if len(r) < 9: continue
            rot = (r[7] if r[7] and not r[7].startswith(('male', 'female')) else '') or r[8]
            gs = sotaque_grupos(lg, rot) if rot else ['sem sotaque marcado']
            for g in gs:
                k = (lg, g); INV[k][0] += 1; INV[k][1].add(r[0])
                if 2 <= len(limpa(r[2])) <= 8 and int(r[3] or 0) >= 2: INV[k][2] += 1; INV[k][3].add(r[0]); G[k].append(r)
    print('INVENTÁRIO (língua | sotaque | frases | pessoas | frases curtas 2-8 palavras | pessoas delas)')
    for k, v in sorted(INV.items(), key=lambda kv: (kv[0][0], -kv[1][0])): print(' %s | %s | %d | %d | %d | %d' % (k[0], k[1], v[0], len(v[1]), v[2], len(v[3])))
    A = []
    for k in sorted(G):
        if k[1] in ('sem sotaque marcado', 'misto', 'outro'): continue
        por = collections.defaultdict(list)
        for r in G[k]: por[r[0]].append(r)
        pessoas = sorted(por); random.Random(7).shuffle(pessoas); esc = []
        for rodada in range(MAXP):
            for p in pessoas:
                if len(esc) < NS and len(por[p]) > rodada: esc.append(random.Random(p + str(rodada)).choice(por[p]))
        for r in esc:
            try: y, _ = librosa.load(os.path.join(casa.pc_escola('entonacao/%s/clips' % k[0]), r[1]), sr=16000)
            except Exception: continue
            A.append(({'frase': r[2], 'lingua': k[0], 'sotaque': k[1], 'pessoa': r[0][:8]}, y[:16000 * 12]))
    dev = 'cuda' if torch.cuda.is_available() else 'cpu'
    m = WhisperForConditionalGeneration.from_pretrained('openai/whisper-small').eval(); m = m.half().to('cuda') if dev == 'cuda' else m
    R = []
    for x, y in A:
        f = proc(y, sampling_rate=16000, return_tensors='pt').input_features.to(dev); f = f.half() if dev == 'cuda' else f
        with torch.no_grad(): lg = m(f, decoder_input_ids=torch.tensor([[m.config.decoder_start_token_id]], device=dev)).logits[0, -1].float()
        R.append({'x': x, 'dois': 'es' if lg[LG_ID['es']] > lg[LG_ID['pt']] else 'pt', 'livre': max(LG_ID, key=lambda l: lg[LG_ID[l]].item()), 'folga': abs(lg[LG_ID['es']].item() - lg[LG_ID['pt']].item())})
    print('\nACERTO DA LÍNGUA POR SOTAQUE · onde rodou: %s · (língua | sotaque | frases | pessoas | certas pt×es | %% | certas entre %d línguas | %% | erros com folga ≥ 1)' % (dev, len(LG_ID)))
    for k in sorted({(r['x']['lingua'], r['x']['sotaque']) for r in R}, key=lambda k: (k[0], k[1])):
        S = [r for r in R if (r['x']['lingua'], r['x']['sotaque']) == k]; c = sum(r['dois'] == k[0] for r in S); l = sum(r['livre'] == k[0] for r in S)
        print(' %s | %s | %d | %d | %d | %.1f%% | %d | %.1f%% | %d' % (k[0], k[1], len(S), len({r['x']['pessoa'] for r in S}), c, 100 * c / len(S), l, 100 * l / len(S), sum(r['dois'] != k[0] and r['folga'] >= 1 for r in S)))
    print('\nOS ERROS (língua | sotaque | ouviu | folga | frase)')
    for r in sorted((r for r in R if r['dois'] != r['x']['lingua']), key=lambda r: (r['x']['lingua'], r['x']['sotaque'])): print(' %s | %s | %s | %.1f | %s' % (r['x']['lingua'], r['x']['sotaque'], r['dois'], r['folga'], r['x']['frase'][:70]))
    sys.exit(0)
if LIVRO:
    import csv
    NL = int(sys.argv[2]) if len(sys.argv) > 2 else 300; A = []; MAXP = 2
    for lg in ('pt', 'es'):
        por = collections.defaultdict(list)
        for r in csv.reader(open(casa.pc_escola('entonacao/%s.tsv' % lg), encoding='utf-8'), delimiter='\t', quotechar=None):
            if len(r) >= 3 and 2 <= len(limpa(r[2])) <= 8 and int(r[3] or 0) >= 2: por[r[0]].append(r)
        pessoas = sorted(por); random.Random(7).shuffle(pessoas); esc = []
        for rodada in range(MAXP):   # uma frase por pessoa na 1ª rodada, a 2ª só se faltar
            for p in pessoas:
                if len(esc) < NL and len(por[p]) > rodada: esc.append(random.Random(p + str(rodada)).choice(por[p]))
        for r in esc:
            try: y, _ = librosa.load(os.path.join(casa.pc_escola('entonacao/%s/clips' % lg), r[1]), sr=16000)
            except Exception: continue
            A.append(({'frase': r[2], 'lingua': lg, 'pessoa': r[0][:8], 'sotaque': (r[8] if len(r) > 8 else '') or '?', 'arq': r[1]}, y[:16000 * 12]))
    dev = 'cuda' if torch.cuda.is_available() else 'cpu'
    m = WhisperForConditionalGeneration.from_pretrained('openai/whisper-small').eval(); m = m.half().to('cuda') if dev == 'cuda' else m
    R = []
    for x, y in A:
        f = proc(y, sampling_rate=16000, return_tensors='pt').input_features.to(dev); f = f.half() if dev == 'cuda' else f
        with torch.no_grad():
            lg = m(f, decoder_input_ids=torch.tensor([[m.config.decoder_start_token_id]], device=dev)).logits[0, -1].float()
        R.append({'x': x, 'dois': 'es' if lg[LG_ID['es']] > lg[LG_ID['pt']] else 'pt', 'livre': max(LG_ID, key=lambda l: lg[LG_ID[l]].item()), 'folga': abs(lg[LG_ID['es']].item() - lg[LG_ID['pt']].item()), 'seg': len(y) / 16000})
    print('livro do Common Voice · onde rodou: %s · frases: %d · pessoas diferentes: %d' % (dev, len(R), len({r['x']['pessoa'] for r in R})))
    for lgc in ('pt', 'es'):
        S = [r for r in R if r['x']['lingua'] == lgc]; c = [r['folga'] for r in S if r['dois'] == lgc]; e = [r['folga'] for r in S if r['dois'] != lgc]
        print(' %s: %d frases, %d pessoas · língua certa (só pt×es) %d/%d = %.1f%% · (entre %d línguas) %d/%d · segundos: mediana %.1f' % (
            lgc, len(S), len({r['x']['pessoa'] for r in S}), len(c), len(S), 100 * len(c) / max(1, len(S)), len(LG_ID), sum(r['livre'] == lgc for r in S), len(S), sorted(r['seg'] for r in S)[len(S) // 2] if S else 0))
        print('   folga nos acertos: mediana %.1f, mínima %.1f · folga nos erros: %s' % (sorted(c)[len(c) // 2] if c else 0, min(c) if c else 0, ' '.join('%.1f' % v for v in sorted(e))))
        print('   confundiu (entre as línguas) com:', dict(collections.Counter(r['livre'] for r in S if r['livre'] != lgc)))
    print('\nO PONTO DE DÚVIDA: abaixo da folga T a resposta é "dúvida" (conta como não-resposta); T · respondidas · certas · % das respondidas · dúvidas · % de dúvidas')
    for T in (0, 0.5, 1, 1.5, 2, 3, 4, 5, 6):
        for lgc in ('pt', 'es', 'as duas'):
            S = [r for r in R if lgc == 'as duas' or r['x']['lingua'] == lgc]; Re = [r for r in S if r['folga'] >= T]; ok = sum(r['dois'] == r['x']['lingua'] for r in Re)
            print(' T=%-3s %-8s respondidas %4d · certas %4d · %6.2f%% · dúvidas %3d (%.1f%%)' % (T, lgc, len(Re), ok, 100 * ok / max(1, len(Re)), len(S) - len(Re), 100 * (len(S) - len(Re)) / max(1, len(S))))
    print('\nOS ERROS (língua certa ≠ ouvida): língua | ouviu | folga | segundos | sotaque | frase')
    for r in sorted((r for r in R if r['dois'] != r['x']['lingua']), key=lambda r: -r['folga']):
        print(' %s | %s | %.1f | %.1fs | %s | %s' % (r['x']['lingua'], r['dois'], r['folga'], r['seg'], r['x']['sotaque'][:40], r['x']['frase'][:80]))
    print('\nACERTOS COM FOLGA PEQUENA (< 2): língua | folga | segundos | sotaque | frase')
    for r in sorted((r for r in R if r['dois'] == r['x']['lingua'] and r['folga'] < 2), key=lambda r: r['folga'])[:40]:
        print(' %s | %.1f | %.1fs | %s | %s' % (r['x']['lingua'], r['folga'], r['seg'], r['x']['sotaque'][:40], r['x']['frase'][:80]))
    sys.exit(0)
A = []
for x in escolhe('es') + escolhe('pt'):
    y, _ = librosa.load(os.path.join(PASTA, x['arquivo']), sr=16000); A.append((x, y))
print('áudios: %d · segundos de fala: mediana %.1f, maior %.1f' % (len(A), sorted(len(y) / 16000 for _, y in A)[len(A) // 2], max(len(y) / 16000 for _, y in A)))
m = WhisperForConditionalGeneration.from_pretrained('openai/whisper-small').eval()
roda('a peça de hoje (Whisper small) na CPU com 2 fios, como o Intelecto usa', m, 'cpu', A, fios=2)
roda('a mesma, na CPU com todos os fios (%d)' % (os.cpu_count() or 2), m, 'cpu', A[::4], fios=os.cpu_count() or 2)
if torch.cuda.is_available():
    livre0 = torch.cuda.mem_get_info()[0] / 2**30; mg = m.half().to('cuda')
    roda('a mesma, na placa', mg, 'cuda', A[::4]); print(' memória da placa que ela ocupou: %.2f GB' % (livre0 - torch.cuda.mem_get_info()[0] / 2**30))
