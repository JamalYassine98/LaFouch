"""O PROGRAMA COMO UM PASSO DA RECEITA: um que já existe no projeto, ou um pequeno que a cabeça escreveu, e a ficha guarda. Da próxima vez ele roda sem a cabeça (as_maos), e o
Intelecto monta a fala com o que ele disse.

    SÓ O QUE LÊ RODA SOZINHO, DEBAIXO DA TRAVA: gravar, apagar, abrir outro programa, ler um lugar de chaves ou abrir uma porta nesta máquina o param na hora. Buscar na internet é ler
    o que não passa por ela não vira receita: fica com a cabeça, que só faz com a ordem do dono

É uma trava contra engano, e não uma prisão contra um invasor: o programa é da nossa cabeça, e o dono o aprova no cartão. É a caixa DEBAIXO DA TRAVA da página "O COMO FEZ" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import json, os, re, resource, subprocess

CPU = 60                         # s de processador, e não de relógio: um laço sem fim acaba aqui
REDE = 20                        # s que ele espera uma página responder
SAIDA, CODIGO = 6000, 6000       # quantas letras do que ele disse voltam · o tamanho do programa que a ficha guarda
PAROU = 77                       # como ele sai quando a trava o para
SEGREDO = re.compile(r'chave|token|secret|passw|senha|credential|key|^git_config|^gh_|^github_|^aws_|^google_', re.I)      # as variáveis que não chegam a ele
GUARDADO = re.compile(r'(^|/)(chaves|\.ssh|\.gnupg|gcloud|\.aws|\.docker)(/|$)|(^|/)(\.env[^/]*|\.netrc|\.git-credentials|credentials[^/]*|environ)$', re.I)      # os lugares que ele não lê
MUDA = ('os.remove', 'os.rename', 'os.rmdir', 'os.mkdir', 'os.link', 'os.symlink', 'os.truncate', 'os.chmod', 'os.chown', 'os.utime', 'os.kill', 'os.setxattr', 'os.removexattr')
ABRE = ('subprocess.Popen', 'os.system', 'os.exec', 'os.posix_spawn', 'os.fork', 'os.forkpty', 'os.spawn', 'pty.spawn')


def existe(nome):
    """o programa do projeto com este endereço (em work/ ou tools/) → o caminho inteiro, ou None"""
    base = os.path.realpath(casa.raiz()); a = os.path.realpath(os.path.join(base, str(nome or '')))
    return a if a.endswith('.py') and os.path.isfile(a) and a.startswith((os.path.join(base, 'work') + os.sep, os.path.join(base, 'tools') + os.sep)) else None


def roda(passo, frase=''):
    """UM passo {'programa', 'args', 'codigo': o texto, se foi a cabeça que o fez} → (deu?, o que ele disse, ou por que não). "<frase>" num argumento é o que o dono disse agora"""
    codigo = passo.get('codigo'); arq = None if codigo else existe(passo.get('programa'))
    if not codigo and not arq: return False, 'o programa "%s" não existe mais' % str(passo.get('programa'))[:80]
    pedido = json.dumps({'arq': arq, 'nome': str(passo.get('programa')), 'codigo': codigo, 'args': [frase if a == '<frase>' else str(a) for a in passo.get('args') or []]})
    r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), pedido], cwd=casa.raiz(), env={**{k: v for k, v in os.environ.items() if not SEGREDO.search(k)}, 'PYTHONIOENCODING': 'utf-8'}, stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, encoding='utf-8', errors='replace', preexec_fn=lambda: resource.setrlimit(resource.RLIMIT_CPU, (CPU, CPU)))
    queixa = r.stderr.strip().split('\n')[-1][:160]; disse = r.stdout.strip()
    if r.returncode == PAROU: return False, 'ele mexe em alguma coisa (%s)' % queixa
    if r.returncode: return False, 'ele não terminou certo (%s)' % (queixa or 'saiu %s' % r.returncode)
    return (True, disse[:SAIDA]) if disse else (False, 'ele não disse nada')


# ── do lado de dentro: o programa, com a trava ─────────────────────────────────────────────────────────────────

def _trava(o_que, a):
    """o Python avisa antes de cada coisa que o programa faz. Não pode? Ele sai na hora, e um “try” dele não a engole"""
    porque = None
    if o_que == 'open':
        nome, modo, sinais = (tuple(a) + (None, None, None))[:3]; n = nome.decode('utf-8', 'replace') if isinstance(nome, bytes) else str(nome)
        grava = isinstance(modo, str) and any(c in modo for c in 'wax+') or isinstance(sinais, int) and sinais & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND)
        if grava and n != os.devnull: porque = 'gravar ' + os.path.basename(n)
        elif GUARDADO.search(n.replace('\\', '/')): porque = 'ler um lugar de chaves'
    elif o_que in MUDA: porque = 'mudar arquivos (%s)' % o_que
    elif o_que in ABRE: porque = 'abrir outro programa'
    elif o_que == 'socket.bind': porque = 'abrir uma porta nesta máquina'
    elif o_que == 'sqlite3.connect' or o_que == 'ctypes.dlopen' and a and a[0]: porque = 'usar %s' % o_que.split('.')[0]
    if porque: os.write(2, ('\n' + porque).encode('utf-8', 'replace')); os._exit(PAROU)


if __name__ == '__main__':
    p = json.loads(sys.argv[1]); sys.argv = [p['arq'] or p['nome']] + p['args']
    sys.path[:0] = [os.path.dirname(p['arq'])] if p['arq'] else [casa.stella(), casa.central(), casa.memoria(), casa.cerebro(), casa.escola()]      # o que a cabeça fez usa a casa sem procurar
    texto = p['codigo'] if p['codigo'] else open(p['arq'], encoding='utf-8').read()
    import socket; socket.setdefaulttimeout(REDE)
    programa = compile(texto, sys.argv[0], 'exec'); sys.addaudithook(_trava)
    exec(programa, {'__name__': '__main__', '__file__': sys.argv[0], '__builtins__': __builtins__})
