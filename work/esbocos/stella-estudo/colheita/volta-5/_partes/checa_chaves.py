import subprocess, json
def g(ref, path):
    return subprocess.run(['git', 'show', ref + ':' + path], capture_output=True, text=True).stdout
ex = {l.split('\t')[0] for l in g('origin/pc/esboco/esboco-1211-170617', 'work/esbocos/stella-estudo/colheita/separacao/chaves.txt').splitlines()}
v4 = {json.loads(l)['situacao'] for l in g('origin/pc/esboco/esboco-1211-222704-333', 'work/esbocos/stella-estudo/colheita/volta-4/semp-trabalho-pt.jsonl').splitlines()}
ks = [l.split('|')[1] for l in open('work/esbocos/stella-estudo/colheita/volta-5/_partes/chaves-novas.txt')]
print(len(ks), len(set(ks)), len(ex), len(v4), [k for k in ks if k in ex or k in v4])
