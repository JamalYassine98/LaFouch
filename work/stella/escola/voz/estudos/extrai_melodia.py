# A MELODIA NO LUGAR CERTO de cada fala do livro (Common Voice, baixa_cv22.py --entonacao), numa língua — para achar os bons professores
# e montar o gabarito (as DUAS aulas, dono 07/12 noite: "português e espanhol"). Retomável: <escola>/melodia_lugar_<língua>.jsonl.
#   python3 extrai_melodia.py <língua: pt|es> [falas=1200]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, sys, csv, json, random, collections
import librosa
import entonacao_escola as ee, entonacao_lugar as el
csv.field_size_limit(10 ** 8)
LG = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 1200
OUT = casa.pc_escola('melodia_lugar_%s.jsonl' % LG)
feitos = {json.loads(l)['id'] for l in open(OUT, encoding='utf-8')} if os.path.exists(OUT) else set()
R = [r for r in csv.reader(open(casa.pc_escola('entonacao/%s.tsv' % LG), encoding='utf-8'), delimiter='\t') if ee.tipo(r[2])]
random.seed(8); random.shuffle(R)
por = collections.defaultdict(lambda: collections.Counter())   # por pessoa: quantas de cada tipo (o par da mesma pessoa)
o = open(OUT, 'a', encoding='utf-8'); n = len(feitos)
for r in R:
    if n >= N: break
    k = ee.TIPOS.index(ee.tipo(r[2]))
    if por[r[0]][k] >= 6 or 'cv-' + r[1] in feitos: continue   # até 6 de cada tipo por pessoa (07/12: muitos exemplos)
    por[r[0]][k] += 1
    try:
        a, _ = librosa.load(os.path.join(casa.pc_escola('entonacao'), LG, 'clips', r[1]), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
        m = el.melodia_lugar(r[2], a, lingua=LG)
    except Exception as e: print('erro', r[1], e, flush=True); continue
    o.write(json.dumps({'id': 'cv-' + r[1], 'cid': r[0], 'tipo': k, 'frase': r[2], 'm': None if m is None else [round(float(z), 4) for z in m]}, ensure_ascii=False) + '\n')
    o.flush(); n += 1
    if n % 100 == 0: print(n, flush=True)
print('PRONTO melodia', LG, n, flush=True)
