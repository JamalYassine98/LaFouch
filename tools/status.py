#!/usr/bin/env python3
"""O STATUS: o que o Claudinho está fazendo, a Fila, e os trabalhos pesados que ele manda à cabeça, no PC.

    status.py ler     CLAUDINHO                                         o que está em andamento, e a Fila
    status.py comeco  CLAUDINHO "assunto" arquivo… [--sei "A: …"]       MARCA O COMEÇO (a conferidora pergunta antes)
    status.py fim     CLAUDINHO "o que fez"                             marca o fim: vai às últimas mudanças
    status.py fila    CLAUDINHO <NN-assunto> "estado" ["descrição"]     cria, ou muda, um item da Fila
    status.py pede-pc ARGUS "a tarefa inteira" [haiku|sonnet|opus]      É TRABALHO PESADO: a cabeça faz, e devolve num ramo só dela (sem o modelo, ela escolhe)
    status.py pc      <id>                                              como está esse trabalho, e o que mudou no ramo dele
    status.py para-pc <id>                                              manda parar

Mora tudo em docs/status, no main e só no main: sessoes/CLAUDINHO.json, fila/ (um arquivo por item, o estado na 1ª linha) e pc/<id>.json. O docs/STATUS.md é
MONTADO daqui: ninguém o escreve à mão. Cada comando junta antes com o que há no GitHub, e envia depois. Não deu para juntar ou para enviar? PARA, diz por
quê, e sai com 2: nunca deixa nada pela metade, nem calado. É o começo e o fim da página "O CLAUDINHO" do circuito."""
import glob, json, os, re, subprocess, sys, time

GIT = os.environ.get('LF_GIT', '1') == '1'                       # 0 = só nesta pasta, sem GitHub (a prova)
SO_CRESCEM = ('docs/MEMORIA-PROJETO.md', 'docs/FALTA-APROVAR-15-11.md')


class Para(Exception): pass


def roda(raiz, *a): return subprocess.run(['git', '-C', raiz, *a], capture_output=True, text=True)


def do_main(raiz):
    """O status só se escreve no main. Chamado de um ramo, ele trabalha numa cópia do main ao lado (<raiz>-status), e o ramo nunca é tocado → a pasta"""
    if not GIT or roda(raiz, 'rev-parse', '--abbrev-ref', 'HEAD').stdout.strip() == 'main': return raiz
    copia = raiz.rstrip('/') + '-status'
    if not os.path.isdir(os.path.join(copia, 'docs')):
        roda(raiz, 'fetch', '-q', 'origin', 'main'); roda(raiz, 'worktree', 'prune')
        if roda(raiz, 'worktree', 'add', '-q', '-B', 'lf-status', copia, 'origin/main').returncode: sys.exit('PAROU: não consegui abrir a cópia do main para o status (%s).' % copia)
    return copia


RAIZ = do_main(os.environ.get('LF_RAIZ', '/home/claude/lafouch'))


def git(*a): return roda(RAIZ, *a)


def aqui(*p): return os.path.join(RAIZ, 'docs', 'status', *p)


def a_conferidora():
    """a conferidora do código, na casa do Argus. Só abre quando é precisa: ler o status não a espera"""
    sys.path.insert(0, os.path.join(RAIZ, *'work/stella/robos/argus/setor_codigo'.split('/'))); import conferidora; return conferidora


# ── junta com o GitHub, e envia ─────────────────────────────────────────────────────────────────────

def junta():
    """traz o main e põe por cima o que é daqui, guardando o que está solto. Não fechou? Desfaz, e para: nunca fica no meio de uma junção"""
    if not GIT: return
    git('config', 'merge.ours.driver', 'true')                    # (o STATUS.md é montado: no conflito fica qualquer lado, e ele é montado de novo)
    if os.path.exists(os.path.join(RAIZ, '.git', 'shallow')): git('fetch', '-q', '--unshallow', 'origin', 'main')
    git('fetch', '-q', 'origin', 'main'); encolheu()
    if not git('merge-base', '--is-ancestor', 'origin/main', 'HEAD').returncode: return   # nada novo lá: nada a juntar, e o que está solto aqui não se toca
    conferidora = a_conferidora(); conferidora.para_o_git(RAIZ, 'origin/main'); r = git('rebase', '-q', '--autostash', 'origin/main'); conferidora.tranca()
    if r.returncode:
        onde = git('diff', '--name-only', '--diff-filter=U').stdout.strip() or (r.stderr or r.stdout).strip()[:200]; git('rebase', '--abort')
        raise Para('não consegui juntar com o main (conflito em: %s). Nada foi enviado. Resolva o conflito e rode de novo.' % onde)


