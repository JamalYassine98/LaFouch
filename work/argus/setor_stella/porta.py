"""SETOR STELLA do Argus (S.T.E.L.L.A, dono 05/12 07:39: "teste primeiro, não adianta ficarmos em achismos").
O Argus confere as peças da Stella NO PC DE VERDADE, pelo caminho de sempre do plantão (pedido na caixa → pasta montada do
commit → esta porta). Roda as provas da Stella, escritas antes do código, e devolve o que cada uma disse.
Pedido: {"setor": "stella", "modo": "rapida"}  ·  Sai: /tmp/argus/porta_stella.json {ok, provas: [{nome, saiu, saida}]}"""
import os, sys, json, glob, subprocess, platform
AQUI = os.path.dirname(os.path.abspath(__file__)); STELLA = os.path.join(os.path.dirname(AQUI), 'stella')
os.makedirs('/tmp/argus', exist_ok=True)
provas = []
for p in sorted(glob.glob(os.path.join(STELLA, 'prova_*.py'))):
    r = subprocess.run([sys.executable, p], capture_output=True, text=True, timeout=600)
    provas.append({'nome': os.path.basename(p), 'saiu': r.returncode, 'saida': (r.stdout + r.stderr)[-1500:]})
    print(os.path.basename(p), '→', (r.stdout.strip().splitlines() or ['(nada)'])[-1], flush=True)
res = {'ok': bool(provas) and all(x['saiu'] == 0 for x in provas), 'provas': provas,
       'maquina': platform.node(), 'python': sys.version.split()[0]}
json.dump(res, open('/tmp/argus/porta_stella.json', 'w'), ensure_ascii=False, indent=1)
print('STELLA:', 'PROVAS OK' if res['ok'] else 'FALHOU', flush=True)
sys.exit(0 if res['ok'] else 1)
