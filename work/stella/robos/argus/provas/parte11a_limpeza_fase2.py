# ARGUS · prova da Parte 11a (dono 30/11 09:32): a FASE 2 da limpeza — o que o commit APAGA
# Num repositório de mentira (com "GitHub" de mentira):
#  1 mudar uma função de arquivo NÃO é apagar · 2 apagar código que RODOU no passeio = FALHA · 3 apagar sem cobertura do publicado = FALHA
#  4 corte fora da lista do dono = FALHA · 5 corte aprovado mas SEM backup = FALHA · 6 backup que não monta = FALHA
#  7 aprovado + backup que monta = passa · 8 corte que mexe nos Retratos no mesmo commit = FALHA · 9 número de testes que cai = FALHA
#  10 seletor de CSS apagado fora da lista = FALHA · 11 a cobertura é do relógio de verdade
import os, sys, json, subprocess, tempfile, shutil
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(A, 'motor'))
import limpeza
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
T = tempfile.mkdtemp(); ORIG = os.path.join(T, 'origem.git'); REP = os.path.join(T, 'rep')
def g(*a, c=REP): return subprocess.run(['git', '-C', c] + list(a), capture_output=True, text=True, check=True).stdout.strip()
subprocess.run(['git', 'init', '-q', '--bare', ORIG], check=True); subprocess.run(['git', 'init', '-q', '-b', 'main', REP], check=True)
g('config', 'user.email', 'a@a'); g('config', 'user.name', 'argus'); g('remote', 'add', 'origin', ORIG)
def escreve(f, t):
    p = os.path.join(REP, f); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(t)
BUILD = "const fs=require('fs');fs.mkdirSync('www',{recursive:true});fs.writeFileSync('www/app.js',fs.readdirSync('src').map(f=>fs.readFileSync('src/'+f,'utf8')).join('\\n'))"
escreve('build.js', BUILD); escreve('src/a.js', 'function usa(){return 1}\nfunction velha(){return 2}\n'); escreve('www/style.css', '.ok{color:red}.sobra{color:blue}\n')
g('add', '-A'); g('commit', '-qm', 'publicado'); g('push', '-q', 'origin', 'main'); PUB = g('rev-parse', 'HEAD')
LISTA = os.path.join(T, 'lista.md'); COB = os.path.join(T, 'cob.json'); BASE = os.path.join(T, 'base.json'); json.dump({}, open(BASE, 'w'))
open(LISTA, 'w').write('- 30/11 · algo\n')
def corte(texto_a, css=None, retrato=False, msg='corte'):
    escreve('src/a.js', texto_a)
    if css is not None: escreve('www/style.css', css)
    if retrato: escreve('work/stella/robos/argus/retratos/app/x.json', '{}')
    g('add', '-A'); g('commit', '-qm', msg)