def encolheu():
    """a memória e a lista viva só crescem: se aqui uma delas ficou menor do que era, alguém a regravou só com a linha nova. Para antes de enviar"""
    def tamanho(onde): r = git('cat-file', '-s', onde); return int(r.stdout.strip() or 0) if not r.returncode else None
    for f in SO_CRESCEM:
        no_main = tamanho('origin/main:' + f)
        if no_main is None: continue
        guardado = tamanho('HEAD:' + f); guardado = no_main if guardado is None else guardado; base = git('merge-base', 'HEAD', 'origin/main').stdout.strip(); antes = (base and tamanho('%s:%s' % (base, f))) or 0
        try: solto = os.path.getsize(os.path.join(RAIZ, f))
        except OSError: solto = guardado
        agora = min(guardado, solto)
        if agora < antes * 0.9: raise Para('%s ENCOLHEU neste aparelho (%d → %d bytes). Esse arquivo só cresce: acrescente no fim, nunca regrave. Recupere com: git checkout origin/main -- %s  e acrescente de novo a sua linha.' % (f, antes, agora, f))


def envia(mensagem):
    monta()
    if not GIT: return
    git('add', 'docs/status', 'docs/STATUS.md'); git('commit', '-qm', 'status: ' + mensagem)
    for _ in range(4):
        if not git('push', '-q', 'origin', 'HEAD:main').returncode: return
        junta(); monta(); git('add', 'docs/STATUS.md'); git('commit', '-qm', 'status: montado de novo')
    raise Para('o envio falhou 4 vezes: o status ficou SÓ neste aparelho. Rode o comando de novo.')


# ── o que está guardado ────────────────────────────────────────────────────────────────────�

def le(p):
    try: return open(p, encoding='utf-8').read()
    except OSError: return ''


def le_json(p, vazio=None):
    try: return json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError): return vazio


def guarda(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def sessoes(): return {os.path.basename(p)[:-5]: le_json(p, {}) for p in sorted(glob.glob(aqui('sessoes', '*.json')))}


def sessao(nome): return le_json(aqui('sessoes', nome + '.json'), {'nome': nome, 'agora': '', 'arquivos': [], 'ultimas': []})


def fila(): return [(os.path.basename(p)[:-3], le(p).split('\n')[0]) for p in sorted(glob.glob(aqui('fila', '*.md')))]


def pedido(pid):
    o = le_json(aqui('pc', pid + '.json'))
    if not o: raise Para('não achei o pedido %s' % pid)
    return o


def bateria(s):
    """A BATERIA: a cada começo e a cada fim, quanto pesa esta conversa (central/cabeca/bateria.py) → o conselho, se é hora de recarregar"""
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'work', 'stella', 'central', 'cabeca')); import bateria as B
        m = B.do_claudinho(B.registro(), ultimo=max((u.get('t', 0) for u in s['ultimas']), default=0)); return B.conta(m) if m and m['motivo'] else ''
    except Exception: return ''


# ── O STATUS.md, montado ────────────────────────────────────────────────────────────────────�

def enderecos(dias=30):
    """o endereço da conversa de cada sessão (o botão "Chamar" do app): está na assinatura dos commits dela ("CLAUDINHO: …"); a que recarrega assina com o novo"""
    E, S = {}, sessoes()
    for r in git('log', '--since=%d days ago' % dias, '--format=%x1e%s%x1f%b').stdout.split('\x1e')[1:]:
        assunto, corpo = (r.split('\x1f', 1) + [''])[:2]; onde = re.search(r'Claude-Session: (https://claude\.ai/code/session_[A-Za-z0-9]+)', corpo); quem = re.match(r'status: ([A-Z]+)\b', assunto) or re.match(r'([A-Z]+):', assunto)
        if onde and quem and quem.group(1) in S: E.setdefault(quem.group(1), onde.group(1))
    return E


