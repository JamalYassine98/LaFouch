# A MEDIDA DO "ANTES" (dono 30/12 12:26: "sem limpeza ainda, só upgrades da escola, para poder ensinar a ela isso"): a prova da fala DE VERDADE (treina._a_fala), com o livro
# de HOJE, em conversas INVENTADAS. Só mede: nenhum livro muda, nenhuma ferramenta roda, nada é guardado. Uso (no PC):  python3 work/esbocos/escola-funciona/mede.py prova-ouvir.json
import sys, os, json, pathlib
try: import numpy  # noqa: F401
except ImportError:   # o python do sistema não tem o que a Stella usa: roda com o MESMO python do plantão dela
    import glob
    for c in glob.glob('/proc/[0-9]*/cmdline'):
        try: A = open(c, 'rb').read().split(b'\0')
        except OSError: continue
        if len(A) > 1 and any(x.endswith(b'plantao.py') for x in A[1:3]) and b'python' in A[0] and A[0].decode() != sys.executable: os.execv(A[0].decode(), [A[0].decode(), os.path.abspath(__file__), *sys.argv[1:]])
    raise
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(p for p in AQUI.parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa
sys.path[:0] = [casa.cerebro(), casa.memoria(), casa.central(), casa.escola()]
import treina
MATERIA = 'tempo-livre'
if __name__ == '__main__':
    Q = json.load(open(AQUI / sys.argv[1], encoding='utf-8')); arq = sorted(pathlib.Path(casa.escola('intelecto', 'base', MATERIA)).glob('*.json'))[-1]; a = json.load(open(arq, encoding='utf-8'))
    SAIDA = os.path.join(os.path.dirname(casa.pc_central()), 'Claude outputs', 'junto', 'medida-' + sys.argv[1].replace('.json', '.txt')); os.makedirs(os.path.dirname(SAIDA), exist_ok=True); open(SAIDA, 'w', encoding='utf-8').close()
    def diz(*t):
        print(*t, flush=True)
        with open(SAIDA, 'a', encoding='utf-8') as f: f.write(' '.join(map(str, t)) + '\n')
    r = treina.aula(MATERIA, log=lambda *x: None, dada={'aula': a, 'arquivo': arq.name, 'prova': Q}); ok = 0
    for q, l in zip(Q, (r or {}).get('linhas') or []):
        c = all(l['certo'].values()); ok += c; f = l.get('resposta') or {}
        diz('%s · %s · %s' % ('CERTO ' if c else 'ERRADO', (q.get('robo') or 'stella').upper(), q['pedido']))
        diz('   ele disse: ' + q['frase'].split('\n')[-1][6:]); diz('   corrigido: ' + ' · '.join('%s %s' % (k, 'ok' if v else 'NÃO (saiu: %s)' % (f.get(k) or 'vazio')) for k, v in l['certo'].items()))
        for i, t in enumerate(f.get('falas') or []): diz('   fala %d: %s' % (i + 1, ' '.join(str(t).split())[:420] or '(não falou: escolheu %s)' % f.get('escolha')))
        diz('')
    diz('===== certas: %d de %d (cada pergunta é feita %s vezes; só vale se TODAS derem certo)' % (ok, len(Q), len((((r or {}).get('linhas') or [{}])[0].get('resposta') or {}).get('falas') or [])))
