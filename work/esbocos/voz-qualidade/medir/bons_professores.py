# ENTONAÇÃO · OS BONS PROFESSORES DO PRÓPRIO LIVRO (dono 07/12 noite: "reutilizar o próprio material"; o ouvido do dono confirmou a
# escolha para a PERGUNTA: "as que eu desconfiei, acertou"). Agora também para a EXCLAMAÇÃO (o ponto fraco da prova difícil).
# Para cada pessoa do Common Voice que leu o tipo (? ou !) E afirmações: o contraste DELA (o tipo − a própria afirmação), medido pela
# régua do PROFESSOR (o contraste das aulas da cartilha). Nota 1 = tão claro quanto o professor. Os melhores entram no gabarito
# (fonte "bom professor do livro", com a nota) — o gabarito é dado e se ajusta; o dono pode tirar quem quiser.
#   python3 bons_professores.py [quantos por tipo=8] [--grava]
import os, sys, json, csv, re, collections
import numpy as np
csv.field_size_limit(10 ** 8)
AQUI = os.path.dirname(os.path.abspath(__file__)); GAB = os.path.join(AQUI, '..', 'gabarito_entonacao.json')
N = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8
QW = r'^(qu[eé]|c[oó]mo|d[oó]nde|cu[aá]nd|cu[aá]l|qui[eé]n|por qu[eé]|cu[aá]nt|ad[oó]nde)\b'
D = [json.loads(l) for l in open('/tmp/cv22/melodia_lugar.jsonl', encoding='utf-8')]
T = {r[1]: r[2] for r in csv.reader(open('/tmp/cv22/entonacao/es.tsv', encoding='utf-8'), delimiter='\t')}
MEL = lambda m: np.array(m[:20])   # a melodia da sílaba forte ao fim (o lugar certo) — a mesma que o dono validou na pergunta
prof = collections.defaultdict(list)
for x in D:
    if not x['cv'] and x['m'] is not None and 'Hace calor' in x['id']: prof[x['tipo']].append(MEL(x['m']))   # o trio do professor
P = collections.defaultdict(lambda: collections.defaultdict(list))
for x in D:
    if not x['cv'] or x['m'] is None: continue
    p = x['id'][3:]; fr = T.get(p, '')
    if x['tipo'] == 1 and re.search(QW, fr.strip().lstrip('¿ ').lower()): continue   # só a pergunta de sim/não (a com palavra pode descer)
    P[x['cid']][x['tipo']].append((p, MEL(x['m'])))
g = json.load(open(GAB, encoding='utf-8')); ja = {it['audio'] for it in g['itens']}; novos = []
for tipo, nome in ((1, 'pergunta'), (2, 'exclama')):
    # a régua do professor: na pergunta, a das 4 aulas (exercicio_entonacao.py, a que o dono validou); na exclamação, o "Hace calor"
    R = np.load('/tmp/cv22/regra_pergunta.npy') if tipo == 1 else np.mean(prof[tipo], 0) - np.mean(prof[0], 0)
    nota = {c: float((np.mean([m for _, m in v[tipo]], 0) - np.mean([m for _, m in v[0]], 0)) @ R / (R @ R)) for c, v in P.items() if v[tipo] and v[0]}
    o = sorted(nota, key=nota.get, reverse=True)
    print('%s: %d pessoas · ≥ 0,5: %d · ≤ 0 (leram chapado): %d · os melhores: %s' % (nome, len(nota), sum(v >= .5 for v in nota.values()),
          sum(v <= 0 for v in nota.values()), ' '.join('%.2f' % nota[c] for c in o[:N])))
    for c in o[:N]:
        if nota[c] < 0.5: break
        (pt, _), (pa, _) = P[c][tipo][0], P[c][0][0]
        for audio, tp in ((pt, nome), (pa, 'afirma')):
            if 'cv:' + audio in ja: continue
            frase = T[audio]; palavras = ' '.join(re.findall(r'[a-záéíóúüñ]+', frase.lower()))
            novos.append({'fonte': 'bom professor do livro', 'nota': 'nota %.2f (a régua do professor; %s)' % (nota[c], 'o ' + nome + ' dela' if tp != 'afirma' else 'a afirmação dela'),
                          'audio': 'cv:' + audio, 'frase': frase, 'pedacos': [[palavras, tp]]})
print('novos no gabarito: %d' % len(novos))
if '--grava' in sys.argv:
    g['itens'] += novos; json.dump(g, open(GAB, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('gravado em', GAB)