def roda(**k): return limpeza.confere_fase2('app', repo=REP, de='origin/main', lista=LISTA, cob=COB, base=BASE, aperta=False, **k)[0]
def volta(): g('reset', '-q', '--hard', PUB)
# 1 mudar de arquivo
escreve('src/b.js', 'function velha(){return 2}\n'); corte('function usa(){return 1}\n'); F = roda(); ok('mudar a função de arquivo não é apagar', not F, str(F)); volta(); os.path.exists(os.path.join(REP, 'src/b.js')) and os.remove(os.path.join(REP, 'src/b.js'))
# 3 sem cobertura
corte('function usa(){return 1}\n'); F = roda(); ok('apagar sem cobertura do publicado = FALHA', any('não há cobertura' in x for x in F), F[0] if F else '')
# 2 apagar o que roda
limpeza.guarda_cobertura(['usa', 'velha'], PUB, cob=COB); F = roda(); ok('apagar código que RODA = FALHA', any('RODA: velha' in x for x in F))
limpeza.guarda_cobertura(['usa'], PUB, cob=COB)
# 4 fora da lista
F = roda(); ok('corte fora da lista do dono = FALHA', any('fora da lista' in x and 'velha' in x for x in F))
# 5 aprovado sem backup
open(LISTA, 'a').write('- 30/11/2026 · DONO: SAI `velha` (src/a.js; foto: nunca roda)\n'); F = roda()
ok('aprovado mas sem backup = FALHA', any('backup' in x for x in F) and not any('fora da lista' in x for x in F), '; '.join(F))
# 6 backup que não monta
g('branch', 'backup-2026-11-30-antes-quebrado', PUB); g('checkout', '-q', 'backup-2026-11-30-antes-quebrado'); escreve('build.js', 'process.exit(1)'); g('add', '-A'); g('commit', '-qm', 'quebra')
g('push', '-q', 'origin', 'backup-2026-11-30-antes-quebrado'); g('checkout', '-q', 'main'); F = roda(); ok('backup que não monta = FALHA', any('não monta' in x for x in F), '; '.join(F))
g('push', '-q', 'origin', '--delete', 'backup-2026-11-30-antes-quebrado'); g('branch', '-D', 'backup-2026-11-30-antes-quebrado'); subprocess.run(['git', '-C', REP, 'branch', '-rd', 'origin/backup-2026-11-30-antes-quebrado'], capture_output=True)
# 7 aprovado + backup bom
g('push', '-q', 'origin', '%s:refs/heads/backup-2026-11-30-antes-velha' % PUB); F = roda(); ok('aprovado + backup que monta = passa', not F, '; '.join(F))
# 7b o dono disse SAI de uma coisa que RODAVA (o tema claro, 06/12 09:12): o "sai" dele vale — passa; sem o "sai", rodar = FALHA
limpeza.guarda_cobertura(['usa', 'velha'], PUB, cob=COB); F = roda(); ok('o dono disse SAI e a função rodava = passa (o sai dele vale)', not F, '; '.join(F))
limpeza.guarda_cobertura(['usa'], PUB, cob=COB)
# 7c a EXCEÇÃO do dono para a limpeza "nada pode piorar": só na versão escrita na linha
open(LISTA, 'a').write('- 06/12/2026 · DONO: a limpeza grande fica depois — EXCEÇÃO só para a limpeza no selo da v655\n')
ok('exceção do dono: vale para a v655 escrita na linha', bool(limpeza.excecao_do_dono(655, lista=LISTA)))
ok('exceção do dono: NÃO vale para a v656 nem para a v65', limpeza.excecao_do_dono(656, lista=LISTA) is None and limpeza.excecao_do_dono(65, lista=LISTA) is None)
# 8 retratos no mesmo commit
volta(); corte('function usa(){return 1}\n', retrato=True); F = roda(); ok('corte que mexe nos Retratos no mesmo commit = FALHA', any('Retratos' in x for x in F))
# 9 testes que caem
volta(); json.dump({'testes': {'run': 395, 'provas': 10 ** 6}}, open(BASE, 'w')); F = roda(testes=393)
ok('número de testes que cai = FALHA', any('tests/run.py 395 → 393' in x for x in F) and any('provas do Argus' in x for x in F)); json.dump({}, open(BASE, 'w'))
# 10 seletor
volta(); corte('function usa(){return 1}\nfunction velha(){return 2}\n', css='.ok{color:red}\n'); F = roda(); ok('seletor apagado fora da lista = FALHA', any('.sobra' in x for x in F), '; '.join(F))
# 12 RAMO ATRÁS DO PUBLICADO (06/12 16:40, v655: a stellaMesa "sumiu" porque o ramo era de 301 commits antes): o publicado ganhou um
#    arquivo que o ramo não tem — não é corte; a limpeza para e manda trazer o main, SEM pedir "DONO: SAI"
volta(); g('checkout', '-q', '-b', 'ramo-velho'); g('checkout', '-q', 'main'); escreve('functions/vivo.js', 'module.exports=1\n')
g('add', '-A'); g('commit', '-qm', 'publicado ganhou functions/vivo.js'); g('push', '-q', 'origin', 'main'); g('checkout', '-q', 'ramo-velho')
F = roda(); ok('ramo atrás do publicado = FALHA "traga o main", sem pedir DONO: SAI', any('atrás do main publicado' in x for x in F) and not any('DONO: SAI `' in x for x in F), '; '.join(F))
g('merge', '-q', 'main'); F = roda(); ok('depois de trazer o main, nenhum corte falso', not any('fora da lista' in x or 'atrás do main' in x for x in F), '; '.join(F))
g('checkout', '-q', 'main')
# 11 a cobertura é medida no relógio DE VERDADE (o tempo de mentira da foto faria o código de temporizador parecer morto)
import inspect, abrir; sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'setor_app')); import mapa_do_app
ok('cobertura no relógio de verdade (quem anda pelo app não liga o tempo de mentira)', 'foto=True' not in inspect.getsource(mapa_do_app) and inspect.signature(abrir.abre).parameters['foto'].default is False)
shutil.rmtree(T, ignore_errors=True)
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
