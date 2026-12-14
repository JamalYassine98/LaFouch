# A PISTA DO "SH" (o julgar da voz, parte 4; dono 07/12: "é o exercício PERFEITO para a régua"). O Common Voice junta Paraguai, Argentina e Uruguai
# num rótulo só ("Rioplatense"). O porteño/uruguaio diz o "ll" e o "y" como "sh/zh" (ʃ/ʒ: "pollo" = "posho"); o paraguaio não (ʝ/ʎ).
# Um ouvido de FONEMAS (wav2vec2 xlsr-53 espeak, que escreve o som e não a palavra) conta, em cada fala, quantos ll/y da frase saíram
# como ʃ/ʒ. Retomável: guarda cada fala em <saida>.jsonl e pula as já feitas.
#   python3 sheismo.py [acervo=<escola>/acervo] [saida=<escola>/sheismo.jsonl] [controle por grupo=200]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, json, os, re, sys, random
csv.field_size_limit(10 ** 8)
AC = sys.argv[1] if len(sys.argv) > 1 else casa.pc_escola('acervo')
OUT = sys.argv[2] if len(sys.argv) > 2 else casa.pc_escola('sheismo.jsonl')
CTRL = int(sys.argv[3]) if len(sys.argv) > 3 else 200
torch_threads = 2


def esperados(s):   # quantos "ll" e "y + vogal" a frase tem (o "y" sozinho e o "y" do fim, como em "hoy", não contam)
    n = 0
    for w in re.findall(r"[a-záéíóúüñ]+", s.lower()):
        n += w.count('ll') + len(re.findall(r'y(?=[aeiouáéíóú])', w))
    return n


def grupo(sotaque):
    if 'Rioplatense' in sotaque or re.search('aragua|rgentin|ruguay|ordob', sotaque, re.I): return 'PILHA'
    if sotaque.startswith('España'): return 'ESP'
    if sotaque.startswith('México'): return 'MEX'
    return None


R = [r for r in csv.reader(open(os.path.join(AC, 'es.tsv'), encoding='utf-8'), delimiter='\t') if esperados(r[2]) >= 1]
fila = [r for r in R if grupo(r[7]) == 'PILHA']
random.seed(7)
for g in ('ESP', 'MEX'): fila += random.sample([r for r in R if grupo(r[7]) == g], CTRL)
feitos = set()
if os.path.exists(OUT): feitos = {json.loads(l)['path'] for l in open(OUT, encoding='utf-8') if l.strip()}
fila = [r for r in fila if r[1] not in feitos]
print('a fazer', len(fila), 'já feitas', len(feitos), flush=True)

import torch, librosa
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
torch.set_num_threads(torch_threads)
M = 'facebook/wav2vec2-xlsr-53-espeak-cv-ft'
proc = Wav2Vec2Processor.from_pretrained(M); mod = Wav2Vec2ForCTC.from_pretrained(M).eval()
o = open(OUT, 'a', encoding='utf-8')
for i, r in enumerate(fila):
    try:
        a, _ = librosa.load(os.path.join(AC, 'es', 'clips', r[1]), sr=16000)
        with torch.no_grad(): lg = mod(proc(a, sampling_rate=16000, return_tensors='pt').input_values).logits
        fon = proc.batch_decode(lg.argmax(-1))[0]
    except Exception as e: print('erro', r[1], e, flush=True); continue
    s = fon.replace(' ', '')
    sh = len(re.findall(r'(?<!t)[ʃʒ]', s))                # o "sh/zh" que não é o "ch" (tʃ)
    nao = len(re.findall(r'(?<![dt])[ʝjʎɟ]|dʒ', s))       # o "y/ll" de quem não é sheísta
    o.write(json.dumps({'path': r[1], 'cid': r[0], 'grupo': grupo(r[7]), 'sotaque': r[7], 'frase': r[2], 'esperados': esperados(r[2]),
                        'fon': fon, 'sh': sh, 'nao': nao}, ensure_ascii=False) + '\n'); o.flush()
    if i % 50 == 0: print(i, len(fila), flush=True)
print('PRONTO sheismo', flush=True)
