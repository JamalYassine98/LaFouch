# O ACERVO DE NATIVOS do Common Voice 22 (CC0) para o Intelecto da Stella (projeto voz, trava T1 — dono 07/12): o v17 tinha só 25
# portugueses; o v22 tem ~73. Baixa os pacotes de áudio do português e guarda só as falas com o sotaque marcado (até 20 por pessoa),
# no mesmo formato do acervo de antes (pt.tsv: client_id, path, sentence, up, down, age, gender, accent, variant).
#   python3 baixa_cv22.py [saida=<escola>/acervo] [língua=pt] [--entonacao]   (es = o espanhol: Paraguai × rio da Prata × Espanha)
#   --entonacao (escola da voz, dono 07/12: "baixar tudo que precisa, é o material escolar da Stella"): em vez do sotaque marcado, as
#   PERGUNTAS e EXCLAMAÇÕES de todo mundo (até 10 por pessoa) + até 5 afirmações das MESMAS pessoas (o par da mesma voz).
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, os, re, sys, tarfile, subprocess, collections
csv.field_size_limit(10 ** 8)
OUT = sys.argv[1] if len(sys.argv) > 1 else casa.pc_escola('acervo')
LG = sys.argv[2] if len(sys.argv) > 2 else 'pt'
B = 'https://huggingface.co/datasets/fsicoli/common_voice_22_0/resolve/main/'
T = os.path.join(os.path.dirname(OUT), 'meta'); os.makedirs(T, exist_ok=True); os.makedirs(os.path.join(OUT, LG, 'clips'), exist_ok=True)
POR_PESSOA = 20
ENT = '--entonacao' in sys.argv
quer, conta, afirma = {}, collections.Counter(), collections.Counter()
for parte in ('validated', 'other'):
    f = os.path.join(T, LG + '-' + parte + '.tsv')
    if not os.path.exists(f): subprocess.run(['curl', '-sL', '--retry', '3', '-o', f, B + 'transcript/%s/%s.tsv' % (LG, parte)], check=True)
    for x in csv.DictReader(open(f, encoding='utf-8'), delimiter='\t'):
        if x['path'] in quer: continue
        if ENT:
            s = (x.get('sentence') or '').strip()
            if s[-1:] in '?!' and conta[x['client_id']] < 10: conta[x['client_id']] += 1; quer[x['path']] = x
            continue
        if not ((x.get('accents') or '').strip() or (x.get('variant') or '').strip()): continue
        if conta[x['client_id']] >= POR_PESSOA: continue
        conta[x['client_id']] += 1; quer[x['path']] = x
if ENT:   # as afirmações das mesmas pessoas (a mesma voz, só a melodia muda)
    for parte in ('validated',):
        for x in csv.DictReader(open(os.path.join(T, LG + '-' + parte + '.tsv'), encoding='utf-8'), delimiter='\t'):
            c = x['client_id']; s = (x.get('sentence') or '').strip()
            if c in conta and s.endswith('.') and afirma[c] < 5 and x['path'] not in quer: afirma[c] += 1; quer[x['path']] = x
print('falas com sotaque marcado:', len(quer), 'de', len(conta), 'pessoas', flush=True)
meta = open(os.path.join(OUT, LG + '.tsv'), 'w', encoding='utf-8'); n = 0
for parte in ('train', 'dev', 'test', 'other'):
    lista = subprocess.check_output(['curl', '-s', 'https://huggingface.co/api/datasets/fsicoli/common_voice_22_0/tree/main/audio/%s/' % LG + parte]).decode()
    for nome in re.findall(r'"path":"([^"]+\.tar)"', lista):
        tmp = os.path.join(T, 'pacote.tar')
        subprocess.run(['curl', '-sL', '--retry', '3', '-o', tmp, B + nome], check=True)
        with tarfile.open(tmp) as tf:
            for m in tf:
                b = os.path.basename(m.name)
                if not m.isfile() or b not in quer: continue
                open(os.path.join(OUT, LG, 'clips', b), 'wb').write(tf.extractfile(m).read())
                x = quer.pop(b)
                meta.write('\t'.join(str(x.get(k) or '').replace('\t', ' ').replace('\n', ' ') for k in
                                     ('client_id', 'path', 'sentence', 'up_votes', 'down_votes', 'age', 'gender', 'accents', 'variant')) + '\n'); n += 1
        meta.flush(); os.remove(tmp); print(nome, 'guardadas até agora', n, flush=True)
print('PRONTO', n, 'falas', flush=True)
