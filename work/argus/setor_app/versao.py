# ARGUS · setor App · a VERSÃO montada (D00, ESBOCO 29/11: o main v641 saiu com o app.js montado ANTES de subir o número —
# app.js 640 × sw.js/version.json 641 —, e a atualização do APK recusava o arquivo para sempre). Um número, quatro lugares:
# www/app.js (APP_BUILD/APP_NOME), www/sw.js (lafouch-vNNN), www/version.json (v/nome) e docs/novidades.json (build/nome),
# e o `node build.js --check` tem de dizer que o app.js está em dia. Qualquer diferença trava o selo.
import os, re, json, subprocess
def numeros(R):
    """{lugar: (número, nome)} lidos dos arquivos (None quando não achou)."""
    def ler(p): return open(os.path.join(R, p), encoding='utf-8').read()
    js = ler('www/app.js'); out = {}
    b = re.search(r'var APP_BUILD = (\d+);', js); n = re.search(r"var APP_NOME = '([^']*)';", js)
    out['www/app.js'] = (int(b.group(1)) if b else None, n.group(1) if n else None)
    s = re.search(r'lafouch-v(\d+)', ler('www/sw.js')); out['www/sw.js'] = (int(s.group(1)) if s else None, None)
    v = json.loads(ler('www/version.json')); out['www/version.json'] = (v.get('v'), v.get('nome'))
    d = json.loads(ler('docs/novidades.json')); out['docs/novidades.json'] = (d.get('build'), d.get('nome'))
    return out
def confere(R):
    """Lista do que está errado (vazia = os quatro batem e o build está em dia)."""
    N = numeros(R); erros = []
    nums = {k: v[0] for k, v in N.items()}; nomes = {k: v[1] for k, v in N.items() if v[1] is not None}
    if len(set(nums.values())) != 1: erros.append('número da versão diferente: ' + ' · '.join('%s %s' % (k, v) for k, v in nums.items()))
    if len(set(nomes.values())) > 1: erros.append('nome da versão diferente: ' + ' · '.join('%s %s' % (k, v) for k, v in nomes.items()))
    r = subprocess.run(['node', 'build.js', '--check'], cwd=R, capture_output=True, text=True, timeout=300)
    if r.returncode: erros.append('node build.js --check: ' + ((r.stderr or r.stdout).strip().splitlines() or ['falhou'])[-1])
    return erros
