# ENTONAÇÃO · OS BONS PROFESSORES DO PRÓPRIO LIVRO (dono 07/12 noite: "reutilizar o próprio material"; o ouvido do dono confirmou a
# escolha para a PERGUNTA: "as que eu desconfiei, acertou"). Agora também para a EXCLAMAÇÃO (o ponto fraco da prova difícil).
# Para cada pessoa do Common Voice que leu o tipo (? ou !) E afirmações: o contraste DELA (o tipo − a própria afirmação), medido pela
# régua do PROFESSOR (o contraste das aulas da cartilha). Nota 1 = tão claro quanto o professor. Os melhores entram no gabarito
# (fonte "bom professor do livro", com a nota) — o gabarito é dado e se ajusta; o dono pode tirar quem quiser.
#   python3 bons_professores.py [quantos por tipo=8] [--grava]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import os, sys, json, csv, re, collections
import numpy as np
csv.field_size_limit(10 ** 8)
AQUI = os.path.dirname(os.path.abspath(__file__)); GAB = os.path.join(AQUI, '..', 'gabarito_entonacao.json')
LETRAS = r'[a-záàâãéêíóôõúüçñ]+'   # as letras das duas línguas
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8
LG = 'pt' if '--pt' in sys.argv else 'es'   # as DUAS aulas (dono 07/12): o português com o professor DELE (os pares do Tatoeba)
QW = {'es': r'^(qu[eé]|c[oó]mo|d[oó]nde|cu[aá]nd|cu[aá]l|qui[eé]n|por qu[eé]|cu[aá]nt|ad[oó]nde)\b',
      'pt': r'^(o que|que|como|onde|quando|qual|quais|quem|por que|porque|quanto|quantos|quantas|cadê|aonde)\b'}[LG]
# o espanhol: o arquivo antigo (com as aulas da cartilha, cv False) + o LIVRO INTEIRO (extrai_melodia.py es → melodia_lugar_es.jsonl)
ARQS = [casa.pc_escola('melodia_lugar.jsonl'), casa.pc_escola('melodia_lugar_es.jsonl')] if LG == 'es' else [casa.pc_escola('melodia_lugar_pt.jsonl')]
D, vistos = [], set()
for arq in ARQS:
    if not os.path.exists(arq): continue
    for l in open(arq, encoding='utf-8'):
        x = json.loads(l); x.setdefault('cv', x['id'].startswith('cv-'))
        if x['id'] not in vistos: vistos.add(x['id']); D.append(x)
T = {r[1]: r[2] for r in csv.reader(open(casa.pc_escola('entonacao/%s.tsv' % LG), encoding='utf-8'), delimiter='\t')}
MEL = lambda m: np.array(m[:20])   # a melodia da sílaba forte ao fim (o lugar certo) — a mesma que o dono validou na pergunta
prof = collections.defaultdict(list)
if LG == 'es':
    for x in D:
        if not x['cv'] and x['m'] is not None and 'Hace calor' in x['id']: prof[x['tipo']].append(MEL(x['m']))   # o trio do professor
else:   # o professor do português: a MESMA frase dita de 2–3 jeitos pela mesma pessoa (a cartilha 2, Tatoeba), na melodia do lugar certo
    import librosa, entonacao_lugar as el, cartilha_escola_base as cb
    TT = {'afirmação': 0, 'pergunta': 1, 'exclamação': 2}
    for x in json.load(open(os.path.join(cb.CART, 'cartilha.json'), encoding='utf-8')):
        if x.get('lingua') != 'pt' or x['n'] < 29: continue
        a, _ = librosa.load(os.path.join(cb.CART, x['arquivo']), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
        m = el.melodia_lugar(x['frase'], a, lingua='pt')
        if m is not None: prof[TT[x['tipo']]].append(MEL([float(z) for z in m]))
P = collections.defaultdict(lambda: collections.defaultdict(list))
for x in D:
    if not x['cv'] or x['m'] is None: continue
    p = x['id'][3:]; fr = T.get(p, '')
    if x['tipo'] == 1 and re.search(QW, fr.strip().lstrip('¿ ').lower()): continue   # só a pergunta de sim/não (a com palavra pode descer)
    P[x['cid']][x['tipo']].append((p, MEL(x['m'])))
g = json.load(open(GAB, encoding='utf-8')); ja = {it['audio'] for it in g['itens']}; novos = []
NOTAS = {}   # tipo → {pessoa: nota} — para quem estuda o livro inteiro (estudo_livro.py) usar a MESMO Intelecto do professor
for tipo, nome in ((1, 'pergunta'), (2, 'exclama')):
    # o Intelecto do professor: na pergunta, a das 4 aulas (exercicio_entonacao.py, a que o dono validou); na exclamação, o "Hace calor"
    R = np.load(casa.pc_escola('regra_pergunta.npy')) if tipo == 1 and LG == 'es' else np.mean(prof[tipo], 0) - np.mean(prof[0], 0)
    nota = {c: float((np.mean([m for _, m in v[tipo]], 0) - np.mean([m for _, m in v[0]], 0)) @ R / (R @ R)) for c, v in P.items() if v[tipo] and v[0]}
    NOTAS[tipo] = nota
    o = sorted(nota, key=nota.get, reverse=True)
    print('%s: %d pessoas · ≥ 0,5: %d · ≤ 0 (leram chapado): %d · os melhores: %s' % (nome, len(nota), sum(v >= .5 for v in nota.values()),
          sum(v <= 0 for v in nota.values()), ' '.join('%.2f' % nota[c] for c in o[:N])))
    for c in o[:N]:
        if nota[c] < 0.5: break
        (pt, _), (pa, _) = P[c][tipo][0], P[c][0][0]
        for audio, tp in ((pt, nome), (pa, 'afirma')):
            if ('cv:' if LG == 'es' else 'cvpt:') + audio in ja: continue
            frase = T[audio]; palavras = ' '.join(re.findall(LETRAS, frase.lower()))   # 10/12: sem ã õ ç ê â à, "você" virava "voc" e "não" "n o" — o pedaço ficava sem medida
            novos.append({'fonte': 'bom professor do livro', 'lingua': LG, 'nota': 'nota %.2f (o Intelecto do professor; %s)' % (nota[c], 'o ' + nome + ' dela' if tp != 'afirma' else 'a afirmação dela'),
                          'audio': ('cv:' if LG == 'es' else 'cvpt:') + audio, 'frase': frase, 'pedacos': [[palavras, tp]]})
print('novos no gabarito: %d' % len(novos))
if '--grava' in sys.argv:
    g['itens'] += novos; json.dump(g, open(GAB, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('gravado em', GAB)
