# A MESA NA NUVEM — a entrada da máquina stella-mesa (o molde da Stella, central/lugar.py): a função da NUVEM a liga quando um robô é
# chamado na sala e o PC dele não está presente:  python3 mesa.py <robô> <código da sala>   (sem prazo: a mesa acaba quando a SALA diz — dono 06/12 23:40)
# e quando o dono conversa com ele no escritório com o PC desligado:  python3 mesa.py <robô> escritorio   (o mesmo atendimento do PC)
#
# O MESMO NASCIMENTO ("um Argus só", parte 2 — dono 10/12 09:28): o corpo da nuvem NASCE DO MAIN, como o do PC. Antes ele só mudava quando
# alguém montava a imagem à mão (sobe.sh) e os dois corpos quase nunca estavam na mesma versão. Agora, ao nascer, ele baixa do projeto
# (público) só a parte da Stella — a mesma lista do sobe.sh, ~4 s — e recomeça com ela; a versão fica escrita em work/stella/VERSAO
# (vigia.quem_sou). Sem internet ou sem o git: nasce com o código que veio na imagem (mais fraco, nunca parado) e diz por quê.
import os, subprocess, sys
PROJETO = 'https://github.com/JamalYassine98/LaFouch.git'
PARTE = ('/work/stella/', '!/work/stella/robos/argus/retratos/', '/work/stella/robos/argus/retratos/app/*.json', '!/work/stella/robos/argus/projetos/',
         '!/work/stella/robos/argus/provas/', '!/work/stella/robos/argus/relatorios/', '!/work/stella/provas/', '!/work/stella/ferramentas/',
         '/work/kit/', '/docs/STATUS.md', '/docs/APP-MAPA.md', '/docs/status/sessoes/')


def nasce(pasta, log=print, projeto=PROJETO, prazo=60):
    """baixa o main (só a parte da Stella) para `pasta` e devolve o caminho do mesa.py novo; None = não deu (segue com o da imagem)."""
    def g(*a, cwd=None): return subprocess.run(['git'] + list(a), cwd=cwd, capture_output=True, text=True, timeout=prazo)
    try:
        r = g('clone', '-q', '--depth', '1', '--filter=blob:none', '--sparse', projeto, pasta)
        if r.returncode: raise OSError(r.stderr.strip()[-200:])
        r = g('sparse-checkout', 'set', '--no-cone', *PARTE, cwd=pasta)
        if r.returncode: raise OSError(r.stderr.strip()[-200:])
        v = g('rev-parse', '--short', 'HEAD', cwd=pasta).stdout.strip(); novo = os.path.join(pasta, 'work', 'stella', 'central', 'nuvem', 'mesa.py')
        if not v or not os.path.isfile(novo): raise OSError('o projeto veio sem a mesa')
        open(os.path.join(pasta, 'work', 'stella', 'VERSAO'), 'w').write(v + '\n')
        log('nascimento: o corpo nasce do main, versão %s' % v); return novo
    except Exception as e:
        log('nascimento: não baixei o main (%s: %s) — nasço com o código da imagem' % (type(e).__name__, str(e)[:160])); return None


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit('uso: mesa.py <robô> <código> | mesa.py <robô> escritorio')
    log = lambda t: print(t, flush=True)
    if not os.environ.get('STELLA_NASCIDO'):   # uma vez só: o corpo que já nasceu do main não baixa de novo
        os.environ['STELLA_NASCIDO'] = '1'
        novo = nasce('/tmp/stella-main', log)
        if novo: os.execv(sys.executable, [sys.executable, novo] + sys.argv[1:])
    os.environ.setdefault('STELLA_TRABALHO', '/tmp/stella-mesa')   # este é o corpo da NUVEM: a marca nasce aqui (o cérebro a lê: guarda, ata, vigia)
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); import lugar
    sys.exit(lugar.no_escritorio(sys.argv[1], log=log) if sys.argv[2] == 'escritorio' else lugar.na_nuvem(sys.argv[1], sys.argv[2], log=log))
