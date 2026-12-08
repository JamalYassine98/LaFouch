# o mudanca.patch INTEIRO sobre a base (0047d68df): a cópia de trabalho (base + escritorio-b + esta parte) × a base pura, só src/,
# www/index.html e www/style.css (o que o esboço muda; o resto do www/ é o que o build.js gera). Monta com esboco._monta.
#   python3 work/esbocos/reuniao-nova/gera_patch.py <base pura> <trabalho>  → work/esbocos/reuniao-nova/mudanca.patch
import sys, os, difflib
A, B = sys.argv[1], sys.argv[2]
D = os.path.dirname(os.path.abspath(__file__))
def arquivos(r):
    out = set()
    for raiz, _, fs in os.walk(os.path.join(r, 'src')):
        for f in fs: out.add(os.path.relpath(os.path.join(raiz, f), r))
    return out | {'www/index.html', 'www/style.css'}
def le(p): return open(p, encoding='utf-8').read().splitlines(True) if os.path.exists(p) else []
saida = []
for rel in sorted(arquivos(A) | arquivos(B)):
    a, b = le(os.path.join(A, rel)), le(os.path.join(B, rel))
    if a == b: continue
    d = list(difflib.unified_diff(a, b, 'a/' + rel if a else '/dev/null', 'b/' + rel if b else '/dev/null', n=3))
    saida.append('diff --git a/%s b/%s\n' % (rel, rel))
    if not a: saida.append('new file mode 100644\n')
    if not b: saida.append('deleted file mode 100644\n')
    for l in d: saida.append(l if l.endswith('\n') else l + '\n\\ No newline at end of file\n')
open(os.path.join(D, 'mudanca.patch'), 'w', encoding='utf-8').write(''.join(saida))
print(len(saida), 'linhas ·', sum(1 for l in saida if l.startswith('diff --git')), 'arquivos')
