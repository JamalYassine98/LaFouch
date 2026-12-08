# PRONÚNCIA · PASSO 1 (a metodologia do sotaque): o brilho do "s" no fim da sílaba separa quem CHIA (carioca, Portugal: "díaX") de quem
# não chia (paulista, espanhol nativo)? Livros: nativos do Common Voice com a região marcada. O corte é escolhido na metade A das pessoas
# e examinado na metade B (nunca vista), com "dúvida" no meio. Depois o Argus (argus-prova/) é medido com o mesmo corte.
#   python3 pronuncia_passo1.py [acervo=<escola>/acervo] [falas por grupo=60]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, os, sys, random, collections, json
import numpy as np, librosa
import pronuncia as pr
csv.field_size_limit(10 ** 8)
AC = sys.argv[1] if len(sys.argv) > 1 else casa.pc_escola('acervo')
N = int(sys.argv[2]) if len(sys.argv) > 2 else 60
GRUPOS = {'CHIA': ('pt', lambda s: s.strip() in ('Carioca', 'Lisboa', 'Lisboeta', 'Porto')),
          'NÃO CHIA': ('pt', lambda s: s.strip() in ('Paulista', 'São Paulo', 'Interior Paulista', 'Paulista,Paulistano,São Paulo')),
          'ESPANHOL': ('es', lambda s: s.startswith('México') or s.startswith('Andino'))}
random.seed(12); P = collections.defaultdict(list)
for g, (lg, f) in GRUPOS.items():
    rs = [r for r in csv.reader(open(os.path.join(AC, lg + '.tsv'), encoding='utf-8'), delimiter='\t') if f(r[7]) and 's' in r[2].lower()]
    for r in random.sample(rs, min(N, len(rs))):
        arq = os.path.join(AC, lg, 'clips', r[1]); a, _ = librosa.load(arq, sr=16000); a, (i0, i1) = librosa.effects.trim(a, top_db=35)
        ch, sc = librosa.load(arq, sr=None); ch = ch[int(i0 * sc / 16000):int(i1 * sc / 16000)]   # o mesmo pedaço, na taxa original
        c = pr.coda_s(r[2], a, ch, sc)
        if c: P[(g, r[0])].extend(c)
    print(g, 'pronto', flush=True)
pessoa = {k: float(np.median(v)) for k, v in P.items()}
json.dump({'%s|%s' % k: v for k, v in pessoa.items()}, open(casa.pc_escola('brilho_s.json'), 'w'))
ks = sorted(pessoa); random.shuffle(ks); A, B = ks[:len(ks) // 2], ks[len(ks) // 2:]
for g in GRUPOS: print('%-9s brilho do "s" (mediana por pessoa): %s Hz' % (g, ' '.join('%.0f' % pessoa[k] for k in sorted(pessoa) if k[0] == g)))
chia = [pessoa[k] for k in A if k[0] == 'CHIA']; nao = [pessoa[k] for k in A if k[0] != 'CHIA']
alto = max(chia) if chia else 0; baixo = min(nao) if nao else 0   # acima de todo chiador = "não chia"; abaixo de todo não-chiador = "chia"
print('cortes da metade A: "chia" se < %.0f Hz · "não chia" se > %.0f Hz · entre: dúvida' % (baixo, alto))
ok = err = duv = 0
for k in B:
    v = pessoa[k]; diz = 'chia' if v < baixo else ('não' if v > alto else None)
    if diz is None: duv += 1
    elif (diz == 'chia') == (k[0] == 'CHIA'): ok += 1
    else: err += 1
print('PROVA (metade B, pessoas nunca vistas): acerta %d · ERRA %d · dúvida %d' % (ok, err, duv))
