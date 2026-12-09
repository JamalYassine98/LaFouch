import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / 'work/stella/casa.py').is_file()) / 'work/stella')); import casa  # a casa da Stella: o endereço de tudo
# O PEDIDO "TRABALHO" — AS SESSÕES MORAM NA NUVEM E SÃO POTENCIADAS PELO PC (work/esbocos/sessoes-potenciadas/ESBOCO.md, aprovado 08/12;
# Fila 140 partes 1 e 2). O olho–nuvem (a conversa que o dono vê) pede: `tools/status.py pede-pc <PAPEL> "<tarefa>"` → um arquivo
# docs/status/pc/<id>.json no main. O plantão do PC (que já roda sempre) olha o main a cada OLHA_SEG, e cada pedido novo vira o olho–PC:
# o Claude Code do plano SEM janela (`claude -p`), com o modelo do peso (escada.modelo_sessao: o simples não gasta o Opus), numa pasta só
# daquele papel (~/.stella/sessoes/<papel>), num ramo novo pc/<papel>/<id> a partir do commit pedido. O andamento e o resultado vão NO
# PRÓPRIO RAMO (docs/status/pc/resultados/<id>.json + .log); o olho–PC É a sessão (dono 08/12 noite): faz e publica no Teste.
# OS CUIDADOS (esboço §Os cuidados): sem janela ninguém aprova um comando — o que ele pode fazer é uma lista (PODE); o resto (push, gh,
# firebase, gcloud, curl, apagar em massa) é recusado (NUNCA) e volta como "precisa do dono". As chaves da API saem do ambiente: o
# `claude -p` usa o LOGIN DO PLANO, nunca os créditos (o ANTHROPIC_API_KEY faria ele gastar a API). O status.py roda sem git (LF_GIT=0):
# o olho–PC nunca escreve no main. Um pedido por papel; no máximo MAX_JUNTOS ao mesmo tempo; TEMPO_MAX por pedido.
import os, re, json, glob, time, shutil, subprocess

PAPEIS = ('ESBOCO', 'APP', 'SITE', 'NUVEM', 'PC', 'PLANTAS', 'IDEIAS', 'AJUDANTE')
PASTA = 'docs/status/pc'
SESSOES = os.path.join(os.path.expanduser('~'), '.stella', 'sessoes')
OLHA_SEG, MAX_JUNTOS, TEMPO_MAX = 60, 2, 60 * 60
# O OLHO–PC É A SESSÃO e PUBLICA NO TESTE (dono 08/12 noite, por escrito: "Autorizo mudar a lista do ajudante do PC: as sessões no PC
# podem publicar no Teste (git push sem forçar e o robô publicar-app); o oficial continua fechado."). A lista antiga proibia todo push e
# todo gh, e as versões pedidas paravam no PC ("sua regra tá quebrada"). O OFICIAL continua fechado: o robô dele (promover-app.yml), o
# da nuvem (publicar-nuvem.yml, que publica também a loja real), o APK, o firebase/gcloud direto (o login do dono) e o push forçado ou
# de apagar ficam em NUNCA — que vale mais que PODE.
PODE = ['Read', 'Edit', 'Write', 'Glob', 'Grep', 'Bash(python3:*)', 'Bash(node:*)', 'Bash(git status:*)', 'Bash(git diff:*)',
        'Bash(git log:*)', 'Bash(git show:*)', 'Bash(git add:*)', 'Bash(git commit:*)', 'Bash(ls:*)',
        'Bash(git fetch:*)', 'Bash(git pull:*)', 'Bash(git merge:*)', 'Bash(git rebase:*)', 'Bash(git switch:*)', 'Bash(git checkout:*)',
        'Bash(git branch:*)', 'Bash(git push:*)',
        'Bash(gh api repos/JamalYassine98/LaFouch/actions/runs:*)', 'Bash(gh api repos/JamalYassine98/LaFouch/actions/workflows/publicar-app.yml/runs:*)',
        'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-app.yml/dispatches:*)',
        # e a NUVEM ajusta a PONTE do projeto de TESTE pelo robô dela (dono 08/12 noite, por escrito: "Autorizo a NUVEM no PC ajustar a
        # ponte do projeto de teste para aceitar o ramo app/atualiza-ao-vivo e disparar o robô configurar-teste; o oficial continua fechado")
        'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/configurar-teste.yml/dispatches:*)',
        'Bash(gh api repos/JamalYassine98/LaFouch/actions/workflows/configurar-teste.yml/runs:*)']
