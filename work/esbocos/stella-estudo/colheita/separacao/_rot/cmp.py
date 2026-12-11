import json, os
B = os.path.dirname(os.path.abspath(__file__)); S = os.path.dirname(B)
def ld(p):
    p = os.path.join(S, '_fonte', p)
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else None
for o in ['argus', 'lulinet', 'laulinet', 'titan', 'semp']:
    for n in ['-2', '-3']:
        pt = ld(o + '-pt' + n + '.jsonl'); es = ld(o + '-es' + n + '.jsonl')
        if pt is None:
            print(o, n, 'sem pt', len(es)); continue
        same = sum(1 for a, b in zip(pt, es) if a['assunto'] == b['assunto'])
        print(o, n, len(pt), len(es), 'igual na linha:', same, 'em comum:', len(set(d['assunto'] for d in pt) & set(d['assunto'] for d in es)))
