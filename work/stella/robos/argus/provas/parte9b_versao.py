import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# ARGUS · prova da trava da VERSÃO montada (D00, ESBOCO 29/11). Numa cópia do projeto em /tmp: montada certa = ok;
# número subido sem montar (o erro do v641) = visto; nome diferente = visto. O main de verdade só é lido.
import os, sys, shutil, subprocess, tempfile, re, json
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = casa.raiz(); sys.path.insert(0, os.path.join(A, 'setor_app'))
import versao
RS = []
def ok(nome, cond): RS.append(bool(cond)); print(('ok    ' if cond else 'FALHA ') + nome)
d = tempfile.mkdtemp(prefix='argus-versao-')
try:
    for x in ('build.js', 'src', 'www', 'lib', 'package.json'):
        s = os.path.join(R, x)
        if os.path.isdir(s): shutil.copytree(s, os.path.join(d, x))
        elif os.path.exists(s): shutil.copy(s, os.path.join(d, x))
    os.makedirs(os.path.join(d, 'docs')); shutil.copy(os.path.join(R, 'docs', 'novidades.json'), os.path.join(d, 'docs'))
    subprocess.run(['node', 'build.js'], cwd=d, capture_output=True, check=True)
    ok('montado pelo build: os 4 batem e o build está em dia', versao.confere(d) == [])
    sw = os.path.join(d, 'www', 'sw.js'); t = open(sw).read(); n = int(re.search(r'lafouch-v(\d+)', t).group(1))
    open(sw, 'w').write(t.replace('lafouch-v%d' % n, 'lafouch-v%d' % (n + 1)))
    nv = os.path.join(d, 'docs', 'novidades.json'); j = json.load(open(nv)); j['build'] = n + 1; json.dump(j, open(nv, 'w'))
    e = versao.confere(d)
    ok('número subido sem montar de novo (o erro do v641) = visto', any('número' in x for x in e) and any('build.js --check' in x for x in e))
    subprocess.run(['node', 'build.js'], cwd=d, capture_output=True, check=True)
    ok('montado de novo depois de subir = ok', versao.confere(d) == [])
    j['nome'] = j['nome'] + '-x'; json.dump(j, open(nv, 'w'))
    ok('nome da versão diferente = visto', any('nome' in x for x in versao.confere(d)))
finally: shutil.rmtree(d)
ok('no main de hoje (v641) o erro é visto', bool(versao.confere(R)) if open(os.path.join(R, 'www', 'sw.js')).read().count('lafouch-v641') else True)
print('%d de %d' % (sum(RS), len(RS))); sys.exit(0 if all(RS) else 1)