NUNCA = ['Bash(git push --force:*)', 'Bash(git push -f:*)', 'Bash(git push origin --force:*)', 'Bash(git push origin -f:*)',
         'Bash(git push --force-with-lease:*)', 'Bash(git push origin --force-with-lease:*)',
         'Bash(git push origin +:*)', 'Bash(git push --delete:*)', 'Bash(git push origin --delete:*)', 'Bash(git push origin :*)',
         'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/promover-app.yml:*)',
         'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-nuvem.yml:*)',
         'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/build-apk.yml:*)',
         'Bash(gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/build-windows.yml:*)',
         'Bash(gh api -X DELETE:*)', 'Bash(gh api -X PUT:*)', 'Bash(gh api -X PATCH:*)',
         'Bash(firebase:*)', 'Bash(gcloud:*)', 'Bash(curl:*)', 'Bash(wget:*)', 'Bash(rm -rf:*)', 'WebFetch']
SEM_CHAVES = ('ANTHROPIC_API_KEY', 'ANTHROPIC_RESERVA_API_KEY', 'ANTHROPIC_AUTH_TOKEN')
ESTADOS_FIM = ('pronto', 'erro', 'parado')
_ID = re.compile(r'^[a-z0-9][a-z0-9-]{3,60}$')
# DE ONDE O OLHO TRABALHA (dono 08/12 18:5x: "o certo é ele usar o plano de uso primeiro E DEPOIS os créditos" — as sessões SÃO os
# olhos do Argus): PRIMEIRO O LOGIN DO PLANO; quando o plano bate no limite (o Claude Code diz), o MESMO trabalho continua na mesma
# pasta pelos CRÉDITOS DE API (a chave), e os próximos vão direto aos créditos ATÉ A HORA QUE O CLAUDE CODE DISSE que o plano volta
# (o rate_limit_event do stream-json; sem a hora, PLANO_DESCANSA). Qualquer outra falha do plano também segue uma vez pelos créditos.
# Os créditos têm o TETO DO DIA = o que sobra ÷ os dias que faltam até CREDITO_ATE ("com calma, que eu quero ver os progressos");
# passou do teto, acabou ou passou a data → sem créditos, o trabalho para com o motivo. Cada trabalho anota o custo (caderno + resultado).
CREDITO_ATE = '2026-12-11 23:59'
GASTOS = os.path.join(SESSOES, 'gasto-api.jsonl')
PLANO_CHEIO = os.path.join(SESSOES, 'plano.json')   # o que o Claude Code disse do plano na última vez (o uso e até quando está cheio)
PLANO_DESCANSA = 3600   # s: limite sem a hora da volta (só pela frase) → os novos trabalhos vão aos créditos por este tempo
_LIMITE = re.compile(r"usage limit|limit reached|hit your (usage )?limit|out of (extra )?usage|weekly limit|limite de uso", re.I)


def _cotas():
    sys.path.insert(0, casa.cerebro()); import cotas; return cotas


def gasto_hoje(arq=None, hoje=None):
    arq = arq or GASTOS; hoje = hoje or time.strftime('%Y-%m-%d'); t = 0.0
    try:
        for l in open(arq, encoding='utf-8'):
            x = json.loads(l); t += x.get('usd', 0) if x.get('dia') == hoje else 0
    except (OSError, ValueError): pass
    return t