def monta():
    S = sessoes(); guarda(aqui('sessoes.json'), dict(sorted(enderecos().items())))
    ultimas = sorted(((u['t'], nome, u['r']) for nome, s in S.items() for u in s['ultimas']), reverse=True)[:25]
    L = ['# STATUS — MONTADO AUTOMATICAMENTE por tools/status.py (NÃO editar à mão)', '', le(aqui('cabecalho.md')).strip(), '', '## Em andamento', '', '| Sessão | Agora | Arquivos |', '|---|---|---|',
         *('| %s | %s | %s |' % (nome, s['agora'], ', '.join(s['arquivos']) or '—') for nome, s in S.items() if s['agora']), '', '## Fila', '', *('- **%s** — %s' % x for x in fila()), '',
         'Histórico antigo (até 19/11 23:50): docs/status/historico-antigo.md', '', '', '## Últimas mudanças (a mais nova em cima)', '',
         *('- %s — %s: %s' % (time.strftime('%d/%m %H:%M', time.localtime(t)), nome, r) for t, nome, r in ultimas)]
    open(os.path.join(RAIZ, 'docs', 'STATUS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')


# ── OS COMANDOS ─────────────────────────────────────────────────────────────────────────

def ler(*_):
    print('== Em andamento ==')
    for nome, s in sessoes().items():
        if s['agora']: print(' %-22s %s  [%s]' % (nome, s['agora'], ', '.join(s['arquivos'])))
    print('== Fila ==')
    for nome, estado in fila(): print(' ', nome, '—', estado[:100])


def _marca(nome, mensagem, diz, **mudou):
    s = dict(sessao(nome), **mudou); conselho = bateria(s); guarda(aqui('sessoes', nome + '.json'), s); envia(mensagem); print(diz)
    if conselho: print(conselho)


def comeco(nome, assunto, *arquivos):
    """o começo de um trabalho passa pela porta da conferidora: ela diz que páginas do Guia ler, pergunta, e só com a resposta certa (--sei "A: …") o trabalho começa"""
    conferidora = a_conferidora(); A = list(arquivos); sei = [A[i + 1] for i, x in enumerate(A[:-1]) if x == '--sei']; A = [x for i, x in enumerate(A) if x != '--sei' and (not i or A[i - 1] != '--sei')]
    abriu, diz = conferidora.antes(assunto, A, sei); print(diz, end='\n' if diz else '')
    if not abriu: sys.exit(3)
    _marca(nome, '%s começa %s' % (nome, assunto), 'ok, marcado', agora=assunto, arquivos=A)


def fim(nome, resumo):
    conferidora = a_conferidora(); aberto = conferidora.fecha(); print('SEM O SELO, e por isso ainda aberto: ' + ', '.join(aberto)) if aberto else None
    _marca(nome, '%s terminou — %s' % (nome, resumo), 'ok, anotado', agora='', arquivos=[], ultimas=([{'t': time.time(), 'r': resumo}] + sessao(nome)['ultimas'])[:10])


def muda_a_fila(nome, item, estado, descricao=None):
    f = aqui('fila', item + '.md'); antes = le(f).split('\n', 1); os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write('%s\n%s\n' % (estado, (descricao if descricao is not None else antes[1] if len(antes) > 1 else '').strip())); envia('fila %s — %s (%s)' % (item, estado[:60], nome)); print('ok, fila atualizada')


def pede_pc(papel, tarefa, motor=None):
    papel = papel.upper(); pid = '%s-%s-%03d' % (papel.lower(), time.strftime('%m%d-%H%M%S'), int(time.time() * 1000) % 1000)
    guarda(aqui('pc', pid + '.json'), {'id': pid, 'papel': papel, 'tarefa': tarefa, 'commit': git('rev-parse', 'origin/main').stdout.strip() if GIT else '0' * 40, 'quem': papel, 'em': time.strftime('%Y-%m-%d %H:%M:%S'), **({'modelo': motor.lower()} if motor else {})})
    envia('%s pede ao PC %s' % (papel, pid)); print('ok, pedido ao PC:', pid)


def para_pc(pid): guarda(aqui('pc', pid + '.json'), dict(pedido(pid), para=True)); envia('parar o pedido %s' % pid); print('ok: o PC para quando o aviso do envio chegar a ele')


def pc(pid):
    o = pedido(pid); ramo = 'pc/%s/%s' % (o['papel'].lower(), pid)
    if GIT: git('fetch', '-q', 'origin', '+refs/heads/%s:refs/remotes/origin/%s' % (ramo, ramo))
    r = git('show', 'origin/%s:docs/status/pc/resultados/%s.json' % (ramo, pid))
    if r.returncode: print('o PC ainda não começou %s (ele acorda pelo aviso do envio; pode estar desligado)' % pid); return
    v = json.loads(r.stdout); print('estado:', v.get('estado'), '·', v.get('modelo') or '', '·', v.get('minutos') or '', 'min ·', v.get('motivo') or '')
    if v.get('resumo'): print(v['resumo'])
    print(git('diff', '--stat', '%s...origin/%s' % (o['commit'], ramo)).stdout.strip())


COMANDOS = {'ler': ler, 'comeco': comeco, 'fim': fim, 'fila': muda_a_fila, 'pede-pc': pede_pc, 'pc': pc, 'para-pc': para_pc}
if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in COMANDOS: sys.exit(__doc__)
    try: junta(); COMANDOS[a[0]](*a[1:])
    except Para as e: print('PAROU:', e); sys.exit(2)
    except TypeError as e: sys.exit('faltou alguma coisa no comando (%s)\n\n%s' % (e, __doc__))
