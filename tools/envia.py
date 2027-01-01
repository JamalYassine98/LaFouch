"""ENVIO CONFERIDO (dono 05/12 08:22–08:32): o único jeito de enviar ao GitHub, para todas as sessões.
Os erros de 05/12 vieram de envios que falharam calados (um "git add" com caminho apagado, um "git pull" escondido por 2>/dev/null).
Aqui nada é escondido e nada é dado como feito sem conferir:
  python3 tools/envia.py "mensagem" arquivo1 arquivo2 … [--apaga arquivo3 …]
  1. cada arquivo pedido existe e MUDOU (senão para e diz qual); apagar só com --apaga;
  2. o envio leva SÓ o que foi pedido (o que estiver mexido e não foi pedido fica como está);
  3. a mensagem leva a autoria (Co-Authored-By e, se a sessão informar CLAUDE_SESSION, o Claude-Session);
  4. traz o que outras sessões enviaram antes (rebase), envia e CONFERE no GitHub arquivo por arquivo;
  5. qualquer falha sai com código ≠ 0 e a mensagem do git. Prova: work/stella/provas/prova_envia.py;
  6. o código da Stella só sai com o selo da conferidora (work/stella/robos/argus/setor_codigo/conferidora.py), o circuito não sai nunca, e depois do envio ela diz que páginas do circuito ficaram a rever. O app sai por aqui também, de dentro da pasta dele."""
import os, re, sys, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), *'work/stella/robos/argus/setor_codigo'.split('/'))); import conferidora   # a conferidora do código
CONVERSA = re.compile(r'(^|/)docs/status/pc/resultados(/|$)')   # a trava (dono 24/12): o que o PC respondeu numa conversa fica no PC (central/cabeca/resposta_da_cabeca.py)

def git(*a, ok=True):
    r = subprocess.run(['git'] + list(a), capture_output=True, text=True)
    if ok and r.returncode != 0:
        para('git %s falhou:\n%s' % (' '.join(a[:3]), (r.stderr or r.stdout).strip()), 4)
    return r

def para(msg, cod=1):
    print('ENVIO PARADO: ' + msg, file=sys.stderr); sys.exit(cod)

def main(args):
    if len(args) < 2: para('uso: envia.py "mensagem" arquivo… [--apaga arquivo…]')
    msg, pede, apaga, modo = args[0], [], [], None
    for a in args[1:]:
        if a == '--apaga': modo = 'apaga'; continue
        (apaga if modo == 'apaga' else pede).append(a)
    os.chdir(git('rev-parse', '--show-toplevel').stdout.strip())
    ramo = git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip()
    ja = [x for x in git('diff', '--cached', '--name-only').stdout.split() if x not in pede + apaga]
    if ja: para('já há arquivos preparados que não foram pedidos: %s' % ', '.join(ja))
    fora = [p for p in pede if CONVERSA.search(os.path.relpath(p).replace(os.sep, '/'))]
    if fora: para('resultado de pedido ao PC não vai ao GitHub por aqui (o projeto é público e a conversa do dono é dele): %s' % ', '.join(fora))
    todos = [os.path.abspath(f) for f in pede + apaga]; diz = conferidora.saida(todos)   # a porta de saída
    if diz: para(diz, 3)
    for p in pede:
        if not os.path.exists(p): para('não existe: %s' % p)
        git('add', '--', p)
        if git('diff', '--cached', '--quiet', '--', p, ok=False).returncode == 0: para('não mudou nada: %s' % p)
    for p in apaga:
        if git('ls-files', '--error-unmatch', '--', p, ok=False).returncode != 0: para('para apagar, precisa existir no projeto: %s' % p)
        git('rm', '-q', '-r', '--', p)
    autoria = 'Co-Authored-By: Claude <noreply@anthropic.com>'   # sem o nome de um modelo: o modelo muda, e o nome escrito à mão ficava velho (31/12)
    if os.environ.get('CLAUDE_SESSION'): autoria += '\nClaude-Session: ' + os.environ['CLAUDE_SESSION']
    git('commit', '-q', '-m', msg, '-m', autoria)
    levou = set(git('show', '--name-only', '--format=', 'HEAD').stdout.split())
    queria = set(pede) | {f for p in apaga for f in levou if f == p or f.startswith(p.rstrip('/') + '/')}
    if levou != queria:
        para('o envio levou %s, mas foi pedido %s (o envio ficou só aqui, não foi ao GitHub)' % (sorted(levou), sorted(queria)), 5)
    git('fetch', '-q', 'origin'); conferidora.para_o_git('.', 'origin/' + ramo)
    git('pull', '-q', '--rebase', '--autostash', 'origin', ramo); conferidora.tranca()
    git('push', '-q', 'origin', 'HEAD:' + ramo)
    git('fetch', '-q', 'origin')
    if git('merge-base', '--is-ancestor', 'HEAD', 'origin/' + ramo, ok=False).returncode != 0: para('o GitHub não tem o envio', 6)
    for f in sorted(levou):
        aqui = git('rev-parse', '-q', '--verify', 'HEAD:' + f, ok=False).stdout.strip()
        la = git('rev-parse', '-q', '--verify', 'origin/%s:%s' % (ramo, f), ok=False).stdout.strip()
        if aqui != la: para('no GitHub, %s está diferente do enviado' % f, 6)
    h = git('rev-parse', '--short', 'HEAD').stdout.strip()
    print('enviado: %d de %d arquivos, conferido no GitHub (%s)' % (len(levou), len(queria), h))
    circuito(levou)


def circuito(levou):
    """depois do envio: a porta se fecha atrás dele, e a conferidora diz que páginas do circuito ficaram a rever. Nunca derruba um envio que já foi"""
    try:
        conferidora.saiu([os.path.abspath(f) for f in levou])
        if conferidora.TEM and not all(f.startswith('docs/status/') for f in levou): conferidora.conferencia(avisa=True)
        if conferidora.AVISOS: print('O CIRCUITO — A REVER: ' + ' · '.join('%s (%s)' % (k, ', '.join(x)) for k, x in sorted(conferidora.AVISOS.items())))
    except Exception as e: print('a conferidora não respondeu depois do envio: %s' % e)

if __name__ == '__main__':
    main(sys.argv[1:])
