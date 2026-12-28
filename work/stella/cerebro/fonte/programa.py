import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O PROGRAMA COMO UM PASSO DA RECEITA (dono 21/12 18:53: "a idéia é ter liberdade de fazer quantas ferramentas ele quiser, e usar o que
# precisa" · 22:25–22:28: "fazer a ferramenta ao ensinar ela quando liga o motor e depois guarda na memória" · "falta só terminar essas
# pontas soltas"): o motor diz que programa usou — um que JÁ EXISTE no projeto ou um pequeno que ele fez — e a ficha o guarda; da próxima
# vez a memória roda (ferramentas._maos) e o Intelecto monta a fala, sem motor.
# SÓ O QUE LÊ RODA SOZINHO (dono 22:26 "concordo plenamente"): o programa roda debaixo da TRAVA (abaixo) — gravar, apagar, abrir outro
# programa ou ler uma chave o PARA na hora. A INTERNET ENTRA, PARA BUSCAR (dono 28/12 19:59: a ferramenta de pesquisa que ele mandou fazer era barrada aqui, e o motor respondia com
# frases): ler uma página ou uma pesquisa é ler. Continua barrado abrir uma porta nesta máquina; as chaves não chegam a ele (o ambiente vai sem elas, e os lugares delas não se leem). Quem não passa por ela não vira receita: continua com a cabeça, que só
# faz com a ordem dele. É uma trava contra engano (o programa é do nosso motor e o dono aprova no cartão), não uma prisão contra invasor.
# Sem relógio: o que o para é o TRABALHO gasto (CPU, segundos de processador), não a hora; sem teclado, não tem o que esperar — e a página que não responde desiste sozinha (REDE).
import os, re, json, resource, subprocess
CPU = 60          # segundos de PROCESSADOR (não de relógio) — um laço sem fim acaba aqui
SAIDA = 6000      # letras do que ele disse que voltam (a lista inteira cabe)
CODIGO = 6000     # o tamanho do programa que a ficha guarda
PAROU = 77        # a saída da trava
REDE = 20         # segundos que ele espera uma página responder: a que não responde vira erro, e não uma espera sem fim
SEGREDO = re.compile(r'chave|token|secret|passw|senha|credential|key|^git_config|^gh_|^github_|^aws_|^google_', re.I)
GUARDADO = re.compile(r'(^|/)(chaves|\.ssh|\.gnupg|gcloud|\.aws|\.docker)(/|$)|(^|/)(\.env[^/]*|\.netrc|\.git-credentials|credentials[^/]*|environ)$', re.I)


def existe(nome):
    """o programa do PROJETO com este endereço (work/… ou tools/…, .py) → o caminho inteiro, ou None"""
    base = os.path.realpath(casa.raiz()); a = os.path.realpath(os.path.join(base, str(nome or '')))
    return a if a.endswith('.py') and os.path.isfile(a) and a.startswith((os.path.join(base, 'work') + os.sep, os.path.join(base, 'tools') + os.sep)) else None


def roda(passo, frase=''):
    """roda UM passo {'programa': nome, 'args': […], 'codigo': o texto, se foi o motor que fez} debaixo da trava → (deu?, o que ele disse ou
    por que não). "<frase>" num argumento = a frase do dono, agora."""
    cod = passo.get('codigo'); arq = None if cod else existe(passo.get('programa'))
    if not cod and not arq: return False, 'o programa "%s" não existe mais' % str(passo.get('programa'))[:80]
    env = {k: v for k, v in os.environ.items() if not SEGREDO.search(k)}
    ped = json.dumps({'arq': arq, 'nome': str(passo.get('programa')), 'codigo': cod, 'args': [frase if a == '<frase>' else str(a) for a in passo.get('args') or []]})
    r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), ped], cwd=casa.raiz(), env=dict(env, PYTHONIOENCODING='utf-8'), stdin=subprocess.DEVNULL, capture_output=True, text=True,
                       encoding='utf-8', errors='replace', preexec_fn=lambda: resource.setrlimit(resource.RLIMIT_CPU, (CPU, CPU)))
    if r.returncode == PAROU: return False, 'ele mexe em alguma coisa (%s)' % (r.stderr.strip().split('\n')[-1][:160])
    if r.returncode: return False, 'ele não terminou certo (%s)' % ((r.stderr.strip().split('\n') or [''])[-1][:160] or 'saiu %s' % r.returncode)
    t = r.stdout.strip()
    return (True, t[:SAIDA]) if t else (False, 'ele não disse nada')


def _trava(ev, a):
    porque = None
    if ev == 'open':
        nome, modo, sinais = (tuple(a) + (None, None, None))[:3]; n = str(nome if not isinstance(nome, bytes) else nome.decode('utf-8', 'replace'))
        grava = (isinstance(modo, str) and any(c in modo for c in 'wax+')) or (isinstance(sinais, int) and sinais & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        if grava and n != os.devnull: porque = 'gravar ' + os.path.basename(n)
        elif GUARDADO.search(n.replace('\\', '/')): porque = 'ler um lugar de chaves'
    elif ev in ('os.remove', 'os.rename', 'os.rmdir', 'os.mkdir', 'os.link', 'os.symlink', 'os.truncate', 'os.chmod', 'os.chown', 'os.utime', 'os.kill', 'os.setxattr', 'os.removexattr'): porque = 'mudar arquivos (%s)' % ev
    elif ev in ('subprocess.Popen', 'os.system', 'os.exec', 'os.posix_spawn', 'os.fork', 'os.forkpty', 'os.spawn', 'pty.spawn'): porque = 'abrir outro programa'
    elif ev == 'socket.bind': porque = 'abrir uma porta nesta máquina'   # buscar na internet é ler (28/12); servir para fora, não
    elif ev == 'sqlite3.connect' or (ev == 'ctypes.dlopen' and a and a[0]): porque = 'usar %s' % ev.split('.')[0]
    if porque:   # sai do processo na hora: um "try" do programa não engole a trava
        os.write(2, ('\n' + porque).encode('utf-8', 'replace')); os._exit(PAROU)


if __name__ == '__main__':
    p = json.loads(sys.argv[1]); sys.argv = [p['arq'] or p['nome']] + p['args']
    sys.path[:0] = [os.path.dirname(p['arq'])] if p['arq'] else [casa.stella(), casa.central(), casa.memoria(), casa.cerebro(), casa.escola()]   # o que o motor fez usa a casa sem procurar
    txt = p['codigo'] if p['codigo'] else open(p['arq'], encoding='utf-8').read()
    import socket; socket.setdefaulttimeout(REDE)
    cod = compile(txt, sys.argv[0], 'exec'); sys.addaudithook(_trava)
    exec(cod, {'__name__': '__main__', '__file__': sys.argv[0], '__builtins__': __builtins__})
