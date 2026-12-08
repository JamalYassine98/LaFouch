# ESCOLA DA VOZ · PRONÚNCIA POR PALAVRA (dono 07/12: "a régua está APRENDENDO e corrige naturalmente — não é díax, é días, como na
# escola"; nenhuma regra minha). Os LIVROS: as palavras recortadas das falas de nativos de espanhol (cada palavra de muitas pessoas).
# A IMPRESSÃO de cada palavra = a camada do meio do XLS-R (o MESMO ouvido do sotaque), média dos quadros da palavra; a hora da palavra
# vem do ouvido de sons (o mesmo alinhamento do "sh"). Nada de escolher "olhe o s": a impressão guarda tudo.
# CONTROLE às avessas: as mesmas palavras ditas por nativos de PORTUGUÊS (as que se escrevem igual: lado, frente, casa, nada…) — essas
# NÃO podem caber no jeito dos nativos de espanhol.
# Retomável: guarda cada palavra em <escola>/palavras.jsonl.   python3 palavras_nativos.py [por palavra=20]
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo (a escola: casa.pc_escola)
import csv, json, os, sys, random, re, collections
import numpy as np, librosa
import sheismo_exame as sx, entonacao as en, limpo_metal as lm
csv.field_size_limit(10 ** 8)
AC = casa.pc_escola('acervo')
OUVIDO = 'sons' if '--sons' in sys.argv else 'sotaque'   # --sons (07/12, o 1º exame: o ouvido do sotaque guarda a VOZ da pessoa): a camada
                                                          # do meio do OUVIDO DE SONS (treinado para dizer o som, não quem fala)
OUT = casa.pc_escola('palavras.jsonl') if OUVIDO == 'sotaque' else casa.pc_escola('palavras_sons.jsonl')
POR = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 20
ARGUS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'argus-prova', 'frases.json'), encoding='utf-8'))
ALVO_ES = sorted({w for f in ARGUS.values() for w in sx.palavras(f)} - {'argus'})
ALVO_PT = ['lado', 'frente', 'casa', 'nada', 'todos', 'mesa', 'vida', 'mundo', 'dias', 'sem', 'mais', 'cada']   # escritas como em espanhol


def impressoes(frase, a, ouvido=None):
    """{palavra: impressão} — cada palavra da frase pela hora que o ouvido de sons deu a ela"""
    ws = sx.palavras(frase); E = sx.esperados(frase); H = en.horas(a); par = dict(sx.alinha(E, [s for s, _ in H]))
    lim, i = [], 0
    for w in ws: n = len(sx.sons(w)); lim.append((w, i, i + n)); i += n
    ini = []
    for w, a0, a1 in lim:
        js = [par[k] for k in range(a0, a1) if k in par]; ini.append((w, H[min(js)][1] if js else None, H[max(js)][1] if js else None))
    import torch
    if (ouvido or OUVIDO) == 'sons':   # o mesmo modelo do ouvido de sons (en.horas já o carregou)
        with torch.no_grad(): h = en._M['m'](en._M['p'](a, sampling_rate=16000, return_tensors='pt').input_values, output_hidden_states=True).hidden_states[12][0].numpy()
    else:
        if 'fe' not in lm._M: lm.ouve(a[:1600])   # carrega o ouvido do sotaque
        with torch.no_grad(): h = lm._M['md'](lm._M['fe'](a, sampling_rate=16000, return_tensors='pt').input_values).hidden_states[8][0].numpy()
    passo = len(a) / 16000 / len(h); out = {}
    for k, (w, t0, t1) in enumerate(ini):
        if t0 is None: continue
        prox = next((x[1] for x in ini[k + 1:] if x[1] is not None), t1 + 0.12)
        q = h[int(t0 / passo):max(int(prox / passo), int(t0 / passo) + 2)]
        if len(q): out.setdefault(w, q.mean(0))
    return out


if __name__ == '__main__':
    feitos = collections.Counter(); vistos = set()
    if os.path.exists(OUT):
        for l in open(OUT, encoding='utf-8'):
            x = json.loads(l); feitos[(x['lg'], x['w'])] += 1; vistos.add(x['path'])
    o = open(OUT, 'a', encoding='utf-8'); random.seed(31)
    for lg, alvo in (('es', ALVO_ES), ('pt', ALVO_PT)):
        R = [r for r in csv.reader(open(os.path.join(AC, lg + '.tsv'), encoding='utf-8'), delimiter='\t') if 3 <= len(r[2].split()) <= 14]
        random.shuffle(R); usados = collections.defaultdict(set)
        for r in R:
            if all(feitos[(lg, w)] >= POR for w in alvo): break
            if r[1] in vistos: continue
            quer = [w for w in set(sx.palavras(r[2])) if w in alvo and feitos[(lg, w)] < POR and r[0] not in usados[w]]
            if not quer: continue
            try:
                a, _ = librosa.load(os.path.join(AC, lg, 'clips', r[1]), sr=16000); a, _ = librosa.effects.trim(a, top_db=35)
                imp = impressoes(r[2], a)
            except Exception as e: print('erro', r[1], e, flush=True); continue
            for w in quer:
                if w in imp:
                    o.write(json.dumps({'lg': lg, 'w': w, 'cid': r[0], 'path': r[1], 'v': [round(float(x), 4) for x in imp[w]]}) + '\n')
                    feitos[(lg, w)] += 1; usados[w].add(r[0])
            o.flush()
        falta = [w for w in alvo if feitos[(lg, w)] < POR]
        print(lg, 'pronto · palavras com menos de %d pessoas: %s' % (POR, ', '.join('%s %d' % (w, feitos[(lg, w)]) for w in falta) or 'nenhuma'), flush=True)
    print('PRONTO palavras', flush=True)
