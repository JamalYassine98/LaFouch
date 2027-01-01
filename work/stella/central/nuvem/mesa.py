"""UMA MÁQUINA LIGA NA NUVEM, e NASCE DO MAIN: é a entrada da stella-mesa (Cloud Run), que a nuvem liga quando o dono fala e o PC está desligado.

    python3 mesa.py <robô> escritorio → baixa do projeto só a parte da Stella (uns 4 segundos), e recomeça com ela: os dois corpos na mesma versão
    → não deu para baixar, ou o de lá não abre? nasce com o código que veio na imagem (sobe.sh), mais velho, e diz por quê → atende (conversa_na_nuvem)
    → o Google a manda parar? ela tem 10 segundos: diz que sai, e faz a conta

O endereço deste arquivo está escrito na imagem (Dockerfile): ele não muda de lugar."""
import os, signal, subprocess, sys

PROJETO = 'https://github.com/JamalYassine98/LaFouch.git'
PARTE = ('/work/stella/', '!/work/stella/robos/argus/retratos/', '/work/stella/robos/argus/retratos/app/*.json', '!/work/stella/robos/argus/projetos/',   # a mesma lista do sobe.sh
         '!/work/stella/robos/argus/provas/', '!/work/stella/robos/argus/relatorios/', '!/work/stella/provas/', '!/work/stella/ferramentas/',
         '/work/kit/', '/docs/STATUS.md', '/docs/APP-MAPA.md', '/docs/status/sessoes/')


def nasce(pasta, log=print, projeto=PROJETO, prazo=60):
    """o main, só a parte da Stella, em `pasta` → o mesa.py de lá; None = não deu"""
    def g(*a, cwd=None):
        r = subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True, timeout=prazo)
        if r.returncode: raise OSError(r.stderr.strip()[-200:])
        return r.stdout.strip()
    try:
        g('clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', projeto, pasta); g('sparse-checkout', 'set', '--no-cone', *PARTE, cwd=pasta)
        versao, novo = g('rev-parse', '--short', 'HEAD', cwd=pasta), os.path.join(pasta, 'work', 'stella', 'central', 'nuvem', 'mesa.py')
        if not versao or not os.path.isfile(novo): raise OSError('o projeto veio sem a mesa')
        compile(open(novo, encoding='utf-8').read(), novo, 'exec')
        open(os.path.join(pasta, 'work', 'stella', 'VERSAO'), 'w').write(versao + '\n'); log('nasci do main, versão %s' % versao); return novo
    except Exception as e: log('não baixei o main (%s: %s): nasço com o código da imagem' % (type(e).__name__, str(e)[:160])); return None


if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[2] != 'escritorio': sys.exit('uso: mesa.py <robô> escritorio')
    eu, log = os.path.abspath(__file__), lambda t: print(t, flush=True)
    recomeca = lambda com: os.execv(sys.executable, [sys.executable, com] + sys.argv[1:])
    if not os.environ.get('STELLA_NASCIDO'):                          # uma vez só; e guarda de onde ela veio, para poder voltar
        os.environ['STELLA_NASCIDO'] = eu; novo = nasce('/tmp/stella-main', log)
        if novo: recomeca(novo)
    os.environ.setdefault('STELLA_TRABALHO', '/tmp/stella-mesa')      # ESTE CORPO É O DA NUVEM (casa.na_nuvem), e esta é a caixa dele (casa.caixa)
    try: import conversa_na_nuvem
    except Exception as e:
        antes = os.environ['STELLA_NASCIDO']
        if antes == eu or not os.path.isfile(antes): raise            # não há para onde voltar
        log('o código do main não abre (%s: %s): volto ao da imagem' % (type(e).__name__, str(e)[:160])); recomeca(antes)
    signal.signal(signal.SIGTERM, signal.default_int_handler)         # mandaram parar: sai pela porta (conversa_na_nuvem.atende: diz que sai, e faz a conta)
    sys.exit(conversa_na_nuvem.atende(sys.argv[1], log))
