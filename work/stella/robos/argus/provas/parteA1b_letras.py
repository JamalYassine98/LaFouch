# ARGUS NOVO · prova das LETRAS e do FFMPEG do mundo fixo (03/12). No PC do dono o navegador desenhava as telas com uma letra de
# máquina de escrever (o PC não tem a Inter da nuvem) e o comparador acusou 2.935 "diferenças" que não existiam; o ffmpeg também
# faltava. Agora as letras viajam com o Argus (motor/letras/) e o navegador SEMPRE abre com elas (kit/sim.py): esta prova garante
# que nenhuma letra da máquina entra, que cada nome de letra do app cai na mesma letra da nuvem dos retratos e que há ffmpeg.
import os, sys, subprocess
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
sys.path.insert(0, os.path.join(os.path.dirname(A), 'kit'))
import sim, mundo
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
ARQ = os.path.join(sim.LETRAS_DIR, 'arquivos')
def fc(conf, *a): return subprocess.run(['fc-' + a[0]] + list(a[1:]), capture_output=True, text=True, env=dict(os.environ, FONTCONFIG_FILE=conf)).stdout
for nome, quer in (('pc', {'sans-serif': 'Inter-Regular.otf', 'system-ui': 'Inter-Regular.otf', 'Segoe UI': 'Inter-Regular.otf', 'Inter': 'Inter-Regular.otf',
                           'Georgia': 'Gelasio[wght].ttf', 'serif': 'DejaVuSerif.ttf', 'Arial': 'LiberationSans-Regular.ttf', 'monospace': 'DejaVuSansMono.ttf',
                           'Times New Roman': 'LiberationSerif-Regular.ttf', 'emoji': 'NotoColorEmoji.ttf'}),
                   ('android', {'sans-serif': 'Roboto[wdth,wght].ttf', 'system-ui': 'Roboto[wdth,wght].ttf', 'Inter': 'Roboto[wdth,wght].ttf', 'serif': 'LiberationSerif-Regular.ttf'})):
    conf = sim.letras_conf(nome)
    arqs = [l.split(':')[0] for l in fc(conf, 'list', ':', 'file').splitlines() if l.strip()]
    ok('%s · o navegador só enxerga as letras do Argus' % nome, arqs and all(os.path.dirname(x) == ARQ for x in arqs), '%d arquivos' % len(arqs))
    for fam, arq in quer.items():
        got = os.path.basename(fc(conf, 'match', '-f', '%{file}', fam).strip())
        ok('%s · "%s" cai em %s' % (nome, fam, arq), got == arq, got)
h = fc(sim.letras_conf('pc'), 'match', '-v', 'sans-serif')
ok('pc · desenho igual ao da nuvem (antialias, hintstyle 0, rgba 5, lcdfilter 0)', all(x in h for x in ('antialias: True', 'hintstyle: 0', 'rgba: 5', 'lcdfilter: 0')))
import ffmpeg; f = ffmpeg.ffmpeg(); r = subprocess.run([f, '-version'], capture_output=True, text=True)
ok('há ffmpeg (o do sistema ou o do imageio-ffmpeg)', r.returncode == 0, f)
print('%d/%d' % (sum(1 for x in R if x[1]), len(R))); sys.exit(0 if all(x[1] for x in R) else 1)
