import json, sys, subprocess
ramo = 'origin/pc/esboco/esboco-1212-004435-308'
arq = sys.argv[1]
ini, fim = int(sys.argv[2]), int(sys.argv[3])
txt = subprocess.run(['git', 'show', f'{ramo}:{arq}'], capture_output=True, text=True, check=True).stdout
L = txt.split('\n')
print('total', len(L))
for i, l in enumerate(L):
    if i < ini or i >= fim or not l.strip():
        continue
    d = json.loads(l)
    print(f"## {i} {d['situacao']} | {d['assunto']} | {d['categoria']}")
    print(' J: ' + ' / '.join(f'{k}:{x}' for k, x in enumerate(d['jeitos'][:8])))
    for k, r in enumerate(d['respostas']):
        print(f'  {k}. {r}')
