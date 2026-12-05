# ARGUS · prova das PALAVRAS APOSENTADAS (dono 30/11 09:16: Retrato e Projeto; a palavra velha não volta no que é vivo).
# Roda num repositório de teste em /tmp: a palavra no vivo = achada · no nome do arquivo = achada · na história (obsoletos) = livre ·
# na linha marcada [aposentada] = livre · e o repositório de verdade hoje = 0.
import sys, os, subprocess, tempfile
sys.path.insert(0, '/home/claude/lafouch/work/stella/robos/argus/motor'); import limpeza
R = []
def ok(nome, cond, d=''): R.append((nome, bool(cond), d)); print(('ok    ' if cond else 'FALHA ') + nome + (' · ' + d if d else ''), flush=True)
V = 'pl' + 'anta'   # a palavra montada em pedaços: esta prova não pode escrevê-la inteira
T = tempfile.mkdtemp(); g = lambda *a: subprocess.run(['git', '-C', T] + list(a), capture_output=True, text=True)
g('init', '-q')
def esc(f, t): os.makedirs(os.path.dirname(os.path.join(T, f)), exist_ok=True); open(os.path.join(T, f), 'w').write(t)
esc('work/stella/robos/argus/motor/a.py', 'x = 1  # o retrato aprovado\n'); esc('work/obsoletos/velho.md', 'a %s antiga\n' % V)
esc('work/stella/robos/argus/motor/b.py', "Y = '%s'  # [aposentada]\n" % V)
g('add', '-A'); ok('nada vivo com a palavra = 0', not limpeza.palavras_aposentadas(T))
esc('work/stella/robos/argus/motor/c.py', 'z = 2  # volta a %s\n' % V); g('add', '-A'); r = limpeza.palavras_aposentadas(T)
ok('a palavra no vivo é achada (arquivo e linha)', [(f, l) for f, l, *_ in r] == [('work/stella/robos/argus/motor/c.py', 1)], str(r))
os.remove(os.path.join(T, 'work/stella/robos/argus/motor/c.py')); esc('work/stella/robos/argus/provas/parte_%s.py' % V, 'ok = 1\n'); g('add', '-A'); r = limpeza.palavras_aposentadas(T)
ok('a palavra no NOME do arquivo é achada', len(r) == 1 and r[0][1] == 0, str(r))
esc('CLAUDE.md', 'Regra: as %ss aprovadas\n' % V.capitalize()); g('add', '-A'); r = limpeza.palavras_aposentadas(T)
ok('maiúscula no começo também é achada', any(f == 'CLAUDE.md' for f, *_ in r), str(r))
ok('o repositório de verdade hoje = 0', not limpeza.palavras_aposentadas(), str(limpeza.palavras_aposentadas()[:5]))
print('RESULTADO: %d/%d' % (sum(c for _, c, _ in R), len(R))); sys.exit(0 if all(c for _, c, _ in R) else 1)
