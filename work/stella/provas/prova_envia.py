"""PROVA do envio conferido — tools/envia.py (escrita ANTES do código; dono 05/12 08:22–08:32: os erros de hoje vieram de
envios que falharam calados: um "git add" com um caminho já apagado falhou inteiro e um "git pull" falhava escondido por 2>/dev/null).
Roda num projeto de mentira (um repositório e um "GitHub" locais, em pasta temporária): nada toca o projeto de verdade nem a rede.
O que é CERTO:
  1. Envio normal: os arquivos pedidos entram, vão ao "GitHub" e a resposta diz "enviado: N de N … conferido no GitHub".
  2. Arquivo pedido que NÃO existe: para com o nome dele, nada é enviado.
  3. Arquivo pedido que não mudou nada: para e diz qual (quem pede acha que mudou — é sinal de engano).
  4. Apagar só com --apaga: o arquivo some no envio e a conferência conta isso.
  5. Outra sessão enviou antes (o "GitHub" andou): o envio traz o novo, põe o seu em cima e envia; nada se perde.
  6. Arquivo mexido que NÃO foi pedido continua mexido e fora do envio.
  7. A mensagem do envio leva as duas linhas de autoria.
O que NUNCA pode acontecer:
  8. Erro escondido: toda falha sai com código diferente de zero e a mensagem do git.
  9. Enviar algo que não foi pedido.
Uso: python3 prova_envia.py → "PROVA OK n/n" ou a lista do que falhou."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, sys, shutil, tempfile, subprocess
sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = casa.raiz()
ENVIA = os.path.join(RAIZ, 'tools', 'envia.py')
casos, falhas = 0, []
def caso(nome, ok):
    global casos; casos += 1
    if not ok: falhas.append(nome)

T = tempfile.mkdtemp(prefix='prova_envia_'); os.environ['CLAUDE_SESSION'] = 'https://claude.ai/code/prova'
def g(*a, cwd): return subprocess.run(['git'] + list(a), cwd=cwd, capture_output=True, text=True)
def env(*a, cwd):
    return subprocess.run([sys.executable, ENVIA] + list(a), cwd=cwd, capture_output=True, text=True)
NUVEM = os.path.join(T, 'github.git'); g('init', '-q', '--bare', '-b', 'main', NUVEM, cwd=T)
def clone(nome):
    d = os.path.join(T, nome); g('clone', '-q', NUVEM, d, cwd=T)
    g('config', 'user.email', 'prova@lafouch', cwd=d); g('config', 'user.name', 'prova', cwd=d); return d
A = clone('a'); open(os.path.join(A, 'base.txt'), 'w').write('0\n'); g('add', '.', cwd=A); g('commit', '-qm', 'base', cwd=A); g('push', '-q', 'origin', 'HEAD:main', cwd=A)
B = clone('b')
def no_github(arq, cwd):
    g('fetch', '-q', cwd=cwd); return g('show', 'origin/main:' + arq, cwd=cwd).returncode == 0

if not os.path.exists(ENVIA):
    caso('existe tools/envia.py', False)
else:
    # 1 · envio normal
    open(os.path.join(A, 'um.txt'), 'w').write('1\n'); open(os.path.join(A, 'dois.txt'), 'w').write('2\n')
    r = env('teste um', 'um.txt', 'dois.txt', cwd=A)
    caso('1 envio normal sai 0', r.returncode == 0)
    caso('1 diz enviado 2 de 2 conferido', 'enviado: 2 de 2' in r.stdout and 'conferido no GitHub' in r.stdout)
    caso('1 chegou ao GitHub', no_github('um.txt', A) and no_github('dois.txt', A))
    # 7 · autoria
    msg = g('log', '-1', '--format=%B', cwd=A).stdout
    caso('7 autoria na mensagem', 'Co-Authored-By: Claude' in msg and 'Claude-Session:' in msg)
    # 2 · arquivo que não existe
    antes = g('rev-parse', 'HEAD', cwd=A).stdout
    r = env('teste dois', 'nao-existe.txt', cwd=A)
    caso('2 não existe: falha com o nome', r.returncode != 0 and 'nao-existe.txt' in (r.stdout + r.stderr))
    caso('2 nada enviado', g('rev-parse', 'HEAD', cwd=A).stdout == antes)
    # 3 · arquivo que não mudou
    r = env('teste tres', 'um.txt', cwd=A)
    caso('3 sem mudança: falha com o nome', r.returncode != 0 and 'um.txt' in (r.stdout + r.stderr))
    # 5 · outra sessão enviou antes
    g('pull', '-q', cwd=B); open(os.path.join(B, 'da-b.txt'), 'w').write('b\n'); g('add', '.', cwd=B); g('commit', '-qm', 'b', cwd=B); g('push', '-q', 'origin', 'HEAD:main', cwd=B)
    open(os.path.join(A, 'tres.txt'), 'w').write('3\n')
    # 6 · arquivo mexido e não pedido
    open(os.path.join(A, 'base.txt'), 'w').write('mexido\n')
    r = env('teste cinco', 'tres.txt', cwd=A)
    caso('5 GitHub andou: envia mesmo assim', r.returncode == 0 and no_github('tres.txt', A) and no_github('da-b.txt', A))
    caso('6 o não pedido continua mexido e fora', open(os.path.join(A, 'base.txt')).read() == 'mexido\n'
         and g('show', 'origin/main:base.txt', cwd=A).stdout == '0\n')
    # 4 · apagar só com --apaga
    r = env('teste quatro', '--apaga', 'dois.txt', cwd=A)
    caso('4 apaga com --apaga', r.returncode == 0 and not no_github('dois.txt', A))
    # 9 · nada além do pedido
    nomes = g('show', '--name-only', '--format=', 'HEAD', cwd=A).stdout.split()
    caso('9 só o pedido no envio', nomes == ['dois.txt'])
    # 8 · erro nunca escondido: um "GitHub" que recusa
    shutil.rmtree(NUVEM); open(os.path.join(A, 'quatro.txt'), 'w').write('4\n')
    r = env('teste oito', 'quatro.txt', cwd=A)
    caso('8 falha de rede aparece (código ≠ 0 e mensagem)', r.returncode != 0 and len((r.stdout + r.stderr).strip()) > 0)

shutil.rmtree(T, ignore_errors=True)
print('PROVA OK %d/%d' % (casos, casos) if not falhas else 'FALHOU %d de %d:\n - ' % (len(falhas), casos) + '\n - '.join(falhas))
sys.exit(1 if falhas else 0)