def teto_hoje(agora=None):
    """o teto de hoje = o que sobra dos créditos ÷ os dias que faltam até CREDITO_ATE (o dia de hoje conta). 0 = acabou ou passou a data."""
    agora = agora or time.time(); fim = time.mktime(time.strptime(CREDITO_ATE, '%Y-%m-%d %H:%M'))
    if agora > fim: return 0.0
    c = _cotas()
    try: sobra = max(0.0, c.limite('claude_mes_usd', agora) - (c._cad().le(c.periodo('claude_mes_usd', agora)).get('claude_mes_usd', 0)))
    except Exception: return 0.0
    dias = int((time.mktime(time.strptime(time.strftime('%Y-%m-%d', time.localtime(fim)), '%Y-%m-%d')) - time.mktime(time.strptime(time.strftime('%Y-%m-%d', time.localtime(agora)), '%Y-%m-%d'))) // 86400) + 1
    return sobra / max(1, dias)


def _chave(): return os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('STELLA_ANTHROPIC_API_KEY')


def creditos(agora=None, arq=None):
    """os créditos de API podem pagar um trabalho agora? (há chave e o gasto de hoje está abaixo do teto do dia)"""
    return bool(_chave()) and gasto_hoje(arq) < teto_hoje(agora)


def plano(arq=None):
    """o último retrato do plano que o próprio Claude Code mandou (rate_limit_event): o uso da semana e das 5 h, e até quando está cheio."""
    try: return json.load(open(arq or PLANO_CHEIO, encoding='utf-8'))
    except (OSError, ValueError): return {}


def plano_cheio(agora=None, arq=None):
    """o plano está no limite agora? (cheio até a hora que o Claude Code disse que volta)"""
    return (agora or time.time()) < float(plano(arq).get('cheio_ate') or 0)


def conta(agora=None, arq=None, cheio=None):
    """de onde o olho–PC começa agora: 'plano' (o login da semana) primeiro; 'api' (os créditos) só com o plano no limite."""
    return 'api' if plano_cheio(agora, cheio) and creditos(agora, arq) else 'plano'


def le_plano(saida):
    """o retrato do plano na saída do Claude Code (a linha rate_limit_event do stream-json; a última vale). {} = não veio."""
    rl = {}
    for l in (saida or '').splitlines():
        if '"rate_limit_event"' not in l: continue
        try: rl = json.loads(l).get('rate_limit_info') or rl
        except ValueError: pass
    if not rl: return {}
    jan = rl.get('unifiedWindows') or {}
    fora = [w for w in jan.values() if isinstance(w, dict) and w.get('status') == 'rejected'] or ([rl] if rl.get('status') == 'rejected' else [])
    return {'em': time.time(), 'semana': (jan.get('seven_day') or {}).get('utilization'), 'cinco_horas': (jan.get('five_hour') or {}).get('utilization'),
            'estado': rl.get('status'), 'cheio_ate': max([float(w.get('resetsAt') or 0) for w in fora] or [0])}


def bateu_limite(j, saida='', rl=None):
    """o Claude Code parou porque o PLANO bateu no limite? 1º pelo que ele mesmo manda (rate_limit_event "rejected"); 2º pela frase."""
    rl = le_plano(saida) if rl is None else rl
    if rl.get('cheio_ate'): return True
    return bool((j.get('is_error') or not j) and _LIMITE.search(str(j.get('result') or '') + ' ' + (saida or '')[-3000:]))
_RODANDO = globals().get('_RODANDO') or {}   # id -> {'proc', 'info', 'pasta', 't', 'log'} (a ponte recarrega o código: o dicionário fica)


def _agora(): return time.strftime('%Y-%m-%d %H:%M:%S')
def _g(raiz, *a, **k): return subprocess.run(['git', '-C', raiz] + list(a), capture_output=True, text=True, **k)
def ramo(p): return 'pc/%s/%s' % (p['papel'].lower(), p['id'])


def valida(p):
    """o pedido → ele mesmo, limpo; levanta ValueError com o motivo se pede algo fora do combinado."""
    if not isinstance(p, dict): raise ValueError('pedido que não é um objeto')
    pid, papel, tarefa, commit = str(p.get('id') or ''), str(p.get('papel') or '').upper(), str(p.get('tarefa') or '').strip(), str(p.get('commit') or '')
    if not _ID.match(pid): raise ValueError('id inválido')
    if papel not in PAPEIS: raise ValueError('papel desconhecido: %s' % papel)
    if not tarefa or len(tarefa) > 8000: raise ValueError('a tarefa precisa de 1 a 8000 letras')
    if not re.fullmatch(r'[0-9a-f]{7,40}', commit): raise ValueError('commit inválido (precisa do hash do main)')
    m = str(p.get('modelo') or '').lower()
    if m and m not in ('haiku', 'sonnet', 'opus'): raise ValueError('modelo desconhecido: %s' % m)
    return dict(p, id=pid, papel=papel, tarefa=tarefa, commit=commit, modelo=m or None)


# O PEDIDO QUE VEM DO CHAT DO APP (o chat único, aprovado 08/12: "APP, …" com a mesa fechada): a ponte do PC recebe a conversa e põe o
# pedido AQUI, na pasta local (sem passar pelo main); o resto é o mesmo caminho (o olho–PC, o ramo pc/<papel>/<id>, o resultado no ramo).
LOCAIS = os.path.join(SESSOES, 'pedidos')
CHAMADA = {'esboco': 'ESBOCO', 'app': 'APP', 'site': 'SITE', 'nuvem': 'NUVEM', 'pc': 'PC', 'plantas': 'PLANTAS', 'ideias': 'IDEIAS', 'ajudante': 'AJUDANTE'}
_SEP = re.compile(r'\s*(?:,|\be\b|\by\b|&|/)\s*')


def chamadas(texto):
    """as sessões chamadas pelo NOME no começo da mensagem ("APP, …", "APP e Esboço, …"), a mesma regra do chat do app
    (src/nucleo/chat-unico.js chatPara): os nomes seguidos até a 1ª palavra que não é nome; sem vírgula, só o primeiro. Robôs não contam."""
    import unicodedata
    n = ''.join(c for c in unicodedata.normalize('NFD', str(texto or '')) if unicodedata.category(c) != 'Mn').lower()
    out = []
    for parte in _SEP.split(n):
        w = (re.match(r'^[^a-z]*([a-z]+)', parte) or [None, ''])[1]
        if w not in CHAMADA: break
        if CHAMADA[w] not in out: out.append(CHAMADA[w])
        if ',' not in n: break
    return out


def pede_local(papel, tarefa, quem='chat', raiz=None, pasta=None, modelo=None):
    """o pedido do chat na pasta local (o plantão pega na próxima volta). Devolve o id. `modelo`: quem chama já sabe o peso (a mesa = conversa)."""
    raiz = raiz or casa.raiz(); pasta = pasta or LOCAIS; os.makedirs(pasta, exist_ok=True)
    _g(raiz, 'fetch', '-q', 'origin', 'main')
    pid = '%s-%s-%03d' % (papel.lower(), time.strftime('%m%d-%H%M%S'), int(time.time() * 1000) % 1000)
    p = {'id': pid, 'papel': papel, 'tarefa': tarefa, 'commit': _g(raiz, 'rev-parse', 'origin/main').stdout.strip(), 'quem': quem, 'em': _agora()}
    if modelo: p['modelo'] = modelo
    json.dump(valida(p), open(os.path.join(pasta, pid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    return pid


def locais(pasta=None):
    L = []
    for f in sorted(glob.glob(os.path.join(pasta or LOCAIS, '*.json'))):
        try: L.append(json.load(open(f, encoding='utf-8')))
        except ValueError: continue
    return L


def pedidos(raiz, pasta_locais=None):
    """os pedidos que estão no main (o canal é o mesmo dos recados) + os do chat do app (a pasta local)."""
    _g(raiz, 'fetch', '-q', 'origin', 'main', '+refs/heads/pc/*:refs/remotes/origin/pc/*')
    L = locais(pasta_locais)
    for f in _g(raiz, 'ls-tree', '--name-only', 'origin/main', PASTA + '/').stdout.split():
        if not f.endswith('.json'): continue
        try: L.append(json.loads(_g(raiz, 'show', 'origin/main:' + f).stdout))
        except ValueError: continue
    return L


def resultado(raiz, p):
    """o resultado que está no ramo do pedido (o que o olho–PC já contou), ou None."""
    r = _g(raiz, 'show', 'origin/%s:%s/resultados/%s.json' % (ramo(p), PASTA, p['id']))
    try: return json.loads(r.stdout) if r.returncode == 0 else None
    except ValueError: return None


def modelo(p):
    if p.get('modelo'): return p['modelo']
    sys.path.insert(0, casa.cerebro()); import escada
    return escada.modelo_argus(p['tarefa'])[0]   # o Argus decide pela escada (dono 09/12 08:58); sem cérebro, a lista de palavras


# A MEMÓRIA COMPARTILHADA, SÓ O PEDAÇO (dono na mesa 09/12 08:27–08:29: "por que todo chamado as sessões precisam ficar relendo TODA
# a memória? vocês são parte da Stella"): o Claude só sabe o que lê, então o plantão (grátis, sem IA) entrega ao olho, DENTRO da ordem,
# o cartão da sessão (quem é + o aberto, da FENIX) e os trechos da memória que o pedido toca — o olho não abre nada para começar.
CARTAO_SECOES = re.compile(r'^##\s.*(quem|aberto|cargo|papel)', re.I | re.M)
CARTAO_MAX, TRECHO_MAX = 2500, 500


def cartao(papel, raiz):
    """o cartão da sessão: só as seções 'quem você é' e 'aberto' da FENIX dela (cortadas), ou ''."""
    try: t = open(os.path.join(raiz, 'work/esbocos/FENIX-%s.md' % papel), encoding='utf-8').read()
    except OSError: return ''
    partes = re.split(r'(?m)^(?=##\s)', t)
    sel = [x.strip() for x in partes if CARTAO_SECOES.match(x)] or [t.strip()]
    return '\n\n'.join(sel)[:CARTAO_MAX]


def memoria_do_pedido(p, raiz, busca=None):
    """o pedaço da memória que o pedido precisa: o cartão + os trechos que o índice acha para a tarefa (a mesa é conversa: só o cartão)."""
    out = [cartao(p['papel'], raiz)]
    if not str(p.get('quem') or '').startswith('mesa'):
        try:
            if busca is None: sys.path.insert(0, os.path.join(casa.raiz(), 'work/stella/memoria')); import indice; busca = indice.busca
            out += ['[%s:%s] %s' % (r['arq'], r['linha'], r['texto'][:TRECHO_MAX]) for r in busca(p['tarefa'], 4)]
        except Exception: pass
    return '\n\n'.join(x for x in out if x)


def instrucao(p, memoria=''):
    return ('Você é o olho %s–PC do Argus (parte da Stella): o músculo da sessão %s, que mora na nuvem e conversa com o dono. Ela te '
            'mandou um trabalho. O CLAUDE.md (as regras) já vem carregado sozinho e a MEMÓRIA que o trabalho precisa vem logo abaixo: NÃO '
            'releia nada para começar (nem CLAUDE.md, nem a FENIX, nem .claude/agents/%s.md). Faltou um fato? python3 '
            'work/stella/memoria/indice.py busca "assunto" e abra só o trecho indicado (dono 09/12: a memória é da Stella, compartilhada; '
            'ler só o necessário). Você e a sessão de work/esbocos/FENIX-%s.md (o cartão abaixo sai dela) são a MESMA sessão (dono 08/12), só o lugar muda.\n\n'
            'A MEMÓRIA (o pedaço deste trabalho):\n%s\n\nO TRABALHO:\n%s\n\n'
            'NESTE MODO (sem janela, ninguém aprova comandos): trabalhe nesta pasta; o seu andamento vai no ramo %s (o plantão o envia). Você É a '
            'sessão: faça o trabalho inteiro do papel, inclusive PUBLICAR NO TESTE quando o papel e o pedido mandam (git push SEM forçar do '
            'ramo do papel ou do main, e o robô do Teste: gh api -X POST repos/JamalYassine98/LaFouch/actions/workflows/publicar-app.yml/'
            'dispatches -f ref=<ramo>). NUNCA o OFICIAL (promover-app, publicar-nuvem, Hosting oficial, APK), push forçado, chaves, firebase '
            'nem gcloud direto — o que precisar disso, pare e diga "precisa do dono: <o quê>". Não rode '
            'tools/status.py (a sessão da nuvem cuida do status). NADA EM SEGUNDO PLANO: rode cada comando e ESPERE o fim dele aqui (prova '
            'longa = em primeiro plano, com timeout grande) — neste modo a sua vez termina quando você para de escrever, e o que ficou rodando '
            'atrás se perde (app-1209-005937: parou em "Aguardando…" com a v669 pronta e nada commitado). Faça commits no caminho. No fim, escreva SÓ um resumo curto em português: o que fez, o que mudou '
            '(arquivos), as provas que rodou e o resultado de cada uma, e o que precisa da sessão ou do dono.'
            % (p['papel'], p['papel'], p['papel'].lower(), p['papel'], memoria or '(nada achado)', p['tarefa'], ramo(p)))


def _conta(pasta, p, info, log=''):
    """o andamento no ramo do pedido (a sessão lê pelo git): grava, commita e empurra SÓ o ramo pc/… (nunca o main)."""
    d = os.path.join(pasta, PASTA, 'resultados'); os.makedirs(d, exist_ok=True)
    json.dump(info, open(os.path.join(d, p['id'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if log: open(os.path.join(d, p['id'] + '.log'), 'w', encoding='utf-8').write(log[-60000:])
    _g(pasta, 'add', '-A'); _g(pasta, '-c', 'user.name=Argus PC', '-c', 'user.email=argus-pc@lafouch', 'commit', '-qm',
                               'olho %s–%s · %s · %s' % (p['papel'], 'NUVEM' if info.get('onde') == 'nuvem' else 'PC', p['id'], info['estado']))
    return _g(pasta, 'push', '-q', '-f', 'origin', 'HEAD:refs/heads/' + ramo(p)).returncode == 0


def comeca(raiz, p, claude=None, pasta_sessoes=SESSOES):
    """o olho–PC começa o pedido: a pasta do papel no commit pedido, o ramo novo e o `claude -p` sem as chaves. Volta o estado."""
    claude = claude or os.environ.get('STELLA_CLAUDE') or shutil.which('claude') or next(   # o instalador põe em ~/.local/bin, que o
        (c for c in (os.path.expanduser('~/.local/bin/claude'), os.path.expanduser('~/.claude/local/claude')) if os.access(c, os.X_OK)), None)   # plantão (aberto pela Stella) pode não ter no caminho
    pasta = os.path.join(pasta_sessoes, p['papel'].lower())
    info = {'id': p['id'], 'papel': p['papel'], 'quem': p.get('quem'), 'commit': p['commit'], 'ramo': ramo(p), 'pedido_em': p.get('em'), 'comeco': _agora(),
            'onde': os.environ.get('STELLA_ONDE') or 'pc'}
    if os.path.isdir(pasta): _g(raiz, 'worktree', 'remove', '--force', pasta); shutil.rmtree(pasta, ignore_errors=True)
    _g(raiz, 'worktree', 'prune')
    r = _g(raiz, 'worktree', 'add', '-q', '-f', '-B', 'lf-' + ramo(p), pasta, p['commit'])
    if r.returncode: raise ValueError('não montei o commit %s: %s' % (p['commit'][:12], r.stderr[-200:]))
    if not claude:
        info.update(estado='erro', motivo='o Claude Code não está instalado no Ubuntu do PC (instalar e entrar com o login do plano)', fim=_agora())
        _conta(pasta, p, info); return 'erro'
    info.update(modelo=modelo(p)); _lanca(pasta, p, info, conta(), claude, pasta_sessoes)
    _conta(pasta, p, info); return 'rodando'


# A SESSÃO NÃO NASCE DO ZERO (dono na mesa 09/12 08:55, "aplique IMEDIATAMENTE"): o próximo trabalho do mesmo papel, na mesma conta,
# RETOMA a conversa anterior (claude --resume) enquanto o que ela já leu ainda está no cache da Anthropic (RETOMA_SEG); depois disso
# reler a conversa velha inteira custa mais do que nascer com o cartão — nasce nova.
RETOMA_SEG = 300


def _retoma_arq(pasta_sessoes): return os.path.join(pasta_sessoes, 'retoma.json')


def guarda_conversa(papel, sid, conta_, pasta_sessoes=SESSOES, agora=None):
    try: d = json.load(open(_retoma_arq(pasta_sessoes), encoding='utf-8'))
    except (OSError, ValueError): d = {}
    d[papel] = {'sid': sid, 'conta': conta_, 'fim': agora or time.time()}
    json.dump(d, open(_retoma_arq(pasta_sessoes), 'w', encoding='utf-8'))


def conversa_viva(papel, conta_, pasta_sessoes=SESSOES, agora=None):
    """o id da conversa do papel para retomar, ou None (outra conta, passou do cache ou não há)."""
    try: x = json.load(open(_retoma_arq(pasta_sessoes), encoding='utf-8')).get(papel) or {}
    except (OSError, ValueError): return None
    ok = x.get('sid') and x.get('conta') == conta_ and (agora or time.time()) - float(x.get('fim') or 0) < RETOMA_SEG
    return x['sid'] if ok else None


def _lanca(pasta, p, info, qual, claude, pasta_sessoes=SESSOES):
    """roda o `claude -p` do pedido na pasta dele, pela conta `qual` ('plano' = o login, sem chaves · 'api' = os créditos)."""
    info.update(estado='rodando', conta=qual, teto_hoje_usd=round(teto_hoje(), 2), gasto_hoje_usd=round(gasto_hoje(), 2))
    env = {k: v for k, v in os.environ.items() if k not in SEM_CHAVES}   # o LOGIN DO PLANO por padrão
    if qual == 'api': env['ANTHROPIC_API_KEY'] = _chave()   # os créditos (só depois do plano)
    env.update({'STELLA_' + k: os.environ[k] for k in SEM_CHAVES[:2] if os.environ.get(k)})   # o cérebro da Stella (escada) ainda pensa (PC 08/12: sem isto, só o PC pequeno respondia)
    env.update(LF_GIT='0', LF_RAIZ=pasta)
    log = open(os.path.join(pasta_sessoes, p['id'] + ('.saida' if qual == 'plano' else '.saida-api')), 'w', encoding='utf-8')
    # stream-json + verbose: a 1ª linha (system/init) diz DE ONDE veio a chave (apiKeySource: 'none' = o plano); a última, o resultado
    ordem = instrucao(p, memoria_do_pedido(p, pasta))
    tarefa = ordem if not info.get('do_plano') else (ordem + ' (CONTINUAÇÃO: o trabalho começou pelo plano, que bateu no limite '
             'no meio; o que já foi feito está nesta pasta — confira com git status/git diff e continue de onde parou.)')
    sid = None if info.get('do_plano') else conversa_viva(p['papel'], qual, pasta_sessoes)
    if sid: info['retomou'] = sid
    pr = subprocess.Popen([claude, '-p', tarefa, '--model', info['modelo'], '--output-format', 'stream-json', '--verbose', '--permission-mode', 'acceptEdits',
                           '--allowedTools', ' '.join(PODE), '--disallowedTools', ' '.join(NUNCA)] + (['--resume', sid] if sid else []),
                          cwd=pasta, env=env, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    _RODANDO[p['id']] = {'proc': pr, 'info': info, 'pasta': pasta, 't': _RODANDO.get(p['id'], {}).get('t') or time.time(), 'log': log, 'p': p, 'claude': claude, 'sessoes': pasta_sessoes}


def _fecha(pid, estado=None, motivo=None):
    e = _RODANDO.pop(pid); e['log'].close(); info = e['info']
    saida = open(e['log'].name, encoding='utf-8', errors='ignore').read()
    j, ini = {}, {}
    for l in saida.splitlines():   # uma linha JSON por evento: o init (a fonte da chave) e o result (o resumo, o custo)
        try: x = json.loads(l)
        except ValueError: continue
        if isinstance(x, dict) and x.get('type') == 'system' and x.get('subtype') == 'init': ini = x
        if isinstance(x, dict) and x.get('type') == 'result': j = x
    if not j:   # o formato antigo (um JSON só) ainda é lido
        try: j = json.loads(saida[saida.find('{'):saida.rfind('}') + 1])
        except ValueError: j = {}
    info['fonte_chave'] = ini.get('apiKeySource') or '?'   # 'ANTHROPIC_API_KEY' = os créditos da API · 'none' = o login do plano
    rc = e['proc'].poll()
    rl = le_plano(saida)
    if rl:   # o retrato do plano (o uso da semana e das 5 h) fica guardado: é ele que decide o próximo trabalho
        if not rl['cheio_ate'] and info.get('conta') == 'plano' and bateu_limite(j, saida, rl): rl['cheio_ate'] = time.time() + PLANO_DESCANSA
        os.makedirs(os.path.dirname(PLANO_CHEIO), exist_ok=True); json.dump(rl, open(PLANO_CHEIO, 'w'))
        info['plano'] = {k: rl.get(k) for k in ('semana', 'cinco_horas', 'estado')}
    falhou = not estado and (rc != 0 or j.get('is_error') or not j)
    if falhou and info.get('conta') == 'plano' and not info.get('do_plano'):
        # O PROJETO NUNCA ESTANCA (dono 08/12: "precisa garantir que isso funciona"): o plano falhou — pelo limite (o Claude Code
        # disse) ou por QUALQUER outro motivo (frase nova, queda) — → o MESMO trabalho segue UMA vez pelos créditos, na mesma pasta.
        cheio = bateu_limite(j, saida, rl)
        if cheio and not rl:
            os.makedirs(os.path.dirname(PLANO_CHEIO), exist_ok=True); json.dump({'em': time.time(), 'estado': 'rejected', 'cheio_ate': time.time() + PLANO_DESCANSA}, open(PLANO_CHEIO, 'w'))
        if creditos():
            info.update(do_plano={'fim': _agora(), 'voltas': j.get('num_turns'), 'limite': cheio, 'resumo': str(j.get('result') or saida[-300:])[:300]})
            _lanca(e['pasta'], e['p'], info, 'api', e.get('claude') or 'claude', e.get('sessoes') or SESSOES)
            _conta(e['pasta'], e['p'], info, saida); return 'rodando'
        if cheio: motivo = motivo or 'o plano da semana bateu no limite e os créditos de hoje acabaram (ou passou a data) — continua quando o plano voltar'
    custo = float(j.get('total_cost_usd') or 0)
    info.update(estado=estado or ('pronto' if rc == 0 and not j.get('is_error') else 'erro'), saiu=rc, fim=_agora(),
                minutos=round((time.time() - e['t']) / 60, 1), resumo=str(j.get('result') or '')[:4000],
                voltas=j.get('num_turns'), custo_usd=custo)
    if info.get('conta') == 'api' and custo:   # o gasto dos créditos: no caderno das cotas (o bolso 'mes') e no diário de hoje
        try: _cotas().gastou('claude_mes_usd', custo)
        except Exception: pass
        os.makedirs(os.path.dirname(GASTOS), exist_ok=True)
        with open(GASTOS, 'a', encoding='utf-8') as f: f.write(json.dumps({'dia': time.strftime('%Y-%m-%d'), 'usd': custo, 'id': pid}) + '\n')
        info['gasto_hoje_usd'] = round(gasto_hoje(), 2)
    if motivo: info['motivo'] = motivo
    if ini.get('session_id'): guarda_conversa(e['p']['papel'], ini['session_id'], info.get('conta'), e.get('sessoes') or SESSOES)
    _conta(e['pasta'], e['p'], info, saida)
    return info['estado']


def _orfao(raiz, p, r, pasta_sessoes=SESSOES):
    pasta = os.path.join(pasta_sessoes, p['papel'].lower())
    if os.path.isdir(pasta): _g(raiz, 'worktree', 'remove', '--force', pasta); shutil.rmtree(pasta, ignore_errors=True)
    _g(raiz, 'worktree', 'prune'); _g(raiz, 'worktree', 'add', '-q', '-f', '-B', 'lf-' + ramo(p), pasta, 'origin/' + ramo(p))
    _conta(pasta, p, dict(r, estado='erro', motivo='o plantão do PC religou no meio do trabalho (o que já tinha sido feito está no ramo)', fim=_agora()))


def para(pid, motivo='o dono mandou parar'):
    e = _RODANDO.get(pid)
    if not e: return False
    e['proc'].kill()
    try: e['proc'].wait(10)
    except subprocess.TimeoutExpired: pass
    _fecha(pid, 'parado', motivo); return True


def olha(raiz=None, claude=None, pasta_sessoes=SESSOES, avisa=print):
    """uma volta: fecha o que terminou, para o que o dono mandou parar (ou passou do tempo) e começa o que é novo. Nunca levanta erro."""
    raiz = raiz or casa.raiz(); feitos = []
    for pid, e in list(_RODANDO.items()):
        if e['proc'].poll() is not None: feitos.append((pid, _fecha(pid)))
        elif time.time() - e['t'] > TEMPO_MAX: para(pid, 'passou de %d min' % (TEMPO_MAX // 60)); feitos.append((pid, 'parado'))
    try: L = pedidos(raiz, os.path.join(pasta_sessoes, 'pedidos'))
    except Exception as x: avisa('trabalho: não li os pedidos (%s)' % x); return feitos
    for bruto in L:
        try: p = valida(bruto)
        except ValueError as x: avisa('trabalho: pedido recusado (%s): %s' % (bruto.get('id'), x)); continue
        if bruto.get('para') and p['id'] in _RODANDO: para(p['id']); feitos.append((p['id'], 'parado')); continue
        if p['id'] in _RODANDO: continue
        r = resultado(raiz, p)
        if r and r.get('onde') == 'nuvem': continue   # o OLHO NA NUVEM pegou (o PC estava desligado): é dele até o fim (work/esbocos/olhos-nuvem)
        if r and r.get('estado') == 'rodando':   # ficou "rodando" de antes de o plantão religar: ninguém o acompanha mais — conta por quê
            try: _orfao(raiz, p, r, pasta_sessoes); feitos.append((p['id'], 'erro'))
            except Exception as x: avisa('trabalho %s: não marquei o órfão (%s)' % (p['id'], x))
            continue
        if r or bruto.get('para'): continue   # já começou (ou terminou) uma vez: nunca roda duas vezes o mesmo pedido
        mesa = str(p.get('quem') or '').startswith('mesa')   # o olho na mesa passa o tempo ESCUTANDO (quase nada de máquina): não espera a vez
        if any(e['p']['papel'] == p['papel'] for e in _RODANDO.values()): continue   # um por papel
        if not mesa and sum(1 for e in _RODANDO.values() if not str(e['p'].get('quem') or '').startswith('mesa')) >= MAX_JUNTOS: continue
        try: feitos.append((p['id'], comeca(raiz, p, claude, pasta_sessoes)))
        except Exception as x: avisa('trabalho %s não começou: %s' % (p['id'], x))
    for pid, est in feitos: avisa('trabalho %s → %s' % (pid, est))
    return feitos
