"""O PC SE ATUALIZA: o GitHub avisa que houve envio ao main, e o código de hoje chega ao PC sozinho.

    busca, com prazo (sem internet: desiste, diz por quê, e segue com o que tem) → ◇ o código que chegou tem o selo do Argus (robos/argus/motor/selo)? não: fica o de antes, e o PC diz por quê → troca as peças, e tira o que saiu do main
    → ◇ mudou alguma coisa que eu já carreguei? → ◇ alguém conversa, estuda ou trabalha? espera: nunca no meio → recomeça com o código novo

É a caixa O PC SE ATUALIZA da página "O PLANTÃO" do circuito."""
import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
import os, shutil, signal, subprocess
import montagem, saude, selo

LEITURA = ('docs/status', 'docs/APP-MAPA.md', 'docs/MEMORIA-PROJETO.md', 'docs/FALTA-APROVAR-15-11.md', 'CLAUDE.md')   # o que se lê do projeto: chega fresco também, e aqui ninguém escreve nele
ESPERA = [False]                    # o código novo já chegou, e espera quem está no meio de alguma coisa
RECOMECA = [lambda: None]           # como este programa recomeça (o plantão diz: plantao)


def git(*a): return subprocess.run(['git', '-C', casa.raiz(), *a], capture_output=True, text=True)


def atualiza(CX, pausado, quem_trabalha):
    """quem_trabalha() → o que está no meio agora ("a conversa", "o trabalho", "o estudo …"), ou '': ninguém"""
    meus = _carregados(); antes = [_conteudo(f) for f in meus]
    saude.conta(CX, pausado, etapa='buscando o código'); r = busca(); tem, diz = selo.confere('codigo', 'origin/main') if r['atualizado'] else (False, r['motivo']); saude.conta(CX, pausado, online=r['online'], atualizado=tem, commit=r['commit'], motivo_rede=None if tem else diz)
    if r['atualizado']: _troca_as_pecas(tem)
    _o_que_nao_vem_no_git()
    mudou = ESPERA[0] or [_conteudo(f) for f in meus] != antes; no_meio = quem_trabalha() if mudou else ''; ESPERA[0] = bool(no_meio)
    if no_meio: print('código novo no main: espera %s terminar' % no_meio, flush=True)
    elif mudou: print('código novo no main: recomeço com ele', flush=True); RECOMECA[0]()


def _carregados():
    """os arquivos da Stella que este programa já leu: só voltam a ser lidos se ele recomeçar"""
    raiz = os.path.abspath(casa.stella()) + os.sep
    return sorted({f for f in (os.path.abspath(getattr(m, '__file__', None) or '/') for m in list(sys.modules.values())) if f.startswith(raiz) and os.path.isfile(f)})


def _conteudo(f):
    try: return open(f, 'rb').read()
    except OSError: return None     # (saiu do main, ou mudou de lugar: também é mudar)


def _troca_as_pecas(com_selo):
    """as peças de hoje (sem o selo, só o que se lê do projeto: os pedidos e o status continuam chegando), e fora o que saiu do main (senão o velho podia ser aberto no lugar do novo). Só o que o git conhece: o que o PC gerou nunca é tocado"""
    pecas = [p for p, _ in montagem.PECAS if com_selo] + list(LEITURA); git('checkout', '-q', 'origin/main', '--', *pecas)
    for f in git('diff', '--cached', '--name-only', '--diff-filter=A', 'origin/main', '--', *pecas).stdout.split(): git('rm', '-q', '-f', '--', f)


def _o_que_nao_vem_no_git():
    """o ffmpeg desta máquina (o pacote imageio-ffmpeg), uma vez só"""
    try: import imageio_ffmpeg  # noqa: F401
    except ImportError:
        fora = [] if sys.prefix != sys.base_prefix else ['--user', '--break-system-packages']   # (no venv do plantão vai para o próprio venv)
        subprocess.run([sys.executable, '-m', 'pip', 'install', *fora, '--disable-pip-version-check', '-q', 'imageio-ffmpeg'])


# ── a busca, com prazo ──────────────────────────────────────────────────────────────────────────

def _prazo(): return int(os.environ.get('ARGUS_PRAZO_REDE', '120'))     # segundos que se espera a internet


def _roda(comando, prazo):
    """→ (como saiu, a saída, o erro); passou do prazo: desliga o programa e os filhos dele (o git deixa filhos que seguram a saída) → (None, '', '')"""
    p = subprocess.Popen(comando, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    try: saida, erro = p.communicate(timeout=prazo); return p.returncode, saida, erro
    except subprocess.TimeoutExpired:
        try: os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError: pass
        p.communicate(); return None, '', ''


def busca():
    """busca o main no GitHub, e nunca fica presa → {online, atualizado, commit, motivo}"""
    aqui = [shutil.which('git') or 'git', '-C', casa.raiz()]; nao = lambda online, motivo: {'online': online, 'atualizado': False, 'commit': None, 'motivo': motivo}
    saiu, _, erro = _roda([*aqui, 'fetch', '-q', 'origin', 'main'], _prazo())
    if saiu is None: return nao(False, 'a rede não respondeu em %d s (internet caída?)' % _prazo())
    if saiu: return nao(False, 'o GitHub recusou a busca: ' + (erro.strip()[-200:] or 'sem detalhe'))
    saiu, commit, _ = _roda([*aqui, 'rev-parse', 'origin/main'], 30); commit = (commit or '').strip()
    if saiu or not commit: return nao(True, 'buscou, mas não achou o main')
    return {'online': True, 'atualizado': True, 'commit': commit[:10], 'motivo': None}
